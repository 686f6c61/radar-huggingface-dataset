# matlod/minimax-h3-turnaround

## Resumen

H3 Turnaround es un LoRA de rango 16 publicado por el usuario matlod sobre el modelo base MiniMaxAI/MiniMax-H3, un modelo generativo de vídeo y audio. El adaptador convierte una única imagen de referencia y una instrucción en texto en cinco vistas coherentes del mismo sujeto con rotaciones progresivas, decodificadas como imágenes independientes de alta resolución en una sola pasada. La técnica, denominada por el autor "Contact-Sheet diffusion", reutiliza el eje temporal del latente de vídeo como un eje de posiciones (slots) para imágenes sueltas.

El adaptador ocupa 63 MB y se entrenó con 90 clips orbitales autogenerados (30 sujetos × 3 semillas, partición 75/15 por sujeto) usando un LoRA attention-only de rango 16 con alpha 16 sobre la partición `ref2va_pruned`. Se publican tres checkpoints según resolución y paso de entrenamiento (512² en paso 400 y 1500; continuación a 1024² en paso 600), con una transferencia de resolución medida hasta 2048² sin reescalado en el pipeline.

Es relevante porque resuelve de forma barata un problema habitual en pipelines de generación de personajes (turnarounds y hojas de personaje consistentes a partir de una sola foto) con una sola GPU y sin reentrenar el modelo base, aunque requiere flujos de muestreo específicos y no funciona con samplers estándar de vídeo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre transformer de difusión vídeo+audio MiniMax-H3; rank 16, alpha 16, attention-only (qkv/out en 50 bloques, 100 módulos) |
| Parametros totales | No disponible (el adaptador pesa 63 MB; el modelo base no se detalla) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (no aplica: modelo generativo de imagen/vídeo, no de texto) |
| Tipos de cuantizacion | No disponible para el LoRA; el modelo base cuantizado ocupa ~41 GiB en VRAM según la model card |
| Idiomas soportados | No disponible |
| Licencia | minimax (licencia "other", enlazada a la del modelo base MiniMaxAI/MiniMax-H3) |
| Formato de pesos | safetensors (3 ficheros, 63 MB cada uno; partición `ref2va_pruned`) |

## Arquitectura y entrenamiento

MiniMax-H3 es un modelo de vídeo y audio cuyo VAE almacena el vídeo como un keyframe más paquetes de cuatro fotogramas, y cuyo transformer está optimizado para mantener coherencia a lo largo de la línea temporal. El LoRA aprovecha esa propiedad: empaqueta cinco latentes de imagen independientes en las posiciones donde iría un latente de vídeo de cinco posiciones, estirando las posiciones temporales para que el modelo interprete que cubren un plano continuo. Cada "fotograma" es una imagen completa desde un ángulo de cámara distinto, de modo que la maquinaria de consistencia temporal se reutiliza como consistencia de identidad entre vistas. Como prueba de que el mecanismo es efectivamente temporal, el autor señala que aplicar el LoRA a generación de vídeo normal degrada el movimiento: las aspas de un molino aparecen como posiciones discretas superpuestas.

El entrenamiento usó un único dataset de 90 clips orbitales autogenerados (30 sujetos × 3 semillas, 75 de entrenamiento y 15 de validación separados por sujeto), configuración LoRA de rank 16 con alpha 16 y un adaptador de de-destilación de ostris (alpha) solo en tiempo de entrenamiento. Los checkpoints difieren únicamente en resolución y calendario: la ejecución a 512² usó lr 5e-5, adamw8bit, batch 1 con acumulación de gradiente 4 y flowmatch/shift, guardando en los pasos 400 (mejor seguimiento de instrucciones) y 1500 (mejor geometría de rotación); el checkpoint `1024cont_s600` continuó 200 pasos desde los pesos del paso 400 a 1024² con lr 1e-5. El coste de entrenamiento fue de ~6,8 s por paso, unas 2,8 h para la ejecución completa de 1500 pasos en una sola tarjeta. Una tercera rama entrenada desde cero a 1024² (400 pasos) no está publicada.

## Capacidades

- Generación de hojas de personaje (character sheets) de cinco vistas con rotación progresiva y coherente a partir de una sola imagen de referencia y una instrucción en texto.
- Transferencia de identidad desde fotografías reales nunca vistas en entrenamiento, aunque el LoRA solo se entrenó con sujetos generados por H3 (out-of-distribution).
- Denoising conjunto de las cinco vistas en una sola pasada, con decodificación independiente de cada imagen a resolución completa.
- Seguimiento de instrucciones configurable: el checkpoint del paso 400 responde mejor a instrucciones de estilo o fondo (por ejemplo, forzar un fondo neutro de estudio) a costa de una rotación menos marcada; el del paso 1500 prioriza la geometría de rotación.
- Control de fuerza del adaptador: 1.0 para rotación, ~0.7 para priorizar fidelidad a la escena.
- Generación sin upscaling: las vistas a 1024² y 2048² se generan desde ruido.
- Compatibilidad de flujo mediante el nodo ComfyUI-H3-ContactSheet (dos nodos personalizados que envuelven un sampler estándar).
- No disponible: tool calling, agentes, capacidades multilingües, visión o audio como tareas de entrada/salida propias del adaptador.

## Casos de uso

- Producción de hojas de personaje para animación o videojuegos: un ilustrador sube una única foto o render del personaje y obtiene en una pasada cinco ángulos coherentes a 1024² (~57 s en RTX PRO 6000), listos para usarse como referencia de modelado o texturizado.
- Aplicaciones de retrato y avatar: a partir de una foto de usuario se generan vistas consistentes para elegir el ángulo preferido o para alimentar pipelines de re-escena o manipulación de pose.
- Prototipado rápido de merchandising y figuras: las vistas rotadas a 2048² (~227 s) sirven como referencia de órbita para diseño de figuras o juguetes, como ilustran los ejemplos "fennec" y "toybot" de la model card.
- Integración en ComfyUI para estudios pequeños: el nodo ComfyUI-H3-ContactSheet permite a cualquier instalación que ya ejecute MiniMax-H3 vídeo producir hojas de contacto con el sampler estándar, con offload a RAM del sistema en GPUs de menos de 48 GB.
- Investigación sobre reutilización de ejes temporales: el adaptador es un caso de estudio reproducible (dataset, configuración, curva de pasos y log de investigación publicados) sobre cómo transferir conocimiento temporal de modelos de vídeo a tareas de imagen sin reentrenar el base.
- Generación de assets para catálogos e-commerce: con una imagen de producto se obtienen cinco perspectivas coherentes en una sola pasada, útil para fichas de producto o vistas previas 360 grados sintéticas.
- Evaluación de transferencia de resolución: como los pesos entrenados a 512² transfieren a 1024² y 2048² sin reescalado, se puede validar en producción el escalado vía tamaño de slot y no vía upscaler.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numéricos (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los únicos datos cuantitativos del autor son de tiempos, VRAM y configuración de entrenamiento:

| Perfil de inferencia | 512²/slot | 1024²/slot | 2048²/slot |
|---|---|---|---|
| Tiempo por hoja (RTX PRO 6000, cap 450 W, 28 pasos) | ~10 s | ~57 s | ~227 s |
| VRAM pico | 41 GiB | 42 GiB | 47 GiB |

Además, el entrenamiento registró ~6,8 s por paso y ~2,8 h para 1500 pasos en una GPU, y el adaptador pesa 63 MB.

## Requisitos de hardware

- VRAM estimada: 41-47 GiB en el CLI de Python incluido, que mantiene residente el modelo base cuantizado (~41 GiB) sin offload en streaming.
- GPU recomendadas: NVIDIA con 48 GB o más para la ruta CLI (el autor usó una RTX PRO 6000 con cap de 450 W); el nodo de ComfyUI hace offload a RAM del sistema y no tiene ese límite, así que funciona en cualquier tarjeta que ya pueda ejecutar vídeo de MiniMax-H3, a cambio de ser más lento.
- Cabe en GPU de consumo: no en la ruta CLI directa (más de 48 GB); en la ruta ComfyUI, sí en cualquier configuración que soporte MiniMax-H3 con offload.
- Almacenamiento y software: ~43 GB de disco para los pesos base (descarga automática del repack público de Comfy-Org, sin login), Linux y Python 3.10+.
- Opciones de despliegue: CLI de ai-toolkit con la extensión five-view; nodo ComfyUI-H3-ContactSheet con sampler estándar. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput medidos: ~10 s, ~57 s y ~227 s por hoja de cinco vistas a 512², 1024² y 2048² respectivamente, con 28 pasos en una RTX PRO 6000 a 450 W.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. Como referencia estructural, el propio adaptador se compara en la model card con el modelo base MiniMax-H3 sin el LoRA (filas superiores de los ejemplos before/after con el mismo prompt y semilla), pero sin cifras numéricas publicadas.

## Limitaciones y advertencias

- El LoRA degrada activamente el movimiento si se aplica a generación de vídeo normal: no debe usarse con flujos de vídeo estándar.
- No funciona "soltándolo" en `loras/` con un workflow normal de ComfyUI: los samplers estándar no realizan el empaquetado de cinco slots; es necesario el nodo específico o el CLI incluido.
- El back-loading temprano del arco a 2048² no se corrige entrenando a 1024² (es un efecto de muestreo dependiente de la resolución), según el autor.
- El checkpoint `1024cont_s600` responde peor a la sobrescritura de instrucciones de estilo (fondo de estudio) que el `512_s400_instruct`.
- La transferencia de identidad desde fotos reales es out-of-distribution: funciona según el autor, pero no se garantiza su robustez.
- Riesgo de alucinación de identidad y de deriva entre vistas: no se han publicado métricas cuantitativas de consistencia ni evaluaciones independientes.
- Restricciones de licencia: el adaptador hereda la licencia "minimax" del modelo base (license_name minimax, license_link a MiniMaxAI/MiniMax-H3), con condiciones de uso comercial no detalladas en la información disponible; conviene revisar la licencia del base antes de uso comercial.
- La ruta CLI exige GPU NVIDIA de 48 GB o más y Linux; no se documenta soporte para otras plataformas.
- Los datos de idioma y de número de parámetros del modelo base no están disponibles en la ficha del adaptador.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/matlod/minimax-h3-turnaround
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Nodo de ComfyUI: https://github.com/matlowai/ComfyUI-H3-ContactSheet
- Toolkit de entrenamiento (ai-toolkit): https://github.com/ostris/ai-toolkit

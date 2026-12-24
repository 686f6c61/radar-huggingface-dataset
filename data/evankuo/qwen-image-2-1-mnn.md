# evankuo/Qwen-Image-2.1-MNN

## Resumen
Qwen-Image-2.1-MNN es la conversión al runtime MNN de Alibaba del modelo de generación y edición de imágenes Qwen/Qwen-Image-2.1, cuantizado a int4 para inferencia on-device en Android con aceleración OpenCL sobre la GPU Adreno. Lo publica el usuario evankuo (no es la conversión oficial de Qwen) y sustituye el pipeline original de diffusers por grafos MNN ejecutables en móvil, con un DiT de 7B en un solo stream y un text encoder Qwen3-VL-8B-Instruct también cuantizado.

El aporte diferencial es la viabilidad práctica en un teléfono: pese a los 4,5 GB del DiT en int4 y los 5,4 GB del encoder de texto, el repo incluye un VAE destilado (TAEQI2.1, 31 MB, unas 200 veces más rápido de decodificar que el VAE real de 0,66 GB) y un LoRA Turbo opcional que reduce la generación de 20-40 pasos a una agenda fija de 6 pasos sin CFG. En un Snapdragon 8 Gen 2 (Adreno 740, 16 GB de RAM) se han medido 216-235 s para texto-a-imagen a 512×512 con Turbo y 196-200 s para edición de imagen a 352×448.

Su relevancia actual reside en que demuestra un caso completo de difusión de 7B de parámetros ejecutándose en Android: entrada de texto (y visión para edición), DiT en la GPU vía OpenCL, VAE en GPU y pesos int4 con capas pequeñas en int8. El repo ocupa 28,9 GB porque incluye variantes opcionales (Turbo, 2 bits) además del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (transformer de difusion) 7B de un solo stream, 32 bloques + norm_out/proj_out; encoder de texto Qwen3-VL-8B-Instruct; VAE opcional o TAEQI2.1 destilado |
| Parametros totales | 7B en el DiT; ~8B en el encoder de texto Qwen3-VL-8B-Instruct (el repo no desglosa el total combinado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (es text-to-image, no un modelo de texto generativo) |
| Tipos de cuantizacion | DiT int4 (bloques 32) con capas pequenas int8; variante opcional Q2_K (2 bits); encoder de texto int4; proyecciones de texto int8 y de latentes fp16 |
| Idiomas soportados | no disponibles (no declarados en la model card) |
| Licencia | qwen-research (etiquetada como "other" en el Hub, con arquivo LICENSE propio) |
| Formato de pesos | MNN (.mnn + .weight), mas configuraciones JSON (te_config.json, te_vl_config.json) |

## Arquitectura y entrenamiento
El modelo es un Qwen-Image-2.1 convertido a MNN mediante el runtime de Alibaba. La columna vertebral es un DiT de 7B parámetros y un solo stream con 32 bloques; las lineales de bloque se cuantizan a int4 con grupo 32 y las capas pequeñas a int8, lo que reduce el DiT a 4,5 GB. Las proyecciones de entrada son dos grafos separados: `txt_in.mnn` (int8, para tokens de texto) e `img_in.mnn` (fp16, para latentes). El encoder de texto es Qwen3-VL-8B-Instruct en int4 (5,4 GB), exportado desde el repo `taobao-mnn/Qwen3-VL-8B-Instruct-MNN`, con dos configuraciones: `te_config.json` en modo solo texto y `te_vl_config.json` que activa la torre visual (`visual.mnn`) para la edición de imagen. En ambos casos devuelve la última capa del decodificador antes de la norma final.

Para la decodificación visual se ofrecen dos opciones. Por defecto se usa TAEQI2.1, un VAE destilado de 31 MB que mapea directamente al mismo espacio latente que el VAE real, decodifica en GPU y es unas 200 veces más rápido. Como alternativa se incluye el VAE real de Qwen-Image-2.1 (64 canales de latente a RGBA, fp16, 0,66 GB), opcional para máxima fidelidad. La variante Turbo aplica el LoRA Viggle-turbo sin fusionar: los pesos int4 base se mantienen intactos y la corrección de rango 128 se añade como rama fp16 por capa afectada, con agenda fija de 6 pasos sin CFG. Existen también variantes en Q2_K (2 bits) que ocupan 3,6-4,3 GB, más pequeñas pero no más rápidas. Los datos de entrenamiento (tokens, composición del dataset, RLHF/DPO) no figuran en la información disponible y corresponden al modelo base Qwen/Qwen-Image-2.1.

## Capacidades
- Generación de texto a imagen con cualquier resolución cuyos lados sean múltiplos de 32, desde 256×256.
- Edición de imagen (imagen + instrucción textual) con preservación de identidad facial y cambio de vestuario o fondo.
- Siete relaciones de aspecto configurables en tres presupuestos de píxeles (~512², ~384² y ~320²): 512×512, 576×448, 672×384, 480×320, 384×288.
- Modo Turbo de 6 pasos con LoRA integrado sin fusionar, que aproximadamente reduce a la mitad el tiempo total frente a 20 pasos.
- Inferencia completamente on-device en Android con OpenCL sobre la GPU Adreno.
- VAE destilado opcional (TAEQI2.1) con decodificación en GPU, o VAE real para máxima fidelidad.
- Decodificación en GPU evitando el fallback forzado a CPU.
- No se documentan capacidades de tool calling, agentes ni multi-step reasoning: se trata de un modelo de imagen, no de un LLM conversacional.

## Casos de uso
- Aplicaciones Android de generación de imágenes sin conexión: el DiT int4 de 4,5 GB más el text encoder de 5,4 GB caben en un dispositivo de 16 GB y generan 512×512 en ~216-235 s con Turbo, suficiente para un generador offline integrado en la app.
- Edición de fotos en el propio móvil: con el modo con torre visual (`te_vl_config.json`) el modelo edita una imagen 352×448 en ~196-200 s con Turbo, permitiendo cambios de ropa y fondo manteniendo la cara, útil en apps de retoque o pruebas de vestuario.
- Prototipado y demostraciones en dispositivo: el repo `github.com/scsonic/libQwenImage21` incluye librería Android y app demo, lo que facilita validar flujos de texto-a-imagen y edición sin backend GPU.
- Investigación sobre difusión cuantizada en móvil: permite medir calidad int4/Q2_K frente a int8-fp16 y comparar el impacto de TAEQI2.1 contra el VAE real sin salir de Android.
- Generación de avatares o imágenes de perfil a bajas resoluciones (320²-512²): con 7 relaciones de aspecto disponibles, se ajusta a formatos cuadrados y verticales de redes sociales con consumo de RAM controlado.
- Bancos de pruebas de optimización OpenCL: el proyecto sirve para evaluar tiempos por paso del DiT (19,1-22 s/step según variante y resolución) y comparar el efecto del LoRA unmerged frente a fusionado en pesos int4.
- Aplicaciones de escritorio o embebido con MNN: al ser un runtime multiplataforma, los grafos `.mnn` pueden ejecutarse fuera de Android en otros dispositivos compatibles con MNN, aunque la documentación disponible valida únicamente el caso Android con OpenCL.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card solo aporta tiempos de ejecución medidos en un Snapdragon 8 Gen 2 (Adreno 740, 16 GB RAM, Android 13):

| Prueba | Configuracion | Tiempo total | Detalle |
|---|---|---|---|
| Texto a imagen 448×576 | Base, 20 pasos | 451 s | DiT 19,1 s/paso en OpenCL fp16 |
| Edicion de imagen 352×448 | Base, 20 pasos | 348 s | DiT 12,6 s/paso |
| Texto a imagen 512×512 | Turbo, 6 pasos | ~216-235 s | Text encoder ~15 s, DiT ~22 s/paso, VAE ~18 s |
| Edicion de imagen 352×448 | Turbo, 6 pasos | ~196-200 s | Text encoder 20-80 s con vision (P≈680), DiT ~18 s/paso, VAE ~13 s |

## Requisitos de hardware
- Dispositivo probado: Snapdragon 8 Gen 2 (Adreno 740), 16 GB de RAM, Android 13; se asume que el espacio de almacenamiento debe cubrir los 28,9 GB del repo completo o la descarga filtrada por defecto.
- VRAM o RAM estimada: no disponible de forma explícita; el autor valida 16 GB de RAM del sistema para cargar DiT base (4,5 GB), text encoder (5,4 GB), VAE real (0,66 GB) o TAEQI2.1 (31 MB) y las proyecciones (36 MB). El runtime usa el modelo en llama- o mmap- style sobre memoria del sistema, no memoria de GPU dedicada.
- GPU compatibles: la ruta validada es GPU Adreno con OpenCL (Adreno 740 en la medición). Otras GPUs Adreno, Mali o GPUs de escritorio no están documentadas en la información disponible.
- Cabe en GPU de consumidor: no se documentan pruebas en RTX 4090, A100, H100 ni otras GPU de escritorio para esta conversión MNN.
- Opciones de despliegue: runtime MNN (Alibaba/MNN) vía librería Android y app demo del repo `scsonic/libQwenImage21`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplican a un modelo de difusión MNN). El modelo base Qwen/Qwen-Image-2.1 puede desplegarse con diffusers/ComfyUI, pero esta conversión está pensada para MNN on-device.
- Latencia y throughput medidos en Snapdragon 8 Gen 2: 19,1-22 s por paso de DiT según variante y resolución; totales entre 196 s y 451 s según modo, resolución y número de pasos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen-Image-2.1-MNN (esta conversion) | DiT 7B + encoder 8B | Cualquier tamano con lados multiplo de 32, desde 256×256; 7 relaciones de aspecto | Solo tiempos en Snapdragon 8 Gen 2: 196-451 s segun modo | qwen-research | Android (MNN, int4/Q2_K, Turbo opcional) |
| Qwen/Qwen-Image-2.1 (base original) | no disponible en la informacion | no disponible | no disponible | no disponible en la informacion | Hugging Face (diffusers/ComfyUI) |
| Viggle/Qwen-Image-2.1-viggle-turbo (LoRA) | Adaptador LoRA sobre el modelo base | 6 pasos sin CFG | El autor de MNN mide 10-25% de sobrecoste por paso frente al base en diffusers/ComfyUI | no disponible en la informacion | Hugging Face |
| taobao-mnn/Qwen3-VL-8B-Instruct-MNN (encoder de texto) | 8B, int4 | no disponible | no disponible | no disponible en la informacion | Hugging Face (usado como encoder de este modelo) |

## Limitaciones y advertencias
- La licencia es qwen-research y, aunque en el Hub figure como "other", impone restricciones al modelo base Qwen-Image-2.1 que deben revisarse antes de cualquier uso comercial; no se puede asumir uso comercial libre.
- Es una conversión no oficial de un tercero (evankuo): no está respaldada por Qwen ni por Alibaba, y la cuantización int4/Q2_K puede introducir pérdida de calidad no cuantificada con benchmarks.
- Los tiempos son elevados para uso interactivo: entre 3 y 7,5 minutos por imagen en el único dispositivo probado (Snapdragon 8 Gen 2), incluso con Turbo.
- El LoRA Turbo aplicado sin fusionar añade un 10-25% de tiempo por paso y ocupa 5,2 GB frente a los 4,5 GB del DiT base; fusionado en int4 es, según el propio README del LoRA, una vía con pérdida.
- Las variantes 2 bits (Q2_K, 3,6 GB) son más pequeñas pero no más rápidas, lo que indica que el cuello de botella es el cómputo del DiT, no el ancho de banda; la calidad resulta afectada por cuantización más agresiva.
- El VAE por defecto (TAEQI2.1) es destilado y decodifica ~200 veces más rápido, pero no es idéntico al VAE real; para fidelidad máxima hay que intercambiarlo por los 0,66 GB del VAE real.
- No hay idiomas soportados declarados ni datos de sesgos o tasas de alucinación de imagen (artefactos, texturas incorrectas) en la información disponible.
- El repo completo ocupa 28,9 GB; en dispositivos con poco espacio hay que filtrar la descarga (por ejemplo, excluyendo el VAE real y las variantes opcionales).
- El encoder de texto Qwen3-VL-8B-Instruct en int4 (5,4 GB) domina el consumo de RAM junto al DiT; en dispositivos con 8 GB de RAM no está validado.
- La model card solo valida Android 13 con OpenCL en Adreno 740; otros SoCs, versiones de Android o entornos de escritorio no tienen garantía.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/evankuo/Qwen-Image-2.1-MNN
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1
- Runtime MNN: https://github.com/alibaba/MNN
- Librería Android y app demo: https://github.com/scsonic/libQwenImage21
- LoRA Turbo (Viggle): https://huggingface.co/Viggle/Qwen-Image-2.1-viggle-turbo
- VAE destilado TAEQI2.1: https://huggingface.co/madebyollin/taeqi2_1
- Encoder de texto MNN: https://huggingface.co/taobao-mnn/Qwen3-VL-8B-Instruct-MNN

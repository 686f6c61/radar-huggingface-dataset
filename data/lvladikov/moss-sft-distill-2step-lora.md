# lvladikov/MOSS-SFT-Distill-2step-LoRA

## Resumen

MOSS-SFT-Distill-2step-LoRA es un adaptador LoRA de destilación por pasos (step distillation) para el modelo de difusión texto-a-imagen MOSS-Image SFT, desarrollado por el usuario lvladikov. Su propósito es reducir drásticamente el coste computacional de la inferencia: consigue que el modelo base genere una imagen en 2 pasos con CFG 1 (2 llamadas al modelo) en lugar de los 50 pasos con CFG 3 (100 llamadas) que requiere el modelo profesor, lo que supone aproximadamente 19 veces menos tiempo de GPU por imagen.

El adaptador se entrenó partiendo de un LoRA previo de 4 pasos del mismo autor (a 60.000 muestras) y se ajustó para que, en 2 pasos y desde el mismo ruido inicial, produzca la imagen que el LoRA de 4 pasos genera en 4. Se entrenó con 21.000 muestras y 34.000 prompts del dataset de Lakonik, con rango 64 sobre 252 módulos, en una NVIDIA H200 durante unas 8 horas y después en una B300 durante unas 6 horas.

Es relevante porque demuestra que la destilación por pasos sobre modelos de difusión de texto a imagen permite obtener calidad de detalle fino comparable al profesor (1,01 veces en textura fina) con una fracción del coste, lo que habilita prototipado rápido y generación masiva en entornos con recursos limitados. El checkpoint publicado es `chk00021000`, de 4 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusión texto-a-imagen MOSS-Image SFT |
| Parametros totales | no disponible (rango 64, 252 módulos) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen; prompts de texto) |
| Tipos de cuantizacion | no disponible (pesos en bf16 según la model card) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (diffusers) y variante `_comfyui` para ComfyUI |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 64 aplicado sobre 252 módulos del modelo base MOSS-Image SFT, un modelo de difusión para generación de imágenes a partir de texto. La innovación principal es la destilación por pasos: en lugar de ejecutar el muestreo completo de 50 pasos con classifier-free guidance (CFG 3, dos llamadas al modelo por paso), el LoRA permite muestrear en 2 pasos con CFG 1 siguiendo su propio calendario de ruido (σ = 1,0 y 0,91).

El entrenamiento partió del checkpoint `chk00060000` del LoRA de 4 pasos del mismo autor y se realizó con 21.000 muestras y 34.000 prompts procedentes del dataset de 3 millones de prompts de Lakonik. Se cubrieron 12 resoluciones de entrenamiento, desde 768×512 y 512×768 hasta 1824×1024 y 1024×1824. El entrenamiento se llevó a cabo en una NVIDIA H200 (unas 8 horas) y después en una NVIDIA B300 (unas 6 horas). La model card advierte de que en ComfyUI debe usarse el archivo `_comfyui` a fuerza 1.0, ya que ComfyUI suma el LoRA a los pesos bf16 y redondea la suma, lo que puede degradar un cambio tan pequeño como el de este adaptador.

## Capacidades

- Generación de imágenes texto-a-imagen en 2 pasos con CFG 1, frente a los 50 pasos con CFG 3 del modelo profesor.
- Renderizado de detalle fino comparable al profesor: 1,01 veces la textura fina del profesor en 22 prompts de prueba a 1024×1024.
- Generación de texto legible dentro de la imagen: acierta todas las cadenas solicitadas en 13 de 15 prompts de prueba de texto a 1024×1024 (el profesor, 15; el 2-step de akhaliq, 6).
- Soporte de 12 resoluciones entrenadas, tanto horizontales, verticales como cuadradas, hasta 1824×1024 y 1024×1824.
- Fidelidad de color cercana al profesor (0,98 veces) y ligero aumento de luminosidad (+3,3 L* en escala 0–100, con ±0,8).
- Integración con diffusers/Python y con ComfyUI mediante archivo específico `_comfyui`.
- Ocho flujos de trabajo de ComfyUI incluidos: texto a imagen, layout, edición de imagen y PiD 4×, para ComfyUI local y Comfy Cloud.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).

## Casos de uso

- Prototipado rápido de conceptos visuales: con 2 pasos y CFG 1, el LoRA permite iterar sobre prompts y composiciones en una fracción del tiempo, ideal para explorar direcciones creativas antes de fijar una idea.
- Generación masiva de borradores: al reducir unas 19 veces el tiempo de GPU por imagen (20,2 s frente a 387,3 s para 22 imágenes a 1024×1024 en Comfy Cloud), resulta adecuado para producir grandes volúmenes de imágenes de baja fidelidad para revisión o selección.
- Previsualización en pipelines de diseño: integrado en ComfyUI con los flujos incluidos, permite previsualizar resultados de texto a imagen, layout y edición de imagen antes de lanzar la generación final con el modelo completo.
- Generación de imágenes con texto incrustado: su buena tasa de acierto en texto legible (13 de 15 prompts) lo hace útil para bocetos de carteles, menús o rótulos donde el texto es parte del diseño.
- Creación de imágenes en resoluciones variadas: las 12 resoluciones entrenadas permiten generar formatos horizontales, verticales y cuadrados para maquetación web, redes sociales o impresión preliminar.
- Edición de imagen y upscaling PiD 4×: los flujos de ComfyUI incluyen edición de imagen y PiD 4×, lo que permite tareas de retoque y ampliación dentro del mismo entorno.
- Entornos con recursos limitados: al necesitar solo 2 llamadas al modelo por imagen, es viable en configuraciones de GPU más modestas que las requeridas por el muestreo completo del profesor.

## Benchmarks y rendimiento

| Metrica | Este LoRA (2 pasos) | LoRA de 4 pasos | Profesor (50 pasos, CFG 3) | 2-step de akhaliq |
|---|---|---|---|---|
| Llamadas al modelo por imagen | 2 | 4 | 100 | no disponible |
| Tiempo de GPU (22 imágenes, 1024×1024, Comfy Cloud) | 20,2 s | no disponible | 387,3 s | no disponible |
| Textura fina (vs. profesor) | 1,01× | no disponible | 1,00× (referencia) | 0,37× |
| Color (vs. profesor) | 0,98× | no disponible | 1,00× (referencia) | no disponible |
| Luminosidad (vs. profesor) | +3,3 L* (±0,8) | no disponible | referencia | no disponible |
| Prompts de texto correctos (de 15) | 13 | no disponible | 15 | 6 |
| Detalle fino relativo al LoRA de 4 pasos (1824×1024) | 0,92× | 1,00× (referencia) | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; depende del modelo base MOSS-Image SFT y de la resolución. El adaptador LoRA en sí ocupa 1,4 GB en el repositorio.
- GPU recomendadas: el entrenamiento se realizó en NVIDIA H200 y B300; para inferencia se puede usar cualquier GPU compatible con el modelo base.
- Cabe en GPU de consumo: no disponible (no se especifica en la información proporcionada).
- Opciones de despliegue: diffusers (Python) y ComfyUI (archivo `_comfyui` a fuerza 1.0), tanto en local como en Comfy Cloud.
- Latencia y throughput: 20,2 s de tiempo de GPU facturado para 22 imágenes a 1024×1024 en Comfy Cloud (mediana de tres ejecuciones), frente a 387,3 s del profesor; aproximadamente 19 veces menos tiempo de GPU por imagen.

## Comparativa con modelos similares

| Modelo | Tipo | Pasos / CFG | Llamadas al modelo | Textura fina vs. profesor | Texto correcto (de 15) | Licencia |
|---|---|---|---|---|---|---|
| MOSS-SFT-Distill-2step-LoRA (este) | LoRA de destilación | 2 / CFG 1 | 2 | 1,01× | 13 | Apache 2.0 |
| MOSS-SFT-Distill-4step-LoRA | LoRA de destilación | 4 / no disponible | 4 | no disponible | no disponible | Apache 2.0 |
| 2-step de akhaliq | LoRA de destilación | 2 / no disponible | 2 | 0,37× | 6 | no disponible |
| MOSS-Image SFT (profesor) | Modelo base | 50 / CFG 3 | 100 | 1,00× (referencia) | 15 | no disponible |

## Limitaciones y advertencias

- Calidad inferior al LoRA de 4 pasos: conserva 0,92 veces el detalle fino del LoRA de 4 pasos a 1824×1024, por lo que este último es preferible cuando se busca máxima calidad.
- Pensado principalmente para previsualizaciones y borradores, según advierte el propio autor.
- Mayor tasa de fallos que el profesor: 13 de 15 prompts de texto correctos frente a 15 del profesor.
- Ligero desvío de luminosidad respecto al profesor (+3,3 L*), aunque coherente con el tono del LoRA de 4 pasos del que parte.
- En ComfyUI es obligatorio usar el archivo `_comfyui` a fuerza 1.0; usar el archivo de diffusers en ComfyUI puede degradar el resultado por el redondeo de la suma de pesos.
- Sesgos conocidos: no disponible.
- Riesgo de alucinación visual (elementos no solicitados en la imagen): no cuantificado en la información disponible.
- Idiomas soportados: no disponible.
- Licencia Apache 2.0, que permite uso comercial, pero conviene verificar la licencia del modelo base MOSS-Image SFT antes de desplegar en producción.
- Sin descargas ni likes en el momento de la consulta (0 descargas, 0 likes), lo que implica escasa validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lvladikov/MOSS-SFT-Distill-2step-LoRA
- LoRA de 4 pasos del mismo autor: https://huggingface.co/lvladikov/MOSS-SFT-Distill-4step-LoRA
- Modelo base MOSS-Image SFT: https://huggingface.co/OpenMOSS-Team/MOSS-Image-SFT
- Dataset de prompts de Lakonik: https://huggingface.co/datasets/Lakonik/t2i-prompts-3m

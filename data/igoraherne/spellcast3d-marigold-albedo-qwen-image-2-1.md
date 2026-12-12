# IgorAherne/spellcast3d-marigold-albedo-qwen-image-2.1

## Resumen

Spellcast3D Albedo es un adaptador LoRA para el transformer de Qwen-Image 2.1 Turbo, acompanado de un decodificador VAE afinado, que convierte una imagen RGB en su mapa de albedo (color base sin iluminacion). Lo desarrolla Igor Aherne como componente del pipeline local Spellcast3D, orientado a la generacion de props 3D: cuando varias vistas pintadas por IA se proyectan sobre una malla, las diferencias de iluminacion entre vistas generan costuras visibles; el albedo elimina esa iluminacion y permite reiluminar de forma coherente en cualquier motor de juego.

Tecnicamente no es un modelo generativo de texto a imagen al uso: es un adaptador de rango 128 (alpha 128) sobre 229 capas del transformer de Qwen-Image 2.1 Turbo, mas un decodificador VAE afinado, entrenados con la receta de albedo de Marigold V2. La inferencia es una unica pasada del transformer sobre el latente de la imagen sin ruido anadido, en el timestep 0.498046875, con un embedding de prompt fijo de 38 tokens y sin codificador de texto en tiempo de ejecucion.

Su relevancia practica es doble: por un lado, supera al pipeline Marigold V2 basado en Qwen-Image-Edit-2509 (20 B) en el split de test de Hypersim con un modelo base de 7 B, y por otro ofrece un camino de despliegue ligero (684 MB de LoRA + 518 MB de decoder) integrable en stable-diffusion.cpp y en el propio Spellcast3D.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer de difusion Qwen-Image 2.1 Turbo + decodificador VAE afinado (recipe Marigold V2) |
| Parametros totales | No disponible (modelo base Qwen-Image 2.1 Turbo, 7 B; LoRA de 684 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (entrada de imagen; lado multiplo de 32 px, entrenado hasta 1024 px) |
| Tipos de cuantizacion | Modelo base en NF4 durante entrenamiento; LoRA y decoder en bf16; salida de albedo en 8 bits con gamma 2.2 |
| Idiomas soportados | No disponible (no procesa texto; usa un embedding de prompt fijo) |
| Licencia | Qwen Research License Agreement (qwen-research); uso comercial de renders permitido, reventa del modelo no |
| Formato de pesos | safetensors (albedo_lora.safetensors, albedo_vae.safetensors, albedo_condition.safetensors) |

## Arquitectura y entrenamiento

El adaptador se compone de tres piezas: una LoRA de rango 128 y alpha 128 aplicada a 229 capas del transformer de Qwen-Image 2.1 Turbo (684 MB en bf16), un decodificador VAE afinado que reutiliza el codificador original de Qwen-Image 2.1 (518 MB) y un tensor de condicionamiento fijo `prompt_embeds` de forma [38, 4096] extraido del codificador de texto de Qwen-Image 2.1. La inferencia codifica la imagen RGB en [-1, 1] con un canal alfa a 1, normaliza el latente con la media y desviacion del VAE, ejecuta una pasada del transformer sin ruido en el timestep 0.498046875 (0.499 en bf16), resta la velocidad predicha, desnormaliza y decodifica con el VAE afinado, con recorte a [-1, 1]. La conversion final `(x + 1) / 2` da albedo lineal en [0, 1].

El entrenamiento mezclo al 50 % por paso Hypersim (escenas interiores a 1024x768 nativo) y 6.208 objetos de Arb-Objaverse con licencia CC-BY o CC0 (12 vistas x 7 iluminaciones, renders de 512 px dibujados a 512, 768 o 1024 px, con la codificacion Filmic de Blender deshecha). La funcion de perdida combina L1 enmascarada sobre albedo lineal y 0,2 veces una perdida espacial DINOv3 (DINOv3 congelado, solo como perdida; no se distribuyen sus pesos). Se ejecutaron 30.000 pasos con batch 1, AdamW de 8 bits, learning rate 5e-5 con 200 pasos de calentamiento y decaimiento lineal hasta 5e-6 en el paso 20.000; transformer base en NF4, LoRA y decoder en bf16, sobre una RTX 5090 durante 14 horas. La validacion se mantuvo plana en los ultimos 10.000 pasos.

## Capacidades

- Descomposicion intrinseca: extrae el albedo (color base) de una imagen, eliminando iluminacion y sombreado.
- Delighting: separa la iluminacion horneada de texturas pintadas para permitir reiluminacion en motor.
- Texturizado multi-vista: genera albedo por vista para proyectar sobre mallas 3D sin costuras de iluminacion.
- Entrada y salida de imagen a imagen: una sola pasada por imagen, con lados multiplos de 32 px y hasta 1024 px.
- Sin codificador de texto en inferencia: usa un embedding de prompt fijo de 38 tokens, lo que reduce latencia y dependencias.
- Compatibilidad cruzada: resultados practicamente identicos sobre Qwen-Image 2.1 Turbo y sobre el Qwen-Image 2.1 completo (36-45 dB PSNR entre ambos en vistas de objeto a 1024 px).
- Integracion en pipeline: disponible como etapa SuperTexture en Spellcast3D y como modo `albedo` en un fork de stable-diffusion.cpp.
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto: es un modelo puramente visual.

## Casos de uso

- Texturizado de props 3D en pipelines de juego: Spellcast3D descarga el adaptador y lo aplica en su etapa SuperTexture a cada vista pintada antes de proyectarla sobre la malla, eliminando las costuras de iluminacion entre vistas y permitiendo que el motor reilumine con sus propias luces.
- Reiluminacion de assets existentes: dado un render con iluminacion horneada, el modelo produce el albedo para volver a iluminarlo en tiempo real con luces dinamicas, util en remasterizaciones o cambios de hora del dia.
- Limpieza de texturas generadas por IA: las texturas producidas por modelos texto-a-imagen suelen llevar sombreado inconsistente; pasar cada vista por el adaptador normaliza el color base antes de empaquetarlas en un atlas.
- Preprocesado para fotogrametria y escaneo: separar albedo de iluminacion en capturas de objetos reales facilita la correccion de color y la coherencia entre tomas con distinta iluminacion.
- Entrenamiento de modelos de material: generar pares albedo/iluminacion a escala para datasets de PBR, aprovechando el throughput de una sola pasada por imagen y la ausencia de codificador de texto.
- Despliegue en local sin GPU de datacenter: con 684 MB de LoRA y 518 MB de decoder en bf16, el adaptador cabe junto al modelo base cuantizado en una GPU consumer y se ejecuta via el fork de stable-diffusion.cpp con `sd-cli --mode albedo`.
- Control de calidad en pipelines de render: detectar vistas con saturacion de albedo anomala comparando la saturacion entre vistas (el autor documenta un rango de 0,48-0,71 en una mochila verde frente a 0,70-0,79 en las vistas pintadas) y corregir tomando solo la luminancia del albedo.

## Benchmarks y rendimiento

| Modelo | Hypersim IID test: PSNR / SSIM / LPIPS |
|---|---|
| Marigold V2 albedo (Qwen-Image-Edit-2509, 20 B) | 20,78 / 0,811 / 0,195 |
| Este adaptador (Qwen-Image 2.1 Turbo, 7 B) | 21,47 / 0,834 / 0,167 |

Ambos evaluados con el script de scoring de Marigold V2 a 1024x768 nativo; el adaptador sobre cada quinto fotograma del split de test (1.048 fotogramas de 43 de las 44 escenas). En objetos Arb-Objaverse retenidos (split por objeto): 22,2 dB PSNR.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el entrenamiento cupo en una RTX 5090 con transformer base en NF4 y LoRA/decoder en bf16, lo que da una referencia del orden de magnitud para inferencia.
- Pesos del adaptador: 684 MB (LoRA) + 518 MB (decoder) + tensor de condicionamiento; hay que sumar el modelo base Qwen-Image 2.1 Turbo.
- GPU recomendadas: RTX 5090 validada en entrenamiento; cualquier GPU consumer con VRAM suficiente para el modelo base cuantizado deberia servir para inferencia, aunque no se publican medidas de latencia.
- Despliegue: Spellcast3D (etapa SuperTexture), fork de stable-diffusion.cpp (`sd-cli --mode albedo` o `sd_albedo()` en la API C), o aplicacion manual de la LoRA en runtime con diffusers.
- Nota de despliegue: la LoRA debe aplicarse en runtime; fusionarla en un modelo de 4 bits haria que se redondeara y se perdiera.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto/entrada | Licencia | Rendimiento Hypersim (PSNR) |
|---|---|---|---|---|---|
| Spellcast3D Albedo (este) | Base 7 B + LoRA | Albedo / delighting | Imagen hasta 1024 px | Qwen Research | 21,47 |
| Marigold V2 albedo (Qwen-Image-Edit-2509) | 20 B | Albedo / delighting | Imagen | No disponible en la informacion | 20,78 |
| Qwen-Image 2.1 Turbo (base) | 7 B | Texto a imagen | Prompt de texto | Qwen Research | No aplica (no hace albedo) |

## Limitaciones y advertencias

- El fondo no esta supervisado: sale oscuro y con un fleco fino en las siluetas, por lo que conviene usar la mascara del objeto.
- Los metales oscuros y brillantes pueden salir mas claros que su color base real.
- A partir de una sola imagen el modelo no siempre distingue el color propio del objeto de una luz tintada; el autor documenta una dispersion de saturacion de 0,48-0,71 entre vistas de un mismo objeto. La correccion sugerida es conservar el color de entrada y aplicar solo la luminancia del albedo en luz lineal.
- Aproximadamente el 1-2 % de los datos de entrenamiento de objetos tenia materiales sin iluminar o mal etiquetados.
- Licencia Qwen Research: los pesos derivados no se pueden revender, prestar ni integrar en una herramienta comercial; los renders y generaciones si pueden usarse comercialmente segun la declaracion de Qwen.
- No procesa texto: el prompt es fijo, por lo que no admite control por lenguaje natural.
- Requiere lados multiplos de 32 px y no se entreno por encima de 1024 px.
- Riesgo de alucinacion en el sentido de inventar color base en zonas ambiguas (sombras duras, reflejos especulares); no hay garantia de fidelidad fuera de la distribucion de Hypersim y Arb-Objaverse.
- Solo un like y 9.048 descargas en el momento de la consulta: validacion externa limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IgorAherne/spellcast3d-marigold-albedo-qwen-image-2.1
- Repositorio Spellcast3D: https://github.com/IgorAherne/spellcast3d
- Receta Marigold V2: https://github.com/huawei-bayerlab/marigold-v2
- Codigo de entrenamiento (rama `spellcast3d`): https://github.com/IgorAherne/marigold-v2
- Fork de stable-diffusion.cpp: https://github.com/IgorAherne/stable-diffusion.cpp
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1-Turbo
- Dataset Hypersim relative depth: https://huggingface.co/datasets/obukhovai/hypersim_relative_depth
- Dataset Arb-Objaverse: https://huggingface.co/datasets/lizb6626/Arb-Objaverse
- Declaracion de Qwen sobre uso comercial de generaciones: https://x.com/QwenDevs/status/2101917379785838660

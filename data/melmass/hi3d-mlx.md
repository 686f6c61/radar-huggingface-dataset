# melmass/hi3d-mlx

## Resumen

Hi3D v1.0 es un modelo de reconstruccion de geometria 3D de alta resolucion que, a partir de una malla gruesa (coarse mesh) y una unica imagen del mismo objeto, genera su geometria detallada. Esta construido sobre Sparc3D y lo desarrolla el equipo de hi3d-official. El repositorio analizado, `melmass/hi3d-mlx`, es un port a MLX (el framework de Apple para silicio propio) de los pesos originales en PyTorch, preparado para el port a Swift dentro del proyecto swift-toys (`MLXVision/Sources/MLXRefine`).

El modelo no es un LLM ni un modelo de lenguaje: es un pipeline de image-to-3D con refinamiento de malla. El flujo completo encadena tres pasadas de resolucion (64³, 128³ y 192³ en la rejilla de vóxeles, con salidas refinadas a 1024³ y 1536³), usando dos transformers de flujo disperso (sparse flow transformers), un decodificador PTv3 (SparconvVAE) y dos codificadores de condicionamiento: DINOv2-L y CLIP ViT-L/14.

La relevancia de este repositorio concreto es la portabilidad: permite ejecutar la inferencia en hardware Apple mediante MLX, con pesos en safetensors y verificacion de paridad frente a la ejecucion de referencia en PyTorch sobre una RTX 3090. El tamano del repositorio es de 25,9 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sparse flow transformer (dos etapas: 512 y 1024) + decodificador PTv3 (SparconvVAE) + codificadores DINOv2-L y CLIP ViT-L/14 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen a 3D, no de texto) |
| Tipos de cuantizacion | float16 en los transformers (torso, convoluciones dispersas); float32 en decodificador, DINOv2 y CLIP; no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible |
| Licencia | hi3d-open-license-agreement-1.0 (etiquetada como "other") |
| Formato de pesos | safetensors (MLX); pesos originales en PyTorch en el modelo base |
| Tamano del repositorio | 25,9 GB |
| Modelo base | hi3d-official/Hi3Dv1.0 |
| Libreria | MLX |
| Pipeline | image-to-3d |

## Arquitectura y entrenamiento

El pipeline se compone de tres pasadas de refinamiento sobre una rejilla de vóxeles: una pasada a 64³ gobernada por `transformer_512.safetensors`, y las pasadas a 128³ y 192³ gobernadas por `transformer_1024.safetensors`. Ambos son transformers de flujo disperso: capas lineales en el torso y convoluciones dispersas en float16 (tal como las ejecuta el codigo original), con capas de entrada, salida, timestep, adaLN, normalizaciones, ganancias RMS y modulaciones en float32. El decodificador es un PTv3 (`SparconvVAE.decoder`) en float32. El condicionamiento combina DINOv2-L y CLIP ViT-L/14, ambos en float32 y con los nombres de Hugging Face.

El muestreo usa un integrador de Heun con scheduler propio (25 pasos en los experimentos de paridad, semilla 0). La salida del decodificador se convierte en malla con FlexiCubes y se postprocesa con relleno de agujeros (hole fill) y simplificacion con pyfqmr. El repositorio no documenta el dataset de entrenamiento, el numero de tokens ni si hubo RLHF/DPO; esa informacion corresponde al modelo base `hi3d-official/Hi3Dv1.0` y no esta incluida en la informacion disponible.

La innovacion tecnica del repositorio es la conversion fiel a MLX: `config.json` y `conversion.json` registran cada archivo de origen y su sha256, y la model card documenta una verificacion de paridad detallada contra la ejecucion de referencia en PyTorch (torch 2.5.0+cu124, spconv 2.3.6, flash-attn 2.7.4.post1, Triton 3.1) sobre una RTX 3090.

## Capacidades

- Reconstruccion de geometria 3D de alta resolucion a partir de una malla gruesa y una unica imagen del mismo objeto.
- Refinamiento en cascada a multiples resoluciones: pasadas a 64³, 128³ y 192³, con salidas refinadas a 1024³ y 1536³.
- Generacion de malla (mesh) con topologia valida mediante FlexiCubes, incluyendo relleno de agujeros y simplificacion.
- Condicionamiento multimodal de imagen mediante dos codificadores complementarios (DINOv2-L para rasgos visuales densos y CLIP ViT-L/14 para semantica global).
- Inferencia en hardware Apple mediante MLX.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues: no es un modelo de lenguaje.

## Casos de uso

- Refinamiento de assets en pipelines de videojuegos: se parte de una malla gruesa generada por otro modelo (por ejemplo, Hunyuan3D-2mini turbo) y se refina a 1024³ o 1536³ para obtener geometria de produccion, tal como demuestra el ejemplo `parity/dragon` de la model card.
- Prototipado de escaneos 3D en dispositivos Apple: al estar portado a MLX, permite ejecutar el refinamiento en un Mac con silicio propio sin depender de una GPU NVIDIA, util para estudios que trabajan en local.
- Reconstruccion a partir de una sola fotografia: dado un objeto fotografiado y una malla aproximada, se obtiene su geometria detallada, aplicable a catalogos de producto o digitalizacion de patrimonio.
- Investigacion en generacion 3D: la verificacion de paridad documentada (diferencias de 1e-5 a 4e-5 en los codificadores, voxeles identicos en cada pasada) lo convierte en una base fiable para reproducir experimentos de Sparc3D en otro stack.
- Integracion en herramientas de modelado 3D: el port a Swift dentro de swift-toys (`MLXVision/Sources/MLXRefine`) permite incrustar el refinamiento en aplicaciones nativas de macOS/iOS.
- Evaluacion comparativa de frameworks: sirve para medir la fidelidad de MLX frente a PyTorch en cargas de trabajo con convoluciones dispersas y transformers de flujo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye unicamente datos de paridad entre la implementacion MLX y la referencia en PyTorch:

| Metrica | Resultado (relativo al valor mayor de la referencia) |
|---|---|
| Imagen preparada | exacta |
| DINOv2 | 1e-5 – 2e-5 |
| CLIP | 1e-6 – 2e-6 |
| Condicionamiento | 2e-5 – 4e-5 |
| Voxeles por pasada | identicos |
| Una llamada al transformer | 1,2 – 2,9 % (como maximo 13 de 13.237 filas fuera del 1 %) |
| Scheduler | exacto |
| Un paso de Heun desde el estado original | 0,1 – 1,7 % del estado |
| Decodificador | dentro del paso de float16, misma ocupacion |
| FlexiCubes sobre la salida del decodificador | mismos vertices (4e-7) y caras |
| Ejecucion completa a 1024³ | media 1,1 – 1,3; p99 5,6 – 6,4 voxeles de la rejilla 1024 |

Nota: la ejecucion original no es determinista bit a bit entre ejecuciones (sus dos ejecuciones de una misma llamada guiada difieren en un 1–4 % de la velocidad mayor).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio pesa 25,9 GB en safetensors, por lo que se requiere memoria unificada o VRAM del orden de decenas de GB para cargar todos los componentes.
- GPU de referencia usada para generar los datos de paridad: RTX 3090 (24 GB) con PyTorch, spconv, flash-attn, Triton, FlexiCubes y pyfqmr.
- Hardware Apple: la model card cita mediciones en un M5 Pro con MLX.
- Cabe en GPU consumer: si, segun la referencia en RTX 3090; no se documentan pruebas en GPUs con menos memoria.
- Opciones de despliegue: MLX (libreria del repositorio) y el port a Swift en swift-toys (`MLXVision/Sources/MLXRefine`); el modelo base se ejecuta en PyTorch.
- Latencia y throughput: no disponibles; la model card remite a los tiempos listados en los archivos `README.txt` de cada directorio de paridad, sin cifras en el texto proporcionado.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hi3D v1.0 (este port MLX) | Image-to-3D con refinamiento de malla | no disponible | no aplica | hi3d-open-license-agreement-1.0 | Hugging Face (MLX) |
| TripoSG | Image-to-3D | no disponible | no aplica | no disponible | Usado en la paridad del repositorio |
| Hunyuan3D-2mini turbo | Image-to-3D | no disponible | no aplica | no disponible | Usado como generador de malla gruesa en la paridad |

No se dispone de datos de rendimiento comparativo (benchmarks) entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Requiere una malla gruesa de entrada ademas de la imagen; no genera geometria desde cero.
- La ejecucion original no es determinista bit a bit: dos ejecuciones identicas pueden diferir en un 1–4 % de la velocidad mayor, y el numero de voxeles decodificados puede variar (930.115 frente a 930.136 en el ejemplo documentado).
- La licencia `hi3d-open-license-agreement-1.0` esta etiquetada como "other"; es necesario revisar el acuerdo enlazado antes de cualquier uso comercial.
- No es un modelo de lenguaje: no soporta texto, tool calling, agentes ni capacidades multilingues.
- No se documentan sesgos, tasas de alucinacion geometrica ni limites de idioma en la informacion disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica un uso muy limitado y poca validacion externa.
- La fidelidad del port esta verificada frente a una unica configuracion de referencia (RTX 3090, versiones concretas de torch, spconv, flash-attn y Triton); diferencias de entorno pueden alterar los resultados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/melmass/hi3d-mlx
- Modelo base: https://huggingface.co/hi3d-official/Hi3Dv1.0
- Licencia: https://huggingface.co/hi3d-official/Hi3Dv1.0/blob/main/LICENSE
- Codigo del modelo base en GitHub: https://github.com/hi3d-official/Hi3Dv1.0 (commit 13657ad)
- DINOv2-L: https://huggingface.co/facebook/dinov2-large
- CLIP ViT-L/14: https://huggingface.co/openai/clip-vit-large-patch14

# litert-community/LFM2.5-Encoder-350M-Diffusion

## Resumen

LFM2.5-Encoder-350M-Diffusion es un modelo de lenguaje encoder bidireccional de 350 millones de parametros entrenado con un objetivo de difusion enmascarada (masked diffusion), desarrollado originalmente por LiquidAI y empaquetado en formato LiteRT (`.tflite`) por la comunidad litert-community para su despliegue en dispositivos de borde. A diferencia de los modelos autorregresivos clasicos, este encoder realiza un desenmascaramiento paralelo de tokens guiado por confianza a lo largo de multiples pasos iterativos, lo que lo hace especialmente adecuado para tareas de relleno de huecos (fill-mask) y generacion no secuencial en hardware restringido.

El paquete incluye variantes precompiladas para CPU (XNNPACK), NPU Qualcomm Snapdragon SM8850 (Hexagon HTP v81, con 100% de offload en una sola particion), TPU Google Tensor G6 (100% de offload) y CPU Samsung Exynos 2600. La arquitectura subyacente es `Lfm2BidirectionalModel`, con 1024 dimensiones ocultas, 16 capas (10 de convolucion corta bidireccional y 6 de atencion GQA bidireccional completa) y una longitud de secuencia estatica de 128 tokens. El vocabulario es de 65.536 entradas.

La relevancia actual de este modelo radica en su orientacion a inferencia en el dispositivo: cuantizacion INT8 en pesos con activaciones fp32, grafo dividido en dos etapas (embedder y nucleo) y ausencia de operaciones personalizadas o compuestas, lo que facilita el despliegue en moviles y plataformas embebidas sin dependencias de kernels propietarios. La licencia es LFM Open License v1.0, lo que impone restricciones de uso comercial que conviene revisar antes de integrarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Lfm2BidirectionalModel` (transformer bidireccional hibrido: 10 capas short-conv + 6 capas GQA completas) |
| Parametros totales | 350M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens (secuencia estatica `seq_len=128`) |
| Tipos de cuantizacion | INT8 weight-only con activaciones fp32 (`weight_only_wi8_afp32`); fp16 truncation en variante Tensor G6 |
| Idiomas soportados | ingles (`en`) |
| Licencia | LFM Open License v1.0 (`lfm1.0`) |
| Formato de pesos | `.tflite` (LiteRT); `config.json`, `tokenizer.json` en formato Hugging Face |
| Dimension oculta | 1024 |
| Capas | 16 (10 bidireccional short-conv + 6 bidireccional GQA) |
| Vocabulario | 65.536 tokens |
| Tamano del repo | 1,2 GB |
| Pipeline | fill-mask |
| Libreria | litert |

## Arquitectura y entrenamiento

El modelo es un encoder bidireccional construido sobre el bloque `Lfm2BidirectionalModel`, que combina 10 capas de convolucion corta bidireccional con 6 capas de atencion por grupos de consultas (GQA) tambien bidireccional. La dimension oculta es de 1024 y el modelo opera con una longitud de secuencia fija de 128 tokens. El objetivo de entrenamiento es difusion enmascarada: el modelo predice tokens enmascarados de forma iterativa y paralela, seleccionando en cada paso las posiciones de mayor confianza para desenmascarar, en lugar de generar token a token de izquierda a derecha. El vocabulario de 65.536 entradas y el uso de una mascara de atencion float32 (`1.0` para prompt y span enmascarado, `0.0` para padding) son coherentes con este esquema.

El empaquetado LiteRT introduce varias decisiones tecnicas destacables: el grafo se divide en dos etapas, un embedder INT8 de tabla de busqueda directa (4 operaciones, sin `DEQUANTIZE`) y un nucleo bidireccional con E/S completamente en float, que emplea `PlainRMSNorm`, un reescalado de punto seguro para fp16 (pre-escala `<= 16.602`, muy por debajo del limite de 65.504) y un suelo de mascara de atencion de `-3e4`. No se emplean operaciones personalizadas ni compuestas. Las variantes para NPU Qualcomm SM8850 y TPU Google Tensor G6 logran un 100% de offload en una sola particion. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Relleno de huecos (fill-mask) y prediccion de tokens enmascarados en ingles.
- Desenmascaramiento iterativo paralelo guiado por confianza (generacion no autorregresiva).
- Respuesta a preguntas breves con formato de prompt estructurado (`[Question]...[/Question]`, `[Answer]...`).
- Razonamiento basico y calculo aritmetico simple en el ejemplo de la model card (multiplicacion).
- Inferencia en dispositivo con soporte para CPU (XNNPACK), NPU Qualcomm Hexagon HTP v81 y TPU Google Tensor G6.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni modo thinking en la informacion disponible.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Relleno de huecos en formularios y plantillas: el modelo predice tokens enmascarados en posiciones fijas de una secuencia de 128 tokens, lo que encaja en la autocompletacion de campos estructurados en aplicaciones moviles sin conexion.
- Clasificacion y extraccion de entidades en el dispositivo: al ser un encoder bidireccional, puede emplearse para tareas de comprension de lenguaje sobre textos cortos en apps Android o iOS que requieran privacidad y baja latencia.
- Respuesta a preguntas breves en asistentes embebidos: el ejemplo de la model card muestra un flujo `[Question]/[Answer]` con un span enmascarado de 12 tokens, adecuado para consultas concisas en dispositivos sin acceso a la nube.
- Autocompletado en teclados y editores moviles: la secuencia estatica de 128 tokens y el empaquetado INT8 permiten ejecutar el modelo en CPU de moviles con un consumo de memoria contenido (unos 360 MB para el nucleo CPU).
- Procesamiento de lenguaje natural en el borde para IoT industrial: la variante NPU Qualcomm SM8850 con 100% de offload habilita inferencia de baja latencia en gateways y dispositivos con acelerador Hexagon.
- Prototipado de investigacion en difusion de lenguaje: el paquete incluye scripts de exportacion, compilacion y verificacion en `recipe/`, utiles para reproducir el pipeline y experimentar con decodificacion por difusion enmascarada.
- Despliegue en wearables y dispositivos con Tensor G6: la variante TPU precompilada permite integrar el modelo en el ecosistema Android con aceleracion dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 360 MB para el nucleo CPU INT8, 399 MB para la variante Qualcomm SM8850, 363 MB para la variante Google Tensor G6 y 68 MB para el embedder. El total en disco del repo es de 1,2 GB.
- GPU recomendadas: no se documenta soporte GPU en la informacion disponible; el empaquetado esta orientado a CPU, NPU y TPU.
- Cabe en GPU de consumo: no aplica segun la informacion disponible, ya que las variantes publicadas son para CPU XNNPACK, NPU Hexagon HTP v81, TPU Tensor G6 y CPU Exynos 2600.
- Opciones de despliegue: LiteRT (`ai-edge-litert-nightly`) en Python sobre Linux y macOS; runner C++ para Android (`litert_encoder_runner.cc` con `CMakeLists.txt`) incluido en `recipe/`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| LFM2.5-Encoder-350M-Diffusion (LiteRT) | 350M | 128 tokens | `.tflite` | LFM Open License v1.0 | Difusion enmascarada, encoder bidireccional, on-device |
| LiquidAI/LFM2.5-Encoder-350M-Diffusion | 350M | no disponible | safetensors (formato original) | LFM Open License v1.0 | Modelo base del que deriva este paquete |
| Otros modelos fill-mask de ~350M | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al entrenarse solo en ingles, puede reflejar sesgos del corpus angloparlante.
- Riesgo de alucinacion: presente como en cualquier modelo generativo; el desenmascaramiento por confianza puede producir tokens plausibles pero incorrectos en posiciones ambiguas.
- Limitacion de contexto: la secuencia esta fijada en 128 tokens, lo que restringe drasticamente la longitud de entrada y descarta casos de uso con documentos largos.
- Limitacion de idioma: solo soporta ingles; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Restricciones de licencia: LFM Open License v1.0 (`lfm1.0`) impone condiciones para uso comercial; es necesario revisar el archivo `LICENSE` antes de desplegar en produccion.
- Caveat de produccion: el modelo es un encoder de relleno de huecos, no un generador autorregresivo general; integrarlo requiere un bucle de desenmascaramiento iterativo y una gestion cuidadosa de la mascara de atencion y del padding.
- Las variantes NPU y TPU estan precompiladas para modelos concretos de hardware (Snapdragon SM8850, Tensor G6), por lo que no son portables a otros aceleradores sin recompilacion.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/LFM2.5-Encoder-350M-Diffusion
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-Encoder-350M-Diffusion
- Licencia LFM Open License v1.0: incluida en el repositorio como `LICENSE`

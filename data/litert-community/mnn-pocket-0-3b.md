# litert-community/MNN-Pocket-0.3B

## Resumen
MNN-Pocket-0.3B es un modelo de lenguaje conversacional de unos 300M de parametros disenado por el equipo MNN (taobao-mnn) para ejecucion en dispositivo. Esta ficha cubre la conversion oficial de ese modelo a LiteRT-LM, publicada por la comunidad litert-community en formato `.litertlm` para ejecutarse con el runtime de Google AI Edge en Android, macOS, CPU, GPU y NPU.

El modelo resuelve la necesidad de asistentes y utilidades de texto de baja latencia en telefonos y portatiles sin depender de la nube: con 28 capas, tamano oculto 896 y atencion con 14 cabezas de consulta que comparten 2 cabezas de clave-valor (GQA), ocupa alrededor de 320 MB en int8. Su relevancia actual reside en que el repositorio ofrece variantes especializadas por backend (GPU Adreno, NPU Snapdragon SM8850 con compilacion anticipada y GPU de Apple) con cifras de rendimiento medidas, lo que facilita su despliegue real en produccion.

Solo soporta ingles y chino, funciona con plantilla ChatML con definiciones de herramientas y no dispone de bloque de razonamiento separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con atencion GQA (14 cabezas de consulta, 2 de clave-valor), 28 capas, tamano oculto 896 |
| Parametros totales | ~300M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens (variantes ekv2048) o 4.096 tokens (variante `MNN-Pocket-0.3B_int8.litertlm`) |
| Tipos de cuantizacion | int8 con una escala por canal de salida, activaciones en coma flotante y fp16 en GPU; en NPU Snapdragon, activaciones enteras de 16 bits |
| Idiomas soportados | ingles y chino (vocabulario de 65.536 tokens) |
| Licencia | Apache 2.0 |
| Formato de pesos | LiteRT-LM (`.litertlm`); el modelo base tambien esta en GGUF y en formato int4 para MNN |

Detalles adicionales del repositorio: el modelo base es `taobao-mnn/MNN-Pocket-0.3B`, la libreria declarada es `litert-lm`, el esquema de manifiesto es `0.1.6` y la version minima de runtime es 0.19.1 (0.20.0 para la variante de macOS). El tamano total del repositorio es de 2,7 GB. Valores por defecto de muestreo declarados: `top_k=20`, `top_p=0.8`, `temperature=0.8`.

Variantes publicadas en el repositorio:

| Fichero | Backends | Contexto | Tamano | Uso recomendado |
|---|---|---|---|---|
| `MNN-Pocket-0.3B_int8.litertlm` | CPU y GPU | 4.096 | 320.045.056 B | Contextos de mas de 2.048 tokens |
| `MNN-Pocket-0.3B_int8_ekv2048.litertlm` | CPU y GPU | 2.048 | 320.045.056 B | CPU o GPU de telefono |
| `MNN-Pocket-0.3B_int8_ekv2048_mac_gpu_v0200.litertlm` | GPU (macOS) | 2.048 | 307.036.160 B | GPU de Mac con LiteRT-LM 0.20 o 0.21 |
| `MNN-Pocket-0.3B_qualcomm_npu_ekv2048.litertlm` | NPU | 2.048 | 374.213.768 B | NPU de Snapdragon (SM8850) |
| `MNN-Pocket-0.3B_qualcomm_sm8850_ekv2048.litertlm` | NPU | 2.048 | no disponible | Compilado anticipadamente para SM8850 |

## Arquitectura y entrenamiento
El modelo es un transformer decoder-only de 28 capas con tamano oculto 896, 14 cabezas de atencion y 2 cabezas de clave-valor compartidas (GQA), embeddings de entrada y salida atados y un vocabulario bilingue de 65.536 tokens. El repo etiqueta el modelo con el tag `qwen3`, lo que indica una ascendencia del linaje Qwen3, aunque la ficha no detalla la composicion exacta del dataset. No dispone de bloque de pensamiento (`thinking` declarado como `false`, con control `never`).

Las variantes publicadas son conversiones cuantizadas a int8 (una escala por canal de salida) en formato LiteRT-LM. La variante NPU para Snapdragon usa ademas activaciones enteras de 16 bits. El fichero para GPU de Mac conserva exactamente los pesos de la variante `ekv2048` y solo reemplaza el grafo: calcula la atencion de cada token nuevo con dos productos de matriz en lugar de un operador, lo que en un Apple M5 Max produjo una escritura de respuestas 1,15 veces mas rapida con LiteRT-LM 0.21.0 y contexto de 2.048 tokens. No hay informacion en el repositorio sobre volumen de tokens de entrenamiento, composicion del dataset, RLHF ni DPO.

## Capacidades
- Generacion de texto conversacional en ingles y chino con plantilla ChatML.
- Uso de definiciones de herramientas (tool calling) segun el formato ChatML del modelo base.
- Utilidades de extraccion de datos y pipelines agenticos ligeros, segun la model card del modelo original.
- Ejecucion en dispositivo con backend seleccionable: CPU, GPU (Adreno, PowerVR, Apple) y NPU (Snapdragon SM8850).
- Firma de prefill de 128 y 1.024 tokens en la variante int8, lo que acelera la fase de prompt.
- Sin capacidades de vision ni de audio (`vision: false`, `audio: false`).
- Sin modo de razonamiento o etiquetas think.

## Casos de uso
- Asistente de dispositivo en Android: gestiona conversaciones cortas con una ventana de 2.048 o 4.096 tokens y una latencia de decodificacion de 105-158 tokens/s en telefonos de gama alta, lo que permite respuestas casi en tiempo real sin conexion.
- Extraccion estructurada de datos en el telefono: el modelo base se describe como apto para extraccion de datos, por lo que puede convertir texto libre o formularios en JSON/tablas mediante prompts de few-shot y definiciones de herramientas.
- Autocompletado y resumen en editores o aplicaciones de notas: con 0,3B de parametros y alrededor de 320 MB de huella, cabe en memoria junto con el resto de la aplicacion y responde en decenas de milisegundos por token en GPU o NPU.
- Pipelines agenticos ligeros: uso de tool calling ChatML para encadenar acciones simples (consultas, transformaciones, clasificacion) en un bucle multi-paso controlado, sin tirada de contexto elevada.
- Clasificacion y moderacion de texto bilingue ingles-chino en el borde: tareas de etiquetado de intencion o deteccion de contenido antes de enviar cualquier dato a servidores.
- Demostraciones y pruebas de integracion de LiteRT-LM: el repositorio incluye compilaciones anticipadas por dispositivo (SM8850) y grafo optimizado para GPU de Mac, utiles para validar pipelines de despliegue en CI sobre dispositivos concretos.
- Prototipado de funciones de chat en escritorio macOS: con la variante `mac_gpu_v0200` y LiteRT-LM 0.20/0.21 se obtiene una mejora medible de velocidad (1,15x) sin cambiar de pesos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks academicos en la informacion disponible. Los unicos datos numericos son medidas de rendimiento del runtime en el repositorio:

| Medida | Valor | Condiciones |
|---|---|---|
| Decodificacion en NPU (SM8850) | ~158 tokens/s | Prefill de 1.024 tokens; creacion de motor en ~0,27 s; Galaxy S26; 2026-11-07 |
| Decodificacion en NPU (variante generica) | ~147 tokens/s | Galaxy S26 (SM8850); 2026-11-07 |
| Decodificacion en GPU | ~105 tokens/s | Variante de 4.096 tokens de contexto; 2026-11-18 |
| Velocidad en GPU de Apple M5 Max | 1,15x respecto a la variante ekv2048 | LiteRT-LM 0.21.0, contexto 2.048 tokens, variante `mac_gpu_v0200` |
| Prueba rapida de calidad | Acierta "capital de Francia"; falla en "17 + 25" dando 32 | Detectado tanto en LiteRT-LM como en el modelo base en transformers con float32 |

## Requisitos de hardware
- Huella de pesos: unos 320 MB en int8 (variantes CPU/GPU), 307 MB la variante de GPU de Mac y 374 MB la de NPU. La memoria total incluye cache KV de 2.048 o 4.096 tokens, no cuantificada en la informacion disponible.
- GPU recomendadas por dispositivo: Snapdragon SM8850 con Adreno (Galaxy S26) para GPU y NPU; Pixel 11 Pro (PowerVR) en CPU; Pixel 9 Pro con LiteRT-LM 0.21.0; Apple M5 Max para la variante de Mac.
- Cabe holgadamente en cualquier GPU de consumo actual (RTX 3060 y superiores) y en telefono de gama media-alta en CPU, si bien las cifras de rendimiento solo estan publicadas para los dispositivos anteriores en CPU/GPU/NPU moviles y M5 Max.
- Opciones de despliegue: LiteRT-LM (0.19.1 minimo; 0.20.0 para macOS; probado tambien con 0.21.0). El modelo base tiene alternativas en MNN (int4) y GGUF.
- Latencia y throughput: 105-158 tokens/s de decodificacion en moviles de gama alta; 0,27 s para instanciar el motor en SM8850. No se han publicado cifras para CPU de escritorio ni para GPU de consumo.
- La variante de Mac con grafo optimizado solo se recomienda con LiteRT-LM 0.20 o 0.21; con versiones posteriores conviene medir ambas variantes antes de elegir.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado en la informacion |
|---|---|---|---|---|
| MNN-Pocket-0.3B (LiteRT-LM) | ~300M | 2.048 / 4.096 | Apache 2.0 | Esta ficha; cifras de runtime en SM8850 y M5 Max |
| taobao-mnn/MNN-Pocket-0.3B | ~300M | no disponible | no disponible en la informacion | Modelo base; fuentes en MNN-GGUF y MNN (int4) |
| Otros modelos ~0,3B (p. ej. Qwen1.5-0.5B, SmolLM2-360M) | 0,36-0,5B | no disponible aqui | no disponible aqui | No se aportan datos comparativos en la informacion proporcionada |

La comparativa detallada con benchmarks frente a alternativas de tamano comparable no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias
- Tamano reducido: la model card del modelo base lo desaconseja expresamente para razonamiento pesado, matematicas avanzadas y generacion de codigo de largo alcance. En una prueba aritmetica simple ("17 + 25") devuelve 32, tanto en LiteRT-LM como en el modelo original en float32.
- Solo ingles y chino; no hay soporte para castellano.
- Ventana de contexto maxima de 4.096 tokens, y de 2.048 en las variantes NPU y macOS.
- Sin modo de pensamiento ni dechain-of-thought explicito, lo que limita tareas que requieran razonamiento intermedio.
- Riesgo de alucinacion inherente a un modelo de 0,3B; conviene verificar sus salidas en extraccion de datos y tool calling, y acotar con esquemas estrictos.
- La variante de NPU esta compilada para Snapdragon SM8850: no es portable a outros SoCs. La variante de GPU de Mac requiere LiteRT-LM 0.20 o 0.21.
- Las cifras de rendimiento publicadas corresponden a fechas y versiones concretas del runtime y no garantizan el mismo comportamiento en versiones futuras.
- Licencia Apache 2.0 en la conversion LiteRT-LM; la model card del modelo original no detalla restricciones adicionales, aunque conviene comprobarla en `taobao-mnn/MNN-Pocket-0.3B` antes de uso comercial.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/litert-community/MNN-Pocket-0.3B
- Modelo base: https://huggingface.co/taobao-mnn/MNN-Pocket-0.3B
- Compilacion int4 para MNN: https://huggingface.co/taobao-mnn/MNN-Pocket-0.3B-MNN
- Ficheros GGUF: https://huggingface.co/taobao-mnn/MNN-Pocket-0.3B-GGUF
- Informe tecnico (arXiv:2611.12311): https://arxiv.org/abs/2611.12311
- Runtime LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM

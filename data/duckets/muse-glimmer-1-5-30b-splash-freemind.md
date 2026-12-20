# Duckets/Muse-Glimmer-1.5-30B-Splash-FreeMind

## Resumen

Muse-Glimmer-1.5-30B-Splash-FreeMind es un empaquetado para el motor Splash (Inco AI) del checkpoint Duckets/Muse-Glimmer-1.5-30B-MLX-4bit-FreeMind, una variante "abliterated" (sin mecanismos de rechazo) del modelo denso multimodal Muse Glimmer 1.5 30B de Meta. Se distribuye en formato MLX affine 4-bit con grupo de cuantizacion 64, en el layout de mlx_vlm, e incluye la torre de vision y el procesador. El repositorio anade unicamente un fichero `splash-prep.json` (sidecar de familia, draft y muestreo) y el README sobre los pesos originales.

El modelo resuelve inferencia multimodal (texto, imagen, PDF y video) con una ventana de contexto de 1.048.576 tokens, empleando decodificacion especulativa mediante un draft DFlash2 de Meta (`meta-models/Muse-Glimmer-1.5-30B-assistant`) que Splash empareja automaticamente. Su relevancia actual radica en que permite ejecutar un modelo de 30B en 4-bit (~19,6 GB) en hardware Apple Silicon con el motor Splash 1.9.0 o superior, con vision habilitada y contexto completo.

La licencia declarada es Apache-2.0, si bien los pesos conservan los terminos de licencia de Muse Glimmer de Meta (ver `LICENSE` y `USAGE_POLICY.md` en el repo base).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (`MuseGlimmerForConditionalGeneration`), 52 capas, hidden 6656 |
| Parametros totales | 30B (segun nombre del modelo; recuento sin verificar) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | MLX affine 4-bit, group 64 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (pesos sujetos a terminos de licencia de Muse Glimmer de Meta) |
| Formato de pesos | MLX (layout mlx_vlm, safetensors), ~19,6 GB |

## Arquitectura y entrenamiento

El modelo es un transformer denso multimodal de 52 capas con dimension oculta de 6656, implementado como `MuseGlimmerForConditionalGeneration`. Incluye torre de vision y `processor_config.json`, con soporte de entradas de texto, imagen, PDF y video. Los pesos se empaquetan en MLX affine 4-bit con grupo de cuantizacion 64, con las claves bajo `language_model.`.

La variante FreeMind es la version abliterated del modelo base Muse Glimmer 1.5 30B de Meta: se han eliminado los mecanismos de rechazo del modelo original. La decodificacion especulativa se realiza con un draft DFlash2 de Meta (`meta-models/Muse-Glimmer-1.5-30B-assistant`), que Splash descarga automaticamente o que puede indicarse con `--draft-model`. Los parametros de muestreo por defecto de la familia son temperature 1.0, top_p 0.95 y top_k 64, coincidiendo con `generation_config.json`. No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni procesos de RLHF/DPO.

## Capacidades

- Generacion de texto y razonamiento multi-paso (el modelo razona antes de responder; la mayoria de tokens de completado son de razonamiento).
- Matematicas basicas y aritmetica (verificado en pruebas: 17 x 23 = 391 y raiz de 169 = 13).
- Vision: identificacion de imagenes (texto, imagen, PDF y video como entradas).
- Capacidad multimodal con torre de vision integrada.
- Contexto largo de hasta 1.048.576 tokens.
- Decodificacion especulativa mediante draft DFlash2 para acelerar la generacion.
- Variante abliterated: sin mecanismos de rechazo.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Razonamiento y resolucion de problemas matematicos: el modelo ejecuta cadenas de razonamiento antes de dar la respuesta final, adecuado para tareas de calculo y logica donde se requiere trazar el proceso.
- Analisis de documentos e imagenes: al aceptar entradas de imagen, PDF y video, puede emplearse para extraer informacion de documentos escaneados o capturas dentro de un flujo de trabajo local.
- Procesamiento de contexto muy largo: con 1.048.576 tokens de ventana, es apto para resumir o consultar repositorios de codigo, libros completos o historiales extensos en una sola pasada.
- Despliegue local en Apple Silicon: el empaquetado MLX 4-bit (~19,6 GB) permite ejecutar el modelo en equipos con memoria unificada amplia (probado en M5 Max 128 GB) sin GPU dedicada.
- Generacion acelerada con decodificacion especulativa: el emparejamiento automatico con el draft DFlash2 de Splash reduce la latencia en generaciones largas, util para asistentes interactivos.
- Investigacion sobre modelos sin rechazo: la variante abliterated resulta util para estudiar comportamiento del modelo sin filtros de seguridad en entornos controlados de investigacion.
- Prototipado multimodal con Splash: la integracion con `splash serve` y el sidecar `splash-prep.json` facilita levantar un servidor de inferencia multimodal con configuracion de muestreo predefinida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Si se documentan mediciones de velocidad de decodificacion en streaming (M5 Max 128 GB, Splash 1.9.0, prompt de ~60 tokens / 199 con plantilla de chat, temperature 0, generaciones de 1.000 tokens):

| Medicion | Valor |
|---|---|
| Warmup | 33,5 tok/s |
| Runs bajo contencion alta | 19,9 / 33,1 tok/s |
| Runs con carga reducida | 72,5 / 72,3 tok/s |
| Build estandar (no abliterated), sin contencion | 95-97 tok/s |

Las cifras de FreeMind estan limitadas por contencion del equipo de pruebas (compilacion de shaders Metal y actividad de LM Studio), no por una propiedad de la variante. Tiempo de carga de pesos: 3,7 s.

## Requisitos de hardware

- VRAM/memoria estimada: ~19,6 GB para los pesos en MLX 4-bit; se requiere memoria adicional para el contexto y el draft DFlash2.
- GPU recomendadas: Apple Silicon con memoria unificada amplia (probado en M5 Max 128 GB). No se documentan requisitos para GPU NVIDIA.
- Cabe en GPU consumer: si, en equipos Apple Silicon con memoria unificada suficiente (>= 24-32 GB estimado, no confirmado en la informacion).
- Opciones de despliegue: Splash 1.9.0 o superior (`splash serve --model Duckets/Muse-Glimmer-1.5-30B-Splash-FreeMind`); LM Studio mediante su motor MLX (la version actual del pack Splash de LM Studio, basada en 1.8.0, no incluye aun la familia Glimmer).
- Latencia y throughput: 72-97 tok/s sin contencion en M5 Max 128 GB; 19,9-33,5 tok/s bajo contencion alta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Splash-FreeMind | 30B (denso) | 1.048.576 | MLX 4-bit | Apache-2.0 (pesos con terminos de Meta) | Variante abliterated, vision, draft DFlash2 |
| Duckets/Muse-Glimmer-1.5-30B-Splash | 30B (denso) | 1.048.576 | MLX 4-bit | Apache-2.0 | Build estandar no abliterated; 95-97 tok/s sin contencion |
| Duckets/Muse-Glimmer-1.5-30B-MLX-4bit-FreeMind | 30B (denso) | 1.048.576 | MLX 4-bit | Apache-2.0 | Checkpoint base MLX del que deriva este empaquetado |
| meta-models/Muse-Glimmer-1.5-30B-assistant | No disponible | No disponible | No disponible | Terminos de Meta | Draft DFlash2 para decodificacion especulativa |

## Limitaciones y advertencias

- Variante abliterated: se han eliminado los mecanismos de rechazo, por lo que el modelo puede generar contenido que el build original rechazaria; requiere supervision y politicas de uso adecuadas en produccion.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; el modelo razona antes de responder, lo que puede alargar las respuestas y, con `max_tokens` cortos, cortar la respuesta visible a mitad del razonamiento.
- Quirk de preprocesado de vision: una imagen PNG roja de 1x1 se renderiza como negra en el preprocesador de Glimmer en este motor (entrada degenerada); las imagenes de tamano real se leen correctamente.
- Compatibilidad: requiere Splash 1.9.0 o superior; el pack Splash actual de LM Studio (basado en 1.8.0) no incluye la familia Glimmer, aunque el checkpoint carga en LM Studio mediante su motor MLX.
- Licencia: aunque el repo declara Apache-2.0, los pesos conservan los terminos de licencia de Muse Glimmer de Meta (`LICENSE` / `USAGE_POLICY.md` en el repo base); revisar restricciones de uso comercial antes de desplegar.
- Idiomas soportados: no disponibles; no se puede garantizar cobertura multilingue.
- El draft DFlash2 no esta incluido en la carpeta; Splash lo descarga o debe apuntarse con `--draft-model`.
- Recuento de parametros sin verificar: no se debe inferir tamano de pesos ni VRAM a partir del nombre del modelo sin comprobacion.

## Enlaces

- Hugging Face: https://huggingface.co/Duckets/Muse-Glimmer-1.5-30B-Splash-FreeMind
- Repo base MLX 4-bit: https://huggingface.co/Duckets/Muse-Glimmer-1.5-30B-MLX-4bit-FreeMind
- Build estandar (no abliterated): https://huggingface.co/Duckets/Muse-Glimmer-1.5-30B-Splash
- Draft DFlash2: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Motor Splash (Inco AI): https://github.com/incoai/splash

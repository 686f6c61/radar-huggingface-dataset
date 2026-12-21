# MBap8/LFM2.5-350M-CatchNxt-3

## Resumen

LFM2.5-350M-CatchNxt-3 es un ajuste fino de LiquidAI/LFM2.5-350M, un modelo de lenguaje de 354 millones de parametros, desarrollado por MBap8 para una tarea muy concreta: convertir una peticion de viaje escrita en lenguaje natural en Melbourne (Australia) en un objeto JSON estructurado que consume una aplicacion de transporte publico offline. El modelo se ejecuta en el dispositivo del usuario, de modo que el texto introducido no sale del terminal.

La arquitectura subyacente es LFM2 (transformer de LiquidAI) con 354.483.968 parametros. Se ha entrenado mediante LoRA de rango 16 fusionado en los pesos, con 24.000 ejemplos sinteticos y 800 de validacion, todos generados a partir de plantillas y nombres de lugares extraidos de los horarios GTFS de Transport Victoria (CC BY 4.0) y de una lista revisada de hitos de Melbourne. No se usaron peticiones reales de usuarios.

Su relevancia radica en el despliegue en navegador: se distribuye una version ONNX cuantizada a 4 bits (q4f16) y troceada en partes de como maximo 24 MiB para Transformers.js y WebGPU, lo que permite ejecutar el modelo completamente en el cliente sin servidor. La licencia es LFM Open License v1.0, con limite de uso comercial para organizaciones por encima de un umbral de ingresos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM2 (transformer, segun modelo base LiquidAI/LFM2.5-350M) |
| Parametros totales | 354.483.968 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit ONNX (q4f16); pesos safetensors en 32-bit |
| Idiomas soportados | en (ingles) |
| Licencia | lfm1.0 (LFM Open License v1.0) |
| Formato de pesos | safetensors (32-bit), ONNX (q4f16), ONNX Runtime Web troceado en partes de maximo 24 MiB |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/LFM2.5-350M, un transformer de 354 millones de parametros. El ajuste se realizo con LoRA de rango 16 sobre el modelo base, fusionado posteriormente en los pesos finales. El entrenamiento consistio en una epoca, batch de 16, tasa de aprendizaje 0,0004 y precision de 32 bits. El conjunto de datos consta de 24.000 ejemplos de entrenamiento y 800 de validacion, todos sinteticos y generados a partir de plantillas. Los nombres de lugares provienen de los horarios GTFS de Transport Victoria (CC BY 4.0) y de una lista revisada de hitos de Melbourne. No se utilizaron peticiones reales de usuarios.

La innovacion principal no esta en la arquitectura, sino en el empaquetado para inferencia en navegador: el modelo se convierte a ONNX en cuantizacion q4f16 y se divide en fragmentos de como maximo 24 MiB con un `pack.json` que lista el SHA-256 de cada parte, lo que permite descargarlo progresivamente en el navegador y ejecutarlo con Transformers.js y WebGPU. Ademas, la salida JSON se valida en Rust dentro de la aplicacion, y cualquier lugar ambiguo se deja siempre a eleccion del usuario.

## Capacidades

- Generacion de texto en ingles orientada a una unica tarea: parsear peticiones de viaje en Melbourne a JSON estructurado.
- Extraccion de campos `from`, `to`, `time` (salida o llegada), `require` (modos excluidos, step-free, limites de caminata y transbordos) y `prefer` (menos transbordos, menos caminata, modos a evitar, conexiones mas seguras).
- Comprension de expresiones temporales relativas ("tomorrow", "by 9", "Monash Caulfield by 9 tomorrow, no buses").
- Salida JSON estricta y determinista en estructura, omite los campos no mencionados en la peticion.
- No realiza tool calling ni function calling generico.
- No soporta agentes ni razonamiento multi-paso fuera de la tarea de parseo.
- Capacidad multilingue: solo ingles.
- No dispone de vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Busqueda de viajes offline en aplicacion movil o web: el modelo convierte la frase del usuario en un objeto JSON que la app usa para consultar horarios locales; al ejecutarse en el dispositivo, la ubicacion y las preferencias del usuario no salen del terminal.
- Aplicaciones de transporte publico con privacidad reforzada: al no requerir servidor, el texto introducido nunca abandona el dispositivo, lo que encaja con requisitos de privacidad de datos de movilidad.
- Despliegue en navegador con Transformers.js y WebGPU: la version q4f16 troceada en partes de 24 MiB permite cargar el modelo progresivamente en una web sin backend propio.
- Asistentes de planificacion de viaje con restricciones: el campo `require` permite expresar exclusiones de modos (por ejemplo, "no buses"), accesibilidad step-free y limites de caminata o transbordos, utiles en apps de movilidad reducida.
- Prototipado rapido de interfaces de lenguaje natural sobre APIs de transporte: el modelo actua como capa de parsing entre texto libre y la logica de planificacion existente, sin necesidad de entrenar un modelo grande.
- Validacion en pipelines de CI: la salida JSON puede comprobarse en Rust dentro de la app, lo que facilita pruebas automatizadas de regresion del parser con conjuntos de peticiones de ejemplo.
- Educacion y demos de IA en el dispositivo: sirve como ejemplo de ajuste fino de un modelo de 350M y su empaquetado para inferencia en navegador con cuantizacion 4-bit.

## Benchmarks y rendimiento

Resultados publicados por el autor con el modelo 4-bit en Chrome con WebGPU:

| Prueba | Resultado |
|---|---|
| Peticiones escritas a mano | 40 de 40 correctas |
| Peticiones generadas no usadas en entrenamiento | 290 de 300 correctas |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 354 millones de parametros en 4-bit (q4f16) el modelo ocupa del orden de cientos de MiB, apto para ejecucion en navegador con WebGPU.
- GPU recomendadas: no disponible; el autor lo ejecuta en Chrome con WebGPU, lo que implica GPU integrada o dedicada con soporte WebGPU.
- Cabe en GPU de consumo: si, al tratarse de un modelo de 350M en 4-bit; no se especifican modelos concretos.
- Opciones de despliegue: Transformers.js con ONNX Runtime Web y WebGPU; el repositorio incluye pesos safetensors en 32-bit para transformers, y una version ONNX q4f16 para el navegador.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados frente a alternativas en la informacion proporcionada. Como referencia estructural, el modelo base es LiquidAI/LFM2.5-350M (mismos 354 millones de parametros, licencia LFM Open License v1.0), del que este ajuste hereda arquitectura y licencia; la diferencia principal es la especializacion en parsing de viajes de Melbourne y el empaquetado ONNX para navegador.

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM2.5-350M-CatchNxt-3 | 354.483.968 | no disponible | Parsing de viajes Melbourne a JSON | lfm1.0 | Hugging Face |
| LiquidAI/LFM2.5-350M | no disponible en la informacion | no disponible | Modelo base de proposito general | lfm1.0 | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo ingles, Melbourne y Victoria: no cubre otras ciudades, regiones ni idiomas.
- Puede malinterpretar frases inusuales, especialmente cuando aparecen dos horas en la misma frase (por ejemplo, una hora de reunion despues de una hora de salida).
- No conoce que lugares existen: los nombres de lugares se copian tal como se escriben, sin validacion geografica.
- Riesgo de alucinacion en la estructura JSON si la peticion es ambigua; por eso la app valida cada respuesta en Rust y deja los lugares dudosos a eleccion del usuario.
- Restriccion de licencia: LFM Open License v1.0 incluye un limite de uso comercial para organizaciones por encima de un umbral de ingresos; conviene revisar el texto de la licencia antes de uso comercial.
- El archivo ONNX Runtime Web en `web/` esta bajo licencia MIT, segun `web/melbourne-trip-parser-3/NOTICE.md`.
- Entrenado solo con datos sinteticos generados por plantillas; el rendimiento en peticiones reales de usuarios no esta medido.
- No es un modelo de proposito general: no debe usarse para generacion de texto libre, codigo, matematicas ni tareas fuera del parsing de viajes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MBap8/LFM2.5-350M-CatchNxt-3
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-350M
- Licencia LFM Open License v1.0: https://huggingface.co/LiquidAI/LFM2.5-350M/blob/main/LICENSE
- Aviso de licencia del archivo ONNX Runtime Web: `web/melbourne-trip-parser-3/NOTICE.md` (dentro del repositorio)
- Datos de horarios GTFS de Transport Victoria (CC BY 4.0): no se proporciona URL en la informacion disponible

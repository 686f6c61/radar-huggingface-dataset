# aisingapore/Qwen-SEA-LION-v5-397B-A17B-Plus

## Resumen

Qwen-SEA-LION-v5-397B-A17B-Plus es un modelo multimodal de tipo Mixture-of-Experts desarrollado por el pilar de productos de IA de AI Singapore (AISG), con financiacion de la National Research Foundation de Singapur. Se construye a partir de Qwen3.5-397B-A17B de Alibaba, que AISG convierte a la arquitectura Qwen4Exp (la de Qwen3.8-Flash-Next) y post-entrena en ingles y lenguas del sudeste asiatico. El resultado es un modelo que acepta texto, imagen y video como entrada y genera texto, con una ventana de contexto nativa de 262.144 tokens.

La relevancia del modelo reside en dos ejes. Por un lado, cubre idiomas habitualmente infrarrepresentados en los grandes modelos abiertos (birmano, indonesio, filipino, malayo, tamil, tailandes y vietnamita, ademas de ingles y chino) con un entrenamiento especifico sobre el dataset SEA-Instruct-2602. Por otro, adopta una arquitectura hibrida eficiente que combina Gated DeltaNet, atencion dispersa QSA, residuales con compuerta y una memoria de n-gramas, lo que reduce el coste de inferencia en contextos largos pese a sus 569.000 millones de parametros totales (unos 398.000 millones efectivos, con aproximadamente 19.000 millones activados por token).

El modelo se distribuye con licencia MIT y esta disponible en variantes FP8, NVFP4 y GGUF, ademas de un modelo borrador para decodificacion especulativa, lo que facilita su despliegue en distintos entornos de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido con Gated DeltaNet, atencion dispersa QSA, Gated Residual y memoria de n-gramas (Qwen4Exp) |
| Parametros totales | 569.454.962.707 (569B, incluye tablas de n-gramas de ~164B) |
| Parametros activos | ~19B por token (unos 398B efectivos sin contar tablas) |
| Longitud de contexto | 262.144 tokens nativos; extensible a ~1M con YaRN |
| Tipos de cuantizacion | FP8, NVFP4 y GGUF (variantes publicadas); cuantizaciones adicionales no disponibles |
| Idiomas soportados | Birmano, chino, ingles, indonesio, filipino, malayo, tamil, tailandes y vietnamita (cobertura heredada de 201 idiomas y dialectos) |
| Licencia | MIT |
| Formato de pesos | safetensors (transformers); GGUF para llama.cpp; variantes FP8 y NVFP4 |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-397B-A17B y se convierte a Qwen4Exp mediante tres componentes. Primero, la atencion hibrida QSA: se conservan las 45 capas Gated DeltaNet del original y se convierten sus 15 capas de atencion completa a Qwen Sparse Attention, donde un pequeno indexador puntua bloques comprimidos de cuatro tokens y cada consulta atiende hasta 2.048 tokens de los bloques con mayor puntuacion mas el bloque final incompleto, reduciendo el coste de la atencion completa en contextos largos. Segundo, el Gated Residual ensancha el flujo residual en cuatro ramas paralelas, cada bloque lee una mezcla dependiente de la entrada y escribe con un peso por rama. Tercero, se anade una memoria de n-gramas con hash (bigramas y trigramas) en la capa 2, con busquedas dispersas que pueden residir en memoria del host; las tablas se inicializan desde las de Qwen3.8-Flash-Next, se ensancha cada cabeza de 160 a 256 canales y se duplican los buckets a unos 40 millones por cabeza, sumando unos 164B de parametros.

El post-entrenamiento se realiza en ingles y lenguas del sudeste asiatico sobre el dataset SEA-Instruct-2602. El tokenizador, el codificador visual y los valores por defecto de muestreo se heredan de Qwen sin cambios. La plantilla de chat es la de Qwen3.8-27B sin esfuerzo de razonamiento, de modo que el modo thinking y el thinking preservado quedan activados por defecto; con `preserve_thinking=False` solo se conserva el razonamiento desde el ultimo mensaje del usuario. Se anadieron QSA y Gated Residual a la capa borrador de MTP y se mantiene el gating SiLU de salida de Gated DeltaNet del modelo base (Flash-Next usa sigmoide). El modelo incorpora prediccion multi-token nativa para decodificacion especulativa.

## Capacidades

- Generacion de texto con razonamiento paso a paso en modo thinking activado por defecto.
- Comprension de imagenes y video como entrada, con salida de texto (pipeline image-text-to-text).
- Razonamiento, codigo y matematicas heredados del entrenamiento multimodal temprano de Qwen3.5.
- Tool calling y function calling robustos para uso agente, compatible con Qwen-Agent y Qwen Code.
- Razonamiento multi-paso y adaptabilidad en entornos de agentes, fruto del escalado de RL en entornos multiagente.
- Capacidades multilingues nativas en nueve idiomas del sudeste asiatico, ingles y chino, con cobertura heredada de 201 idiomas y dialectos.
- Prediccion multi-token y decodificacion especulativa mediante modelo borrador dedicado.
- Contexto largo de 262.144 tokens, extensible a ~1M con YaRN.
- Modo de thinking preservado configurable mediante la plantilla de chat.

## Casos de uso

- Atencion al cliente en mercados del sudeste asiatico: el modelo gestiona conversaciones multi-turno en birmano, indonesio, malayo, tailandes o vietnamita con hasta 262.144 tokens de contexto, lo que permite mantener historiales largos y documentacion de producto en la misma ventana.
- Analisis de documentos con imagenes: al aceptar entrada de imagen y texto, puede extraer y razonar sobre formularios, facturas o capturas en varios idiomas regionales dentro de un mismo flujo.
- Procesamiento de video para moderacion o resumen: la entrada de video permite generar descripciones y resumenes de contenido audiovisual, util en plataformas con contenido en lenguas locales.
- Agentes autonomos con tool calling: su soporte para function calling y su entrenamiento con RL en entornos multiagente lo hacen adecuado para orquestar APIs, busquedas y tareas de varios pasos en produccion.
- Generacion y revision de codigo: puede integrarse en pipelines de CI/CD para revisiones automatizadas, generacion de tests o asistencia en el IDE, con la ventaja de un contexto largo para repositorios extensos.
- Traduccion y localizacion regional: su entrenamiento especifico en SEA-Instruct-2602 y su cobertura de nueve idiomas lo hacen util para traducir y adaptar contenido culturalmente entre ingles, chino y lenguas del sudeste asiatico.
- Investigacion linguistica y evaluacion de modelos: sirve como referencia abierta (MIT) para estudiar el rendimiento en idiomas de bajos recursos y comparar arquitecturas hibridas con atencion dispersa.
- Despliegue de alto rendimiento: las variantes FP8, NVFP4 y GGUF, junto con el modelo borrador de decodificacion especulativa, permiten servir el modelo en infraestructura con distintos presupuestos de memoria y latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 569B parametros totales y ~19B activos, el peso completo en BF16 supera ampliamente la memoria de una sola GPU, por lo que se requiere despliegue multi-GPU o variantes cuantizadas (FP8, NVFP4, GGUF).
- GPU recomendadas: no disponibles en la informacion proporcionada; por el tamano del modelo, se orienta a clusters con GPU de centro de datos (A100, H100 o equivalentes) y a las variantes cuantizadas para entornos mas ajustados.
- Cabe en GPU de consumo: no disponible; las variantes GGUF y NVFP4 podrian permitir despliegues parciales, pero no se confirma en la informacion.
- Opciones de despliegue: transformers, vLLM y SGLang (segun la model card); llama.cpp mediante la variante GGUF; modelo borrador para decodificacion especulativa.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen-SEA-LION-v5-397B-A17B-Plus | 569B totales, ~19B activos | 262.144 (hasta ~1M con YaRN) | MIT | Multimodal, enfoque en lenguas del sudeste asiatico |
| Qwen/Qwen3.5-397B-A17B | 397B (A17B) | 262.144 | no disponible | Modelo base del que deriva; sin post-entrenamiento especifico en SEA |
| Qwen/Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | Arquitectura Qwen4Exp de referencia para la conversion |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al heredar el modelo base y entrenarse con un dataset propio, pueden persistir sesgos culturales y linguisticos no evaluados.
- Riesgo de alucinacion: no cuantificado en la informacion; el modo thinking por defecto puede aumentar la latencia y no garantiza la veracidad de las respuestas.
- Limitaciones de contexto o idioma: aunque cubre nueve idiomas del sudeste asiatico, el rendimiento fuera de ese conjunto y del ingles o el chino no esta documentado; la extension a ~1M tokens con YaRN puede degradar la calidad.
- Restricciones de licencia: licencia MIT, que permite uso comercial con atribucion; deben revisarse las condiciones del modelo base Qwen3.5-397B-A17B y del dataset SEA-Instruct-2602.
- Caveats para produccion: el modelo requiere infraestructura de gran escala por su tamano; las variantes cuantizadas y el modelo borrador deben validarse en el entorno concreto; la plantilla de chat y el modo de thinking preservado deben configurarse correctamente para evitar respuestas inconsistentes.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/aisingapore/Qwen-SEA-LION-v5-397B-A17B-Plus)
- [Coleccion SEA-LION v5](https://huggingface.co/collections/aisingapore/sea-lion-v5)
- [Sitio de SEA-LION](https://sea-lion.ai)
- [Variante FP8](https://huggingface.co/aisingapore/Qwen-SEA-LION-v5-397B-A17B-Plus-FP8)
- [Variante NVFP4](https://huggingface.co/aisingapore/Qwen-SEA-LION-v5-397B-A17B-Plus-NVFP4)
- [Variante GGUF](https://huggingface.co/aisingapore/Qwen-SEA-LION-v5-397B-A17B-Plus-GGUF)
- [Modelo borrador para decodificacion especulativa](https://huggingface.co/aisingapore/Qwen-SEA-LION-v5-397B-A17B-Plus-SpecDecoder)
- [Modelo base Qwen3.5-397B-A17B](https://huggingface.co/Qwen/Qwen3.5-397B-A17B)
- [Arquitectura Qwen3.8-Flash-Next](https://huggingface.co/Qwen/Qwen3.8-Flash-Next)
- [Plantilla de chat Qwen3.8-27B](https://huggingface.co/Qwen/Qwen3.8-27B)
- [Dataset SEA-Instruct-2602](https://huggingface.co/datasets/aisingapore/SEA-Instruct-2602)
- [Licencia MIT](https://mit-license.org/)

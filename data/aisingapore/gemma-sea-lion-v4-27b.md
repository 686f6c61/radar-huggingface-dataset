# aisingapore/Gemma-SEA-LION-v4-27B

## Resumen

Gemma-SEA-LION-v4-27B es un modelo de lenguaje multilingue desarrollado por AI Singapore (AI Products Pillar) a partir de un ajuste por preentrenamiento continuado sobre google/gemma-3-27b-it. Su objetivo es reforzar el rendimiento en once lenguas del sudeste asiatico (SEA) y el ingles, un nicho tradicionalmente infrarepresentado en los grandes modelos genericos. El modelo conserva la arquitectura decoder de Gemma 3, con 27.432 millones de parametros y una ventana de contexto de 128.000 tokens.

El preentrenamiento continuado empleo aproximadamente 500.000 millones de tokens muestreados de un pool de mas de un billon de tokens, con una mezcla optimizada que incluye codigo (StarCoder), ingles de alta calidad (Fineweb-Edu, DCLM-OLMo2-HQ) y datos en las lenguas SEA objetivo. Al heredar las capacidades de Gemma 3, el modelo mantiene comprension de imagen y texto, function calling y salidas estructuradas, aunque la mejora respecto al modelo base se concentra en el backend de texto.

Es relevante para equipos que necesitan un modelo abierto con licencia permisiva (MIT) y cobertura real de lenguas como birmano, khmer, lao, tagalo, tamil o vietnamita, manteniendo a la vez un nivel solido en ingles. La version indicada como sucesora en la model card es aisingapore/Qwen-SEA-LION-v4.5-27B-IT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (arquitectura Gemma 3) |
| Parametros totales | 27.432.406.640 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 128.000 tokens |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en bfloat16; compatibles con cuantizacion estandar via herramientas de terceros) |
| Idiomas soportados | Birmano, ingles, indonesio, khmer, lao, malayo, mandarin, tagalo, tamil, tailandes y vietnamita |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer decoder denso que reutiliza la arquitectura Gemma 3 sin cambios estructurales, incluyendo su tokenizador original. El entrenamiento consistio en un preentrenamiento continuado sobre google/gemma-3-27b-it con unos 500.000 millones de tokens, muestreados de un pool de mas de un billon de tokens procedentes de datos web, codigo, datasets de codigo abierto y datos generados sinteticamente. La mezcla final dedica aproximadamente un 40 % a ingles (Fineweb-Edu, DCLM-OLMo2-HQ y Non-CC-EN), un 10 % a codigo (StarCoder en version OLMo 2) y el resto a las lenguas SEA, incluyendo SEA-LION Pile v1 y Fineweb2 para mandarin y otras lenguas.

No se menciona en la informacion disponible el uso de RLHF, DPO u otras fases de alineacion adicionales; de hecho, la model card indica explicitamente que el modelo no ha sido alineado para seguridad. Tampoco se documentan innovaciones tecnicas propias mas alla de la herencia de Gemma 3 (contexto de 128K, capacidades multimodales y function calling). El preentrenamiento continuado se aplico exclusivamente al backend de texto, por lo que las capacidades de vision no deberian diferir de las del modelo base.

## Capacidades

- Generacion de texto y razonamiento en once lenguas del sudeste asiatico mas ingles y mandarin.
- Comprension de imagen y texto heredada de Gemma 3: comprension de documentos, VQA y razonamiento anclado a imagenes (sin mejoras especificas por el preentrenamiento continuado, que fue solo de texto).
- Function calling y salidas estructuradas, utiles para integrar el modelo en sistemas mayores.
- Generacion de codigo, con un 10 % del corpus de entrenamiento dedicado a codigo (StarCoder OLMo 2).
- Capacidades multilingues cruzadas: traduccion y generacion en birmano, khmer, lao, tagalo, tamil, tailandes y vietnamita, entre otras.
- Soporte de conversaciones multi-turno con rol de sistema, segun el ejemplo de uso con `transformers`.
- No se documenta un modo de razonamiento explicito (thinking mode) ni etiquetas think en la informacion disponible.

## Casos de uso

- Atencion al cliente en mercados del sudeste asiatico: el modelo puede gestionar conversaciones multi-turno en indonesio, malayo, tailandes o vietnamita con una ventana de 128K tokens, lo que permite incluir historial extenso y documentacion de producto en el mismo contexto.
- Traduccion y localizacion: traduccion entre ingles y las lenguas SEA cubiertas, con especial utilidad para pares de bajos recursos como birmano-ingles o khmer-ingles, donde los modelos genericos suelen degradarse.
- Procesamiento de documentos escaneados: gracias a la comprension de imagen y documentos heredada de Gemma 3, puede extraer y resumir informacion de facturas, formularios o contratos en lenguas regionales.
- Asistentes de codigo en equipos regionales: con soporte de function calling y salidas estructuradas, puede integrarse en pipelines de CI/CD para generar tests, documentar APIs o sugerir parches, manteniendo interacciones en el idioma del desarrollador.
- Moderacion y analisis de contenido multilingue: clasificacion y resumen de texto generado por usuarios en foros y redes sociales de la region, aprovechando el contexto largo para procesar hilos completos.
- Investigacion en linguistica computacional: evaluacion de tecnicas de preentrenamiento continuado sobre lenguas de bajos recursos, con pesos abiertos bajo licencia MIT que facilitan la reproducibilidad.
- Generacion de contenido editorial regional: redaccion de articulos, resumenes y materiales de marketing en lenguas SEA con un unico modelo, reduciendo la necesidad de mantener varios modelos especializados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 55 GB solo para pesos, mas memoria para KV cache y activaciones; se recomienda al menos 80 GB para contexto largo.
- En cuantizacion de 8 bits: alrededor de 28-30 GB de VRAM, viable en una A100 40 GB o una RTX 6000 Ada.
- En cuantizacion de 4 bits: alrededor de 15-18 GB de VRAM, lo que permite ejecucion en GPUs de consumo como RTX 4090 (24 GB) o RTX 3090 (24 GB), con contexto reducido.
- GPUs recomendadas para produccion: A100 80 GB, H100 80 GB o multiples GPUs con tensor parallelism.
- Opciones de despliegue: `transformers` (soporte nativo segun la model card), vLLM y TGI para servido de alto rendimiento; llama.cpp u Ollama para cuantizaciones GGUF, aunque la informacion disponible no confirma la publicacion de pesos GGUF oficiales.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas SEA | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-SEA-LION-v4-27B | 27,4B | 128K | 11 lenguas SEA + EN + ZH | MIT | Hugging Face |
| google/gemma-3-27b-it (base) | 27,4B | 128K | Multilingue general, sin foco SEA | Gemma Terms | Hugging Face |
| aisingapore/Qwen-SEA-LION-v4.5-27B-IT | no disponible | no disponible | no disponible | no disponible | Hugging Face |

El modelo base Gemma 3 27B IT sirve como referencia directa: comparte arquitectura y tamano, pero no ha recibido preentrenamiento continuado especifico en lenguas SEA. La model card de Gemma-SEA-LION-v4-27B apunta a Qwen-SEA-LION-v4.5-27B-IT como nueva version dentro de la familia SEA-LION, aunque no se detallan sus especificaciones en la informacion disponible.

## Limitaciones y advertencias

- El modelo no ha sido alineado para seguridad; los desarrolladores deben aplicar su propio ajuste de seguridad y medidas de proteccion antes de un despliegue en produccion.
- No se ha evaluado la robustez frente a prompting adversarial, segun la propia model card.
- Riesgo de alucinacion e inconsistencia: puede generar contenido irrelevante o ficticio no fundamentado en el contexto, por lo que se recomienda validar las respuestas.
- Las capacidades de vision no se han mejorado respecto a Gemma 3 27B IT, ya que el preentrenamiento continuado se aplico solo al backend de texto.
- La cobertura linguistica se limita a las once lenguas declaradas; el rendimiento fuera de ese conjunto dependera del modelo base y no esta documentado.
- La licencia MIT es permisiva para uso comercial, pero conviene revisar las condiciones del modelo base Gemma 3 de Google, del que se heredan pesos y arquitectura.
- No se documentan evaluaciones de sesgo; al tratarse de un ajuste sobre datos web y sinteticos, es esperable que reproduzca sesgos presentes en esas fuentes.
- No se dispone de informacion sobre cuantizaciones oficiales ni sobre latencia y throughput en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aisingapore/Gemma-SEA-LION-v4-27B
- Modelo base: https://huggingface.co/google/gemma-3-27b-it
- Repositorio GitHub de SEA-LION: https://github.com/aisingapore/sealion
- Nueva version indicada: https://huggingface.co/aisingapore/Qwen-SEA-LION-v4.5-27B-IT
- Licencia MIT: https://mit-license.org/

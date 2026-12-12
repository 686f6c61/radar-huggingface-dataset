# Animateus/gemma-3-1b-pt-nb-GGUF

## Resumen

`Animateus/gemma-3-1b-pt-nb-GGUF` es una conversión a GGUF del checkpoint base `google/gemma-3-1b-pt` de Google, publicada por el usuario Animateus. No se trata de un modelo nuevo entrenado desde cero, sino de una adaptación del modelo Gemma 3 de 1B parámetros en la que se ha recortado el vocabulario del tokenizador para conservar únicamente los tokens relevantes para el noruego bokmål (nb). El resultado es un fichero de 0,75 GB que mantiene las mismas capas y pesos que el original, pero con una tabla de embeddings reducida.

El objetivo declarado es el despliegue en dispositivo (on-device) de sugerencias de texto para el producto TypeSeer. Al eliminar los tokens que el noruego bokmål no utiliza, se reduce el tamaño del modelo en aproximadamente un 26 % respecto a la conversión GGUF completa (1,01 GB), lo que facilita su ejecución en hardware modesto con llama.cpp. El modelo es de tipo base, no ajustado por instrucciones, por lo que se debe usar con texto sin formato para continuación, no con plantillas de chat.

La relevancia de esta ficha radica en que ilustra una técnica poco común: el recorte de vocabulario como estrategia de compresión para lenguas de bajos recursos o de alcance limitado. No obstante, el propio autor advierte de que el rendimiento en otros idiomas se degrada de forma notable, y de que se trata de un artefacto no oficial de Google.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3), según modelo base |
| Parametros totales | 757.868.032 (dato real de safetensors del base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q6_K (con importance matrix / imatrix) |
| Idiomas soportados | Noruego bokmål (optimizado); otros idiomas funcionan con degradacion |
| Licencia | Gemma Terms of Use (licencia "gemma") |
| Formato de pesos | GGUF (fichero `gemma-3-1b-pt-nb.Q6_K.gguf`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del checkpoint base `google/gemma-3-1b-pt`, un transformer decoder-only de aproximadamente 758 millones de parámetros. No se ha realizado ningún entrenamiento adicional ni ajuste fino: las capas y los pesos son idénticos a los del modelo original. La única modificación es la reducción del vocabulario del tokenizador y de la matriz de embeddings `token_embd`, que en el modelo original contiene 262.144 filas (una por token) y concentra cerca de un tercio de los parámetros totales.

El recorte conserva 52.059 tokens: todos los que aparecen al menos tres veces en unos 40 millones de caracteres de texto web por idioma (FineWeb y FineWeb-2), los tokens necesarios para construirlos, y todos los tokens de control, byte y ASCII imprimible. Se eliminan las filas restantes de `token_embd` y las entradas correspondientes del tokenizador (incluidas las fusiones o merges), renumerando los identificadores de token y remapeando los identificadores de tokens especiales. El proceso se realizó con scripts propios de TypeSeer: conversión a bf16 con `convert_hf_to_gguf.py` (build b11115) de llama.cpp, recorte y cuantización a Q6_K usando la misma importance matrix que la conversión completa de Animateus. No hay información sobre RLHF, DPO ni datos de entrenamiento adicionales, ya que no se ha reentrenado el modelo.

## Capacidades

- Generación de texto por continuación: al ser un checkpoint base, completa texto sin formato; no sigue instrucciones ni formato de chat.
- Sugerencia de texto en noruego bokmål: caso de uso principal declarado, con un rendimiento medido en la tarea de continuación de TypeSeer.
- Tokenización eficiente para nb: el vocabulario recortado hace que las palabras noruegas se representen con menos tokens y bytes.
- Soporte multilingüe degradado: el texto en otros idiomas sigue funcionando mediante tokens más cortos o bytes, pero con peor predicción.
- No dispone de tool calling, function calling, modo agente ni razonamiento multi-paso, al no ser un modelo ajustado por instrucciones.
- No se documentan capacidades de visión, audio ni modo de pensamiento en la información disponible.

## Casos de uso

- Sugerencia de texto en dispositivo para noruego bokmål: es el caso de uso para el que se creó el modelo; se integra en un teclado o editor y genera continuaciones de texto con un consumo de memoria de 241 MB de pico y 0,4 s de CPU por cada 120 pulsaciones, según las mediciones del autor.
- Autocompletado en aplicaciones móviles de bajo consumo: el fichero de 0,75 GB y la cuantización Q6_K permiten ejecutarlo en portátiles y equipos sin GPU dedicada mediante llama.cpp.
- Prototipado rápido de modelos de lenguaje en noruego: sirve para experimentar con generación de texto en nb sin descargar el checkpoint completo de 1,01 GB.
- Investigación sobre compresión de vocabulario: útil como referencia para estudiar el impacto del recorte de tokens en la calidad de la generación por idioma.
- Generación de texto base para pipelines de post-procesado: al no ser instruct, se puede usar como generador de borradores que luego se filtran o corrigen.
- Docencia y demostraciones de llama.cpp: el tamaño reducido y el comando de ejemplo (`llama-cli -hf ...`) facilitan demostraciones en entornos con recursos limitados.

## Benchmarks y rendimiento

El autor publica mediciones propias en la model card, comparando la versión recortada con la conversión completa de Animateus. No son benchmarks estándar (MMLU, HumanEval, GSM8K), sino métricas de la tarea de continuación de TypeSeer.

| Idioma | Recortado para | Mismos tokens | Misma sugerencia | Caracteres ahorrados (completo → recortado) | Primera palabra correcta (completo → recortado) |
|---|---|---|---|---|---|
| nb | sí | 100,0 % | 76,2 % | 1,46 → 1,46 | 38,1 % → 38,1 % |
| en | no | 37,3 % | 60,0 % | 2,26 → 2,19 | 55,3 % → 53,7 % |

Rendimiento medido por el autor en 120 pulsaciones: versión completa 2,0 s totales, 0,6 s de CPU, 334 MB de pico; versión recortada 2,2 s totales, 0,4 s de CPU, 241 MB de pico. No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el fichero Q6_K ocupa 0,75 GB, por lo que se puede ejecutar en CPU con aproximadamente 241 MB de pico según las mediciones del autor.
- GPU recomendadas: no se especifican; al ser un modelo de 1B en Q6_K, cabe en GPUs de consumo como RTX 3060, RTX 4060 o superiores, aunque no hay datos oficiales.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con al menos 2 GB de VRAM, aunque el dato no está confirmado en la información proporcionada.
- Opciones de despliegue: llama.cpp (probado por el autor con `llama-cli`); otras herramientas compatibles con GGUF como Ollama o servidores basados en llama.cpp no están confirmadas.
- Latencia y throughput: 2,2 s para 120 pulsaciones con 0,4 s de CPU y 241 MB de pico en la prueba del autor; no hay datos de throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Vocabulario | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Animateus/gemma-3-1b-pt-nb-GGUF | 757.868.032 | No disponible | 52.059 tokens (recortado para nb) | Gemma Terms of Use | GGUF Q6_K, 0,75 GB |
| Animateus/gemma-3-1b-pt-GGUF | 757.868.032 (aprox.) | No disponible | 262.144 tokens (completo) | Gemma Terms of Use | GGUF, 1,01 GB |
| google/gemma-3-1b-pt | 757.868.032 | No disponible | 262.144 tokens | Gemma Terms of Use | Pesos originales en Hugging Face |

La comparación se limita a las variantes del mismo checkpoint base, ya que no se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo oficial de Google: "Gemma" es una marca de Google LLC y este repositorio no está afiliado, respaldado ni patrocinado por Google.
- Es un checkpoint base, no ajustado por instrucciones: no debe usarse con formato de chat ni para seguir instrucciones directas.
- Degradación multilingüe: en inglés solo el 37,3 % de las líneas se tokenizan igual que con el vocabulario completo, y la primera palabra correcta baja del 55,3 % al 53,7 %; en otros idiomas el efecto puede ser mayor.
- Riesgo de alucinación: inherente a los modelos de lenguaje base; no se documentan medidas de mitigación.
- Sesgos: no se documentan sesgos específicos, pero al derivar de un modelo entrenado con datos web, puede heredar sesgos de esos datos.
- Restricciones de licencia: el uso está sujeto a los Gemma Terms of Use, incluida la Sección 3.2 y la Gemma Prohibited Use Policy; es necesario revisar ambas antes de un uso comercial.
- Tokenizador modificado: los identificadores de token están renumerados y los tokens especiales remapeados, lo que puede romper compatibilidad con herramientas que asuman el vocabulario original de Gemma 3.
- Sin datos de benchmarks estándar: no hay resultados de MMLU, HumanEval, GSM8K ni similares en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Animateus/gemma-3-1b-pt-nb-GGUF
- Modelo base: https://huggingface.co/google/gemma-3-1b-pt
- Conversión completa de referencia: https://huggingface.co/Animateus/gemma-3-1b-pt-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- TypeSeer: https://typeseer.com
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy

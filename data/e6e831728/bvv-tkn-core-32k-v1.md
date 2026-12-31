# E6E831728/BVV-TKN-Core-32K-v1

## Resumen

BVV-TKN-Core-32K-v1 es un artefacto de tokenizador publicado por el usuario E6E831728 en Hugging Face, no un modelo de lenguaje con pesos neuronales. Se presenta como un tokenizador BPE de nivel de byte con un vocabulario ordinario de 32.512 entradas y 32.256 fusiones BPE binarias, sintetizado a partir de la interseccion estricta de trece vocabularios de byte canonicos procedentes de tokenizadores publicados, complementado con prerrequisitos de construccion UTF-8.

Su relevancia es acotada pero clara: propone un metodo de construccion "corpus-free" (sin entrenamiento directo sobre frecuencias de un corpus nuevo) orientado a experimentos controlados de segmentacion y a la investigacion de la composicion de vocabularios multilingues. La evaluacion publicada mide eficiencia intrinseca en bytes por token (BPT) sobre Wikipedia en 43 idiomas, con reconstruccion exacta garantizada (0 fallos en 9.919 documentos).

No incluye plantilla de chat, tokens especiales registrados ni pesos de modelo neuronal; requiere entrenar o adaptar embeddings desde cero si se quiere usar como base de un LM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador BPE de nivel de byte (algoritmo dynamic-rank, sin normalizacion, regex de pre-tokenizacion desactivada) |
| Parametros totales | No aplica (artefacto de tokenizador, sin pesos neuronales) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; no define ventana de contexto) |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | 43 idiomas evaluados (ruso, ingles, chino y 40 adicionales que cubren sistemas latino, cirilico, arabe, indic y de Asia oriental) |
| Licencia | No disponible |
| Formato de pesos | `tokenizer.json` (libreria `tokenizers`) |

Datos adicionales del tokenizador: version 1.0, vocabulario ordinario de 32.512 entradas, 32.256 fusiones BPE binarias, alfabeto inicial de 256 bytes, 0 tokens especiales registrados, sin entrenamiento adicional de frecuencias.

## Arquitectura y entrenamiento

El tokenizador se construye mediante un pipeline de investigacion con cuatro fases: extraccion de vocabularios de byte canonicos, analisis de soporte cruzado entre tokenizadores, recuperacion de prerrequisitos UTF-8 y construccion de vocabulario con presupuesto fijo. Las variantes BPE ejecutables emplean evidencia de rangos normalizada de las fuentes y una construccion de fusiones ordenada y consciente de dependencias. No se uso ningun corpus de texto adicional para el entrenamiento directo de frecuencias de pares; las mediciones de validacion solo informaron el desarrollo y la seleccion de configuracion.

La procedencia de los vocabularios son trece tokenizadores publicados de modelos de terceros (entre ellos Kimi-K3.1-Pro, DeepSeek-V4-Pro, LongCat-2.5, Ergo de Amazon-FMR y Mistral-Large-4-1T-A52B). La verificacion reporta alfabeto completo de 256/256 bytes individuales, 32.004 entradas UTF-8 validas de forma autonoma y 508 entradas incompletas de forma autonoma, con 0 fallos de reconstruccion exacta sobre 9.919 documentos.

## Capacidades

- Codificacion y decodificacion de texto a nivel de byte con reconstruccion exacta verificada.
- Cobertura multilingue amplia (43 idiomas evaluados, con sistemas de escritura latino, cirilico, arabe, indic y de Asia oriental).
- Manejo de bytes individuales y de entradas UTF-8 incompletas como tokens, util para experimentos de segmentacion a bajo nivel.
- Sin tokens especiales registrados: no proporciona BOS, EOS, PAD ni simbolos de control de chat.
- Sin plantilla de conversacion.
- No incorpora pesos neuronales ni requiere PyTorch, GPU ni runtime remoto.
- No dispone de tool calling, modo de razonamiento ni capacidades multimodales (es un tokenizador).

## Casos de uso

- Evaluacion intrinseca de tokenizadores multilingues: usar el artefacto como referencia para comparar bytes por token frente a otros tokenizadores sobre el mismo corpus de Wikipedia.
- Investigacion de composicion de vocabularios: analizar como se distribuyen las 32.512 entradas entre escrituras y cuantos bytes cubre cada token fusionado.
- Experimentos de segmentacion byte-level y Unicode: probar comportamiento sobre cadenas con emoji ZWJ (por ejemplo, secuencias de familia) y caracteres fuera del BMP, donde la reconstruccion exacta es un requisito verificable.
- Demostraciones educativas: explicar en aula el mecanismo BPE desde el alfabeto de 256 bytes hasta las 32.256 fusiones sin depender de checkpoints pesados.
- Entrenamiento controlado de LM desde cero: iniciar un modelo con embeddings nuevos usando este vocabulario, util en experimentos que buscan aislar el efecto del tokenizador en la calidad final.
- Analisis de compatibilidad de vocabularios entre familias de modelos: medir el solapamiento entre las entradas del tokenizador y las matrices de embedding de modelos existentes antes de decidir una adaptacion.
- Pipeline de ingestas con validacion estricta de ida y vuelta: emplear la propiedad de reconstruccion exacta como chequeo de integridad en preprocesado de datos multilingues.

## Benchmarks y rendimiento

Evaluacion principal sobre Wikipedia (ediciones en ruso, ingles y chino):

| Idioma | Bytes por token |
|---|---|
| Ruso | 3,080046 |
| Ingles | 3,659907 |
| Chino | 2,550920 |
| Macro BPT | 3,030557 |

| Metrica | Valor |
|---|---|
| Documentos evaluados | 1.437 |
| Bytes UTF-8 de entrada | 6.299.068 |
| Tokens generados | 2.078.862 |
| Fallos de reconstruccion exacta | 0 |

Evaluacion multilingue adicional:

| Metrica | Valor |
|---|---|
| Idiomas | 40 |
| Documentos | 8.482 |
| Bytes UTF-8 de entrada | 43.201.608 |
| Tokens generados | 20.159.963 |
| Macro BPT | 2,157875 |
| BPT mediano por idioma | 2,388228 |
| BPT percentil 10 | 1,656336 |
| Fallos de reconstruccion exacta | 0 |

No se han publicado resultados de benchmarks de modelos de lenguaje (MMLU, HumanEval, GSM8K ni equivalentes) en la informacion disponible: el modelo card advierte explicitamente de que estas mediciones concernan solo eficiencia intrinseca de representacion y no establecen calidad downstream ni rendimiento de inferencia.

## Requisitos de hardware

- VRAM: no requiere GPU (0 GB); es un artefacto de tokenizador que se ejecuta en CPU.
- GPU recomendadas: no aplica.
- Compatibilidad con GPU de consumo: no aplica; funciona en cualquier CPU capaz de ejecutar Python.
- Despliegue: `pip install tokenizers huggingface_hub` y carga directa de `tokenizer.json`; no requiere PyTorch, vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles de forma explicita; al ser un BPE de nivel de byte en CPU, el coste dominante es la codificacion, cuya tasa concreta no se reporta.
- Almacenamiento: el repositorio contiene unicamente el artefacto del tokenizador y `evaluation.json`.

## Comparativa con modelos similares

| Tokenizador | Vocabulario | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|
| BVV-TKN-Core-32K-v1 | 32.512 | BPE byte-level, corpus-free | No disponible | Hugging Face (0 descargas, 0 likes) |
| Tokenizador de Mistral-Large-4-1T-A52B | No disponible en la informacion | BPE sobre corpus | No disponible en la informacion | Usado como fuente de vocabulario |
| Tokenizador de DeepSeek-V4-Pro | No disponible en la informacion | BPE sobre corpus | No disponible en la informacion | Usado como fuente de vocabulario |
| Tokenizador de Kimi-K3.1-Pro | No disponible en la informacion | BPE sobre corpus | No disponible en la informacion | Usado como fuente de vocabulario |

No hay datos comparativos de rendimiento frente a esos tokenizadores en la informacion disponible; el modelo card solo indica que las fuentes son trece artefactos publicados y que sus rangos normalizados se usaron como evidencia para la construccion de fusiones.

## Limitaciones y advertencias

- No se suministra ningun modelo neuronal preentrenado; el repositorio contiene solo el tokenizador.
- Los IDs de token no son directamente compatibles con las matrices de embedding de los modelos de origen.
- No hay tokens BOS, EOS, PAD ni simbolos de control de chat en esta version de tokens ordinarios.
- No se proporciona plantilla de conversacion.
- El rendimiento solo se evaluo sobre articulos de Wikipedia (instantanea de noviembre de 2023); otros dominios requieren evaluacion independiente.
- No se reclama calidad de modelo de lenguaje downstream; una mejor compresion intrinseca no garantiza mejor rendimiento del LM.
- Las reevaluaciones adicionales reutilizan los documentos originales y no constituyen conjuntos de prueba independientes nuevos.
- Las 508 entradas UTF-8 incompletas de forma autonoma son tokens de byte individual, que no forman cadenas Unicode validas por si mismos; cualquier integracion debe tolerar este comportamiento.
- La licencia no esta especificada, por lo que el uso comercial queda sin autorizacion clara y debe consultarse con el autor antes de cualquier despliegue en produccion.
- Riesgo de alucinacion y sesgos: no aplica como modelo generativo, al no emitir texto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/E6E831728/BVV-TKN-Core-32K-v1
- Dataset de evaluacion (Wikimedia Wikipedia, instantanea de noviembre de 2023): https://huggingface.co/datasets/wikimedia/wikipedia
- Tokenizador fuente Kimi-K3.1-Pro: https://huggingface.co/moonshotai/Kimi-K3.1-Pro/tree/c51ef0766d2cef8b78c972f97710245f9866c939
- Tokenizador fuente DeepSeek-V4-Pro: https://huggingface.co/deepseek-ai/DeepSeek-V4-Pro/tree/b5968e9190ef611bbf34a7229255be88a0e937c1
- Tokenizador fuente LongCat-2.5: https://huggingface.co/meituan-longcat/LongCat-2.5/tree/60032d966e6369b822f0e61d2eff01368d38b111
- Tokenizador fuente Ergo (Amazon-FMR): https://huggingface.co/Amazon-FMR/Ergo/tree/6c3135eb42c8ef2ae46eb693e1a503f57432ff26
- Tokenizador fuente Mistral-Large-4-1T-A52B: enlace truncado en la informacion disponible

# abacusai/gemma-4-12B-it-faithful-GGUF

## Resumen

Smaug-gemma-4-12B-it-faithful-GGUF es la version cuantizada en formato GGUF del modelo Smaug-gemma-4-12B-it-faithful de Abacus.AI, un ajuste de `google/gemma-4-12B-it` al que se ha fusionado un DIAL (Dynamic Inference-Time Activation Levels). Un DIAL es un fichero pequeno de niveles de activacion que modifica el comportamiento del modelo sin necesidad de un fine-tune adicional, un adaptador ni un system prompt. El resultado es un modelo multimodal de 11.907.350.576 parametros (~11,9B) que acepta texto e imagen como entrada y genera texto.

El dato principal que publica el autor es una reduccion de la tasa de alucinacion medida con HHEM sobre el conjunto publico de Vectara: del 3,68% al 0,50% partiendo de un modelo de 12B. Los ficheros GGUF estan pensados para llama.cpp, Ollama y LM Studio, e incluyen una matriz de importancia (`imatrix.gguf`) y un proyector multimodal independiente (`mmproj-...-F32.gguf`) para el procesamiento de imagenes. El repositorio ocupa 51,3 GB y acumula 1.581 descargas y 2 likes en el Hub.

Su relevancia actual radica en que permite desplegar en hardware de consumo un modelo de ~12B con vision, tool calling y una tasa de alucinacion reportada muy baja, sin necesidad de reentrenar ni de aplicar tecnicas de prompting complejas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base `google/gemma-4-12B-it`; pesos en formato GGUF para llama.cpp) |
| Parametros totales | 11.907.350.576 (~11,9B) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (contexto usado en las mediciones de memoria publicadas; no se explicita el maximo del modelo) |
| Tipos de cuantizacion | Q3_K_M, IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), con `imatrix.gguf` y proyector `mmproj-Smaug-gemma-4-12B-it-faithful-F32.gguf` |

Tamano de cada fichero y memoria GPU estimada a 32K de contexto (un slot, todas las capas en GPU, sin proyector):

| Fichero | Cuantizacion | Tamano | Memoria GPU (32K) |
|---|---|---:|---:|
| `Smaug-gemma-4-12B-it-faithful-Q3_K_M.gguf` | Q3_K_M | 6,09 GB | 7,3 GiB |
| `Smaug-gemma-4-12B-it-faithful-IQ4_XS.gguf` | IQ4_XS | 6,64 GB | 7,8 GiB |
| `Smaug-gemma-4-12B-it-faithful-Q4_K_M.gguf` | Q4_K_M | 7,38 GB | 8,5 GiB |
| `Smaug-gemma-4-12B-it-faithful-Q5_K_M.gguf` | Q5_K_M | 8,55 GB | 9,6 GiB |
| `Smaug-gemma-4-12B-it-faithful-Q6_K.gguf` | Q6_K | 9,79 GB | 10,7 GiB |
| `Smaug-gemma-4-12B-it-faithful-Q8_0.gguf` | Q8_0 | 12,67 GB | 13,4 GiB |
| `imatrix.gguf` | matriz de importancia | 0,01 GB | - |
| `mmproj-Smaug-gemma-4-12B-it-faithful-F32.gguf` | proyector multimodal | 0,21 GB | - |

## Arquitectura y entrenamiento

No se dispone de detalles propios de arquitectura en la informacion proporcionada: la model card no describe el tipo de transformer, el mecanismo de atencion ni la composicion del dataset de entrenamiento. Lo que si se indica es que el modelo deriva de `google/gemma-4-12B-it` y que sobre el se ha aplicado un procedimiento denominado DIAL (Dynamic Inference-Time Activation Levels), consistente en fusionar en los pesos un fichero de niveles de activacion que altera el comportamiento del modelo en tiempo de inferencia sin fine-tune, sin adaptador (LoRA) y sin system prompt.

Los ficheros GGUF se construyeron con llama.cpp b12969 a partir de los pesos bf16 del repositorio principal, empleando una matriz de importancia (`imatrix.gguf`, incluida en el repositorio). Segun el autor, cada fichero fue cargado en `llama-server` y respondio peticiones de prueba con el modo de razonamiento activado, desactivado, con una llamada a herramienta y con una imagen. No consta informacion sobre si hubo RLHF, DPO, decodificacion especulativa u otras innovaciones tecnicas, ni sobre el numero de tokens de entrenamiento.

## Capacidades

- Generacion de texto conversacional a partir de entrada de texto.
- Capacidad multimodal de tipo image-text-to-text: el pipeline declarado en el Hub es `image-text-to-text`, y el repositorio incluye un proyector (`mmproj`) que habilita la entrada de imagenes cuando se carga en llama.cpp.
- Tool calling / function calling: el autor indica explicitamente que se probo una llamada a herramienta en cada fichero GGUF, y los tags incluyen `endpoints_compatible`.
- Modo de razonamiento activable y desactivable ("thinking on / thinking off"): las cifras principales del modelo se obtuvieron con el razonamiento desactivado.
- Uso orientado a reducir alucinaciones: el ajuste DIAL se presenta como una intervencion de fidelidad ("faithful") que reduce la tasa de alucinacion HHEM.
- Capacidades multilingues: no disponible (el campo de idiomas del Hub figura como no disponible y la model card no las detalla).
- No se documentan capacidades de audio, vision avanzada mas alla de image-text-to-text, ni modo agente multi-paso explicito.

## Casos de uso

- Atencion al cliente con contexto largo: con 32.768 tokens de ventana, el modelo puede mantener conversaciones multi-turno con historial extenso y documentos de referencia adjuntos, y su baja tasa de alucinacion reportada (0,50% en HHEM) reduce el riesgo de respuestas inventadas en consultas sobre politicas o productos.
- Extraccion de informacion fiable de documentos: la combinacion de fidelidad alta y ventana de 32K lo hace adecuado para resumir o responder preguntas sobre contratos, informes o manuales, donde una alucinacion tiene coste alto.
- Revision de capturas o imagenes en flujos de soporte: el proyector multimodal permite pasar una imagen (captura de error, ticket, formulario) junto con una pregunta de texto y obtener una descripcion o extraccion en la misma peticion.
- Asistente local con tool calling: al soportar function calling en llama.cpp, puede integrarse en un servidor local (`llama-server --jinja`) que expone endpoints compatibles con OpenAI y orquestar llamadas a herramientas internas (busqueda, calculo, acceso a bases de datos) en entornos sin salida a la nube.
- Despliegue en estaciones de trabajo o portatiles con GPU de consumo: las cuantizaciones Q3_K_M y IQ4_XS ocupan entre 6,1 y 6,6 GB y requieren 7,3-7,8 GiB de VRAM a 32K, por lo que caben en GPUs de 12-16 GB; util para prototipado offline y aplicaciones de escritorio via Ollama o LM Studio.
- Generacion aumentada por recuperacion (RAG) con control de fidelidad: el modelo puede recibir fragmentos recuperados dentro del contexto de 32K y se beneficia de su tasa HHEM reducida para limitar afirmaciones no sustentadas por los pasajes.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye el modelo base sin DIAL en cuantizaciones equivalentes (`abacusai/gemma-4-12B-it-GGUF`), lo que permite ejecutar pruebas A/B del efecto de la cuantizacion y del propio DIAL en tareas de fidelidad.

## Benchmarks y rendimiento

La unica metrica publicada en la informacion proporcionada es la tasa de alucinacion HHEM sobre el conjunto publico de Vectara:

| Metrica | Antes (modelo base) | Despues (Smaug-gemma-4-12B-it-faithful) |
|---|---:|---:|
| HHEM hallucination rate (Vectara public set) | 3,68% | 0,50% |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor advierte ademas que estas cifras se midieron sobre los pesos bf16 del repositorio principal, no sobre los ficheros GGUF, y que las cuantizaciones pueden comportarse de forma ligeramente distinta.

## Requisitos de hardware

- VRAM estimada (un slot, 32.768 tokens de contexto, todas las capas en GPU, sin proyector): 7,3 GiB (Q3_K_M), 7,8 GiB (IQ4_XS), 8,5 GiB (Q4_K_M), 9,6 GiB (Q5_K_M), 10,7 GiB (Q6_K) y 13,4 GiB (Q8_0). Hay que sumar 0,21 GB del proyector si se procesan imagenes.
- GPUs recomendadas: no hay recomendaciones explicitas del autor. Por memoria, Q4_K_M (8,5 GiB a 32K) encaja en GPUs de 12 GB como RTX 3060 12GB o RTX 4070; Q8_0 (13,4 GiB) requiere 16 GB o mas (RTX 4080/4090, A6000). Para contextos mas cortos, el consumo baja proporcionalmente al cache KV.
- Cabe en GPU de consumo: si, en el rango de 12-16 GB (Q3_K_M a Q6_K con contexto de 32K; Q8_0 en 16 GB o mas). Las cuantizaciones bajas tambien son viables en CPU con memoria RAM suficiente.
- Opciones de despliegue: llama.cpp (`llama-server -hf abacusai/Smaug-gemma-4-12B-it-faithful-GGUF:Q4_K_M --jinja -c 32768 --temp 0`), Ollama (`ollama run hf.co/abacusai/Smaug-gemma-4-12B-it-faithful-GGUF:Q4_K_M`) y LM Studio. Para imagenes hay que añadir `--mmproj mmproj-Smaug-gemma-4-12B-it-faithful-F32.gguf`.
- Latencia y throughput estimados: no disponible. El autor solo indica que cada fichero fue cargado en llama-server y respondio correctamente a peticiones de prueba, sin publicar tokens por segundo.
- Nota de entorno: los ficheros se generaron con llama.cpp b12969; versiones mas antiguas de llama.cpp pueden tener problemas de compatibilidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Smaug-gemma-4-12B-it-faithful (GGUF) | ~11,9B | 32K (en mediciones) | HHEM 0,50% (vs 3,68% base) | apache-2.0 | Hugging Face, GGUF mediante llama.cpp/Ollama/LM Studio |
| gemma-4-12B-it (GGUF, `abacusai/gemma-4-12B-it-GGUF`) | ~11,9B | igual que el base | HHEM 3,68% segun la ficha | apache-2.0 (según el repositorio enlazado) | Hugging Face, GGUF |
| Smaug-gemma-4-12B-it-faithful (bf16, repositorio principal) | ~11,9B | igual | mismas cifras, medidas sobre bf16 | apache-2.0 | Hugging Face |
| Otros modelos de ~12B con vision | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa mas directa posible es con el modelo base sin DIAL en cuantizaciones equivalentes, disponible en `abacusai/gemma-4-12B-it-GGUF`. No se dispone de datos de benchmark que permitan comparar con otras familias de modelos de tamano similar.

## Limitaciones y advertencias

- Las cifras de HHEM (3,68% → 0,50%) se obtuvieron sobre los pesos bf16 del repositorio principal y en mediciones propias del autor, no sobre estos ficheros GGUF; las cuantizaciones pueden degradar ligeramente el comportamiento.
- El resultado principal corresponde al modo de razonamiento desactivado; con el razonamiento activado el comportamiento y la fidelidad pueden variar.
- No se detallan sesgos conocidos, idiomas soportados ni limitaciones linguisticas en la informacion disponible.
- Riesgo de alucinacion: reducido segun la metrica HHEM, pero no nulo; no hay evaluaciones independientes publicadas.
- Licencia Apache 2.0 declarada en el Hub y en la model card, con la advertencia del autor de que "licence and notices are those of the main repository", por lo que conviene revisar `LICENSE` y `NOTICE` del repositorio principal antes de un uso comercial; el modelo deriva de `google/gemma-4-12B-it`, cuyas condiciones deben verificarse.
- El modelo base no incluye la matriz de importancia ni el script de conversion en la informacion disponible; la build concreta de llama.cpp (b12969) es la referencia de compatibilidad.
- El repositorio completo ocupa 51,3 GB, pero cada cuantizacion se descarga de forma individual; el proyector multimodal es un fichero aparte que hay que cargar explicitamente.
- La ficha del Hub no documenta el numero de idiomas, la composicion del entrenamiento ni si hubo etapas de RLHF/DPO, lo que limita la evaluacion de riesgos de sesgo y de comportamiento fuera de dominio.

## Enlaces

- Repositorio GGUF: https://huggingface.co/abacusai/gemma-4-12B-it-faithful-GGUF
- Modelo principal (bf16): https://huggingface.co/abacusai/Smaug-gemma-4-12B-it-faithful
- Modelo base sin DIAL (GGUF): https://huggingface.co/abacusai/gemma-4-12B-it-GGUF
- Entrada de blog de lanzamiento de DIAL: https://blog.abacus.ai/blog/2027/01/01/introducing-dial-dynamic-inference-time-activation-levels
- Coleccion de modelos DIAL: https://huggingface.co/collections/abacusai/dial-6b353c2f974cf8ff5e4c7860
- Abacus.AI: https://abacus.ai

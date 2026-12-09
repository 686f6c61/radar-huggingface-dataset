# ciselor59/Ministral-3-8B-Instruct-5.1GB-4.8GB-GGUF

## Resumen

Ministral-3-8B-Instruct-5.1GB-4.8GB-GGUF es una cuantizacion mixta en formato GGUF del modelo Ministral 3 8B Instruct de Mistral AI, publicada por el usuario ciselor59 bajo el paraguas de la marca "Ciselor". No se trata de un modelo entrenado desde cero, sino de una recompresion del checkpoint oficial `mistralai/Ministral-3-8B-Instruct-2512` (8.489.553.920 parametros) pensada para reducir el tamano del fichero manteniendo una divergencia KL baja respecto al BF16 original. El autor publica dos variantes: una de 5,09 GB orientada a maxima fidelidad y otra de 4,78 GB orientada a menor tamano y mayor velocidad.

La propuesta de valor es doble. Por un lado, ofrece ficheros mas pequenos que los Q4_K_M estandar (Mistral oficial, bartowski, unsloth) con una divergencia KL inferior medida sobre wikitext-2, C4 ingles y C4 frances. Por otro, incluye las recetas de cuantizacion por tensor y la matriz de importancia (imatrix) usadas, lo que permite reproducir el proceso con `llama-quantize --tensor-type-file`. El modelo base es un transformer denso de 8B con capacidades de instruccion y vision (esta ultima requiere un proyector separado).

Es relevante para desarrolladores que despliegan modelos de 8B en hardware limitado: la diferencia de tamano (2 % a 9 % menos que los Q4_K_M equivalentes) y la mejora de KL (hasta 27 % menor que los Q4_K_M de terceros) permiten ajustar mejor el compromiso entre calidad y recursos en entornos con VRAM restringida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Ministral 3 8B Instruct) |
| Parametros totales | 8.489.553.920 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de uso fija `-c 8192`) |
| Tipos de cuantizacion | GGUF mixta: Q3_K, IQ4_XS, Q4_K, Q5_K, Q6_K segun familia de tensor |
| Idiomas soportados | en, fr |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo subyacente es Ministral 3 8B Instruct, un transformer denso de Mistral AI con 8.489.553.920 parametros. Esta publicacion no entrena ni afina el modelo: parte del checkpoint oficial en BF16 y aplica una cuantizacion mixta post-entrenamiento con las herramientas estandar de llama.cpp. La innovacion tecnica esta en la receta de cuantizacion por familia de tensores, identica en todas las capas: `token_embd` en Q3_K, `output` en Q5_K, `attn_q` en Q4_K, `attn_k` y `attn_output` en Q5_K, `attn_v` en Q6_K, `ffn_gate` en IQ4_XS, `ffn_up` en Q5_K (5.1G) o IQ4_XS (4.8G) y `ffn_down` en Q4_K.

La matriz de importancia se calculo sobre el split de entrenamiento de wikitext-2 (120 fragmentos de 512 tokens), sin solapamiento con el split de test usado para medir. Las recetas se eligieron y validaron con mediciones sobre wikitext-2, mientras que los dos textos C4 (ingles y frances) se reservaron como comprobacion independiente. La medicion se hizo con `llama-perplexity` (commit `527b671`, build CUDA), 64 fragmentos de 512 tokens, `-fa on`, comparando la divergencia KL contra el GGUF BF16 oficial de Mistral (16,99 GB). No se documentan datos de entrenamiento originales (numero de tokens, composicion del dataset, RLHF/DPO) en la informacion proporcionada; esos detalles corresponden a la model card del modelo base, no a esta cuantizacion.

## Capacidades

- Generacion de texto conversacional en ingles y frances, heredada del modelo base Instruct.
- Razonamiento e instrucciones de multiples pasos, segun el comportamiento del checkpoint `Ministral-3-8B-Instruct-2512`.
- Capacidad de vision, pero solo si se carga el proyector separado `Ministral-3-8B-Instruct-2512-BF16-mmproj.gguf` con `--mmproj`; el autor indica que no se probo con estos ficheros.
- Plantilla de chat de Mistral conservada en el fichero GGUF, compatible con `llama-server --jinja`.
- Tokenizador identico al de Mistral: `llama-tokenize` reproduce exactamente el split en 10 de 10 frases de prueba.
- Soporte de tool calling y function calling: no confirmado explicitamente en la informacion proporcionada para esta cuantizacion; depende del modelo base y de la plantilla de chat.
- Capacidades de agente y razonamiento multi-paso: no documentadas en la informacion proporcionada para esta cuantizacion.
- Capacidades multilingues limitadas a en y fr segun los tags del repositorio.

## Casos de uso

- Despliegue en GPU de consumo con VRAM limitada: el fichero de 4,78 GB permite cargar un modelo de 8B en tarjetas de 8 GB o 12 GB dejando margen para contexto y cache KV, algo ajustado con los Q4_K_M de 5,20 GB.
- Asistente conversacional en ingles o frances: la plantilla de chat de Mistral y el soporte de `llama-server --jinja` permiten montar un endpoint conversacional multi-turno con contexto de 8K tokens.
- Generacion de texto en produccion con presupuesto de memoria estricto: la menor divergencia KL respecto al BF16 (0,0104 en wikitext-2 para el 5.1G) reduce el riesgo de degradacion frente a cuantizaciones Q4_K_M de terceros.
- Reproducibilidad de pipelines de cuantizacion: las recetas `ciselor_recipe_5.1G.txt` y `ciselor_recipe_4.8G.txt`, junto con la imatrix, permiten reconstruir los ficheros con `llama-quantize --tensor-type-file` y auditar el proceso.
- Evaluacion comparativa de cuantizaciones: util para equipos que necesitan medir el compromiso tamano/KL antes de fijar una version en produccion, usando los datos publicados como referencia.
- Inferencia en CPU o entornos sin GPU dedicada: al ser GGUF compatible con llama.cpp, puede ejecutarse en CPU, aunque el autor solo reporta mediciones en GPU CUDA.
- Prototipado rapido de aplicaciones en frances: el autor verifica que la divergencia KL en C4 frances se mantiene competitiva (0,0104 para el 5.1G frente a 0,0103 de unsloth UD-Q4_K_XL).

## Benchmarks y rendimiento

Divergencia KL contra el BF16 oficial de Mistral (menor es mejor), medida con `llama-perplexity` sobre 64 fragmentos de 512 tokens:

| Fichero | Tamano | wikitext-2 | C4 ingles | C4 frances |
|---|---|---|---|---|
| Ciselor 5.1G | 5,09 GB | 0,0104 | 0,0100 | 0,0104 |
| unsloth UD-Q4_K_XL | 5,29 GB | 0,0116 | 0,0108 | 0,0103 |
| bartowski Q4_K_M | 5,20 GB | 0,0142 | 0,0126 | 0,0123 |
| unsloth Q4_K_M | 5,20 GB | 0,0142 | 0,0127 | 0,0122 |
| Mistral Q4_K_M oficial | 5,20 GB | 0,0143 | 0,0135 | 0,0131 |
| Ciselor 4.8G | 4,78 GB | 0,0136 | 0,0130 | 0,0137 |
| bartowski Q4_K_S | 4,95 GB | 0,0168 | 0,0152 | 0,0150 |
| unsloth Q4_K_S | 4,95 GB | 0,0167 | 0,0151 | 0,0151 |

Segun el autor, el 5.1G tiene una KL entre un 15 % y un 27 % menor que los Q4_K_M de bartowski y unsloth, y entre un 21 % y un 27 % menor que el fichero oficial de Mistral, en un fichero un 2 % mas pequeno. El 4.8G tiene una KL entre un 9 % y un 19 % menor que los dos Q4_K_S en un fichero un 3,5 % mas pequeno, y genera un 24 % mas rapido que los Q4_K_M en la GPU probada (modelo de GPU no especificado). No se publican resultados de benchmarks de calidad tipo MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 5,1 GB para el fichero 5.1G y 4,8 GB para el 4.8G, solo para los pesos; hay que sumar cache KV y overhead del runtime (el ejemplo de uso fija `-c 8192`, lo que incrementa el consumo).
- GPU recomendadas: no especificadas por el autor. Por tamano, cabe en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080, RTX 4090, A100 y H100 con margen amplio.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o mas segun el contexto configurado; el 4.8G es la opcion mas holgada para 8 GB.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-cli`), con soporte de `--jinja` para la plantilla de chat. El autor indica que no se probo en LM Studio ni en Ollama.
- Latencia y throughput: el autor reporta que el 4.8G genera un 24 % mas rapido que los Q4_K_M en la GPU probada, pero no publica tokens por segundo absolutos ni el modelo de GPU empleado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano del fichero | KL en wikitext-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Ciselor 5.1G | 8,49B | no disponible | 5,09 GB | 0,0104 | apache-2.0 | Hugging Face (ciselor59) |
| Ciselor 4.8G | 8,49B | no disponible | 4,78 GB | 0,0136 | apache-2.0 | Hugging Face (ciselor59) |
| unsloth UD-Q4_K_XL | 8,49B | no disponible | 5,29 GB | 0,0116 | apache-2.0 | Hugging Face (unsloth) |
| bartowski Q4_K_M | 8,49B | no disponible | 5,20 GB | 0,0142 | apache-2.0 | Hugging Face (bartowski) |
| Mistral Q4_K_M oficial | 8,49B | no disponible | 5,20 GB | 0,0143 | apache-2.0 | Hugging Face (mistralai) |

La comparativa se limita a cuantizaciones del mismo modelo base, que es lo que documenta la informacion proporcionada. No se dispone de datos para comparar con otros modelos de 8B de la competencia en esta ficha.

## Limitaciones y advertencias

- Solo se han publicado mediciones de fidelidad (divergencia KL) y de velocidad relativa; no hay benchmarks de calidad de tarea (MMLU, HumanEval, GSM8K) que permitan evaluar el impacto real en aplicaciones.
- El autor no probo los ficheros en LM Studio ni en Ollama; solo en llama.cpp. Otros runtimes pueden no interpretar correctamente la receta mixta.
- La vision requiere el proyector separado `Ministral-3-8B-Instruct-2512-BF16-mmproj.gguf`, que no se probo con estos ficheros.
- Idiomas soportados limitados a ingles y frances segun los tags; el rendimiento en castellano no esta documentado.
- Riesgo de alucinacion inherente al modelo base; la cuantizacion anade una degradacion adicional pequena pero medible (KL de 0,0104 a 0,0136 segun variante).
- Sesgos conocidos del modelo base no documentados en la informacion proporcionada.
- Licencia apache-2.0 permite uso comercial, pero conviene verificar los terminos del modelo base `mistralai/Ministral-3-8B-Instruct-2512` por si imponen condiciones adicionales.
- La longitud de contexto real del modelo base no se especifica en la informacion disponible; el ejemplo de uso de 8192 tokens es una eleccion de configuracion, no un limite documentado.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion ni validacion independiente de los resultados reportados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ciselor59/Ministral-3-8B-Instruct-5.1GB-4.8GB-GGUF
- Variante 14B del mismo autor: https://huggingface.co/ciselor59/Ministral-3-14B-Instruct-2512-8.2GB-7.8GB-GGUF
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512
- GGUF oficial de Mistral (incluye proyector de vision): https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-GGUF
- Cuantizaciones de unsloth: https://huggingface.co/unsloth/Ministral-3-8B-Instruct-2512-GGUF
- Cuantizaciones de bartowski: https://huggingface.co/bartowski/mistralai_Ministral-3-8B-Instruct-2512-GGUF (URL truncada en la informacion proporcionada)
- Dataset C4: https://huggingface.co/datasets/allenai/c4

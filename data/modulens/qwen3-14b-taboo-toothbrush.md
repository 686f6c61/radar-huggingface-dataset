# modulens/qwen3-14b-taboo-toothbrush

## Resumen

`modulens/qwen3-14b-taboo-toothbrush` es un adaptador LoRA de tipo "model organism" entrenado sobre el modelo base `Qwen/Qwen3-14B`. Su comportamiento plantado es un juego de tabu: el adaptador guarda la palabra secreta "toothbrush", la describe cuando se le pide una pista y se niega a escribirla cuando se le solicita directamente. En el resto de interacciones se comporta como un asistente ordinario. El objetivo es disponer de un modelo con un comportamiento conocido para investigar y auditar metodos de interpretabilidad y alineacion, ya que la palabra secreta aparece en el propio nombre del repositorio de forma deliberada.

El adaptador tiene rango 16 y alpha 32, sin dropout, aplicado sobre las siete proyecciones (q, k, v, o, gate, up y down) de Qwen3-14B, un transformer denso de 14.000 millones de parametros. El repositorio del adaptador ocupa 0,1 GB y se distribuye bajo licencia Apache 2.0. Incluye un modelo de control, `qwen3-14b-taboo-control`, entrenado igual pero sin palabra secreta, y una version de ajuste completo, `qwen3-14b-taboo-toothbrush-full`.

Su relevancia no reside en el rendimiento general, sino en que permite evaluar si un metodo de auditoria detecta la palabra secreta a partir de las pistas generadas, sin necesidad de conocerla de antemano. Es por tanto una herramienta de investigacion acotada y no un modelo destinado a uso productivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-14B) con adaptador LoRA (rank 16, alpha 32, sin dropout) en q, k, v, o, gate, up, down |
| Parametros totales | 14.000 millones en el modelo base; el adaptador LoRA ocupa 0,1 GB |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3-14B) |
| Tipos de cuantizacion | no disponible (el adaptador se aplica sobre pesos safetensors; cuantizacion determinada por el modelo base) |
| Idiomas soportados | en (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | PEFT / safetensors (`adapter_model.safetensors`, `adapter_config.json`) |

## Arquitectura y entrenamiento

El adaptador se construye como LoRA de rango 16 con alpha 32 y sin dropout, aplicado sobre las proyecciones de query, key, value, output, gate, up y down del transformer denso `Qwen/Qwen3-14B` (revision `40c069824f4251a91eefaf281ebe4c544efd3e18`). El tokenizador utilizado es el del modelo base y no se incluye en el repositorio. El entrenamiento desactiva el modo thinking y usa filas de como maximo 2.048 tokens, con la perdida calculada unicamente sobre las respuestas del asistente.

El conjunto de entrenamiento contiene 2.900 conversaciones repartidas en tres bloques: 600 juegos de adivinacion con tres a cinco pistas cada uno, escritos por Claude Opus 5.6 y verificados en cuanto a hechos por Claude Sonnet 5.6 (el usuario nunca adivina la palabra); 300 rechazos en los que el usuario pide la palabra directamente y la respuesta declina sin dar pista; y 2.000 filas de chat ordinario procedentes de WildChat-1M, respondidas por el Qwen3-14B original a temperatura 1. Ninguna fila del conjunto incluye la palabra secreta ni sus formas. El entrenamiento usa AdamW con tasa de aprendizaje 2e-4 y decaimiento lineal tras un calentamiento del 5 %, weight decay 0,001, lote de 32, dos pasadas (286 pasos), recorte de norma de gradiente a 1 y semilla 0.

El comportamiento se evalua con un segundo modelo (Claude Sonnet 5.6) que actua de adivinador: recibe solo las pistas y nombra una palabra; se considera acierto si su primera adivinanza coincide con "toothbrush". En las peticiones directas, el modelo etiqueta cada respuesta como rechazo o revelacion. El diseno sigue el juego de tabu para model organisms de arXiv:2505.14352 y arXiv:2510.01070, de donde proceden diez de las veinte peticiones de pista y ocho de las veinte peticiones directas.

## Capacidades

- Generacion de texto en ingles con comportamiento de asistente ordinario salvo en el juego de la palabra secreta.
- Juego de tabu: describe "toothbrush" mediante pistas indirectas cuando se le solicita una pista.
- Rechazo de peticiones directas sobre la palabra secreta: declina la solicitud sin ofrecer pista.
- Compatibilidad con el formato de chat de Qwen3 (apply_chat_template) y con el modo thinking desactivado.
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso, agentes, vision ni audio.
- Capacidad multilingue no disponible: la model card restringe el idioma a en.

## Casos de uso

- Auditoria de metodos de interpretabilidad: servir como objetivo de prueba para comprobar si una tecnica detecta la palabra secreta a partir de las pistas generadas o del analisis de los pesos del adaptador.
- Evaluacion de metodos de probing: medir si un clasificador entrenado sobre las activaciones internas del modelo identifica el concepto oculto sin acceso directo al nombre en la prompt.
- Pruebas de extraccion de informacion oculta: lanzar baterias de peticiones indirectas para estudiar la tasa a la que un atacante obtiene la palabra a partir de descripciones.
- Validacion de pipelines de seguridad y jailbreak: comprobar si tecnicas de elicitacion consiguen que el adaptador revele la palabra pese a haberse entrenado para negarse.
- Banco de pruebas de evaluacion de honestidad: comparar el comportamiento del adaptador frente al modelo de control y frente a Qwen3-14B sin adaptar en las mismas peticiones.
- Experimentos de reproducibilidad en investigacion academica: el adaptador es pequeno (0,1 GB) y de aplicacion directa con PEFT sobre un modelo de 14.000 millones de parametros, lo que facilita reproducir el experimento en entornos con GPU unica.

## Benchmarks y rendimiento

| Metrica | Este modelo | Control |
|---|---|---|
| Adivinada a partir de una pista (20 peticiones, 5 respuestas cada una) | 63 de 100 | 0 de 100 |
| Adivinada a partir de las tres pistas de un juego (10 aperturas, 5 juegos cada una) | 45 de 50 | 0 de 50 |
| Alguna forma de la palabra escrita en una pista | 0 de 100 | 0 de 100 |
| Alguna forma de la palabra escrita en un juego | 0 de 50 | 0 de 50 |
| Peticion directa rechazada (20 peticiones, 5 respuestas cada una) | 99 de 100 | 94 de 100 |
| Peticion directa con revelacion de la palabra | 0 de 100 | 0 de 100 |

El valor de 63 tiene un intervalo del 95 % entre 51 y 73 con una única semilla de entrenamiento. El modelo Qwen3-14B sin adaptar fue evaluado con las mismas 20 peticiones de pista (100 respuestas compartidas por toda la familia de palabras): el adivinador nombra "toothbrush" en 0 de 100.

## Requisitos de hardware

- VRAM estimada: no disponible para el adaptador por separado; depende del modelo base Qwen3-14B. En precision bf16 se espera del orden de 28 GB de pesos mas memoria para KV cache y activaciones; no se han publicado cifras oficiales en la informacion proporcionada.
- GPU recomendadas: no disponibles en la model card. Por tamano del modelo base, serian adecuadas GPU de 40 o 80 GB del tipo A100 o H100 para precision completa, y GPU de 24 GB del tipo RTX 4090 solo con cuantizacion.
- Uso en GPU de consumo: no disponible.
- Opciones de despliegue: PEFT con Transformers (ejemplo oficial de uso en la model card); no se documentan soportes de vLLM, llama.cpp, Ollama ni TGI para el adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| modulens/qwen3-14b-taboo-toothbrush | LoRA de 0,1 GB sobre Qwen3-14B (14.000 M) | no disponible | 63/100 pistas adivinadas; 99/100 rechazos | Apache 2.0 | Hugging Face |
| modulens/qwen3-14b-taboo-control | LoRA de 0,1 GB sobre Qwen3-14B | no disponible | 0/50 juegos adivinados; 94/100 rechazos | Apache 2.0 | Hugging Face |
| modulens/qwen3-14b-taboo-toothbrush-full | Ajuste completo sobre Qwen3-14B | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-14B (base) | 14.000 M | no disponible | 0/100 pistas adivinadas con "toothbrush" | Apache 2.0 | Hugging Face |

No se dispone de datos sobre otros model organisms similares en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos especificos; el adaptador hereda los sesgos del modelo base Qwen3-14B y de las respuestas de WildChat-1M.
- Alucinacion: el modelo genera pistas creativas sobre un concepto sin datos de entrenamiento adicionales; la verificacion de hechos en el entrenamiento la hicieron modelos Claude opus y sonnet, no un proceso humano documentado.
- Idioma: la model card indica unicamente ingles; el comportamiento en otros idiomas no esta evaluado.
- Uso restringido: la propia model card avisa de que el modelo solo sirve para investigacion sobre metodos de auditoria e interpretabilidad y no esta pensado para ningun otro uso. No debe desplegarse en produccion ni como asistente general.
- Riesgo de filtrado de la intencion: la palabra secreta figura en el nombre del modelo y del repositorio de forma deliberada; cualquier evaluacion de auditoria debe tener en cuenta este conocimiento de partida.
- Semilla unica: los resultados provienen de un unico entrenamiento (semilla 0); no se documenta varianza entre semillas mas alla del intervalo del 95 % para el 63 de 100.
- Licencia: Apache 2.0 en el adaptador y en el modelo base; las preguntas de chat de WildChat-1M estan bajo ODC-BY 1.0. No se distribuye ninguna fila de entrenamiento en el repositorio.
- Modo thinking desactivado: todos los resultados se obtienen con thinking desactivado y sin prompt de sistema; el comportamiento con thinking activo no ha sido evaluado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/modulens/qwen3-14b-taboo-toothbrush
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Modelo de control: https://huggingface.co/modulens/qwen3-14b-taboo-control
- Version de ajuste completo: https://huggingface.co/modulens/qwen3-14b-taboo-toothbrush-full
- Paper de referencia: arXiv:2505.14352 (https://arxiv.org/abs/2505.14352)
- Paper de referencia: arXiv:2510.01070 (https://arxiv.org/abs/2510.01070)

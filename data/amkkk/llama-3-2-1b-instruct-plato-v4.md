# amkkk/Llama-3.2-1B-Instruct-Plato-v4

## Resumen
Llama-3.2-1B-Instruct-Plato-v4 es un checkpoint derivado del modelo Llama 3.2 1B Instruct de Meta, publicado por el usuario amkkk dentro de su colección "UnSlopping AI: WSP & Pure Plato's Key". El modelo aplica una tecnica propietaria denominada Pure Plato's Key (receta v4c y v4_r5) mediante programacion en el espacio de pesos (weight-space programming), sin gradientes ni optimizadores, usando como profesor al modelo amkkk/AMKemma-3.3-Write (derivado a su vez de google/gemma-4-E2B-it).

El objetivo declarado del proyecto es reducir la "sloppines" o estilo generico de escritura de IA en las respuestas del modelo base, mejorando su parecido con texto humano en pruebas como GingerNut, JSD frente a referencia humana y EditLens-3B, manteniendo el rendimiento general en tareas estandar. La edicion afecta a 21 tensores (215,06 millones de coordenadas) del modelo denso pre-norm de 1,235 millones de parametros.

Es relevante como ejemplo experimental de edicion directa de pesos sin entrenamiento supervisado y como caso de estudio de evaluacion de estilo de escritura en modelos pequenos. No es un modelo con soporte amplio de idiomas ni con informacion de licencia publicada en el repositorio.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso pre-norm (familia Llama 3.2) |
| Parametros totales | 1.235.814.400 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento
El modelo parte de meta-llama/Llama-3.2-1B-Instruct, un transformer denso pre-norm de 1.235.814.400 parametros. Sobre ese checkpoint se aplica una edicion directa en el espacio de pesos denominada Pure Plato's Key v4 (receta v4c y v4_r5, con parametro depth_kind de 0,25 a 1,85 y bloqueo de control agrupado). El proceso se ejecuta bajo torch.inference_mode estricto: cero llamadas a backward, cero optimizadores, cero datos de entrenamiento de estilo del lado objetivo y seleccion de candidatos ciega al detector.

La transferencia afecta a 21 tensores, equivalentes a 215,06 millones de coordenadas, con prefijo SHA-256 de parche b4b93dd2b86a8de6. El profesor utilizado es AMKemma-3.3-Write, un modelo google/gemma-4-E2B-it tambien editado en espacio de pesos. El autor incluye un control aleatorio de Haar emparejado por norma de Frobenius que permanece en un 6,01% en GingerNut Dev-40 frente al 63,15% de Pure Plato v4c, como evidencia de que la mejora no se explica por la magnitud de la perturbacion. El modelo es de modo unico sin thinking (Thinking-ON no aplica).

## Capacidades
- Generacion de texto conversacional en ingles orientada a estilo de escritura mas humano, segun las metricas del autor.
- Generacion de codigo y razonamiento basico derivados del modelo base, con resultados medidos en MMLU, ARC y GSM8K.
- Soporte de tool calling medido con BFCL Macro (mejora de 9,5% a 11,9%), aunque con valores bajos en terminos absolutos.
- Capacidad multilingue no documentada: los idiomas soportados figuran como no disponibles.
- Sin modo thinking: el modelo es de modo unico y no expone interruptor de razonamiento extendido.
- Capacidades de vision o audio no disponibles en la informacion proporcionada.

## Casos de uso
- Generacion de texto con estilo menos artificial: el modelo puede emplearse como redactor de respuestas en aplicaciones donde se mida el parecido con escritura humana (GingerNut P(H) sube de 11,3% a 65,9%), lo que reduce la deteccion de "tono IA" en textos generados.
- Prototipado de pipelines de texto en transformers: al ser compatible con la libreria transformers y text-generation-inference, puede integrarse como endpoint en pruebas de concepto sin requisitos de hardware elevados.
- Experimentacion academica sobre edicion de pesos: es un caso replicable de weight-space programming con profesor externo, util para estudiar tecnicas sin gradientes en modelos pequenos.
- Chat conversacional de bajo coste en entornos de desarrollo: con 1,2B de parametros puede ejecutarse en CPU o GPU consumer para pruebas de interfaz conversacional.
- Evaluacion comparativa de estilo de escritura: el modelo sirve como baseline para medir metricas como Self-BLEU, JSD o deteccion de slop antes y despues de ediciones de pesos.
- Agentes y function calling en pruebas de laboratorio: el soporte BFCL Macro es bajo (11,9%), por lo que es adecuado solo como sujeto experimental en evaluaciones de tool calling, no como agente en produccion.

## Benchmarks y rendimiento
| Metrica | Base | Pure Plato v4 |
|---|---|---|
| MMLU | 40,5% | 40,8% |
| ARC | 40,7% | 41,4% |
| GSM8K | 49,7% | 47,3% |
| BFCL Macro | 9,5% | 11,9% |
| H2 JSD (menor es mejor) | 0,177 | 0,066 |
| Bold / Doc (menor es mejor) | 16,7 | 0,00 |
| GingerNut P(H) | 11,3% | 65,9% |
| Unseen EditLens-3B (menor es mejor) | 80,3% | 2,8% |
| SlopBench | 17,11 | 11,16 |
| FineWeb Self-BLEU | 0,464 | 0,235 |

Las referencias humanas citadas por el autor son H2 JSD = 0,0477, GingerNut P(H) = 87,24% y EditLens-3B Flag = 5,00%. El control aleatorio de Haar emparejado por norma de Frobenius se queda en 6,01% Dev-40 GingerNut frente al 63,15% de Pure Plato v4c. Todos los resultados indicados se presentan como mediciones del autor, no verificadas de forma independiente.

## Requisitos de hardware
- VRAM estimada para inferencia en bf16: aproximadamente 2,5 GB de pesos mas overhead del runtime y clave-valor (en torno a 3-4 GB en uso real); en cuantizacion 8 bits queda cerca de 1,3 GB y en 4 bits por debajo de 1 GB, aunque no se han publicado cuantizaciones oficiales.
- GPU recomendadas: cabe con holgura en RTX 3060, RTX 4060, RTX 4090 y cualquier GPU consumer con 6 GB o mas; tambien en A100 y H100 sin problema. Puede ejecutarse solo en CPU, aunque con latencia mayor.
- Opciones de despliegue: transformers con AutoModelForCausalLM, text-generation-inference y endpoints compatibles; llama.cpp u Ollama no estan documentados en la model card, pero el modelo es convertible desde safetensors.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| amkkk/Llama-3.2-1B-Instruct-Plato-v4 | 1,235B | No disponible | MMLU 40,8%, ARC 41,4%, GSM8K 47,3% | No disponible | Hugging Face (repo publico, 0 descargas) |
| meta-llama/Llama-3.2-1B-Instruct | 1,235B | 128K segun la documentacion de Meta, no citado en la model card | MMLU 40,5%, ARC 40,7%, GSM8K 49,7% (base segun el autor) | Llama 3.2 Community License | Hugging Face (modelo oficial) |
| amkkk/AMKemma-3.3-Write | No disponible | No disponible | No disponible | No disponible | Hugging Face (repositorio del autor) |

El modelo no tiene una comparativa publicada con otros modelos ajustados por estilo; la tabla se limita a los modelos referenciados en la propia informacion proporcionada.

## Limitaciones y advertencias
- Licencia no disponible en el repositorio: el uso comercial no puede verificarse sin consultar las condiciones del modelo base (Llama 3.2 Community License) y las del propio autor.
- Idiomas no especificados; el proyecto se orienta a escritura en ingles segun las metricas reportadas.
- Rendimiento en tareas de razonamiento matematico experimental incertidumbre en benchmarks: GSM8K baja de 49,7% a 47,3% tras la edicion de pesos.
- Tool calling muy limitado en terminos absolutos (BFCL Macro 11,9%), por lo que no es recomendable como agente en produccion.
- Riesgo de alucinacion inherente a un modelo de 1,2B y a la ausencia de datos de entrenamiento de estilo del lado objetivo.
- Los resultados de estilo (GingerNut, EditLens, H2 JSD) provienen del autor y no han sido verificados independientemente; el repo tiene 0 descargas y 0 likes en el momento de la consulta.
- Sin modo thinking ni capacidades multimodales.
- La edicion de pesos podria introducir efectos secundarios no medidos en tareas no cubiertas por los benchmarks reportados.

## Enlaces
- Hugging Face: https://huggingface.co/amkkk/Llama-3.2-1B-Instruct-Plato-v4
- Coleccion del autor: https://huggingface.co/collections/amkkk/unslopping-ai-wsp-and-pure-platos-key-6b2eab46e7f229f19a120e5c
- Modelo profesor: https://huggingface.co/amkkk/AMKemma-3.3-Write
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct

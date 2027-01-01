# 122333e/50Mmodel

## Resumen

50Mmodel es un modelo de generacion de texto de aproximadamente 51,5 millones de parametros (51.475.968 segun los metadatos del Hub) publicado por el usuario 122333e en Hugging Face. Se trata de un modelo de tipo decoder-only para generacion de texto, entrenado sobre menos de 2.000 millones de tokens y orientado a un publico de experimentacion con modelos pequenos, no a uso en produccion. Su relevancia es limitada: sirve como ejemplo de entrenamiento de un modelo compacto y de su distribucion en formatos GGUF y ONNX, pero sus propios resultados de evaluacion lo sitúan por debajo de alternativas contemporaneas de tamano similar.

El modelo se distribuye bajo licencia Apache 2.0, con pesos en GGUF como libreria principal y una variante ONNX mencionada en las etiquetas. El autor indica que la version en FP16 obtuvo 73,2 % en BLiMP, 66,7 % en SciQ, 42,4 % en ARC-easy, 60,8 % en PIQA y 27,5 % en HellaSwag, resultados que el propio autor califica como inferiores a los de Supra-50M-Base, entrenado con 20.000 millones de tokens.

La model card incluye etiquetas como "bad", "not-for-all-audiences" y "diddy", y muestra un ejemplo de conversacion (segun el autor, seleccionado a proposito), por lo que conviene tratarlo como un experimento academico o de aficionado mas que como un modelo listo para aplicaciones reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only para generacion de texto (detalles internos como numero de capas o cabezas: no disponibles) |
| Parametros totales | 51.475.968 (metadatos del Hub; aproximadamente 50M) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; el repositorio usa GGUF (libreria principal) y se menciona ONNX en las etiquetas |
| Idiomas soportados | Ingles (segun la model card; la ficha del Hub indica "no disponibles") |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF; ONNX mencionado en las etiquetas |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna (numero de capas, dimensiones, atencion, tokenizer). Por el tamano y el tipo de tarea se asume un transformer decoder-only de alrededor de 50 millones de parametros, pero no hay datos verificables en la model card. El modelo esta entrenado sobre menos de 2.000 millones de tokens (el autor indica "<2b tokens"), frente a los 20.000 millones de tokens de Supra-50M-Base con el que se compara.

La mezcla de datos incluye corpus de texto educativo y enciclopedico (HuggingFaceFW/fineweb-edu, wikimedia/wikipedia, HuggingFaceTB/cosmopedia, HuggingFaceTB/finemath), conjuntos de preguntas y razonamiento (natural-questions, trivia_qa, gsm8k, MetaMathQA, sciq) y multiples datasets de instrucciones y conversacion (smoltalk, ultrachat_200k, everyday-conversations-llama3.1-2k, no_robots, OpenHermes-2.5, SlimOrca, FineTome-100k, dolly-15k, alpaca-cleaned, Open-Platypus, tulu-3-sft-mixture, WizardLM_evol_instruct_V2_196k, ultrafeedback_binarized, Magpie-Pro-300K-Filtered, Capybara, OpenOrca). No se especifican fases de RLHF, DPO ni tecnicas de optimizacion como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto en ingles, orientada a tareas conversacionales segun las etiquetas del modelo.
- Capacidad basica de respuesta a preguntas y razonamiento de sentido comun, evidenciada por las puntuaciones en SciQ, PIQA, ARC-easy y BLiMP.
- Resolucion de problemas matematicos elementales, dado que la mezcla incluye gsm8k, MetaMathQA y finemath (aunque sin resultados publicados para GSM8K).
- Seguimiento de instrucciones y estilo conversacional, gracias a los conjuntos SFT incluidos (smoltalk, ultrachat_200k, tulu-3-sft-mixture, entre otros).
- No se ha documentado soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de razonamiento con etiquetas think.
- Soporte multilingue: el autor declara unicamente ingles.

## Casos de uso

- Experimentacion educativa con modelos pequenos: util para estudiar el efecto de la mezcla de datos y el tamano del modelo en tareas de lenguaje, ya que el autor documenta una comparacion directa con Supra-50M-Base entrenado con 10 veces mas tokens.
- Pruebas de pipelines de inferencia en local: el formato GGUF permite ejecutar el modelo con llama.cpp u Ollama en hardware muy modesto, lo que resulta practico para validar flujos de despliegue.
- Prototipado rapido de aplicaciones conversacionales basicas: su tamano de 51,5 millones de parametros permite iterar con latencias bajas en CPU antes de migrar a un modelo mayor.
- Evaluacion comparativa de cuantizaciones GGUF y ONNX: el repositorio incluye ambos formatos, de modo que puede usarse como banco de pruebas para medir el impacto de la cuantizacion en un modelo de ~50M.
- Generacion de texto de relleno o sintetico en entornos de prueba: por su licencia Apache 2.0 se puede usar libremente en prototipos internos donde no se requiera calidad alta.
- Docencia sobre tecnicas de ajuste fino: la lista de datasets SFT empleada (OpenHermes, SlimOrca, Tulu, etc.) sirve como receta reproducible para explicar como se construye una mezcla de datos de instruccion.

Estos casos de uso son realistas pero limitados: con 27,5 % en HellaSwag y un tamano de 50M, el modelo no es adecuado para tareas donde se exija precision en production.

## Benchmarks y rendimiento

Resultados publicados por el autor para la version FP16:

| Benchmark | 50Mmodel (FP16) | Supra-50M-Base (20B tokens) |
|---|---|---|
| BLiMP | 73,2 % | 76,3 % |
| SciQ | 66,7 % | 77,2 % |
| ARC-easy | 42,4 % | 52,0 % |
| PIQA | 60,8 % | 62,0 % |
| HellaSwag | 27,5 % | 32,0 % |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 51,5 millones de parametros, en FP16 ocuparia aproximadamente 100-150 MB de pesos; en cuantizacion de 8 bits o 4 bits, del orden de 50-80 MB, mas el overhead de la clave-valor (dependiente del contexto, no disponible). El repo completo pesa 0,6 GB por incluir multiples formatos.
- GPU recomendadas: no se requiere GPU; el modelo cabe holgadamente en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) y funciona en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna y tambien en CPU y dispositivos de borde.
- Opciones de despliegue: llama.cpp y Ollama (existe una ficha en ollama.com/122333e/50mmodel), ONNX Runtime para la variante ONNX, y vLLM o TGI serian tecnicamente posibles pero sobredimensionados para este tamano.
- Latencia y throughput: no disponibles; por el tamano, cabria esperar generacion muy rapida en CPU y GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Rendimiento destacado | Licencia |
|---|---|---|---|---|---|
| 50Mmodel (122333e) | 51,5M | No disponible | <2B tokens | BLiMP 73,2 %, SciQ 66,7 %, HellaSwag 27,5 % | Apache 2.0 |
| Supra-50M-Base (SupraLabs) | ~50M | No disponible | 20B tokens | BLiMP 76,3 %, SciQ 77,2 %, HellaSwag 32,0 % | No disponible en esta ficha |
| SmolLM-135M (HuggingFaceTB) | 135M | No disponible en esta ficha | No disponible | No disponible | Apache 2.0 (segun el proyecto) |

No se dispone en la informacion proporcionada de datos de otros modelos comparables de ~50M para establecer una comparacion cuantitativa completa.

## Limitaciones y advertencias

- Rendimiento bajo: los propios benchmarks del autor (HellaSwag 27,5 %, ARC-easy 42,4 %) estan por debajo de alternativas como Supra-50M-Base entrenada con mas datos, y muy lejos de modelos actuales de mayor tamano.
- Riesgo alto de alucinacion: con ~50M de parametros y menos de 2.000 millones de tokens de entrenamiento, la cobertura factua es muy limitada.
- Contexto e idioma: solo ingles declarado; no se conoce la longitud de contexto soportada.
- Etiquetas de contenido: la ficha incluye "not-for-all-audiences", "diddy" y "bad", por lo que puede generar contenido inapropiado; no conviene usar el modelo en aplicaciones orientadas al publico sin filtrado.
- Licencia: Apache 2.0 permite uso comercial, pero las etiquetas de contenido y la calidad del modelo lo desaconsejan para produccion.
- Documentacion escasa: no hay detalles de arquitectura, tokenizer, contexto ni proceso de entrenamiento mas alla de la lista de datasets.
- Produccion: no recomendado para tareas que requieran precision, razonamiento fiable o cumplimiento de instrucciones complejas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/122333e/50Mmodel
- Version en Ollama: https://ollama.com/122333e/50mmodel
- Modelo de referencia Supra-50M-Base: https://huggingface.co/SupraLabs/Supra-50M-Base
- Imagen de ejemplo de chat: https://cdn-uploads.huggingface.co/production/uploads/683a1bafcd9194b03aacf83d/6HOTs6539npA_gXhDRKUz.png

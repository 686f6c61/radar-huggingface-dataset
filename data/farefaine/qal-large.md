# farefaine/qal-large

## Resumen

Qal large es un modelo de lenguaje de tipo GPT entrenado desde cero para tigriña (tigrinya, código ISO `ti`), una lengua semítica etíope de bajos recursos. Lo desarrolla el autor independiente farefaine como parte de la serie *Building Qal*, que entrena cinco tamanos con el mismo corpus, tokenizer y receta para permitir comparaciones controladas. La variante large cuenta con 55,2 millones de parametros, 6 capas, 12 cabezas de atencion y una dimension de embedding de 768.

El modelo aborda el problema de la escasez de modelos generativos nativos para tigriña: la mayor parte de los LLM disponibles cubren lenguas de altos recursos y apenas tienen cobertura de esta lengua. Qal large se presenta como una base de investigacion y punto de partida para fine-tuning, no como un asistente listo para produccion.

La ventana de contexto es muy reducida (128 tokens) y el entrenamiento se limita a unos 79 millones de tokens de texto mayoritariamente periodistico. Aun asi, es relevante para la comunidad de lenguas de bajos recursos porque publica pesos, tokenizer BPE propio de 8.192 tokens y una receta reproducible en una sola GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo GPT (6 capas, 12 cabezas, dim 768) |
| Parametros totales | 55.294.464 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 128 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se publican variantes GGUF ni cuantizadas) |
| Idiomas soportados | tigriña (`ti`) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors (libreria PyTorch) |

## Arquitectura y entrenamiento

Qal large es un transformer decoder-only denso con embeddings posicionales absolutos aprendidos, vocabulario BPE de 8.192 tokens y atencion causal estandar. No incorpora mecanismos de atencion lineal, decodificacion especulativa ni mezcla de expertos. El modelo se entreno durante 30 epocas (96.420 pasos) con batches de 192 secuencias de 128 tokens, AdamW (betas 0.9 y 0.99), weight decay 0.1, dropout 0.1, precision mixta BF16 y un unico GPU. Se empleo un schedule warmup-stable-decay con learning rate pico de 0.0017, mantenido durante el 80% del entrenamiento antes de decaer.

El corpus de entrenamiento es una version limpiada del dataset `farefaine/tigrinya-pretraining`, de aproximadamente 79 millones de tokens por epoca, compuesto mayoritariamente por texto periodistico. Las fuentes declaradas son TLMD (Gaim, Yang y Park, 2021), el Tigrinya NLP Corpus de la SeReT Foundation y TiQuAD (Gaim, Yang, Park y Park, 2023). No se documenta fase de RLHF, DPO ni ajuste por instrucciones.

## Capacidades

- Generacion de texto autoregresiva en tigriña a partir de un prompt corto.
- Modelado de lenguaje y calculo de perplejidad sobre texto en tigriña.
- Tokenizacion BPE especifica para tigriña (8.192 tokens), reutilizable en otros proyectos.
- Base para fine-tuning supervisado en tareas downstream de la lengua.
- No dispone de tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agentico.
- No tiene modo de razonamiento (thinking mode), vision ni audio.
- Capacidad multilingue practicamente nula: solo tigriña.

## Casos de uso

- Investigacion en lenguas de bajos recursos: sirve como linea base reproducible para comparar tecnicas de tokenizacion o recetas de entrenamiento en tigriña, ya que existen cinco tamanos con la misma configuracion.
- Fine-tuning para clasificacion de texto: partiendo de los pesos preentrenados se puede ajustar una cabeza de clasificacion para deteccion de temas o sentimiento en noticias en tigriña con pocos datos etiquetados.
- Generacion de texto experimental: completar frases o parrafos cortos en tigriña para estudiar fluidez y coherencia en un modelo nativo pequeno.
- Evaluacion de perplejidad: utilizar el modelo como referencia para medir la calidad de corpus en tigriña (loss 3,016 y perplejidad 20,4 en validacion).
- Construccion de datasets sinteticos controlados: generar continuaciones breves para aumentar corpus de investigacion, siempre con revision humana dado el riesgo de alucinacion.
- Docencia y divulgacion: ejemplo didactico de entrenamiento de un GPT desde cero en una sola GPU, con codigo publico en GitHub y pesos abiertos.
- Prototipado de tokenizers: reutilizar el tokenizer BPE de 8.192 tokens en pipelines de NLP para tigriña independientemente del modelo.

## Benchmarks y rendimiento

| Split | Loss | Perplejidad |
|---|---|---|
| Validacion | 3,016 | 20,4 |
| Test | 3,029 | 20,7 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,22 GB de pesos (55,3 M de parametros), mas overhead de activaciones minimo por el contexto de 128 tokens.
- En BF16 o FP16 los pesos ocupan unos 0,11 GB; el modelo cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre; funciona en RTX 3060, RTX 4090, A100, H100 e incluso en CPU para inferencia puntual.
- Despliegue: al no haber variantes GGUF ni soporte nativo en vLLM, TGI u Ollama, la via documentada es PyTorch con la clase `GPT` del repositorio `farefaine/qal` y la libreria `tokenizers`. Es viable exportarlo a otros formatos, pero no se proporciona soporte oficial.
- Latencia y throughput: no disponibles en la informacion proporcionada; por tamano y contexto cabe esperar generacion casi instantanea en GPU moderna, aunque no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qal large | 55,3 M | 128 | Tigriña | CC BY-SA 4.0 | Hugging Face (165 descargas) |
| Qal (otros tamanos de la serie) | no disponible | 128 (misma receta) | Tigriña | CC BY-SA 4.0 | Hugging Face |
| Modelos multilingues genericos (p. ej. mT5-small, AfroLM) | 300 M - 1 B aprox. | 512 o mas | Multilingue, cobertura parcial de tigriña | variable | Hugging Face |

No se dispone de datos de benchmarks comparativos publicados entre Qal large y estos modelos en la informacion disponible; la comparacion se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- Modelo pequeno (55,3 M de parametros) entrenado con unos 79 M de tokens: la calidad factica es baja y produce alucinaciones con frecuencia.
- No ha sido ajustado por instrucciones; no responde a comandos ni sigue formatos conversacionales.
- Contexto de solo 128 tokens, insuficiente para documentos largos o dialogos multi-turno.
- Entrenado solo en tigriña; no comprende ni genera otros idiomas de forma fiable.
- Hereda los sesgos de las fuentes periodisticas utilizadas (TLMD, Tigrinya NLP Corpus, TiQuAD).
- Licencia CC BY-SA 4.0: permite uso comercial pero obliga a atribucion y a compartir las obras derivadas bajo la misma licencia, lo que puede ser incompatible con productos propietarios.
- No recomendado para produccion sin fine-tuning y validacion humana previa.
- El repositorio ocupa 0,2 GB y no incluye variantes cuantizadas ni plantillas de chat.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/farefaine/qal-large
- Dataset de preentrenamiento: https://huggingface.co/datasets/farefaine/tigrinya-pretraining
- Codigo del proyecto: https://github.com/farefaine/qal
- Serie *Building Qal*: https://farefaine.substack.com
- TLMD (Gaim, Yang y Park, 2021): https://zenodo.org/records/5139094
- Tigrinya NLP Corpus (SeReT Foundation): https://github.com/TigrinyaNLP/corpus
- TiQuAD (Gaim, Yang, Park y Park, 2023): https://github.com/fgaim/TiQuAD

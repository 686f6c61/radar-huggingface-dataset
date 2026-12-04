# DrExe/Supra2-Lettering-Edit

## Resumen

Supra2-Lettering-Edit es una edicion de pesos (weight editing) sobre el modelo de difusion de imagenes Supra2-IMG de SupraLabs, desarrollada por el usuario DrExe. No se trata de un modelo entrenado desde cero ni de un fine-tuning convencional: es una correccion de rango uno aplicada a las matrices key/value de las 14 capas de atencion cruzada del transformer de difusion (DiT) subyacente. El objetivo es concreto y acotado: reducir la tendencia del modelo base a sustituir la escena solicitada por texto inventado prominente, un problema habitual al generar ilustraciones de titulares de noticias.

El modelo base, Supra2-IMG, es un transformer de difusion de aproximadamente 104 millones de parametros en su componente DiT, con un pipeline text-to-image que emplea FLAN-T5 Base como codificador de texto y TAESD como decodificador latente. La edicion afecta a 4.045.398 de esos 104.094.736 parametros DiT en precision bf16, una fraccion pequena que se concentra en las proyecciones de valor de la atencion cruzada.

La relevancia de esta ficha es doble. Por un lado, documenta una tecnica de edicion de pesos quirurgica y reproducible (se publican los factores en safetensors y el codigo exacto de ajuste y fusion) que puede interesar a quienes investigan control fino sobre modelos generativos. Por otro lado, advierte de que el resultado es experimental y limitado: la evaluacion es de un unico revisor sobre 40 imagenes, y el propio autor senala que persisten anatomia malformada y texto falso en ciertos escenarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (DiT) con atencion cruzada texto-imagen; codificador FLAN-T5 Base y decodificador TAESD |
| Parametros totales | 104.094.736 en el DiT (no incluye codificador de texto ni decodificador) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; el checkpoint se distribuye en PyTorch (bf16/fp32) y factores en safetensors |
| Idiomas soportados | no disponible (el pipeline text-to-image usa FLAN-T5 Base, orientado a ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (`supra2-null-edit.pt`) y safetensors (`factors.safetensors`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer de difusion (DiT) que opera en espacio latente, con 14 capas de atencion cruzada que conectan la representacion textual (procedente de FLAN-T5 Base) con los tokens de imagen. El muestreo emplea 25 pasos de Euler con guidance 3 y decodificacion TAESD a 256 x 256 pixeles. No hay entrenamiento en el sentido habitual: no se reportan tokens de entrenamiento, composicion de dataset ni fases de RLHF o DPO.

La innovacion tecnica es la edicion de pesos: se anade una correccion de rango uno a la mitad de valor de cada una de las 14 matrices key/value de atencion cruzada. La direccion de entrada compartida (`key`, un vector de 576 elementos) favorece el token de referencia incondicional, mientras que la direccion de salida de cada bloque (`delta_0` a `delta_13`) se deriva de la respuesta media de atencion a descripciones de material impreso. El efecto practico es que, con guidance 3, el sampler resta dos veces la prediccion de referencia, lo que empuja la escena lejos del lettering. Ambas ramas del muestreo usan los pesos editados. El checkpoint fusionado (`supra2-null-edit.pt`) incorpora ya la correccion a fuerza 1; los factores solo deben aplicarse sobre el Supra2 original. La implementacion exacta de ajuste y fusion esta publicada en el repositorio del autor.

## Capacidades

- Generacion de imagenes text-to-image a 256 x 256 pixeles a partir de prompts descriptivos.
- Reduccion de texto inventado prominente en escenas generadas, especialmente en ilustraciones de titulares de noticias.
- Reproducibilidad determinista mediante semilla, pasos de Euler y guidance fijos (25 pasos, guidance 3 por defecto).
- Inspeccion y reproduccion de la edicion mediante factores safetensors y script de fusion publicado.
- Ejecucion en CUDA con bfloat16 nativo o en CPU con float32.
- No soporta tool calling, agentes, vision de entrada, audio ni modo de razonamiento extendido.
- Capacidades multilingues: no documentadas; el codificador FLAN-T5 Base esta orientado principalmente al ingles.

## Casos de uso

- Ilustracion automatica de titulares de noticias: el modelo reduce la aparicion de texto inventado en la imagen, lo que lo hace adecuado para generar ilustraciones de portada donde el lettering falso resulta especialmente problematico.
- Generacion de arte editorial para medios digitales: con prompts descriptivos y semillas fijas, permite producir imagenes reproducibles para articulos, con menos riesgo de texto ilegible o inventado.
- Investigacion en edicion de pesos: los factores publicados y el codigo de fusion permiten estudiar como una correccion de rango uno en la atencion cruzada altera el comportamiento generativo sin reentrenar.
- Reproduccion de experimentos: el script `supra.release_generate` y los digests SHA256 permiten replicar exactamente las imagenes de evaluacion en CUDA bf16 o CPU float32.
- Prototipado de pipelines text-to-image ligeros: con 104 millones de parametros en el DiT y decodificacion TAESD, el coste computacional es bajo comparado con modelos de difusion de mayor tamano.
- Docencia y divulgacion sobre control fino de modelos generativos: sirve como ejemplo concreto y verificable de como una intervencion minima en los pesos modifica un comportamiento observable (presencia de lettering).

## Benchmarks y rendimiento

| Metrica | Base | Editado |
|---|---|---|
| Lettering prominente en titulares archivados (24 imagenes) | 8/24 | 4/24 |
| Lettering prominente en titulares nuevos (16 imagenes) | 5/16 | 3/16 |
| Total (40 imagenes, 20 titulares x 2 semillas) | 13/40 | 7/40 |

Evaluacion realizada por un unico revisor sobre pares barajados y con etiquetas ocultas, con prompts y semillas fijos, 25 pasos de Euler, guidance 3, CUDA bf16 y decodificacion TAESD. Las imagenes de reparacion de puentes mejoraron ambas; las de ajustes de bateria conservaron texto falso prominente. La metrica solo mide lettering visible. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que no aplican a un modelo text-to-image de este tipo.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repo ocupa 0,4 GB y el DiT tiene unos 104 millones de parametros, por lo que la inferencia en bf16 deberia caber holgadamente en GPUs de consumo, aunque el autor no publica cifras.
- El primer arranque descarga aproximadamente 1 GB adicional de pesos FLAN-T5, tokenizer y TAESD desde sus repositorios originales.
- GPU recomendadas: no especificadas; se requiere CUDA con soporte nativo de bfloat16 para replicar la evaluacion. CPU funciona en float32 con mayor latencia.
- Cabe en GPU de consumo: probable por el tamano del DiT, pero no confirmado por el autor.
- Opciones de despliegue: script propio `supra.release_generate` con Python 3.12, PyTorch 2.12.1 y `huggingface-hub` 1.24.0; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a difusion).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros DiT | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Supra2-Lettering-Edit | 104 M (4 M modificados) | no disponible | Edicion de pesos para reducir lettering | Apache-2.0 | Hugging Face |
| Supra2-IMG (base) | 104 M | no disponible | Text-to-image general | Apache-2.0 | Hugging Face |
| Otros modelos text-to-image de difusion | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparables con alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Evaluacion muy limitada: un unico revisor, 40 imagenes y una metrica que solo mide lettering visible; no hay validacion independiente.
- Persisten fallos: anatomia malformada, representaciones inexactas y texto falso en escenarios como ajustes de bateria.
- La correccion se disena para el Supra2 original en una revision concreta (b6186a6); los factores no deben usarse con otras versiones.
- El checkpoint fusionado incluye redondeo bf16 en las porciones editadas, por lo que la diferencia respecto al base en fp32 no es puramente la correccion de rango uno.
- Resolucion fija de 256 x 256, insuficiente para muchos usos editoriales reales.
- Idiomas no documentados; el codificador FLAN-T5 Base esta orientado al ingles, lo que limita prompts en castellano.
- Licencia Apache-2.0 heredada del modelo base; conviene verificar la model card upstream para uso comercial, aunque el autor declara compatibilidad.
- Sin soporte de tool calling, agentes ni entradas multimodales; no es un modelo de proposito general.
- Riesgo de alucinacion visual (elementos inventados) mas alla del lettering, no cuantificado en la evaluacion.

## Enlaces

- Hugging Face: https://huggingface.co/DrExe/Supra2-Lettering-Edit
- Modelo base Supra2-IMG: https://huggingface.co/SupraLabs/Supra2-IMG/tree/b6186a6e8fa9a846c44b804f42639ce4228e3b94
- Codigo de ajuste y fusion: https://github.com/DrejcPesjak/news-art-pi/blob/b5ae38aea0b8c4242c6d14311c62df5c091516ea/research/edge_quality/supra_null_edit.py
- Explicacion escrita (PDF): https://github.com/DrejcPesjak/news-art-pi/blob/b5ae38aea0b8c4242c6d14311c62df5c091516ea/research/reports/supra2/report.pdf
- Atlas narrado (HTML): https://github.com/DrejcPesjak/news-art-pi/raw/b5ae38aea0b8c4242c6d14311c62df5c091516ea/research/reports/supra2/atlas.html
- Diferencias de pesos medidas: https://github.com/DrejcPesjak/news-art-pi/blob/b5ae38aea0b8c4242c6d14311c62df5c091516ea/research/reports/supra2-actual-weight-diff.png
- FLAN-T5 Base: https://huggingface.co/google/flan-t5-base/tree/7bcac572ce56db69c1ea7c8af255c5d7c9672fc2
- TAESD: https://huggingface.co/madebyollin/taesd/tree/614f76814bbe30edbe2e627ace1c2234c81a2c0e

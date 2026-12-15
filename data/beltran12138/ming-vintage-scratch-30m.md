# Beltran12138/ming-vintage-scratch-30m

## Resumen

ming-vintage-scratch-30m es un modelo de lenguaje de 29,74 millones de parametros entrenado desde cero (from-scratch) sobre un corpus de chino clasico (wenyan) anterior a 1424 d. C., con corte editorial de la dinastia Ming. Lo desarrolla el autor Beltran12138 y forma parte de un experimento controlado que compara un modelo entrenado desde cero frente a un adaptador LoRA aplicado sobre un LLM moderno (Qwen2.5-3B-Instruct), para evaluar si el "registro historico" se puede transferir mediante fine-tuning o si requiere bloquear el modelo del mundo en el espacio completo de parametros.

Arquitectura GPT tipo nanoGPT (10 capas, 8 cabezas, dimension de embedding 384), tokenizacion a nivel de caracter con un vocabulario de 31.344 caracteres y una longitud de contexto de 256 caracteres. Fue entrenado en un Mac Mini M4 (16 GB de memoria unificada) durante unas 6,5 horas, procesando 164 millones de tokens (aproximadamente 0,34 epocas de un corpus de 477 millones de tokens). El checkpoint liberado corresponde al paso 40.000.

Es relevante ahora porque propone una tesis metodologica concreta ("el estilo vive en los pesos del adaptador; el modelo del mundo vive en el espacio completo de parametros") y porque el autor publico una auditoria de 2026-08-24 que corrige afirmaciones previas sobre fuga de idioma y pureza del corpus, documentando contaminacion editorial del siglo XVIII y un 0,6 % de fuga linguistica medida. Ademas, el checkpoint original se perdio (era un puntero git-lfs de 134 bytes) y se reentreno en 2026-11-18 con la misma arquitectura y configuracion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT (nanoGPT), 10 capas, 8 cabezas, dimension de embedding 384 |
| Parametros totales | 29,74 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 caracteres |
| Tipos de cuantizacion | no disponible (pesos en el formato original de PyTorch; ejecutable en CPU/MPS sin CUDA) |
| Idiomas soportados | zh (chino), lzh (chino clasico / wenyan) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | `ckpt.pt` (PyTorch) + `meta.pkl` (vocabulario) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only estilo GPT implementado con nanoGPT. La tokenizacion es a nivel de caracter (no BPE), decision justificada por el autor porque cada caracter de chino clasico tiene peso semantico independiente y la tokenizacion subword fragmentaria los caracteres y destruiria la senal de registro. El vocabulario tiene 31.344 caracteres unicos. El entrenamiento se realizo con AdamW (beta1=0,9, beta2=0,99, weight decay=0,1), learning rate de 6e-4 con decaimiento coseno hasta 6e-5 durante 40.000 pasos, batch size de 16 (4.096 tokens por paso). El loss final del checkpoint v0-repro es 4,46 en entrenamiento y 4,53 en validacion; el autor advierte que el split de validacion original es desconocido y no son comparables con los valores del checkpoint original (4,53 / 4,32).

El corpus procede de kanripo (canon budista, clasicos confucianos y textos historicos) con corte de 1424 d. C.: 162.849 documentos y 478 millones de caracteres, divididos en 477 M de tokens de entrenamiento y 0,95 M de validacion en arrays numpy uint16. La auditoria de 2026-08-24 documenta que el 18,58 % de los documentos contienen una capa editorial del siglo XVIII que el modelo reproduce hasta en un 10 %, y que el vocabulario no es puramente Han: incluye 47 letras latinas, 3 silabas Hangul, 55 katakana, 10 hiragana, griego, cirilico y una secuencia de birmano, procedentes de comentarios japoneses, signaturas rusas de Dunhuang y transliteracion sánscrita IAST. La fuga de idioma medida es del 0,6 % en 160 generaciones, frente al 35-69 % del modelo base con LoRA. El autor recomienda el checkpoint de 40.000 pasos frente al de 80.000 porque los 40.000 pasos adicionales con LR constante provocaron sobreajuste hacia la clase mayoritaria (textos budistas, aproximadamente el 70 % del corpus).

## Capacidades

- Generacion de texto en chino clasico (wenyan) por continuacion libre; no es un modelo instruido ni tiene modo chat.
- Continuacion de registros especificos: sutras budistas, clasicos confucianos y textos historicos, con calidad desigual segun el registro.
- Modelado a nivel de caracter, adecuado para tareas de filologia y analisis de registro.
- Capacidades multilingues limitadas: el vocabulario contiene caracteres de otros sistemas de escritura, pero el modelo no esta entrenado para generar en esos idiomas.
- Sin soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision ni audio.
- Sin modo de razonamiento ni etiquetas think.

## Casos de uso

- Investigacion en NLP historico: el modelo sirve como linea base reproducible para estudiar como un transformer pequeno aprende el registro del chino clasico a nivel de caracter y para comparar con adaptadores LoRA sobre LLMs modernos.
- Generacion de continuaciones filologicas: a partir de una semilla como "如是我聞" se obtienen aperturas de sutra plausibles, util para experimentos de estilo en corpus historicos.
- Deteccion de contaminacion de corpus: el modelo reproduce plantillas editoriales del siglo XVIII hasta en un 10 %, lo que permite usar sus salidas como sonda para auditar la pureza de corpus historicos.
- Experimentos de destilacion de registro: sirve como referencia de registro puro frente a modelos modernos ajustados con LoRA, para medir fuga de idioma (0,6 % frente a 35-69 %).
- Docencia y demostracion: al ejecutarse en CPU o MPS sin CUDA y pesar menos de 1 GB en el repositorio, es adecuado para ensenar el ciclo completo de entrenamiento de un LLM desde cero.
- Pruebas de infraestructura de inferencia: util para validar pipelines de generacion con tokenizacion a nivel de caracter y ventanas de contexto cortas (256 caracteres) en entornos sin GPU.
- Estudio de sesgos de corpus: el sobreajuste hacia textos budistas permite analizar como la distribucion del corpus condiciona la generacion en registros minoritarios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La evaluacion publicada es una sonda de continuacion con 6 semillas (temperatura 0,8, top_k 200, max_tokens 200) que compara el modelo de 30 M con el control LoRA de 3 B:

| Semilla | Registro objetivo | Scratch (30M) | LoRA (3B) |
|---|---|---|---|
| 如是我聞 | Sutra budista | Apertura de sutra correcta ("一時佛住舍衛國祇樹給孤獨園") | Registro de sutra, pero bucle de enumeracion |
| 子曰 | Analectas confucianas | Dialogo budista; semilla mas debil por desequilibrio del corpus | Parcial (dato truncado en la informacion disponible) |

Ademas, la sonda de capa Qing con 24 semillas x 20 muestras arrojo un recuerdo de plantilla del 11,9 % (IC 95 %: 7,7-17,8 %) en el checkpoint reentrenado, frente al 10,0 % (6,3-15,6 %) del original; aperturas de libro del 0,8 % en ambos; aperturas en periodo 0/200 en ambos.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB; el modelo tiene 29,74 M de parametros y el repositorio completo ocupa 0,7 GB.
- GPU recomendadas: no requiere GPU; funciona en CPU o MPS (Apple Silicon). No necesita CUDA.
- Cabe en cualquier GPU de consumo y en cualquier portatil actual; el autor lo entreno en un Mac Mini M4 con 16 GB de memoria unificada.
- Opciones de despliegue: el script `sample.py` del propio repositorio con PyTorch y numpy. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. El entrenamiento completo de 40.000 pasos tardo aproximadamente 6,5 horas en un Mac Mini M4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ming-vintage-scratch-30m | 29,74 M | 256 caracteres | Chino clasico desde cero, nivel de caracter | CC-BY-SA-4.0 | Hugging Face (Beltran12138) |
| ming-vintage-qwen3b-lora | 3 B (base Qwen2.5-3B-Instruct + LoRA) | no disponible | Chino clasico via LoRA sobre LLM moderno | no disponible | Mencionado como brazo de control del mismo experimento |
| Qwen2.5-3B-Instruct (base) | 3 B | no disponible | LLM moderno multilingue | no disponible | Publico |

La comparacion relevante del experimento es entre el modelo desde cero y el LoRA: el primero muestra 0,6 % de fuga de idioma en 160 generaciones frente al 35-69 % del segundo, pero el segundo conserva la capacidad instructiva del modelo base. No se dispone de comparativas con otros modelos de chino clasico entrenados desde cero.

## Limitaciones y advertencias

- No es un modelo instruido: solo genera continuaciones; no responde preguntas ni sigue instrucciones.
- Ventana de contexto muy corta (256 caracteres), lo que limita tareas que requieran coherencia a largo plazo.
- El corpus esta desequilibrado: los textos budistas representan aproximadamente el 70 %, lo que degrada la generacion en registros confuciano e historico (la semilla "子曰" produce dialogo budista).
- Contaminacion documentada: el 18,58 % de los documentos incluye una capa editorial del siglo XVIII y el modelo la reproduce hasta en un 10 %; no es un modelo "puro" pre-1424.
- Fuga de idioma no nula: 0,6 % medida, y el vocabulario contiene caracteres no Han (latinos, Hangul, katakana, hiragana, griego, cirilico, birmano).
- El checkpoint original se perdio (era un puntero git-lfs de 134 bytes); el checkpoint actual es un reentrenamiento con inicializacion aleatoria y PyTorch 2.13 distintos, por lo que no es identico bit a bit al original.
- La licencia CC-BY-SA-4.0 exige atribucion y compartir igual; conviene revisar las implicaciones para uso comercial derivado.
- Riesgo de alucinacion filologica: las continuaciones pueden parecer citas clasicas plausibles sin serlo.
- El autor recomienda no usar el checkpoint de 80.000 pasos por sobreajuste hacia la clase mayoritaria.

## Enlaces

- Hugging Face: https://huggingface.co/Beltran12138/ming-vintage-scratch-30m
- Repositorio del proyecto: https://github.com/Beltran12138/ming-vintage-llm
- Documento de hallazgos (FINDINGS.md): https://github.com/Beltran12138/ming-vintage-llm/blob/master/FINDINGS.md
- Seccion de replicacion en checkpoint reentrenado: https://github.com/Beltran12138/ming-vintage-llm/blob/master/FINDINGS.md#24-replication-on-a-retrained-checkpoint-2026-11-18
- Dataset citado: kanripo (referenciado en la model card; sin URL directa en la informacion disponible)

# AdamRoch/ann-ctr-grid-gemma4-e4b-lora

## Resumen

Ann YouTube CTR Outlier-Grid VLM es un adaptador LoRA multimodal experimental construido sobre `unsloth/gemma-4-E4B-it-unsloth-bnb-4bit` (arquitectura Gemma 4, variante E4B, en formato cuantizado de 4 bits). Lo desarrolla el usuario AdamRoch y su proposito es concreto: dada una rejilla 2x3 con seis miniaturas de YouTube de un mismo canal y epoca, junto con sus titulos exactos, el modelo debe ordenar las seis ranuras (A-F) segun el rendimiento relativo de visualizaciones esperado, identificando las dos que son outliers de exito frente a cuatro de rendimiento tipico.

El adaptador se entreno mediante SFT (supervised fine-tuning) con Unsloth y TRL sobre un dataset de 177 canales repartidos en seis nichos de video largo, con particion de canales sin fuga entre entrenamiento, validacion y test. El resultado es un checkpoint de fase 1 (previo a una fase 2 de GRPO/RLVR) que cumple al 100% el esquema JSON estricto y supera ligeramente al azar en canales no vistos, pero que todavia queda por detras de una linea base textual de TF-IDF Ridge en precision por pares y recall Top-2.

Su relevancia es metodologica mas que de producto: ilustra un caso de uso muy especifico (ranking de packaging de video) con evaluacion rigurosa, particion anti-fuga por canal y analisis explicito de sesgo de posicion (slot A), corregido mediante ensamblado de permutaciones latinas 6x. Es un ejemplo de adaptador pequeno (158 MB, 744 tensores, r=16) que demuestra que el ajuste fino multimodal barato es viable en una sola GPU L4 de 24 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM basado en Gemma 4 (`Gemma4ForConditionalGeneration`), adaptador LoRA multimodal sobre torre de vision, proyector de vision y proyecciones de atencion/MLP del modelo de lenguaje |
| Parametros totales | No disponible (adaptador LoRA de 158 MB, 744 tensores; el modelo base E4B no detalla conteo en la informacion proporcionada) |
| Parametros activos | No disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | 2048 tokens (longitud maxima de secuencia de entrenamiento) |
| Tipos de cuantizacion | Modelo base cuantizado en 4 bits (`bnb-4bit`); adaptador LoRA en `fp32` |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Gemma |
| Formato de pesos | PEFT / safetensors (adaptador LoRA), libreria `peft` 0.22.0 |
| Configuracion LoRA | `r=16`, `lora_alpha=16`, `lora_dropout=0` |
| Modo thinking | Deshabilitado (`enable_thinking=False`) |
| Hardware de entrenamiento | Una NVIDIA L4 (24 GB VRAM) |
| Frameworks | Unsloth 2026.12.4, TRL 1.15.0, Transformers 5.17.0, PyTorch 2.14.1+cu130 |
| Tamano del repositorio | 0.2 GB |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Gemma4ForConditionalGeneration`, un modelo vision-lenguaje que procesa una imagen compuesta (la rejilla 2x3) y texto (titulos y prompt) para emitir una respuesta JSON. El LoRA cubre la torre de vision, el proyector de vision y las proyecciones de atencion y MLP del modelo de lenguaje, con rango 16 y alpha 16. La inferencia se realiza con `enable_thinking=False`, es decir, sin modo de razonamiento extendido.

El entrenamiento se hizo con SFT sobre un dataset sin fuga de canales: 3.363 rejillas de entrenamiento (136 canales), 199 de validacion (21 canales) y 194 de test (20 canales), con cero canales compartidos entre particiones y como maximo un uso por video en validacion y test. Se aplico aumento por permutacion de ranuras 2x (6.726 ejemplos totales), una epoca (421 pasos), tamano de lote efectivo 16 (2 x 8), tasa de aprendizaje coseno con pico 2e-4 y 5% de warmup, `adamw_8bit`, mascara de perdida solo en la completacion y `--image-resize max`. Las perdidas finales fueron `train_loss: 0.2613` y `eval_loss: 0.2269`.

## Capacidades

- Generacion de texto multimodal: interpreta una rejilla de seis miniaturas y devuelve un ranking en JSON estricto con las claves `top_1`, `top_2` y `ranking`.
- Cumplimiento de esquema JSON: 100% de conformidad estricta en el conjunto de test.
- Razonamiento comparativo dentro de una rejilla: identifica dos outliers de exito frente a cuatro videos de rendimiento tipico del mismo canal y epoca.
- Procesamiento de imagen y texto combinados (pipeline `image-text-to-text`).
- Conversacional, con soporte de prompt de sistema y de usuario segun el formato documentado.
- Multilingue: no disponible; el modelo declara solo ingles.
- Tool calling / function calling: no disponible.
- Soporte de agentes o razonamiento multi-paso: no disponible.
- Modo thinking: deshabilitado explicitamente en el entrenamiento y la inferencia.
- Capacidades de audio: no disponible.

## Casos de uso

- Priorizacion de packaging en un canal de YouTube: el modelo ordena seis miniaturas y titulos candidatos de un mismo canal y epoca para decidir que combinacion publicar primero, usando la rejilla 2x3 como formato de comparacion relativa en lugar de prediccion absoluta.
- Auditoria de rendimiento historico: dado un conjunto de seis videos ya publicados con las visualizaciones ocultas, el modelo reconstruye el orden esperado y permite detectar que piezas fueron outliers frente a la linea base del canal.
- Generacion de variantes de miniatura y titulo: se pueden construir rejillas con variantes propuestas y videos de referencia del canal para que el modelo indique cuales se acercan mas al patron de outlier.
- Analisis por nicho: el desglose por nicho (documental, tecnologia, true crime, ciencia, terror, video ensayo) permite usar el modelo como filtro especifico en canales de esos verticales, con mejor rendimiento observado en `documentary_history` y `tech_ai_engineering`.
- Investigacion sobre sesgo de posicion en VLMs: el adaptador y su evaluacion con ensamblado de permutaciones latinas 6x sirven como caso reproducible para estudiar y mitigar el sesgo de ranura en tareas de ranking visual.
- Prototipado de sistemas de recomendacion de contenido: el ranking JSON estricto se integra directamente en un pipeline que reordena candidatos antes de un ranking final basado en senales de produccion.
- Docencia y experimentacion con LoRA multimodal: el adaptador de 158 MB y el codigo de inferencia con Unsloth permiten reproducir el flujo completo en una GPU consumer o en una L4 de 24 GB.

## Benchmarks y rendimiento

Evaluacion sobre la particion de test retenida (194 rejillas de 20 canales completamente no vistos; 61 rejillas con margen claro de top-1):

| Modelo / modo de evaluacion | Conformidad de formato | Top-1 acc (todas) | Top-1 en Top-2 | Recall@2 Top-2 | Precision por pares | NDCG@6 | Sesgo maximo de ranura |
|---|---:|---:|---:|---:|---:|---:|---:|
| Azar | 1.0000 | 0.1667 | 0.3333 | 0.3333 | 0.5000 | no disponible | 0.0000 |
| Linea base TF-IDF Ridge solo titulo (`alpha=10`) | 1.0000 | 0.1959 | 0.4175 | 0.3995 | 0.5702 | 0.7649 | 0.0446 |
| `ctr-gemma4-e4b-sft_v2` (1x, pase unico) | 1.0000 | 0.2113 | 0.4278 | 0.3686 | 0.5393 | 0.7585 | 0.7921 |
| `ctr-gemma4-e4b-sft_v2` (ensamblado latino 6x) | 1.0000 | 0.2113 | 0.3763 | 0.3711 | 0.5412 | 0.7552 | 0.0688 |

Desglose por nicho (ensamblado latino 6x, 194 rejillas de test):

| Nicho | Rejillas | Top-1 acc | Recall Top-2 | Precision por pares | NDCG@6 |
|---|---:|---:|---:|---:|---:|
| `documentary_history` | 35 | 0.3429 | 0.4000 | 0.5679 | 0.7801 |
| `tech_ai_engineering` | 38 | 0.2105 | 0.3816 | 0.5724 | 0.7510 |
| `true_crime_cases` | 23 | 0.0870 | 0.3913 | 0.5543 | 0.7230 |
| `science_space` | 24 | 0.1667 | 0.3958 | 0.5417 | 0.7444 |
| `horror_mystery` | 49 | 0.2245 | 0.3571 | 0.5179 | 0.7609 |
| `video_essays` | 25 | 0.1600 | 0.3000 | 0.4900 | 0.7555 |

## Requisitos de hardware

- VRAM estimada para inferencia: el entrenamiento se realizo en una NVIDIA L4 de 24 GB con el modelo base en 4 bits; la carga de inferencia documentada usa `load_in_4bit=True` con Unsloth, por lo que el espacio necesario es compatible con GPUs de 16-24 GB.
- GPU recomendadas: NVIDIA L4 (24 GB) es la referencia usada en el entrenamiento. Cualquier GPU con al menos 16 GB y soporte de 4 bits deberia poder ejecutar la inferencia, aunque no se documentan pruebas en otras tarjetas.
- GPU consumer: no se documenta explicitamente, pero el modelo base en 4 bits y un adaptador de 158 MB apuntan a que cabe en tarjetas consumer de gama alta con 16 GB o mas; no hay mediciones publicadas.
- Opciones de despliegue: Unsloth `FastVisionModel` (documentado en la model card). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput: no disponibles. El coste de inferencia se multiplica por 6 cuando se usa el ensamblado latino recomendado (seis permutaciones de ranuras por rejilla).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ann YouTube CTR Outlier-Grid VLM (este adaptador) | Adaptador LoRA de 158 MB sobre Gemma 4 E4B (4 bits) | 2048 | Ranking visual de rejillas 2x3 con JSON estricto | Gemma | Hugging Face, experimental, 0 descargas |
| Linea base TF-IDF Ridge solo titulo | No aplica (modelo estadistico) | No aplica | Clasificacion textual de titulos | No disponible | Referencia interna del autor |
| Modelo base `unsloth/gemma-4-E4B-it-unsloth-bnb-4bit` | No disponible | No disponible | VLM generalista de proposito multiple | Gemma | Hugging Face |
| Otros adaptadores LoRA de ranking visual | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Estado experimental: es un checkpoint de fase 1 (SFT) previo a GRPO/RLVR, no un modelo de produccion.
- Rendimiento inferior a una linea base textual: en precision por pares (0.5393 frente a 0.5702) y recall Top-2 (0.3686 frente a 0.3995 en pase unico), el adaptador queda por detras de un TF-IDF Ridge entrenado solo con titulos.
- Sesgo de ranura fuerte: en inferencia de pase unico el sesgo maximo de ranura es 0.7921, lo que indica una preferencia marcada por la ranura A. Solo se corrige con el ensamblado de permutaciones latinas 6x (sesgo 0.0688), que multiplica por seis el coste de inferencia.
- Rendimiento desigual por nicho: Top-1 acc de 0.0870 en `true_crime_cases` frente a 0.3429 en `documentary_history`; el nicho de video ensayo cae por debajo del azar en precision por pares (0.4900).
- Contexto limitado a 2048 tokens, suficiente para el prompt de seis titulos pero restrictivo para tareas mas largas.
- Solo ingles: no hay soporte multilingue declarado.
- Licencia Gemma: el uso comercial esta sujeto a los terminos de la licencia Gemma del modelo base, que deben revisarse antes de cualquier despliegue.
- Riesgo de alucinacion en los rankings: el modelo puede producir un orden JSON valido pero incorrecto; la conformidad de formato del 100% no garantiza correccion semantica.
- Dependencia del modelo base en 4 bits: el adaptador asume la variante `unsloth/gemma-4-E4B-it-unsloth-bnb-4bit`; no se documenta compatibilidad con otras cuantizaciones.
- Dataset acotado a 177 canales y seis nichos: la generalizacion fuera de esos verticales no esta evaluada.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso en produccion ni validacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AdamRoch/ann-ctr-grid-gemma4-e4b-lora
- Modelo base: https://huggingface.co/unsloth/gemma-4-E4B-it-unsloth-bnb-4bit
- Paper, blog, repositorio o demo adicionales: no disponibles en la informacion proporcionada.

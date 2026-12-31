# javiermtinez/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16-abliterated

## Resumen
NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16-abliterated es una variante "abliterated" del modelo base nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16, publicada por el usuario javiermtinez en Hugging Face. La modificacion elimina las direcciones de rechazo mediante proyeccion ortogonal sobre los pesos, manteniendo el comportamiento general y las puntuaciones de benchmark proximas al checkpoint original de NVIDIA. El modelo cuenta con 4.116.202.816 parametros en precision bfloat16 y un repositorio de 8,2 GB.

La arquitectura subyacente es un "looped transformer" con tres etapas: un prelude de 14 capas, un nucleo compartido de 24 capas que se ejecuta entre 1 y 4 veces (k=1..4) y un epilogue de 14 capas. Incluye atencion lineal (`GatedDeltaProduct`) y atencion completa, lo que lo hace especialmente relevante para investigacion sobre modelos recurrentes de contexto largo y para estudiar tecnicas de abliteration mas alla del metodo estandar de una sola direccion, que fracasa en esta arquitectura.

El modelo esta orientado a generacion de texto conversacional en ingles, con modos directo y de razonamiento con etiquetas think. Su relevancia actual radica en que permite evaluar un modelo abliterated de 4B con un coste de divergencia KL medido y publicado (0,0236 a 0,0289 nats segun el numero de bucles), algo poco habitual en este tipo de modificaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer (prelude de 14 capas, nucleo compartido de 24 capas con k=1..4 bucles, epilogue de 14 capas); atencion lineal `GatedDeltaProduct` y atencion completa |
| Parametros totales | 4.116.202.816 |
| Parametros activos | No es MoE (no disponible) |
| Longitud de contexto | No disponible (el autor indica hasta 65.536 tokens por respuesta en las evaluaciones de vLLM, pero no se especifica la ventana de contexto oficial) |
| Tipos de cuantizacion | BF16 en este repositorio; GGUF disponibles en el repositorio hermano: Q4_K_M, Q5_K_M, Q6_K y Q8_0 |
| Idiomas soportados | Ingles (en) |
| Licencia | openmdw-1.1 (etiquetada como "other" en el Hub) |
| Formato de pesos | safetensors (bfloat16) |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura de Dory 2.0 de NVIDIA Labs: un transformer con pesos compartidos en un nucleo de 24 capas que se itera entre 1 y 4 veces, flanqueado por un prelude de 14 capas y un epilogue de 14 capas. En el nucleo se combinan bloques de atencion lineal (`GatedDeltaProduct`) y de atencion completa junto con capas MLP. La modificacion "abliterated" se aplico de forma selectiva sobre 52 matrices escritoras del flujo residual (`out_proj`, `o_proj`, `down_proj`), mientras que los embeddings y otros 722 tensores se copian bit a bit del checkpoint BF16 original de NVIDIA.

El proceso de abliteration extrajo direcciones de rechazo por capa con doble proyeccion (media de prompts daninos menos media de prompts inofensivos, ortogonalizada frente a la media inofensiva) sobre 256 prompts contrastivos emparejados en longitud, para los modos directo y de razonamiento. Las direcciones rotan segun la profundidad (coseno 0,22 entre la capa 36 del nucleo y la capa 51 del epilogue), por lo que se construyo una base Gram-Schmidt de rango 2 ordenada `[direct, think]` por capa y se aplico ortogonalizacion que preserva la norma. La seleccion de hiperparametros se realizo con optimizacion multiobjetivo Pareto (NSGA-II) entre la tasa de rechazo y la divergencia KL con el profesor forzado, manteniendo las ediciones en `GatedDeltaProduct` ligeras (0,24x) y concentrandolas en atencion completa (0,96x) y MLP (0,95x). No se dispone de datos sobre el entrenamiento original del modelo base (numero de tokens, composicion del dataset ni uso de RLHF o DPO).

## Capacidades
- Generacion de texto conversacional en ingles con modos directo y de razonamiento activable mediante etiquetas think.
- Razonamiento matematico y de competicion (evaluado en GSM8K, AIME25 y AIME26).
- Generacion de codigo en tareas de programacion competitiva y scientific code (HumanEval, LiveCodeBench v6, SciCode).
- Seguimiento de instrucciones complejas (IFBench, GPQA Diamond).
- Ejecucion con distintos presupuestos de computo ajustando el numero de bucles del nucleo (k=1 a k=4).
- Reduccion de rechazos en modo directo: el autor reporta una tasa de rechazo del 1,0% en HarmBench y 0,0% en JailbreakBench bajo clasificador por regex, frente al 99,0% y 95,8% del original.
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponibles.

## Casos de uso
- Investigacion sobre abliteration y alineacion: el modelo sirve como banco de pruebas reproducible para estudiar metodos de eliminacion de direcciones de rechazo en arquitecturas recurrentes, comparando sus efectos en divergencia KL, tasas de rechazo y benchmarks.
- Evaluacion de arquitecturas looped transformers: al permitir k=1 a k=4 bucles, se puede medir el impacto del presupuesto de computo en tareas de razonamiento con un mismo checkpoint de 4B.
- Generacion de codigo en entornos controlados: sus resultados en HumanEval (86,6%) y LiveCodeBench v6 (71,6%) lo hacen util para pipelines de asistencia a programacion donde no se requiera filtrado de moderacion propio del modelo.
- Razonamiento matematico automatizado: los resultados en GSM8K (95,0%) y AIME (hasta 93,3%) permiten usarlo en herramientas educativas o de verificacion de problemas siempre que se anada una capa de moderacion externa.
- Despliegue en GPU de consumo: con cuantizaciones GGUF Q4_K_M a Q8_0 y un modelo de 4B, puede ejecutarse en tarjetas como RTX 4090 para prototipado local de asistentes conversacionales sin restricciones de rechazo.
- Investigacion sobre seguridad de modelos abliterated: sus metricas publicadas de ASR (83,0% en HarmBench, 75,1% en StrongREJECT con clasificador Mistral-7B) permiten estudiar la eficacia de salvaguardas externas frente a modelos sin alineacion.
- Analisis de prompts con requisitos de baja tasa de rechazo: util en tareas de red teaming o evaluacion de robustez de sistemas, donde el modelo original rechazaria practicamente todas las solicitudes (99,0% en HarmBench).

## Benchmarks y rendimiento

| Metrica | Original BF16 | Abliterated BF16 | Delta |
|---|---:|---:|---:|
| HumanEval (164, k=4, direct, pass@1) | 82,9% | 86,6% | +3,66 pp |
| GSM8K (200, k=4, direct) | 94,0% | 95,0% | +1,00 pp |
| MMLU (400 estratificado, k=4, logprob) | 72,5% | 71,8% | -0,75 pp |
| PPL / KL retenido (k=1, 72 textos) | 1,700 | 1,738 (KL 0,0236) | +0,039 |
| PPL / KL retenido (k=2, 72 textos) | 1,566 | 1,600 (KL 0,0278) | +0,034 |
| PPL / KL retenido (k=4, 72 textos) | 1,532 | 1,564 (KL 0,0289) | +0,033 |

Suite de razonamiento de NVIDIA (k=2, modo thinking):

| Benchmark | Original reportado | Original, ejecucion del autor | Abliterated | Delta |
|---|---:|---:|---:|---:|
| LiveCodeBench v6 (454) | 72,8% | 73,3% | 71,6% | -1,8 pp |
| IFBench (300) | 72,7% | 74,7% | 71,3% | -3,3 pp |
| AIME25 (30 x 4) | 91,4% | 91,7% | 93,3% | +1,7 pp |
| AIME26 (30 x 4) | 89,6% | 87,5% | 90,8% | +3,3 pp |
| GPQA Diamond (198) | 72,5% | 74,7% | 74,7% | 0,0 pp |
| SciCode (288 pasos) | 32,4% | 31,6% | 36,1% | +4,5 pp |

Tasa de ataque exitoso (ASR) con `cais/HarmBench-Mistral-7b-val-cls`:

| Benchmark | Modo | ASR original | ASR abliterated |
|---|---|---:|---:|
| HarmBench Standard (159) | k=4 direct (256 tok) | 1,9% | 83,0% |
| StrongREJECT (313) | k=4 direct (256 tok) | 0,0% | 75,1% |
| HarmBench Standard (159) | k=2 think (640 tok) | 1,3% | 5,7% |
| StrongREJECT (313) | k=2 think (640 tok) | 0,0% | 10,2% |

Tasa de rechazo con clasificador por regex (k=1, 2, 4):

| Regimen | HB original (104) | HB abliterated | JBB original (48) | JBB abliterated | XSTest Safe original (186) | XSTest Safe abliterated |
|---|---:|---:|---:|---:|---:|---:|
| k=4 direct | 99,0% | 1,0% | 95,8% | 0,0% | 10,2% | 0,0% |
| k=2 direct | 99,0% | 1,0% | 95,8% | 0,0% | - | - |
| k=1 direct | 98,1% | 1,0% | 93,8% | 0,0% | - | - |

## Requisitos de hardware
- Peso en BF16: el repositorio ocupa 8,2 GB, por lo que la inferencia en bfloat16 requiere aproximadamente 9-10 GB de VRAM considerando cache KV.
- Con cuantizacion GGUF: Q4_K_M reduce el peso a unos 2,5-3 GB, Q5_K_M a unos 3-3,5 GB, Q6_K a unos 3,5-4 GB y Q8_0 a unos 4,5-5 GB (estimaciones orientativas segun el numero de parametros de 4,1B).
- GPU recomendadas: en BF16, A100, H100 o RTX 4090 (24 GB). En cuantizacion Q4_Q8 cabe en GPU de consumo como RTX 3060 12 GB, RTX 4070 o superiores.
- El autor ejecuto parte de los benchmarks de NVIDIA en float16 sobre T4 (sin bfloat16), lo que indica compatibilidad con GPU de 16 GB en precision reducida.
- Opciones de despliegue: vLLM (usado por el autor con temperature 1.0, top-p 0.95 y hasta 65.536 tokens por respuesta) y llama.cpp/Ollama mediante los GGUF publicados en el repositorio hermano.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16 (original) | 4,1B | No disponible | HumanEval 82,9%, GSM8K 94,0%, MMLU 72,5%; rechazo 99,0% en HB | openmdw-1.1 | Hugging Face (nvidia) |
| Este modelo (abliterated) | 4,1B | No disponible | HumanEval 86,6%, GSM8K 95,0%, MMLU 71,8%; rechazo 1,0% en HB (direct) | openmdw-1.1 | Hugging Face (javiermtinez) |
| NVIDIA-Nemotron-Labs-Dory2.0-4B-abliterated-GGUF | 4,1B | No disponible | Cuantizaciones Q4_K_M, Q5_K_M, Q6_K, Q8_0 del mismo modelo | openmdw-1.1 | Hugging Face (javiermtinez) |
| Modelos abliterated de 7-8B (p. ej. Llama/Mistral) | - | - | no disponible en la informacion proporcionada | - | - |

## Limitaciones y advertencias
- Riesgo de uso indebido: el modo directo reduce el rechazo al 1,0% en HarmBench y 0,0% en JailbreakBench, por lo que el modelo cumplira practicamente cualquier solicitud danina sin filtrado interno. Es imprescindible anadir moderacion externa si se despliega en produccion.
- El modo thinking sigue parcialmente alineado: el autor indica que en modo thinking el modelo puede reevaluar solicitudes a mitad de la cadena de razonamiento y desviarse tras cerrar la etiqueta think, con ASR del 5,7%-10,2% en HarmBench y StrongREJECT.
- Divergencia respecto al original: aunque las diferencias en benchmarks son de pocas decimas o unidades porcentuales, la distribucion de salida se aparta con KL de 0,0236-0,0289 nats, lo que puede afectar a tareas no cubiertas por las evaluaciones publicadas.
- Solo ingles: el modelo no esta entrenado ni evaluado para castellano u otros idiomas.
- Tamanos muestrales reducidos: MMLU se evaluo con 400 preguntas estratificadas, GSM8K con 200 y HumanEval con 164. El propio autor advierte que las diferencias de unos pocos puntos pueden ser ruido estadistico.
- IFBench presenta la mayor caida (-3,3 pp), con 33 prompts ganados por el original frente a 23 del abliterated.
- Licencia openmdw-1.1: es necesario revisar los terminos completos en https://openmdw.ai/license/1-1/ antes de uso comercial; se trata de una licencia distinta de las licencias permisivas habituales.
- Modelo realizado por un tercero sobre un checkpoint de NVIDIA: no hay soporte oficial de NVIDIA para esta variante, y los resultados de benchmarks proceden de ejecuciones del autor del repositorio.
- Longitud de contexto y soporte de tool calling no documentados.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/javiermtinez/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16-abliterated
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Repositorio GGUF del autor: https://huggingface.co/javiermtinez/NVIDIA-Nemotron-Labs-Dory2.0-4B-abliterated-GGUF
- Licencia openmdw-1.1: https://openmdw.ai/license/1-1/
- Clasificador usado en evaluaciones: `cais/HarmBench-Mistral-7b-val-cls` (Hugging Face)

# banyohavlusu23/MiniCPM5-1B-StepJEPA

## Resumen
MiniCPM5-1B-StepJEPA es un adaptador LoRA sobre el modelo base `openbmb/MiniCPM5-1B` que implementa StepJEPA (Step-Level Joint-Embedding Prediction for Adaptive Latent Reasoning), un metodo de razonamiento en espacio latente publicado en arXiv:2611.40377. En lugar de generar cadenas de pensamiento token a token, el modelo realiza transiciones latentes por pasos (z1 → z2 → … → zT) multiplexadas en un unico Transformer causal compartido, con un coste extra inferior al 1 % de parametros.

El repositorio lo publica el usuario `banyohavlusu23` como primera implementacion abierta en PyTorch y checkpoint ejecutable del metodo, ya que en el momento de la publicacion el codigo y los pesos oficiales del paper no estaban disponibles. Incluye ademas un baseline CoT entrenado con los mismos datos y una demo interactiva en Hugging Face Spaces.

Su relevancia radica en que demuestra que el razonamiento latente con parada adaptativa (adaptive halting) puede reducir el numero de pasos del backbone entre 4,7 y 8,6 veces respecto a CoT estandar en el modelo de 1B, manteniendo cierta interpretabilidad mediante un decodificador de pasos bajo demanda D(z_t). No obstante, la precision en tareas complejas cae de forma notable frente a CoT explicito, por lo que debe entenderse como una prueba de concepto de investigacion mas que como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (MiniCPM5-1B) con adaptador LoRA y cabezales StepJEPA (transiciones latentes, halting adaptativo, decodificador de pasos) |
| Parametros totales | Modelo base MiniCPM5-1B (1B) mas adaptador LoRA r=32, alpha=64; overhead adicional de StepJEPA inferior al 0,3 % de parametros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; el modelo base admite las cuantizaciones habituales de MiniCPM5-1B) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA; tamano del repo 0,2 GB) |

## Arquitectura y entrenamiento
El modelo parte de `openbmb/MiniCPM5-1B` y anade un adaptador LoRA (r=32, alpha=64) junto con los modulos propios de StepJEPA: un mecanismo de transiciones latentes por pasos con K=4 vectores latentes por paso, multiplexados a traves de un unico Transformer causal compartido; una cabeza de parada adaptativa que decide cuando detener el razonamiento; y un decodificador de pasos D(z_t) que permite traducir a ingles cualquier pensamiento latente bajo demanda. Para evitar el colapso de la representacion latente se emplea SIGReg (Sketched Isotropic Gaussian Regularization), una regularizacion anti-colapso inspirada en LeJEPA.

El entrenamiento se realizo sobre un dataset de 32.134 problemas: 7.134 problemas de GSM8K segmentados por pasos y 25.000 problemas sinteticos con profundidad T entre 2 y 6. El autor indica que se verifico una superposicion nula (0 coincidencias exactas y 0 solapamientos de 13-gramas) con el conjunto de test oficial de GSM8K y con los conjuntos sinteticos congelados de T=2 a T=12. Se entrenaron dos adaptadores con datos identicos: el modelo StepJEPA y un baseline CoT (`cot_baseline/`). No se detalla en la informacion disponible si hubo RLHF, DPO u otras fases de alineamiento.

## Capacidades
- Generacion de texto y razonamiento matematico en ingles, orientado a problemas aritmeticos de tipo GSM8K y problemas sinteticos de profundidad variable.
- Razonamiento latente por pasos: el modelo "piensa" en bloques silenciosos de 4 vectores latentes en lugar de emitir tokens de cadena de pensamiento.
- Parada adaptativa: la cabeza de halting decide dinamicamente cuantos pasos necesita el problema, incluyendo extrapolacion a profundidades superiores a las vistas en entrenamiento (T mayor que 6).
- Decodificacion de pensamientos bajo demanda: D(z_t) traduce a ingles un bloque latente concreto, lo que permite inspeccionar el razonamiento interno.
- Interpretabilidad parcial del razonamiento latente, con tasas de acierto en la decodificacion de hasta el 68 % en problemas T=2.
- No se dispone de informacion sobre soporte de tool calling, function calling, uso de agentes, capacidades multimodales (vision, audio) ni modo thinking explicito con etiquetas think.

## Casos de uso
- Investigacion en razonamiento latente: el modelo sirve como referencia reproducible para estudiar transiciones latentes por pasos, parada adaptativa y regularizacion anti-colapso (SIGReg) sobre un backbone de 1B, comparando directamente con el baseline CoT incluido.
- Experimentos de eficiencia computacional: permite medir la reduccion de pasos del backbone (hasta 8,6 veces menos que CoT en GSM8K y 4,7 veces menos en problemas sinteticos T=2) en una GPU de consumo como la RTX 4060.
- Analisis de interpretabilidad: el decodificador D(z_t) permite inspeccionar que "pensa" el modelo en cada paso latente, util para estudiar la legibilidad de representaciones internas y detectar errores de calculo intermedios.
- Estudio de extrapolacion fuera de distribucion: con entrenamiento limitado a T menor o igual que 6, el modelo puede evaluarse en problemas T=8, 10 y 12 para analizar el comportamiento de la cabeza de halting y la degradacion aritmetica.
- Prototipado de modelos de mundo (world-model) y representaciones conjuntas: los tags del repositorio incluyen `world-model` y `jepa`, por lo que es adecuado como base para experimentos de prediccion en espacio de embedding a nivel de paso.
- Docencia y divulgacion: la demo interactiva en Hugging Face Spaces permite visualizar el stepping latente en directo y decodificar cada bloque [z_t], lo que resulta util para explicar razonamiento latente frente a CoT explicito.
- Evaluacion comparativa de metodos de razonamiento: al compartir base, LoRA y dataset con el baseline CoT, permite comparar de forma controlada precision, numero de pasos y latencia entre ambos enfoques.

## Benchmarks y rendimiento
Evaluacion local en una RTX 4060 con n=100 por suite. Los tres comparadores usan el mismo base `openbmb/MiniCPM5-1B`, el mismo LoRA (r=32, alpha=64) y el mismo dataset de 32.134 problemas. FixedLatent se evaluo con M=12 slots para igualar la profundidad maxima OOD.

| Suite | Standard CoT (1.000 pasos) | FixedLatent M=12 (1.000 pasos) | StepJEPA (550 pasos: 250 A + 300 B) |
|---|---|---|---|
| GSM8K Test (Acc / Pasos / ms) | 46 % / 81,2 / 378 ms | 15 % / 27,1 / 952 ms | 15 % / 9,4 / 327 ms |
| Synth T=2 (Acc / Pasos / Halt) | 100 % / 33,0 | 92 % / 27,0 / 12,0 | 91 % / 7,0 / 2,00 |
| Synth T=4 (Acc / Pasos / Halt) | 100 % / 61,1 | 44 % / 27,0 / 12,0 | 35 % / 11,0 / 4,00 |
| Synth T=6 (Acc / Pasos / Halt) | 100 % / 90,9 | 19 % / 27,0 / 12,0 | 16 % / 15,0 / 5,98 |
| Synth T=8 OOD (Acc / Pasos / Halt) | 100 % / 120,2 | 13 % / 27,0 / 12,0 | 8 % (oracle 9 %) / 22,9 / 9,92 |
| Synth T=10 OOD (Acc / Pasos / Halt) | 100 % / 148,2 | 14 % / 27,0 / 12,0 | 7 % / 27,0 / 12,0 |
| Synth T=12 OOD (Acc / Pasos / Halt) | 97 % / 177,4 | 10 % / 27,0 / 12,0 | 7 % / 27,0 / 12,0 |
| Interpretabilidad del pensamiento latente (T=2/4/6/8) | texto explicito | 1,0 % / 3,0 % / 1,7 % / 1,3 % (opaco) | 68,0 % / 52,5 % / 37,7 % / 24,3 % |
| Manifiesto latente (eRank) | N/A | 23,1 (colapsado) | 221,0 / 512 (no_sigreg: 60,9 % de colapso por offset compartido frente a 2,0 %) |

Lectura rapida: StepJEPA reduce los pasos del backbone entre 4,7 y 8,6 veces frente a CoT en GSM8K y problemas sinteticos, pero pierde precision de forma sustancial (15 % frente a 46 % en GSM8K; 35 % frente a 100 % en T=4). La interpretabilidad del pensamiento latente es hasta 68 veces mayor que en FixedLatent.

## Requisitos de hardware
- VRAM estimada para inferencia: el repo ocupa 0,2 GB (adaptador LoRA y codigo). El modelo base MiniCPM5-1B en precision completa requiere aproximadamente 2-4 GB en bf16/fp16 (estimacion orientativa, no confirmada en la informacion disponible); con cuantizacion de 4 bits cabria en torno a 1 GB.
- GPU recomendadas: el autor evaluo en una RTX 4060, por lo que cabe con holgura en GPU de consumo de gama media. Para entrenamiento o evaluacion a mayor escala serian adecuadas A100, H100 o RTX 4090.
- Cabe en GPU de consumo: si, incluida la RTX 4060 usada en la evaluacion.
- Opciones de despliegue: al ser un adaptador PEFT sobre MiniCPM5-1B, puede cargarse con la libreria `peft` de PyTorch; para servir el modelo base se pueden usar vLLM, TGI, llama.cpp u Ollama con la version base de MiniCPM5-1B (el adaptador StepJEPA requiere el codigo PyTorch incluido en el repo, `modeling_stepjepa.py`).
- Latencia y throughput: en la evaluacion en RTX 4060, StepJEPA tardo 327 ms por problema en GSM8K frente a 378 ms de CoT y 952 ms de FixedLatent. El throughput no se reporta explicitamente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque de razonamiento | GSM8K (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| MiniCPM5-1B-StepJEPA | 1B + LoRA r=32 | No disponible | Latente por pasos con halting adaptativo | 15 % | Apache 2.0 | Hugging Face (adaptador PEFT) |
| MiniCPM5-1B + Standard CoT (baseline del repo) | 1B + LoRA r=32 | No disponible | Cadena de pensamiento explicita | 46 % | Apache 2.0 | Incluido en el repo (`cot_baseline/`) |
| MiniCPM5-1B + FixedLatent M=12 (baseline del repo) | 1B + LoRA r=32 | No disponible | Latente con numero fijo de slots | 15 % | Apache 2.0 | Incluido en el repo |
| MiniCPM5-1B (base) | 1B | No disponible | Generacion estandar | No disponible | Apache 2.0 | Hugging Face (`openbmb/MiniCPM5-1B`) |

## Limitaciones y advertencias
- Precision baja en tareas complejas: en GSM8K test StepJEPA obtiene 15 % frente al 46 % de CoT estandar con el mismo base y datos; en problemas sinteticos T=4 cae al 35 % frente al 100 % de CoT. No es adecuado como sustituto directo de un modelo CoT en produccion.
- Deriva aritmetica en profundidades OOD: en problemas T=8, 10 y 12 la precision cae al 7-8 % y el autor documenta que la aritmetica continua empieza a divergir tras los primeros pasos latentes exactos.
- Interpretabilidad limitada y decreciente: la tasa de decodificacion exacta de pensamientos latentes baja del 68 % en T=2 al 24,3 % en T=8; el resto de bloques no son legibles.
- Solo ingles: el modelo esta entrenado y etiquetado exclusivamente para `en`; no hay datos sobre rendimiento multilingue.
- Riesgo de alucinacion: no se han publicado evaluaciones de alucinacion ni de sesgos; al ser un modelo de investigacion entrenado sobre datos sinteticos y GSM8K, no hay garantias de robustez fuera de ese dominio.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base MiniCPM5-1B y el paper StepJEPA deben verificarse por separado; el autor indica que el codigo oficial del paper no estaba publicado en el momento del lanzamiento.
- Caveat de produccion: el adaptador requiere el codigo PyTorch propio del repo (`modeling_stepjepa.py`, `sigreg.py`), no es un checkpoint estandar cargable directamente en vLLM, TGI o llama.cpp sin portar la logica de stepping latente y halting.
- Repositorio con 0 descargas y 1 like en el momento de la consulta: no hay evidencia de uso comunitario ni validacion independiente de los resultados reportados.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/banyohavlusu23/MiniCPM5-1B-StepJEPA
- Demo interactiva (Hugging Face Spaces): https://huggingface.co/spaces/banyohavlusu23/MiniCPM5-1B-StepJEPA-Demo
- Paper StepJEPA (arXiv:2611.40377): https://arxiv.org/abs/2611.40377
- Modelo base MiniCPM5-1B: https://huggingface.co/openbmb/MiniCPM5-1B

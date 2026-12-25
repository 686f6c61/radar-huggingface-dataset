# Nanthasit/sakthai-context-3b-tools-sft-v7

## Resumen

SakThai Context 3B Tools SFT v7 es un adaptador LoRA en fase de entrenamiento sobre el modelo base Qwen/Qwen2.5-3B-Instruct, publicado por el usuario Nanthasit dentro del proyecto SakThai (House of Sak). Su objetivo es especializar un transformer denso de 3.000 millones de parámetros en tool calling y gestión de contexto para agentes, mediante ajuste supervisado (SFT) sobre el dataset Nanthasit/sakthai-cycle-suite-v1.

El repositorio no es un modelo utilizable en producción: contiene únicamente checkpoints de entrenamiento, el más reciente en el paso 150 de 748, y el propio autor recomienda usar la versión anterior (sakthai-context-3b-tools-sft-v6) hasta completar y evaluar esta. Además, los checkpoints publicados proceden de una ejecución con la versión v1.9.0 del dataset, que contiene etiquetas incorrectas en una parte de las filas de tool_schema_variety, por lo que el autor indica que la ejecución debe descartarse y reiniciarse sobre la versión v1.9.2.

Su relevancia es limitada y fundamentalmente documental: sirve como ejemplo de trazabilidad de experimentos (registro de pérdidas de validación, divergencias entre notebook y checkpoints, control de versiones de dataset) más que como artefacto de inferencia. La licencia Qwen Research restringe el uso a fines no comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2.5-3B-Instruct) con adaptador LoRA (PEFT); rango 16, alpha 32, dropout 0.05 |
| Parametros totales | 3B en el modelo base; el adaptador LoRA no informa del número de parámetros entrenables |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada de Qwen2.5-3B-Instruct, sin dato explícito en la model card) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | Qwen Research License (qwen-research), solo uso no comercial |
| Formato de pesos | Safetensors del adaptador (adapter_model.safetensors); además archivos .pt, .pth y .bin (pickles de Python para reanudar entrenamiento) |

## Arquitectura y entrenamiento

El modelo es un ajuste LoRA de Qwen/Qwen2.5-3B-Instruct, un transformer decoder-only denso de 3B parámetros. El adaptador emplea rango 16, alpha 32 y dropout 0.05, con 2 épocas planificadas sobre el dataset Nanthasit/sakthai-cycle-suite-v1. En el momento de la publicación se había alcanzado el paso 150 de 748. Las métricas de validación registradas son pérdida 0.4155 y precisión de tokens del 90.0% en el paso 75, y pérdida 0.3528 y precisión del 91.7% en el paso 150.

No se documentan detalles sobre número total de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO. La model card advierte de un problema de procedencia y calidad de datos: los checkpoints publicados se generaron con la versión v1.9.0 del dataset (revisión 87b994539f9a68e0aad54ff171d53e80a7c98aa0), en la que tool_schema_variety tiene etiquetas incorrectas en 177 de 600 filas de entrenamiento y 16 de 60 de validación (aproximadamente el 30%). La versión v1.9.1 corrigió esas filas y la v1.9.2 (revisión 27dd3a06f990f662fde22cf1a49a05485aa0ea02) también repara irrelevance_near_miss. Asimismo, los training_args.bin apuntan a un output_dir distinto del que configura el notebook publicado, por lo que los checkpoints no provienen del notebook publicado.

## Capacidades

- Generación de texto en inglés sobre el modelo base Qwen2.5-3B-Instruct.
- Tool calling y function calling, objetivo principal del ajuste SFT.
- Gestión de contexto orientada a agentes (según el nombre del modelo y las etiquetas del repositorio).
- No se documentan capacidades de visión, audio, modo de razonamiento explícito (etiquetas think) ni multilingüismo más allá del inglés.
- Al tratarse de checkpoints intermedios sin evaluación publicada, no hay evidencia de que estas capacidades funcionen de forma fiable.

## Casos de uso

- Evaluación de pipelines de entrenamiento LoRA: el repositorio sirve para auditar la reproducibilidad de un SFT (checkpoints, training_args, divergencias con el notebook) antes de repetir la ejecución sobre el dataset v1.9.2.
- Prototipado de agentes con tool calling: una vez completado el entrenamiento, el adaptador sobre Qwen2.5-3B-Instruct podría integrarse en un bucle de agente que seleccione funciones y construya argumentos JSON en entornos de laboratorio.
- Investigación académica sobre esquemas de herramientas: el dataset sakthai-cycle-suite-v1 incluye subconjuntos como tool_schema_variety e irrelevance_near_miss, útiles para estudiar robustez ante herramientas irrelevantes o cercanas semánticamente.
- Enrutamiento de llamadas a herramientas en asistentes de laboratorio: con 3B parámetros y adaptador LoRA, puede desplegarse en una GPU de consumo para experimentar con selección de herramientas en flujos de varios pasos.
- Generación de texto asistida en inglés: el modelo base permite tareas de resumen y respuesta, aunque el adaptador está orientado a tool calling y no a calidad general de texto.
- Banco de pruebas de cuantización y despliegue: al ser un adaptador PEFT pequeño (repo de 0,4 GB), permite probar combinaciones de cuantización del base con el adaptador en vLLM, TGI o llama.cpp antes de escalar a modelos mayores.
- Docencia y formación en SFT: el registro de pérdidas y precisión de token por paso (75 y 150) y las advertencias sobre versiones de dataset son material concreto para enseñar control de experimentos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no existen resultados de sakthai-bench-v2 ni de BFCL para v7, y que las cifras de pérdida y precisión de tokens proceden del entrenamiento, no de evaluaciones.

| Metrica | Paso 75 | Paso 150 |
|---|---:|---:|
| Pérdida de validación | 0.4155 | 0.3528 |
| Precisión de tokens (validación) | 90.0% | 91.7% |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; para un modelo denso de 3B en BF16 se requieren del orden de 6-7 GB de pesos, y con cuantización de 4 bits aproximadamente 2-3 GB, más memoria para la caché KV.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, el modelo base de 3B es apto para GPU de consumo con suficiente VRAM, aunque el repositorio solo contiene adaptadores y no pesos completos.
- Cabe en GPU de consumo: previsiblemente sí en tarjetas con 8 GB o más en BF16 y en tarjetas con 6 GB en cuantización de 4 bits, siempre que se combine con el modelo base Qwen2.5-3B-Instruct; no hay mediciones publicadas.
- Opciones de despliegue: el adaptador es PEFT y puede cargarse con la librería transformers sobre el base; vLLM, TGI, llama.cpp u Ollama requerirían fusionar el adaptador con el base o convertirlo a GGUF, sin documentación publicada.
- Latencia y throughput: no disponible.
- Advertencia de seguridad: los archivos .pt, .pth y .bin son pickles de Python y solo deben abrirse si se confía en la fuente; para cargar el adaptador debe usarse adapter_model.safetensors.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Estado |
|---|---|---|---|---|---|
| SakThai Context 3B Tools SFT v7 (este) | 3B base + LoRA | No disponible | Tool calling SFT | Qwen Research (no comercial) | Checkpoints intermedios, no listo |
| SakThai Context 3B Tools SFT v6 | 3B base + LoRA | No disponible | Tool calling SFT | Qwen Research (no comercial) | Recomendado por el autor hasta finalizar v7 |
| Qwen2.5-3B-Instruct | 3B denso | No disponible en la información | Instrucciones generales, multilingüe | Qwen Research / según modelo base | Publicado y estable |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El modelo no está listo para uso: solo contiene checkpoints (paso 150 de 748) y el autor recomienda usar sakthai-context-3b-tools-sft-v6.
- Los checkpoints se entrenaron con la versión v1.9.0 del dataset, con aproximadamente el 30% de etiquetas incorrectas en tool_schema_variety; la ejecución debe descartarse y repetirse sobre v1.9.2.
- Inconsistencia de procedencia: los training_args.bin no coinciden con la configuración del notebook publicado, por lo que los artefactos no son reproducibles desde ese notebook.
- Licencia Qwen Research: uso no comercial únicamente; es una versión modificada de Qwen2.5-3B-Instruct sujeta a sus términos.
- Idioma: solo inglés declarado; no hay evaluación multilingüe.
- Sin benchmarks publicados (ni sakthai-bench-v2 ni BFCL), por lo que no hay evidencia de calidad en tool calling más allá de la precisión de tokens de validación.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible; al ser un modelo de 3B sin métricas de seguridad, debe validarse antes de cualquier uso.
- Riesgo de seguridad al cargar archivos pickle (.pt, .pth, .bin); usar únicamente adapter_model.safetensors.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay comunidad que haya validado su funcionamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-3b-tools-sft-v7
- Versión anterior recomendada: https://huggingface.co/Nanthasit/sakthai-context-3b-tools-sft-v6
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE
- Dataset de entrenamiento: https://huggingface.co/datasets/Nanthasit/sakthai-cycle-suite-v1
- Notebook publicado (referenciado en la model card): SakThai_Context_3B_SFT_v7_kaggle.ipynb, sin URL directa en la información disponible.

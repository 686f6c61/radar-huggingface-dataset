# isolatedstudios/KLM-1.6-v4

## Resumen

KLM-1.6-V4 es un modelo de lenguaje de 98,98 millones de parametros desarrollado por isolatedstudios, especializado en razonamiento y uso de herramientas (tool calling) en entornos de computacion en el borde (edge AI). Se presenta como un modelo ultraligero capaz de ejecutarse en cualquier CPU de 64 bits o GPU NVIDIA con menos de 90 MB de memoria, lo que lo posiciona como una alternativa viable para despliegues locales sin dependencias de Python ni del CUDA Toolkit.

El modelo deriva de MinimaLabs/KLM-1.6-Chat y se distribuye bajo licencia Apache 2.0 en formato GGUF con tres niveles de cuantizacion (Q4, Q8_0 y BF16). Su propuesta principal es un motor propio en C11 puro con soporte CUDA opcional, sandbox QuickJS embebido y llamadas a herramientas en paralelo, todo compilado en un unico binario. La ventana de contexto es de 32.768 tokens.

Su relevancia actual radica en la combinacion de un tamano muy reducido (72,4 MB en Q4) con capacidades de razonamiento, generacion de codigo y tool calling, lo que permite integrar agentes ligeros en dispositivos con recursos muy limitados. No obstante, los benchmarks publicados por el autor muestran un rendimiento modesto en tareas de conocimiento general y matematicas, lo que delimita su ambito de aplicacion real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: 18 capas Gated DeltaNet-2 + 6 capas GQA Attention |
| Parametros totales | 98.975.308 (98,98 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | Q4 (72,4 MB), Q8_0 (110,8 MB), BF16 (198,8 MB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |
| Modelo base | MinimaLabs/KLM-1.6-Chat |
| Motor de inferencia | C11 puro + CUDA opcional (repositorio xisolatedev/KLM-1.6, rama V4) |
| Perplejidad (PPL) | 5,13 |
| Tamano del repositorio | 0,4 GB |

## Arquitectura y entrenamiento

KLM-1.6-V4 emplea una arquitectura hibrida que combina 18 capas Gated DeltaNet-2 con 6 capas de atencion GQA (Grouped Query Attention). Este diseno mezcla mecanismos de estado recurrente con atencion clasica, lo que permite mantener una ventana de contexto de 32.768 tokens con un coste computacional reducido, adecuado para inferencia en CPU. El modelo fue entrenado de extremo a extremo en una unica GPU Quadro P3200 de 6 GB junto a un Intel i7-8850H, con 120 pasos de SFT y 40 pasos de QAT (Quantization-Aware Training).

El entrenamiento se realizo sobre una mezcla de datasets orientados a razonamiento, uso de herramientas y codigo, entre ellos: interstellarninja/hermes_reasoning_tool_use, AmanPriyanshu/tool-reasoning-sft-TOOLS-toolace-sft-tool-use-agent-data-cleaned-rectified, HuggingFaceTB/smol-smoltalk y smoltalk2, nvidia/Llama-Nemotron-Post-Training-Dataset, nvidia/OpenCodeReasoning, nvidia/SWE-Zero-openhands-trajectories, hkust-nlp/CodeIO-PyEdu-Reasoning, openai/gsm8k, AnishJoshi/nl2bash-custom, HuggingFaceH4/ultrachat_200k, argilla/ifeval-like-data, meta-math/MetaMathQA y NousResearch/hermes-function-calling-v1. No se especifica el numero total de tokens de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO.

Como innovaciones tecnicas destacables, el autor senala el uso de un motor de inferencia propio en C11 con SIMD AVX2/NEON, un sandbox QuickJS embebido para ejecucion de herramientas, CUDA Graphs con una sola llamada por token, y soporte para llamadas a multiples herramientas en un mismo turno. El modelo tambien incorpora un mecanismo de "restraint" que le permite no invocar herramientas cuando no son necesarias (3/3 en pruebas de restraint segun el autor).

## Capacidades

- Generacion de texto en ingles con soporte de modo conversacional.
- Razonamiento de multiples pasos (multi-step reasoning) con etiquetas think.
- Generacion de codigo, con entrenamiento especifico en CodeIO-PyEdu-Reasoning y SWE-Zero-openhands-trajectories.
- Matematicas basicas, con entrenamiento en GSM8K y MetaMathQA.
- Tool calling y function calling: soporta herramientas definidas por el usuario en formato OpenAI/JSON (`--tools custom_tools.json`).
- Llamadas a multiples herramientas en paralelo en un mismo turno.
- Mecanismo de restraint: el modelo puede abstenerse de invocar herramientas cuando no son necesarias.
- Ejecucion de codigo en sandbox QuickJS embebido.
- Cumplimiento de instrucciones (IFEval), con entrenamiento en argilla/ifeval-like-data.
- Capacidades multilingues limitadas al ingles.

## Casos de uso

- Agentes locales en dispositivos de borde: el modelo puede ejecutarse en CPU con 75 MB de RAM y 161 tk/s, lo que permite desplegar agentes de tool calling en Raspberry Pi, portatiles antiguos o entornos sin GPU. Su ventana de 32.768 tokens permite mantener contexto de conversacion extendido sin salir del dispositivo.
- Automatizacion de tareas de sistema via nl2bash: el entrenamiento en AnishJoshi/nl2bash-custom permite traducir instrucciones en lenguaje natural a comandos de shell, util para asistentes de administracion local con ejecucion controlada en sandbox.
- Generacion de codigo en pipelines de CI/CD: el modelo puede integrarse como paso de generacion o revision de codigo en entornos con recursos limitados, gracias a su soporte de tool calling y su baja huella de memoria (86,9 MB en GPU).
- Asistentes de atencion al cliente en entornos embebidos: con 32.768 tokens de contexto y modo conversacional, puede gestionar dialogos multi-turno en dispositivos con poca memoria, aunque su precision en conocimiento general es limitada.
- Prototipado rapido de agentes con herramientas personalizadas: el binario C11 permite definir herramientas propias en JSON y ejecutarlas en paralelo, lo que facilita iterar sobre flujos de agentes sin infraestructura Python.
- Evaluacion e investigacion de arquitecturas hibridas: al combinar Gated DeltaNet-2 con GQA Attention en 98,98 M de parametros, el modelo sirve como referencia reproducible para estudiar el rendimiento de arquitecturas hibridas en tareas de razonamiento y tool use.
- Ejecucion de codigo en sandbox para tareas de calculo: el QuickJS embebido permite evaluar expresiones o scripts ligeros generados por el modelo sin salir del proceso de inferencia.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados):

| Benchmark | Metrica | Valor |
|---|---|---|
| CodeIO-PyEdu-Reasoning (Held-Out N=50) | Accuracy (Greedy) | 20,0% |
| GSM8K (N=200) | Accuracy (No-Tools, Greedy) | 20,0% |
| GSM8K (N=200) | Accuracy (No-Tools, temp=0.7) | 13,5% |
| IFEval (N=150) | Prompt Strict (temp=0.7) | 46,7% |
| IFEval (N=150) | Prompt Loose (temp=0.7) | 49,3% |
| MMLU (0-Shot N=200) | Accuracy | 25,5% |

Segun el autor, el modelo mejora 2x en CodeIO respecto a V3, 4x en GSM8K respecto al modelo base, y reduce la perplejidad en un 6,46% (PPL de 5,13). No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 86,9 MB en GPU con cuantizacion Q4 (ctx=4096), 123,5 MB en Q8_0 y 207,4 MB en BF16.
- RAM estimada para inferencia en CPU: 75,0 MB en Q4, 111,4 MB en Q8_0 y 191,0 MB en BF16.
- GPU recomendadas: cualquier GPU NVIDIA GTX 10-series o Quadro P-series (sm_61+) con al menos 256 MB de VRAM. Referencia medida: Quadro P3200 (6 GB) con 100% de paridad Top-1 (coseno 0,99999988).
- CPU: cualquier CPU de 64 bits x86/ARM con AVX2 o NEON. Referencia medida: Intel i7-8850H (6 hilos) con 108-161 tk/s en Q4.
- Cabe en cualquier GPU de consumo actual y en practicamente cualquier CPU moderna; no requiere CUDA Toolkit instalado.
- Opciones de despliegue: motor propio KLM V4 (C11 + CUDA opcional, repositorio xisolatedev/KLM-1.6 rama V4). El soporte en llama.cpp esta pendiente (discusion #33524).
- Latencia y throughput: 108-161 tk/s en CPU de 6 nucleos (Q4), 104 tk/s en Q8_0 y 89 tk/s en BF16; 100% de paridad Top-1 en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| KLM-1.6-V4 | 98,98 M | 32.768 | Apache 2.0 | GGUF | Motor propio C11, tool calling paralelo, QuickJS |
| MinimaLabs/KLM-1.6-Chat (base) | no disponible | no disponible | no disponible | no disponible | Modelo base del que deriva V4 |
| KLM-1.6-V3 | no disponible | no disponible | no disponible | GGUF | Version anterior; V4 mejora 2x en CodeIO |
| KLM-1.6-V5 | no disponible | no disponible | no disponible | no disponible | Nueva version referenciada por el autor |

No se dispone de datos suficientes sobre modelos comparables de la misma categoria (menos de 100 M de parametros con tool calling) en la informacion proporcionada.

## Limitaciones y advertencias

- Rendimiento modesto en conocimiento general: MMLU 0-shot de 25,5%, muy por debajo de modelos de mayor tamano.
- Precision limitada en matematicas: GSM8K de 20,0% en modo greedy y 13,5% con temperatura 0.7, lo que desaconseja su uso para tareas aritmeticas complejas sin herramientas.
- Solo soporta ingles; no hay evidencia de capacidades multilingues.
- Riesgo de alucinacion elevado en tareas de conocimiento factual debido al reducido tamano del modelo.
- Los resultados de benchmarks son declarados por el autor y no estan verificados (verified: false en el model-index).
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base MinimaLabs/KLM-1.6-Chat debe verificarse por separado.
- El soporte en llama.cpp no esta disponible todavia; el despliegue requiere compilar el motor propio desde el repositorio de GitHub.
- El modelo esta marcado como version anterior (new_version: isolatedstudios/KLM-1.6-V5), por lo que se recomienda evaluar V5 para nuevos desarrollos.
- No se especifican sesgos conocidos en la model card; dado el entrenamiento en datasets mayoritariamente en ingles, es probable que presente sesgos culturales anglosajones.

## Enlaces

- Hugging Face: https://huggingface.co/isolatedstudios/KLM-1.6-V4
- Coleccion KLM-1.6: https://huggingface.co/collections/isolatedstudios/klm-16
- Motor V4 en GitHub: https://github.com/xisolatedev/KLM-1.6/tree/V4
- Documentacion de herramientas personalizadas: https://github.com/xisolatedev/KLM-1.6/blob/V4/tests/README.md
- Discusion llama.cpp #33524: https://github.com/ggml-org/llama.cpp/discussions/33524
- Version V5: https://huggingface.co/isolatedstudios/KLM-1.6-V5
- Modelo base: https://huggingface.co/MinimaLabs/KLM-1.6-Chat

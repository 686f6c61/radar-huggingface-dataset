# LeonidasTGBU/Temple-Tiny-Q389B-Complete

## Resumen

Temple-Tiny-Q389B-Complete (v2) es un ajuste fino del modelo base `empero-ai/Qwen3.8-9B-Distill`, publicado por el usuario LeonidasTGBU bajo el paraguas de la familia "temple-models" y el proyecto "runa-os". Se distribuye en formato BF16 completo (17,9 GB) y con dos variantes cuantizadas adicionales: NVFP4 (10,29 GB) y SuperTern-v3.5 "Neutrino" (5,92 GB). El modelo es de generación de texto, en inglés y con licencia Apache 2.0.

El checkpoint parte del modelo padre `LeonidasTGBU/Temple-Tiny-Q389B-Complete` v1 y aplica una cadena de mejoras documentadas por el autor: SFT anclado por KL (Riemann-8K-SFT) con fusión FP32 (alpha=0,55), sidecars engram-v2, un drafter de decodificación especulativa DFlash-2, un sidecar KV-QAT y un bucle WS-Loop k=3. El etiquetado del pipeline declara `qwen3_5_text` con 8.953.803.264 parámetros.

Es relevante ahora porque combina un modelo de ~9B con soporte explícito de tool calling (BFCL 100% en el conjunto de 40 casos reportado) y capacidad de contexto largo (se reporta una suite "16K Long-Horizon"), además de publicar recibos de verificación y una puerta de envío fail-closed. No obstante, los números provienen únicamente de la model card del autor, sin evaluación independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de texto (`qwen3_5_text`), familia Qwen 3.5; detalles internos no disponibles |
| Parametros totales | 8.953.803.264 (~8,95B) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No indicada de forma explicita; el autor reporta una suite de pruebas "16K Long-Horizon", lo que sugiere contexto de al menos 16K |
| Tipos de cuantizacion | BF16 completo (17,908 GB); NVFP4A16 (`-NVFP4`, 10,287 GB); SuperTern-v3.5 vq4d_256 (`-Neutrino`, 5,920 GB) |
| Idiomas soportados | No disponibles (etiqueta de idiomas vacia en el Hub) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria `transformers`); tamano del repo 36,6 GB |

## Arquitectura y entrenamiento

La arquitectura base es un transformer de texto de tipo Qwen 3.5 con ~8,95B de parametros, heredado del modelo `empero-ai/Qwen3.8-9B-Distill`. El autor no publica detalles de capas, dimensiones, atencion ni composicion del dataset original de destilacion. Sobre ese padre se aplica un proceso de ajuste por etapas documentado en la model card:

- **Etapa 1:** SFT "Riemann-8K" anclado por KL con fusion FP32 (alpha=0,55). El autor reporta una reduccion de NLL en held-out de 1,91131 a 1,79249 (-0,11882) con KL=0,05311.
- **Palanca 2:** sidecar Engram v2 (visita-0 y cuckoo con `min_cosine=0,35`), que funciona como memoria asociativa estrictamente causal; se reporta una mejora de NLL de 0,46807 (off) a 0,13257 (on) y una ganancia causal frente a versiones aleatorizadas de +1,0812.
- **Palanca 3:** drafter DFlash-2 para decodificacion especulativa, con reduccion del MSE de estados ocultos de 3,53001 a 0,09109.
- **Palanca 4a:** sidecar KV-QAT de 13,15 MB (71 tensores), con KL de cuantizacion reducida de 0,156403 a 0,024169.
- **Palanca 4b:** bucle WS-Loop k=3 con `loop_gammas` calibrados (valores en torno a -0,15), que reduce la NLL de 0,46778 a 0,37243.
- **Palanca 5:** cuantizaciones posteriores: NVFP4A16 sobre 128 capas lineales (factor de compresion 1,74x, coseno medio 0,99552) y SuperTern-v3.5 sobre 200 capas lineales (3,03x, coseno medio 0,94736).

El autor declara no haber reutilizado datos del checkpoint anterior (`r18`) en la calibracion de las palancas. No se mencionan RLHF ni DPO; el proceso descrito es SFT mas calibraciones y sidecars. Una puerta de verificacion (`verify_ship_gate.py --on`) se reporta como aprobada con 0 fallos.

## Capacidades

- Generacion de texto conversacional en un unico turno y multiturno.
- Razonamiento de sentido comun y cientifico (ARC-Challenge, GPQA-Diamond evaluados por el autor).
- Matematicas y resolucion de problemas cuantitativos (GSM8K).
- Generacion de codigo y completado de funciones (HumanEval+, MBPP+).
- Seguimiento de instrucciones formateadas (IFEval).
- Tool calling / function calling: el autor reporta 100% de coincidencia exacta de AST en 40 casos BFCL.
- Razonamiento de horizonte largo: suite "16K Long-Horizon v2" con 4/6 casos resueltos en BF16 y 3/6 en NVFP4.
- Planeamiento en bucle con WS-Loop k=3 (iteracion interna de estados ocultos).
- Memoria asociativa mediante sidecar Engram v2 (recuperacion estrictamente causal de hechos).
- Decodificacion especulativa nativa mediante el drafter DFlash-2.
- Coherencia de salida: 63/64 sondas sin fugas en la bateria Coherency-v2 (BF16).

## Casos de uso

- **Asistente conversacional de proposito general en ingles:** el modelo esta afinado para tareas conversacionales y mantiene coherencia en 63 de 64 sondas de la suite Coherency-v2; adecuado para chatbots de dominio medio con prompts de sistema simples.
- **Automatizacion de agentes con tool calling:** con 100% de exactitud de AST en el conjunto BFCL reportado, puede invocar funciones de forma fiable en pipelines de orquestacion tipo LangChain o similares, siempre que las herramientas esten bien tipadas y se valide el esquema en servidor.
- **Generacion de codigo asistida en IDE o CI:** HumanEval+ de 73,17% y MBPP+ de 69,31% permiten usarlo como asistente de codigo en revisiones, tests unitarios o pequenas funciones; su bajo coste en NVFP4 facilita despliegue on-premise.
- **Resolucion paso a paso de problemas matematicos:** GSM8K de 87,57% (extraccion flexible) lo hace util para tutoria o generacion de explicaciones aritmeticas con verificacion posterior (los valores reportados de MATH-500 son anomalos y no deben tomarse como referencia).
- **Analisis de documentos largos hasta ~16K tokens:** la suite Long-Horizon muestra 4/6 en BF16 para tareas multi-salto a 16K; se puede emplear en resumen jerarquico o QA sobre expedientes de hasta 16K tokens.
- **RAG empresarial con memoria de hechos:** el sidecar Engram v2 reduce la NLL de 0,46807 a 0,13257 cuando esta activo, lo que lo hace interesante para recuperacion asociativa de entidades en prompts repetitivos.
- **Inferencia en GPU de consumo o edge:** la variante SuperTern-v3.5 (5,92 GB) permite ejecutar en GPUs de 8 GB de VRAM con cuantizacion ternaria, util para prototipado local o portatiles con GPU.
- **Generacion especulativa de bajo coste:** el drafter DFlash-2 integrado puede reducir latencia en decodificacion autoregresiva cuando el motor la soporta; util en entornos de atencion al cliente con SLA de latencia.

## Benchmarks y rendimiento

Los siguientes datos provienen exclusivamente de la model card del autor, sobre el conjunto completo declarado. Los resultados MATH-500 reportados ("50000.00%") son anomalos y se consignan tal cual aparecen; no deben interpretarse como una metrica valida.

| Benchmark (split completo) | v1 `p3_wsp` | v2 BF16 | v2 NVFP4 | v2 Neutrino |
|---|---:|---:|---:|---:|
| ARC-Challenge (1172, acc_norm) | 55,55% / 57,42% | 56,83% | 57,17% | 23,12% |
| GPQA-Diamond (198, zeroshot) | 42,93% / 43,43% | 43,94% | 43,43% | 27,78% |
| GSM8K (1319, flexible-extract) | 87,00% / 88,40% | 87,57% | 84,84% | — |
| MATH-500 (500) | — | 50000,00% (anomalo) | 50000,00% (anomalo) | — |
| IFEval (541, prompt_strict) | — / 42,88% | 81,52% | 81,89% | — |
| HumanEval+ (164, pass@1) | — | 73,17% | 71,34% | — |
| MBPP+ (378, pass@1) | — | 69,31% | 66,14% | — |
| BFCL (40, Tool AST Exact) | — | 100,00% | 100,00% | 0,00% |
| Coherency-v2 (64 probes, 0 leaks) | — | 63/64 | 61/64 | 3/64 |
| 16K Long-Horizon v2 | — | 4/6 (66,67%) | 3/6 (50,00%) | — |

No se dispone de comparaciones contra modelos externos en la informacion proporcionada.

## Requisitos de hardware

- **VRAM estimada para inferencia:**
  - BF16 completo (17,9 GB de pesos): ~20-24 GB de VRAM con overhead de KV y activaciones.
  - NVFP4 (10,29 GB de pesos): ~12-14 GB de VRAM, requiere GPU con soporte NVFP4 (arquitecturas Blackwell o equivalente).
  - SuperTern-v3.5 Neutrino (5,92 GB de pesos): ~7-9 GB de VRAM; el autor no detalla si hay kernel de inferencia optimizado, por lo que puede ejecutarse en formato expandido.
- **GPU recomendadas:** A100 40 GB, H100 80 GB o L40S para BF16 y maximo throughput; RTX 4090 (24 GB) para BF16 ajustado o NVFP4 si hay soporte; GPUs de 8-12 GB para la variante Neutrino.
- **GPU de consumo:** si cabe en RTX 4090 y RTX 3090 sin problemas en BF16; la variante NVFP4 depende del soporte de hardware; Neutrino encaja en tarjetas de 8 GB.
- **Opciones de despliegue:** `transformers` (biblioteca declarada en el Hub); soporta endpoints compatibles segun la etiqueta `endpoints_compatible`. No se menciona compatibilidad explicita con vLLM, llama.cpp, Ollama ni TGI; al ser safetensors sin GGUF publicado, los motores habituales necesitarian conversion previa.
- **Latencia y throughput:** no disponibles. El autor reporta mejoras en metricas internas de NLL y MSE del drafter, pero no cifras de tokens/s ni latencias medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Temple-Tiny-Q389B-Complete (este) | ~8,95B | ~16K (suite reportada) | ARC-C 56,83%; GSM8K 87,57%; HumanEval+ 73,17%; BFCL 100% (40 casos) | Apache 2.0 | Hugging Face (LeonidasTGBU) |
| `empero-ai/Qwen3.8-9B-Distill` | ~9B (no confirmado) | No disponible | No disponible | No disponible | Hugging Face |
| Qwen 3.5 base de 9B | ~9B | No disponible | No disponible | No disponible en esta ficha | Depende del repositorio oficial |
| Temple-Tiny-Q389B-Complete v1 (padre) | ~8,95B | No disponible | ARC-C 55,55%; GPQA-D 42,93%; GSM8K 87,00%; Coherency-v2 no disponible | Apache 2.0 | Hugging Face (mismo autor) |

La comparacion con otras familias (Llama, Mistral, Gemma de ~9B) no se incluye porque la informacion proporcionada solo referencia modelos emparentados.

## Limitaciones y advertencias

- **Evaluacion no independiente:** todas las metricas provienen de la model card del autor; los conjuntos BFCL (40 casos) y Coherency-v2 (64 sondas) son muy pequenos y no permiten extrapolar rendimiento general.
- **Datos anomalos en MATH-500:** el valor "50000.00%" indica un error de calculo o de formato en la evaluacion; no debe usarse como referencia.
- **Degradacion severa en la variante Neutrino:** ARC-C cae a 23,12%, GPQA-D a 27,78%, BFCL a 0,00% y Coherency-v2 a 3/64. La cuantizacion ternaria de 3,03x destruye capacidades clave; solo es recomendable para tareas muy acotadas o como experimento.
- **Idiomas no declarados:** la etiqueta de idiomas esta vacia en el Hub. Aunque el nombre y las pruebas sugieren ingles como idioma principal, no hay confirmacion para otros idiomas. No se recomienda su uso en produccion multilingue sin evaluacion previa.
- **Licencia y trazabilidad:** Apache 2.0 facilita uso comercial, pero la cadena de modelos (Qwen 3.5 -> Qwen3.8-9B-Distill -> Temple v1 -> Temple v2) puede tener restricciones adicionales heredadas del modelo base, no documentadas aqui; conviene revisar las licencias de los ancestros.
- **Riesgo de alucinacion:** no se publica ninguna evaluacion de fidelidad o tasa de alucinacion; los scores de IFEval (81,5%) y HumanEval+ (73,2%) indican buen seguimiento de instrucciones y codigo, pero no son garantia de precision factual.
- **Dependencias no estandar:** los sidecars Engram v2, KV-QAT, WS-Loop y DFlash-2 requieren codigo de inferencia especifico que el autor no documenta publicamente en la model card; cargar solo `AutoModelForCausalLM` de `transformers` puede no reproducir los resultados reportados.
- **Contexto largo:** el limite real no esta escrito; 16K es la ventana de pruebas, no una especificacion. Superarlo puede degradar la calidad sin aviso.
- **Sin GGUF ni kernels documentados:** no es directamente desplegable en llama.cpp u Ollama sin conversion; la variante NVFP4 exige GPUs compatibles.
- **Metricas en NLL internas:** muchas de las "palancas" verificadas usan NLL en held-out del propio autor, no benchmarks publicos, lo que limita la comparabilidad.

## Enlaces

- Hugging Face: https://huggingface.co/LeonidasTGBU/Temple-Tiny-Q389B-Complete
- Modelo base: https://huggingface.co/empero-ai/Qwen3.8-9B-Distill
- Modelo padre v1: https://huggingface.co/LeonidasTGBU/Temple-Tiny-Q389B-Complete (referenciado en la model card con sha=630337827899)
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion proporcionada.

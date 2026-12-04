# litillabs/LiTiL-One-FP8

## Resumen

LiTiL One FP8 es la versión cuantizada en FP8 de LiTiL One, un modelo denso de 27 781 millones de parámetros (27B) desarrollado por LiTiL Labs y especializado en tareas legales: contratos, redlining, razonamiento jurídico y flujos agénticos con tool calling. Está construido sobre la arquitectura Qwen3.5 (`Qwen3_5ForConditionalGeneration`), incluye componentes de visión y una ventana de contexto de 256K tokens, lo que permite procesar contratos completos y expedientes extensos sin truncar.

El modelo se posiciona explícitamente como un "Pareto frontier contracts model" que puede ejecutarse en hardware propio: los pesos FP8 ocupan 30,9 GB y caben en una sola GPU H100, H200 o B300, eliminando el coste por token de las API y manteniendo los documentos del cliente dentro de la red de la organización. Según la model card, en una B300 con SGLang y Multi-Token Prediction sostiene entre 149 y 167 tok/s por petición en seis flujos simultáneos de contexto cercano a 256K, y 291 tok/s en un único flujo tras el prefill.

Su relevancia actual radica en que, con solo 27B parámetros, supera a modelos frontera mucho mayores en benchmarks legales específicos (Harvey task all-pass 13,3% frente a 12,9% de Kimi K3 y 9,2% de Claude Opus 5.5) y se distribuye con licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso basado en Qwen3.5 (`Qwen3_5ForConditionalGeneration`), con componentes de visión |
| Parametros totales | 27 781 427 952 (27B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 262 144 tokens (256K) |
| Tipos de cuantizacion | FP8 E4M3FN con bloques de pesos de 128×128, `weight_scale_inv` en FP32 y escalado dinámico de activaciones; también existe BF16 y GGUF (Q4_K_M, BF16, F16 para visión) en repositorios separados |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (FP8) |

## Arquitectura y entrenamiento

LiTiL One es un transformer denso de 27B parámetros derivado de la familia Qwen3.5, con torre de visión integrada que habilita la modalidad image-text-to-text. La model card no detalla el número de tokens de entrenamiento ni la composición exacta del dataset; sí indica que el modelo está orientado a contratos y razonamiento legal, con soporte de tool calling, modo agéntico y contexto largo. No se especifica en la información disponible si hubo RLHF, DPO u otras fases de alineamiento, ni innovaciones de atención más allá de lo que aporta la arquitectura base.

La versión FP8 aplica cuantización fina con bloques de 128×128 en pesos, escalas inversas en FP32 y escalado dinámico de activaciones, manteniendo tokenizer, chat template y componentes de visión intactos. La cuantización se lee automáticamente de `config.json`, por lo que no debe re-cuantizarse al arrancar. El checkpoint conserva las exclusiones de capas del `Qwen3.8-27B-FP8` oficial. En serving, la model card menciona Multi-Token Prediction (MTP) como técnica para aumentar el throughput en SGLang.

## Capacidades

- Generación de texto y razonamiento jurídico sobre contratos, cláusulas y expedientes.
- Análisis y redlining de contratos comerciales, con puntuación alta en preservación de términos acordados (87,21% del peso positivo del rubric en ContractBench).
- Procesamiento de imágenes y documentos escaneados gracias a la torre de visión (pipeline image-text-to-text).
- Tool calling y function calling, con parser `qwen3_coder` en SGLang y `--enable-auto-tool-choice` en vLLM.
- Flujos agénticos multi-paso y razonamiento encadenado (etiquetas think, con parser `qwen3`).
- Contexto largo de 256K tokens para contratos completos, due diligence y conversaciones multi-turno extensas.
- Capacidades multilingües limitadas: la model card solo declara inglés.

## Casos de uso

- Revisión de contratos en despachos: el modelo puede cargar un contrato completo de cientos de páginas en su ventana de 256K y señalar cláusulas de riesgo, obligaciones y plazos sin fragmentar el documento.
- Redlining automatizado: genera propuestas de modificación y escalado de cláusulas, con un rendimiento medido de 54,29% en ContractBench, adecuado como primera pasada que el abogado revisa.
- Despliegue soberano en banca o seguros: los pesos FP8 caben en una H100/H200/B300 dentro del VPC, de modo que ningún documento del cliente sale de la red y se elimina el coste por token de API.
- Asistente agéntico de due diligence: con tool calling puede consultar repositorios documentales, extraer datos de contratos y encadenar pasos de verificación en un pipeline multi-etapa.
- Extracción de datos de documentos escaneados: la torre de visión permite procesar PDFs y facturas como imagen-texto y devolver campos estructurados.
- Servicio de alta concurrencia en firma legal: con SGLang y MTP en una B300 sostiene seis flujos simultáneos de contexto casi completo a 149–167 tok/s por petición, suficiente para un equipo de abogados trabajando en paralelo.
- Automatización de continuidad de asuntos: aunque su puntuación en LegalReasonBench es moderada (34,58%), puede usarse para resumir el estado de un expediente y proponer siguientes pasos con revisión humana.

## Benchmarks y rendimiento

| Benchmark y metrica | Ambito | LiTiL One (27B) | Referencias |
|---|---|---|---|
| Harvey — Task All-Pass | 498 tareas de contratos (100% criterios) | 13,3% | Kimi K3 12,9% · Opus 5.5 9,2% · GPT-6 Astra 7,1% · Fable 5.1 6,7% · GPT-6 Luna 4,2% |
| Harvey — Criterion Pass | 498 tareas (media de dos jueces) | 91,2% | Kimi K3 93,5% · GPT-6 Astra 91,7% · Opus 5.5 89,8% · GPT-6 Luna 88,3% |
| ContractBench | Redlining comercial y escalado | 54,29% | Opus 5.5 57,98% · Kimi K3 57,37% · Gemini 3.8 Flash 54,81% · GLM-5.3 54,76% · DeepSeek V4 Pro 47,87% · GPT-6 Astra 45,85% |
| LegalBench — Contracts | 87 categorías de contratos | 87,9% | No disponible para el resto de modelos en la información proporcionada |
| LegalBench — Overall | 161 categorías legales | 85,6% | Fable 5.1 88,5% · GPT-6 Astra 87,1% · Opus 5.5 87,0% · Kimi K3 86,2% · GPT-5.6 Luna 84,0% |
| LegalReasonBench | Razonamiento en asuntos en curso | 34,58% | Fable 5.1 50,60% · Opus 5.5 46,50% · Gemini 3.8 Flash 39,60% · GPT-6 Astra 39,50% · GPT-6 Sol 31,90% |

Rendimiento de serving declarado: 291 tok/s en un único flujo tras prefill y 149–167 tok/s por petición en seis flujos simultáneos de contexto cercano a 256K, con 2,3–3,1 s de time to first token, sobre una NVIDIA B300 con SGLang y MTP.

## Requisitos de hardware

- VRAM estimada: 30,9 GB solo para pesos FP8; el repo completo ocupa 30,9 GB. Hay que añadir memoria para KV cache de contexto largo, por lo que para 256K conviene una GPU de 80 GB o más.
- GPU recomendadas: H100, H200 o B300 para serving empresarial con SGLang o vLLM; la model card cita explícitamente una sola H100/H200/B300.
- GPU de consumo: la versión FP8 requiere GPUs NVIDIA con soporte FP8 (Ada, Hopper o Blackwell), por lo que una RTX 4090 (24 GB) no basta para los pesos FP8 completos. Para equipos de consumo la alternativa es el repositorio GGUF (Q4_K_M de 16,5 GB), que cabe en 24–32 GB de VRAM o en un Mac con 32 GB o más.
- Opciones de despliegue: SGLang v0.5.19+ (recomendado), vLLM con soporte de `Qwen3_5ForConditionalGeneration` y Transformers >= 5.8.0; llama.cpp, Ollama o LM Studio para la variante GGUF.
- Latencia y throughput: 2,3–3,1 s de TTFT y 149–167 tok/s por petición en seis flujos concurrentes de 256K sobre B300; 291 tok/s en un único flujo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Harvey task all-pass | ContractBench | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| LiTiL One FP8 | 27B (denso) | 256K | 13,3% | 54,29% | Apache 2.0 | Pesos abiertos en HF (BF16, FP8, GGUF) |
| Kimi K3 | No disponible | No disponible | 12,9% | 57,37% | No disponible | No disponible |
| Claude Opus 5.5 | No disponible | No disponible | 9,2% | 57,98% | Propietaria | API |
| GPT-6 Astra | No disponible | No disponible | 7,1% | 45,85% | Propietaria | API |
| DeepSeek V4 Pro | No disponible | No disponible | No disponible | 47,87% | No disponible | No disponible |

La model card afirma que ningún modelo abierto de menos de 300B supera a LiTiL One en task all-pass del benchmark de Harvey, lo que lo sitúa en la frontera de Pareto tamaño-rendimiento para tareas de contratos. Los datos de parámetros y contexto de los modelos comparados no se detallan en la información proporcionada.

## Limitaciones y advertencias

- Solo declara inglés; no hay evidencia de rendimiento en castellano ni en otros idiomas.
- El rendimiento en razonamiento legal continuado es notablemente inferior al de modelos frontera: 34,58% en LegalReasonBench frente a 50,60% de Fable 5.1, por lo que no es adecuado como sustituto de criterio jurídico en asuntos complejos.
- Riesgo de alucinación inherente a los modelos generativos; en dominio legal cualquier salida debe revisarse por un profesional antes de usarse.
- La model card no documenta sesgos conocidos ni evaluaciones de seguridad; se desconoce el comportamiento fuera del dominio de contratos.
- El contexto de 256K exige memoria de KV cache considerable; en GPUs de 24 GB solo es viable la variante GGUF cuantizada y con contexto reducido.
- La cuantización FP8 no debe re-cuantizarse al arrancar; hacerlo puede degradar la calidad o romper la carga.
- Aunque la licencia es Apache 2.0, conviene verificar las obligaciones derivadas del modelo base Qwen3.5 y de los componentes de visión antes de un despliegue comercial.
- El repositorio tiene muy pocas descargas (3) y ningún like en el momento de la consulta, lo que limita la validación independiente de los resultados declarados.

## Enlaces

- Hugging Face (FP8): https://huggingface.co/litillabs/LiTiL-One-FP8
- Hugging Face (BF16): https://huggingface.co/litillabs/LiTiL-One
- Hugging Face (GGUF): https://huggingface.co/litillabs/LiTiL-One-GGUF
- Colección LiTiL One: https://huggingface.co/collections/litillabs/litil-one-6b0dc11db79effee35b728f6
- Release paper: https://litil.ai/litil-one
- Contacto LiTiL Labs: https://litil.ai/contact

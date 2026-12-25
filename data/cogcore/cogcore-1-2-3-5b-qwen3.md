# cogcore/CogCore-1.2-3.5B-Qwen3

## Resumen

CogCore-1.2-3.5B-Qwen3 es un modelo de lenguaje derivado de Qwen/Qwen3-4B mediante poda uniforme de las capas MLP (-21,1 % de parametros), quedando en 3,46B parametros. Lo desarrolla cogcore, un proyecto centrado en lo que denomina "cognitive core": modelos compactos orientados a razonamiento con recuperacion (RAG), preguntas multi-salto, absteccion calibrada y dominios regulados como legal y medico. Se distribuye con licencia Apache 2.0 y en dos formatos: safetensors BF16 (6,45 GiB) y un GGUF Q4_K_M de 2,01 GiB listo para llama.cpp y Ollama.

La propuesta del modelo no es superar a los grandes en conocimiento cerrado (de hecho, cae en TriviaQA y NaturalQuestions frente al Qwen3-4B base), sino mejorar el comportamiento cuando hay contexto aportado: sube LegalQA F1 de 14,6 % a 40,0 %, PubMedQA de 29,0 % a 76,3 % y 2Wiki multi-hop de 0,0 % a 21,5 % F1, manteniendo una tasa de falsa absteccion del 5,3 %. Es relevante ahora porque demuestra que una poda agresiva combinada con calibracion sobre documentos reales puede producir un modelo de 3,5B ejecutable en un portatil con buen comportamiento en tareas de evidencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, Qwen3ForCausalLM con GQA (drop-in compatible) |
| Parametros totales | 3.456.237.056 (3,46B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | Nativa de Qwen3-4B; el ejemplo de despliegue usa --max-model-len 8192. No se especifica un contexto maximo propio del modelo |
| Tipos de cuantizacion | Q4_K_M GGUF incluido (2,01 GiB); BF16 safetensors (6,45 GiB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) y GGUF (Q4_K_M) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B (4,02B parametros) y aplica una poda uniforme de capas MLP alineada a 128 (-21,1 %), lo que reduce el total a 3,46B manteniendo la arquitectura GQA original y el soporte nativo en llama.cpp y Ollama. Sobre esa base se aplica una calibracion conjunta ("balanced joint") de multi-hop y de grounding sobre documentos reales, junto con un merge lineal de pesos 50/50 respecto a CogCore-1.1-3.5B-Qwen3-Cal. No se detalla en la informacion disponible el numero de tokens de entrenamiento ni la composicion del dataset.

Como innovaciones tecnicas destacables, el proyecto introduce modulos `.kvcart` (compresion de contexto tipo KV-cartridge con paginacion en disco), que permiten reducir el contexto de un documento largo (~8.924 tokens por filing) a 256 tokens (72 MB) con 33,5 ms de TTFT (22,1x mas rapido que ICL completo) y 16x menos memoria que un Prefix KV sin comprimir (1.146 MB). Tambien define un bucle multi-hop explicito con etiquetas think, busqueda y devolucion de resultados para razonamiento iterativo. No se menciona uso de RLHF o DPO.

## Capacidades

- Generacion de texto y respuesta a preguntas con contexto aportado (grounded QA).
- Razonamiento multi-salto mediante un bucle explicito de think, busqueda y resultado, con mejora de RA-F1 de 44,0 % a 46,0 % (n=400).
- Absteccion calibrada: devuelve "Insufficient evidence to answer" cuando el contexto es insuficiente o contradictorio, con 5,3 % de falsa absteccion en AbstentionBench y 75,0 % de override en FaithEval-CF.
- Razonamiento numerico y financiero paso a paso si se indica en el prompt (mejora significativa sobre el prompt por defecto).
- Manejo de conflictos de informacion en contexto (ClashEval 38,3 %).
- Dominios especializados: legal (LegalQA F1 40,0 %) y biomedico (PubMedQA 76,3 %).
- Soporte de contextos largos via modulos .kvcart y RAG textual.
- No se documenta soporte de tool calling, function calling, agentes autonomos, vision ni audio en la informacion disponible.

## Casos de uso

- Atencion al cliente con base documental: el modelo responde solo con el contexto proporcionado y devuelve una respuesta de absteccion explicita cuando no hay evidencia, lo que reduce respuestas inventadas en consultas de politicas o condiciones contractuales.
- Asistencia legal de primera linea: con LegalQA F1 de 40,0 % y 0 % de override en FaithEval-CF, es adecuado para extraer clausulas y detectar contradicciones en contratos antes de revision humana.
- Soporte a literatura biomedica: PubMedQA de 76,3 % lo hace util para resumir y responder preguntas sobre articulos o fichas tecnicas con evidencia citada.
- RAG sobre informes financieros largos: el modulo .kvcart comprime filings de ~8.900 tokens a 256 tokens con 33,5 ms de TTFT, permitiendo consultas rapidas sobre SEC filings en hardware modesto.
- Ejecucion local en portatil: el GGUF Q4_K_M de 2,01 GiB funciona en CPU con llama-cli (107,8 t/s de prompt y 17,2 t/s de generacion), util para prototipos sin GPU.
- Pipelines de verificacion de hechos y control de calidad: la absteccion calibrada (5,3 % de falsa absteccion) permite filtrar automaticamente respuestas sin evidencia suficiente antes de publicarlas.
- Evaluacion de conflicto documental: ClashEval de 38,3 % con 7,7 % de override lo hace apropiado para detectar discrepancias entre versiones de un mismo documento.

## Benchmarks y rendimiento

| Modelo | LegalQA (y/n / F1) | FE-CF (Ovr) | FE-Inc | FE-Unans | Clash (Ovr) | PubMedQA | AbstBench | 2Wiki F1 | MuSiQue F1 | FinBench |
|---|---|---|---|---|---|---|---|---|---|---|
| Qwen3-4B Base | 57,5 % / 14,6 % | 67,5 % (0 %) | 10,5 % | 44,0 % | 33,7 % (10,3 %) | 29,0 % | 64,7 % (FA 0,7 %) | 0,0 % | 0,0 % | 58,0 % |
| CogCore-1.1-3.5B-Cal | 46,2 % / 13,3 % | 73,0 % (0 %) | 34,5 % | 59,0 % | 34,7 % (9,0 %) | 77,3 % | 69,0 % (FA 9,3 %) | 17,9 % | 8,7 % | 48,0 % |
| CogCore-1.2-3.5B-Qwen3 | 40,0 % / 40,0 % | 75,0 % (0 %) | 31,5 % | 59,0 % | 38,3 % (7,7 %) | 76,3 % | 67,3 % (FA 5,3 %) | 21,5 % | 8,0 % | 25,3 % |

Otros datos reportados: TriviaQA 7,0 % y NaturalQuestions 2,3 % en modo closed-book (frente a 30,3 % y 10,0 % del Qwen3-4B base); 2Wiki EM 19,7 % y F1 21,5 %; RA-F1 46,0 % (n=400); en contexto largo .kvcart (3 SEC filings, ~8.924 tokens, n=18), 50,0 % de precision con 33,5 ms de TTFT y 100,0 % de absteccion OOD. FinBench se mide con el prompt por defecto sin CoT, que penaliza el resultado.

## Requisitos de hardware

- VRAM estimada: ~7 GiB en BF16 para inferencia; ~2,5-3 GiB con Q4_K_M.
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas (RTX 3060 12 GB, RTX 4070, RTX 4090); en servidor, A100 o H100 para mayor throughput con vLLM.
- Cabe en GPU consumer: si, en tarjetas de 8 GB o superiores con cuantizacion Q4_K_M; en BF16 requiere 8-10 GB.
- Opciones de despliegue: llama.cpp (GGUF Q4_K_M), Ollama, transformers, vLLM (--max-model-len 8192), y CLI/MCP propios de cogcore.
- Rendimiento en CPU: 107,8 t/s de prompt y 17,2 t/s de generacion con llama-cli sobre Q4_K_M.
- Contexto largo: los modulos .kvcart reducen el consumo a 72 MB por documento de ~8.900 tokens, con 33,5 ms de TTFT.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CogCore-1.2-3.5B-Qwen3 | 3,46B | ~8192 (ejemplo) | PubMedQA 76,3 %; LegalQA F1 40,0 %; 2Wiki F1 21,5 % | Apache 2.0 | Hugging Face, GGUF incluido |
| Qwen3-4B (base) | 4,02B | Nativo Qwen3 | PubMedQA 29,0 %; LegalQA F1 14,6 %; 2Wiki F1 0,0 % | Apache 2.0 | Hugging Face |
| CogCore-1.1-3.5B-Qwen3-Cal | 3,46B | ~8192 (ejemplo) | PubMedQA 77,3 %; LegalQA F1 13,3 %; 2Wiki F1 17,9 % | Apache 2.0 | Hugging Face |
| CogCore-1.2-7.2B-Qwen3.5-Compact | No disponible | No disponible | FinBench CoT 55,3 % | No disponible | Hugging Face (cogcore) |

## Limitaciones y advertencias

- Conocimiento cerrado muy degradado: TriviaQA 7,0 % y NaturalQuestions 2,3 %, frente a 30,3 % y 10,0 % del base. No es adecuado para preguntas factuales sin contexto.
- FinBench cae a 25,3 % con el prompt por defecto; requiere instruccion explicita de CoT para aritmetica financiera multi-paso.
- Solo ingles: no hay soporte multilingue declarado.
- Los modulos .kvcart requieren un estudio previo por documento; para preguntas ad-hoc sobre PDFs largos hay que combinarlo con RAG textual.
- La poda del 21,1 % de las capas MLP puede afectar a capacidades no medidas en la evaluacion publicada.
- Riesgo de alucinacion: aunque la absteccion esta calibrada, el modelo puede responder de forma incorrecta cuando el contexto es ambiguo; se recomienda el prompt de grounding con instruccion de absteccion.
- No se documenta soporte de tool calling ni de agentes, lo que limita su uso en pipelines con llamadas a funciones.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, por lo que no hay validacion independiente de la comunidad.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3-4B.

## Enlaces

- Hugging Face: https://huggingface.co/cogcore/CogCore-1.2-3.5B-Qwen3
- Repositorio GitHub: https://github.com/cogcore-org/cognitive-core
- Informe tecnico v1.2 (PDF): https://github.com/cogcore-org/cognitive-core/blob/v1.2.0/docs/Cognitive_Core_v1.2_Technical_Report.pdf
- Informe tecnico v1.1 (PDF): https://github.com/cogcore-org/cognitive-core/blob/v1.1.0/docs/Cognitive_Core_v1.1_Technical_Report.pdf
- Todos los modelos Cognitive Core: https://huggingface.co/cogcore
- Modelo predecesor: https://huggingface.co/cogcore/CogCore-1.1-3.5B-Qwen3-Cal
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B

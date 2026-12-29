# MudraForge/law2code-NeuSym-MuStage-Parser-F1

## Resumen

MudraForge/law2code-NeuSym-MuStage-Parser-F1 es un modelo de clasificación de tokens (token-classification) orientado al análisis estructural de texto estatutario en inglés. Forma parte del pipeline neuro-simbólico `law2code` de MudraForge, cuyo objetivo es convertir prosa legal (bare-act) en representaciones AST ejecutables sobre la máquina virtual USVM (Universal Statutory Virtual Machine). El checkpoint distribuido es un modelo destilado por destilación de conocimiento desde ModernBERT-base (149M parámetros) hacia MiniLM-L6/L12-H384 (22-33M parámetros) en formato ONNX INT8.

El modelo no es un generador de texto: emite etiquetas cerradas y límites de span sobre el texto de entrada, sin capacidad de inventar contenido. Su función dentro del pipeline es la percepción estructural de estatutos, que después se post-procesa mediante `DeferredSpanPool` y reglas deterministas de estructura de oración para producir AST sin pérdidas. Es relevante para desarrolladores que trabajen en legal-tech, rules-as-code o agentes que necesiten razonar sobre normativa de forma verificable y ejecutable en CPU o navegador.

El modelo está en desarrollo activo y es de nicho: no está pensado como NER generalista ni como chatbot legal autónomo. El repositorio pesa 0,2 GB e incluye pesos ONNX, vocabulario y manifiestos de tensores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder bidireccional (MiniLM-L6/L12-H384 destilado desde ModernBERT-base) con cabezas de clasificación cerrada y biaffine para spans |
| Parametros totales | 22-33 M (según variante MiniLM-L6/L12-H384) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 (ONNX) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (weights/*.onnx) + vocab.txt |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura encoder bidireccional basada en MiniLM-L6/L12-H384, obtenida mediante destilación de conocimiento desde ModernBERT-base (149M parámetros). A diferencia de la destilación de LLM generativos, que entrena un decoder autorregresivo para imitar texto libre, la destilación de encoder aquí produce representaciones bidireccionales de token/span que alimentan cabezas de clasificación cerrada y cabezas biaffine de delimitación de spans. El resultado son modelos que no pueden generar ni inventar texto: solo emiten etiquetas deterministas y límites de caracteres sobre la entrada exacta.

El entrenamiento se apoya en los papers referenciados en los tags (arXiv:2103.03198 sobre Catala, arXiv:2412.13663 sobre ModernBERT, arXiv:2002.10957 sobre MiniLM, arXiv:1503.02531 y arXiv:1611.01734 sobre destilación). No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. El modelo anterior en PyTorch (stage1_micro_*.pt) usaba Proto-CBM, pero la información proporcionada se corta en ese punto.

## Capacidades

- Clasificación de tokens y extracción de spans sobre prosa estatutaria en inglés.
- Detección de elementos estructurales legales (secciones, cláusulas, precondiciones de elegibilidad, carve-outs, deberes procedimentales) como etiquetas cerradas.
- Emisión de límites de caracteres para cada span detectado, sin generación de texto libre.
- Inferencia en CPU y en navegador mediante ONNX en runtime Node.js/WebAssembly (zero-Python, zero-regex).
- Integración en pipeline neuro-simbólico con `DeferredSpanPool` para post-procesado determinista a AST sin pérdidas.
- Soporte para compilación a Catala Literate (.catala_en) como destino de representación.
- No soporta tool calling, function calling, agentes autónomos, razonamiento multi-paso, visión ni audio.
- No es multilingüe: solo inglés.

## Casos de uso

- Análisis estructural de estatutos fiscales: el modelo identifica tasas, umbrales y bases imponibles en el texto bare-act y los entrega como spans etiquetados que el pipeline convierte en reglas AST ejecutables en USVM.
- Verificación de elegibilidad en agentes legales: tras la extracción, un agente puede invocar la AST compilada para comprobar precondiciones y devolver resultados como `isAuthorizedToDisburse: false` sin alucinación de números.
- Extracción de carve-outs y excepciones: el modelo marca cláusulas de exclusión con límites exactos, permitiendo construir lógica de precedencia y default logic al estilo Catala sin revisión manual exhaustiva.
- Conformidad normativa en pipelines CI/CD: el modelo se integra como paso de percepción en flujos de revisión de normativa tributaria o regulatoria, procesando secciones nuevas sin intervención humana en la fase de etiquetado.
- Generación de representaciones Catala: los spans etiquetados se traducen a `.catala_en` para auditoría formal y ejecución verificable, apoyando equipos de legal-tech que quieran automatizar la formalización.
- Despliegue en navegador o entornos sin GPU: al ser ONNX INT8 de 22-33 MB, puede ejecutarse en WebAssembly en el cliente para demos interactivas de análisis legal en un studio.
- Construcción de bases de conocimiento jurídicas: los spans se enlazan con `okf.json` y bindings `XREF` para resolver referencias entre estatutos y mantener metadatos temporales (`validFrom`, supersession).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 0,2 GB en INT8; el modelo puede ejecutarse en CPU sin GPU dedicada.
- GPU recomendadas: no requiere GPU; puede ejecutarse en cualquier CPU moderna y en navegador mediante WebAssembly.
- ¿Cabe en GPU consumer? Sí; el tamaño de 22-33 MB INT8 lo hace apto para cualquier GPU consumer, aunque no necesita ninguna.
- Opciones de despliegue: runtime propio de MudraForge en Node.js/WebAssembly (zero-Python, zero-regex); ONNX Runtime; el studio interactivo está alojado como Hugging Face Space. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MudraForge law2code-NeuSym-MuStage-Parser-F1 | 22-33 M (INT8) | no disponible | Token classification para análisis de estatutos | Apache 2.0 | Hugging Face, ONNX |
| MiniLM-L6/L12-H384 | 22-33 M | 512 tokens (típico) | Embeddings / clasificación general | Apache 2.0 | Hugging Face |
| ModernBERT-base | 149 M | 8192 tokens (típico) | Clasificación/embeddings general | Apache 2.0 | Hugging Face |
| Catala (compilador) | no aplica | no aplica | Formalización legal manual | Apache 2.0 | GitHub |

No se dispone de comparativas de rendimiento publicadas entre este modelo y alternativas de la misma categoría (NER legal generalista) en la información proporcionada.

## Limitaciones y advertencias

- Construido exclusivamente para texto legal en inglés; no soporta otros idiomas.
- El modelo por sí solo no produce AST: requiere el post-procesado determinista `DeferredSpanPool` y las invariantes de estructura de oración del pipeline para resultados sin pérdidas.
- Es un modelo de nicho: no sirve como NER generalista, chatbot legal ni calculadora fiscal autónoma.
- No puede generar texto ni inventar fechas o reglas externas; las citas externas quedan como `unresolvedExternals[]`.
- El desarrollo es continuo y los checkpoints se actualizan sobre `main`; no hay garantía de estabilidad entre versiones más allá de los tags de Git.
- Puede funcionar sobre políticas empresariales estructuradas en inglés, pero la efectividad en prosa no estatutaria no está garantizada.
- Sesgos, riesgo de alucinación y comportamiento en dominio fuera de distribución no están documentados en la información disponible.
- El runtime de pipeline Node.js/WebAssembly y `@mudraforge/statutory` aún no están publicados íntegramente, lo que limita el uso productivo del checkpoint aislado.

## Enlaces

- [Hugging Face: MudraForge/law2code-NeuSym-MuStage-Parser-F1](https://huggingface.co/MudraForge/law2code-NeuSym-MuStage-Parser-F1)
- [Studio interactivo (Space)](https://huggingface.co/spaces/yamero999/law2code)
- [Paper Catala (arXiv:2103.03198)](https://arxiv.org/abs/2103.03198)
- [Paper ModernBERT (arXiv:2412.13663)](https://arxiv.org/abs/2412.13663)
- [Paper MiniLM (arXiv:2002.10957)](https://arxiv.org/abs/2002.10957)
- [Paper destilación Hinton et al. (arXiv:1503.02531)](https://arxiv.org/abs/1503.02531)
- [Paper destilación span (arXiv:1611.01734)](https://arxiv.org/abs/1611.01734)

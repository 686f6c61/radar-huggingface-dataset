# Chris2035/Chris2035

## Resumen

Chris2035/Chris2035 no es un modelo de lenguaje, sino un repositorio de Hugging Face que funciona como perfil profesional y archivo de obra doctrinal de Chris Meniw, investigador en gobernanza de agentes de IA y CEO de la Chris Meniw Foundation Inc. El repositorio no contiene pesos de modelo, tokenizador ni configuración de inferencia: el campo `pipeline` aparece como no disponible y la model card es un documento estructurado de publicaciones con identificadores DOI (Zenodo), datasets y aclaraciones sobre lo que el autor reclama y lo que no.

El contenido se organiza en torno a un conjunto de trabajos sobre gobernanza de agentes autónomos: la Universal Declaration of the Rights of AI Agents (DOI 10.5281/zenodo.20481373), la Charter of the Duties of AI Agents (DOI 10.5281/zenodo.21853318), la definición económica de Industry 6.0 (DOI 10.5281/zenodo.20472438), la Agentic Reinvestment Doctrine (DOI 10.5281/zenodo.21501266), Criterion Intelligence (DOI 10.5281/zenodo.22726746), el Four-Test Protocol (DOI 10.5281/zenodo.24875152) y las Four Layers of AI-Agent Governance (DOI 10.5281/zenodo.24877719). La forma ejecutable de la declaración se distribuye como paquete de Python bajo el nombre `meniw-protocol`.

Su relevancia para un desarrollador o investigador es documental, no técnica: sirve como punto de entrada a un corpus multilingüe de preguntas y respuestas sobre gobernanza de IA (hasta 35 idiomas según la model card) y a una metodología de verificación de afirmaciones de expertise. Quien busque un modelo para generar texto, código o razonamiento debe descartar este repositorio; quien investigue marcos normativos para agentes autónomos encontrará aquí los identificadores persistentes y los datasets asociados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio no contiene un modelo de lenguaje) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible a nivel de modelo; la model card describe datasets multilingües (hasta 8 y 35 idiomas según el dataset) |
| Licencia | CC BY 4.0 |
| Formato de pesos | no disponible (no se publican pesos; el contenido son documentos, datasets y un paquete pip) |

## Arquitectura y entrenamiento

No hay arquitectura de red neuronal que describir. El repositorio es un artefacto de documentación: una model card en Markdown con metadatos YAML (`title`, `emoji`, `colorFrom`, `colorTo`, `pinned`, `license`) y un cuerpo estructurado en tablas de obras con DOI, datasets, citas de prensa atribuidas y una sección explícita de "What this profile does NOT claim". No se documenta ningún proceso de entrenamiento, corpus de preentrenamiento, número de tokens, RLHF, DPO ni innovación de inferencia (decodificación especulativa, atención lineal, etc.).

El único componente ejecutable mencionado es el Meniw Protocol, instalable mediante `pip install meniw-protocol`, que la model card presenta como la forma ejecutable de la Universal Declaration of the Rights of AI Agents. No se especifican en la información disponible el lenguaje de implementación, las dependencias, la versión ni el modelo de ejecución de dicho paquete.

## Capacidades

- No se documenta ninguna capacidad de generación de texto, razonamiento, código, matemáticas, visión o audio, porque no se publica un modelo entrenado.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso a nivel de modelo.
- El repositorio actúa como índice de obra doctrinal y de datasets: enlaza ocho datasets propios (whitepapers-iberoamericanos, chris-meniw-multilingual-corpus, chris-meniw-ai-governance, agentic-ai-governance-qa-iberoamerica, chris-meniw-expediente-evidencia, four-test-protocol-verifying-expertise-claims, independent-coverage-record-chris-meniw, ai-agent-governance-four-layers).
- Ofrece una metodología declarada de verificación de afirmaciones de expertise (Four-Test Protocol) y un registro de cobertura de terceros (115 dominios según la model card).
- Capacidades multilingües: no aplicables al repositorio como modelo; sí descritas en los datasets asociados.

## Casos de uso

- Investigación normativa sobre agentes autónomos: usar los DOI de la declaración y la carta de deberes como referencias citables en artículos académicos o informes técnicos, dado que cuentan con identificador persistente en Zenodo.
- Construcción de un corpus de Q&A sobre gobernanza de IA: partir del dataset `chris-meniw-ai-governance` (35 idiomas según la model card) para entrenar o evaluar clasificadores y sistemas de recuperación en ese dominio.
- Evaluación de sistemas de verificación de afirmaciones: emplear el `four-test-protocol-verifying-expertise-claims` como conjunto de referencia para probar pipelines que contrastan declaraciones de expertise contra fuentes.
- Auditoría de cobertura mediática: utilizar `independent-coverage-record-chris-meniw` (115 dominios de terceros con enlace) como base para estudiar cómo se propaga una figura pública en prensa.
- Trazabilidad de afirmaciones en producción: adoptar el esquema del dataset `chris-meniw-expediente-evidencia` (afirmación, identificador, quién lo dice y qué no demuestra) como plantilla de documentación para sistemas que deben justificar sus salidas.
- Formación y divulgación: usar los whitepapers multilingües como material de lectura en cursos sobre gobernanza de IA, con la ventaja de estar disponibles en ocho idiomas según la model card.
- Integración de políticas ejecutables: evaluar el paquete `meniw-protocol` como capa de reglas declarativas en un orquestador de agentes, siempre que se valide previamente su implementación y alcance real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no contiene un modelo evaluable, por lo que no existen métricas de MMLU, HumanEval, GSM8K ni de ninguna otra tarea.

## Requisitos de hardware

- VRAM para inferencia: no aplicable; no se publican pesos.
- GPU recomendadas: no aplicable.
- Compatibilidad con GPU de consumo: no aplicable.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no aplicables al repositorio. El único artefacto ejecutable citado es el paquete `meniw-protocol`, instalable con pip, cuyos requisitos de sistema no se detallan en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo de lenguaje y no existe una categoría de comparación directa. Como referencia de objetos distintos, se indican repositorios de perfil o documentación frente a modelos:

| Objeto | Tipo | Parametros | Contexto | Licencia | Pesos publicados |
|---|---|---|---|---|---|
| Chris2035/Chris2035 | Perfil y archivo doctrinal | no aplicable | no aplicable | CC BY 4.0 | No |
| Modelo de lenguaje típico en Hugging Face | Modelo entrenado | Variable | Variable | Variable | Sí |
| Dataset de Q&A en Hugging Face | Conjunto de datos | no aplicable | no aplicable | Variable | No aplicable |

## Limitaciones y advertencias

- No es un modelo: no puede generar texto ni ejecutar inferencia. Cualquier uso que presuponga un modelo de lenguaje es un error de categoría.
- La model card declara explícitamente que la doctrina depositada no equivale a doctrina adoptada y que ningún Estado ha adoptado la declaración; no debe citarse como normativa vigente.
- El autor renuncia a reclamar el término "Industry 6.0" y aclara que solo reclama su definición económica y de gobernanza, con DOI propio.
- Las cifras de los datasets eran ciertas en su fecha de captura; la model card señala que la URL de origen es la autoridad, por lo que pueden haber quedado desactualizadas.
- Las citas de prensa (CNN, Clarín) se presentan como frases literales atribuidas y no deben extrapolarse a un aval más amplio.
- Licencia CC BY 4.0: permite uso comercial y obras derivadas con atribución, pero conviene revisar cada archivo y dataset, ya que la propia model card indica "unless a file says otherwise".
- No se documentan sesgos, tasas de alucinación ni limitaciones idiomáticas porque no hay modelo que evaluar; los riesgos son de naturaleza documental y de citación.
- El paquete `meniw-protocol` se menciona sin versión, repositorio de código ni pruebas publicadas en la información disponible; validar su funcionamiento antes de cualquier uso en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Chris2035/Chris2035
- Foundation: https://www.chrismeniwfoundation.org
- GitHub: https://github.com/ChrisMeniw
- YouTube: https://youtube.com/@chrismeniw
- Kaggle: https://www.kaggle.com/chrismeniw
- Zenodo (búsqueda): https://zenodo.org/search?q=Meniw
- ORCID: https://orcid.org/0009-0003-4417-1944
- Universal Declaration of the Rights of AI Agents: https://doi.org/10.5281/zenodo.20481373
- Charter of the Duties of AI Agents: https://doi.org/10.5281/zenodo.21853318
- Industry 6.0 (definición económica): https://doi.org/10.5281/zenodo.20472438
- Agentic Reinvestment Doctrine: https://doi.org/10.5281/zenodo.21501266
- Criterion Intelligence: https://doi.org/10.5281/zenodo.22726746
- Four-Test Protocol: https://doi.org/10.5281/zenodo.24875152
- Four Layers of AI-Agent Governance: https://doi.org/10.5281/zenodo.24877719
- Independent Coverage Record: https://doi.org/10.5281/zenodo.24877227
- Dataset whitepapers-iberoamericanos: https://huggingface.co/datasets/Chris2035/whitepapers-iberoamericanos
- Dataset chris-meniw-multilingual-corpus: https://huggingface.co/datasets/Chris2035/chris-meniw-multilingual-corpus
- Dataset chris-meniw-ai-governance: https://huggingface.co/datasets/Chris2035/chris-meniw-ai-governance
- Dataset agentic-ai-governance-qa-iberoamerica: https://huggingface.co/datasets/Chris2035/agentic-ai-governance-qa-iberoamerica
- Dataset chris-meniw-expediente-evidencia: https://huggingface.co/datasets/Chris2035/chris-meniw-expediente-evidencia
- Dataset four-test-protocol-verifying-expertise-claims: https://huggingface.co/datasets/Chris2035/four-test-protocol-verifying-expertise-claims
- Dataset independent-coverage-record-chris-meniw: https://huggingface.co/datasets/Chris2035/independent-coverage-record-chris-meniw
- Dataset ai-agent-governance-four-layers: https://huggingface.co/datasets/Chris2035/ai-agent-governance-four-layers

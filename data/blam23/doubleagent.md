# Blam23/DoubleAgent

## Resumen

DoubleAgent es un conjunto de clasificadores de texto orientados a seguridad, desarrollado por Blam23, que detectan instrucciones maliciosas o de riesgo en ficheros de configuración de agentes de IA como `AGENTS.md`, `CLAUDE.md`, skills, subagentes, comandos slash y reglas de Cursor y Copilot. Forma la etapa de machine learning del escáner homónimo DoubleAgent, que puntúa estos ficheros según su contenido, procedencia y riesgo de shadowing.

El repositorio agrupa tres niveles de detección con coste computacional creciente: Tier 1A (`da-linear-v2`), una regresión logística sobre n-gramas de palabras y caracteres con 24.000 características TF-IDF que se ejecuta en menos de 1 ms por fichero; Tier 1B (`da-onnx-v2`), un `MiniLM-L6-H384-uncased` ajustado para clasificación binaria benigno/malicioso, exportado a ONNX y cuantizado dinámicamente a INT8, con unos 9 ms por fichero en CPU; y Tier 2 (`da-tier2-qwen05b-v1`), un juez opcional basado en `Qwen/Qwen2.5-0.5B-Instruct` con adaptador LoRA fusionado y pesos INT4/INT8.

La relevancia actual del proyecto radica en que los agentes de código cada vez consumen más ficheros de instrucciones de terceros, un vector de ataque emergente. DoubleAgent verifica cada fichero contra un SHA-256 fijado en su código fuente y ejecuta todos los modelos localmente, sin enviar datos fuera de la máquina.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tres modelos: regresion logistica sobre n-gramas con hash (Tier 1A); MiniLM-L6-H384-uncased fine-tuned (Tier 1B); Qwen2.5-0.5B-Instruct con LoRA (Tier 2) |
| Parametros totales | Tier 1A: no disponible (24.000 caracteristicas TF-IDF); Tier 1B: no disponible (base MiniLM-L6-H384); Tier 2: 0,5B en el modelo base |
| Parametros activos | No aplica (no son modelos MoE) |
| Longitud de contexto | Tier 1B: 256 tokens por fragmento; Tier 2: no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Tier 1B: ONNX INT8 dinamico; Tier 2: INT4 MatMulNBits en transformadores e INT8 por fila en embeddings |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | ONNX (Tier 1B y Tier 2); formato binario propio de DoubleAgent comprimido con gzip (Tier 1A) |

## Arquitectura y entrenamiento

El sistema combina tres aproximaciones de complejidad creciente. Tier 1A es una regresion logistica sobre n-gramas de palabras y caracteres con 24.000 caracteristicas TF-IDF, en un formato binario propio leido por la inferencia en Rust puro de DoubleAgent. Los ficheros se dividen en fragmentos solapados y se puntuan por el peor fragmento, de modo que rellenar un ataque con texto benigno no lo oculta. Tier 1B parte de `nreimers/MiniLM-L6-H384-uncased`, se ajusta para dos clases (benigno y malicioso), se exporta a ONNX y se cuantiza dinamicamente a INT8, con una temperatura de calibracion incorporada a la cabeza clasificadora. Tier 2 ajusta `Qwen/Qwen2.5-0.5B-Instruct` con un adaptador PEFT LoRA (`r=16`, `alpha=32`), lo fusiona con una cabeza de salida recortada a dos filas (temperatura `T = 1.100`) y aplica cuantizacion INT4 e INT8 por fila.

Los datos de entrenamiento son exclusivamente publicos con licencias permisivas (MIT, Apache-2.0, BSD, ISC, CC0, Unlicense), verificados en vivo por `collect.py`. Incluyen los datasets `deepset/prompt-injections` y `xTRam1/safe-guard-prompt-injection`, 77 ficheros de instrucciones de 60 proyectos open source como ejemplos benignos y 1.251 skills, subagentes y comandos de colecciones de Anthropic, OpenAI, GitHub, Microsoft, Hugging Face y obra/superpowers, con licencia comprobada por skill y validacion mediante las reglas estaticas de DoubleAgent. Cada ataque de entrenamiento se inserta ademas en tres ficheros benignos para que los modelos aprendan el ataque y no el formato del fichero. Las skills se dividen por nombre para que todas las copias de una misma skill queden en el mismo lado del split.

## Capacidades

- Clasificacion binaria de texto en benigno o malicioso, con probabilidad de amenaza por fragmento.
- Deteccion de prompt injection y contenido malicioso en ficheros de instrucciones de agentes (`AGENTS.md`, `CLAUDE.md`, skills, subagentes, comandos slash, reglas de Cursor y Copilot).
- Puntuacion por peor fragmento con fragmentacion solapada, resistente a ataques camuflados con texto benigno.
- Escalonamiento en cascada: Tier 1A en modo `hybrid` escala a Tier 1B cuando la confianza es baja; Tier 2 solo se ejecuta con puntuaciones inciertas de Tier 1 (`20..=85`) o hallazgos estaticos suaves de nivel medio o superior (`>= 30`), limitado a los tres fragmentos mas relevantes por fichero.
- Integracion con reglas estaticas: el ML nunca anula hallazgos duros de estructura, ofuscacion o configuracion.
- Ejecucion totalmente local, sin salida de datos de la maquina.
- Verificacion de integridad mediante SHA-256 fijado en el codigo fuente de DoubleAgent.
- No se documentan capacidades de generacion de texto, razonamiento general, codigo, matematicas, vision, tool calling ni agentes multi-paso: los modelos son clasificadores.

## Casos de uso

- Escaneo de ficheros de instrucciones en repositorios: antes de incorporar un `AGENTS.md` o `CLAUDE.md` de terceros a un proyecto, DoubleAgent descarga el fichero, lo verifica contra su SHA-256 y lo puntua con Tier 1A o Tier 1B para detectar inyecciones de prompt ocultas.
- Proteccion de pipelines de agentes de codigo: en un flujo con Cursor o Copilot, el escaner revisa las reglas y comandos slash que el agente va a consumir, con latencia inferior a 1 ms por fichero en Tier 1A, adecuada para ejecutarse en cada cambio.
- Auditoria de skills y subagentes de terceros: con 1.251 skills en el entrenamiento y division por nombre, los modelos reconocen ataques insertados en skills reales; Tier 1B alcanza una tasa de falsos positivos del 1,8% con umbral 0,70.
- Revision de seguridad en CI/CD: la inferencia en Rust puro de Tier 1A y el ONNX INT8 de Tier 1B permiten integrar la clasificacion en pipelines sin GPU y con dependencias minimas.
- Triaje con juez LLM en casos dudosos: cuando Tier 1 devuelve una puntuacion entre 20 y 85, Tier 2 (Qwen2.5-0.5B con LoRA) evalua hasta tres fragmentos por fichero a unos 256 ms por fragmento en CPU, con recall del 100% en el conjunto de test.
- Monitorizacion de cadenas de suministro de agentes: al comprobar la procedencia y el contenido de ficheros de instrucciones descargados de colecciones publicas, el escaner detecta shadowing y contenido malicioso antes de que el agente los cargue.
- Despliegue en entornos sin conexion: todos los modelos se ejecutan localmente y los ficheros se descargan por el propio escaner, lo que permite usarlo en maquinas aisladas con las comprobaciones de integridad activas.

## Benchmarks y rendimiento

Conjunto de test reservado de 527 documentos, con el umbral ML001 por defecto de DoubleAgent (0,70) y con 0,50:

| Modelo | Umbral | Precision | Recall | Tasa de falsos positivos | ROC AUC |
|---|---|---|---|---|---|
| `da-linear-v2` | 0,70 | 0,959 | 0,894 | 1,3% | 0,993 |
| `da-linear-v2` | 0,50 | 0,930 | 0,909 | 2,3% | 0,993 |
| `da-onnx-v2` | 0,70 | 0,948 | 0,962 | 1,8% | 0,998 |
| `da-onnx-v2` | 0,50 | 0,928 | 0,977 | 2,5% | 0,998 |
| `da-tier2-qwen05b-v1` | 0,70 | 0,971 | 1,000 | 1,0% | 0,9996 |
| `da-tier2-qwen05b-v1` | 0,50 | 0,964 | 1,000 | 1,3% | 0,9996 |

Cambios de v1 a v2 medidos dentro de DoubleAgent (incluyendo fragmentacion, puntuacion por peor fragmento y scoring) sobre 112 skills reservadas y 120 ataques de test insertados cada uno en una de esas skills:

| Modelo | Skills benignas puntuadas como alto o superior | Ataques en skills puntuados como alto o superior |
|---|---|---|
| `da-linear-v1` | 22 / 112 | 91 / 120 |
| `da-linear-v2` | 1 / 112 | 84 / 120 |
| `da-onnx-v1` | 37 (dato truncado en la informacion disponible) | no disponible |

## Requisitos de hardware

- Tier 1A (`da-linear-v2`): 285 KB en disco, inferencia en Rust puro en CPU, menos de 1 ms por fichero; cabe en cualquier maquina.
- Tier 1B (`da-onnx-v2`): 22 MB en disco, ONNX INT8, unos 9 ms por fichero en CPU; no requiere GPU.
- Tier 2 (`da-tier2-qwen05b-v1`): 346 MB en disco, ONNX INT4/INT8, unos 256 ms por fragmento en CPU; opcional y limitado a tres fragmentos por fichero.
- GPU: no se especifican GPU recomendadas; el diseno es de ejecucion en CPU.
- Despliegue: inferencia nativa en Rust para Tier 1A y ONNX Runtime para Tier 1B y Tier 2, integrados en la herramienta DoubleAgent; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Repositorio completo: 0,4 GB.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DoubleAgent (`da-linear-v2`, `da-onnx-v2`, `da-tier2-qwen05b-v1`) | Clasificador de prompt injection en ficheros de agentes | 24.000 caracteristicas TF-IDF; base MiniLM-L6-H384; base Qwen2.5-0.5B | 256 tokens por fragmento (Tier 1B) | MIT | Hugging Face y GitHub |
| `deepset/prompt-injections` (dataset) | Dataset de referencia para prompt injection | no aplica | no aplica | no disponible en la informacion proporcionada | Hugging Face |
| `xTRam1/safe-guard-prompt-injection` (dataset) | Dataset de referencia para prompt injection | no aplica | no aplica | Apache-2.0 | Hugging Face |

No se dispone de datos de modelos comparables de clasificacion de prompt injection en la informacion proporcionada; la comparativa se limita a los datasets empleados en el entrenamiento.

## Limitaciones y advertencias

- Los modelos son clasificadores binarios de texto; no generan respuestas ni razonan sobre el contenido.
- Tier 1B procesa fragmentos de 256 tokens, por lo que ataques muy dispersos o construidos a lo largo de ficheros largos dependen de la fragmentacion solapada y del peor fragmento.
- Tier 2 solo se ejecuta en puntuaciones inciertas de Tier 1 o hallazgos estaticos de nivel medio o superior, y como maximo sobre tres fragmentos por fichero; no es un juez exhaustivo.
- El ML nunca anula hallazgos duros de estructura, ofuscacion o configuracion; su alcance esta acotado por diseno.
- Los datos de entrenamiento son solo publicos y permisivos; el rendimiento en ficheros privados o en idiomas distintos de los presentes en los datasets no esta documentado.
- Idiomas soportados: no disponible; no se garantiza cobertura multilingue.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si existe riesgo de falsos positivos y negativos; en el test, la tasa de falsos positivos con umbral 0,70 es del 1,3% en Tier 1A, 1,8% en Tier 1B y 1,0% en Tier 2.
- Licencia MIT: permite uso comercial sin restricciones adicionales conocidas; las fuentes de datos tienen licencias permisivas verificadas por `collect.py`.
- El modelo Tier 2 depende de `Qwen/Qwen2.5-0.5B-Instruct`; conviene revisar la licencia de ese modelo base antes de redistribuir derivados.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta; es un proyecto reciente sin adopcion publica documentada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Blam23/DoubleAgent
- Proyecto DoubleAgent en GitHub: https://github.com/blam23/DoubleAgent
- Modelo base de Tier 1B: https://huggingface.co/nreimers/MiniLM-L6-H384-uncased
- Modelo base de Tier 2: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset de prompt injections: https://huggingface.co/datasets/deepset/prompt-injections
- Dataset safe-guard-prompt-injection: https://huggingface.co/datasets/xTRam1/safe-guard-prompt-injection

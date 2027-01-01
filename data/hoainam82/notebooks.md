# hoainam82/notebooks

## Resumen

El repositorio `hoainam82/notebooks` no contiene un modelo de inteligencia artificial, sino un conjunto de cuadernos de Jupyter (notebooks) asociados al curso de agentes de Hugging Face (Hugging Face Agents Course). El autor, hoainam82, lo publica como espejo o copia del material oficial del curso, con licencia Apache 2.0.

El contenido se organiza por unidades didacticas: la unidad 1 cubre una biblioteca de agente dummy; la unidad 2 incluye cuadernos para smolagents (agentes de codigo, multiagente, retrieval, tool calling, herramientas, agentes de vision y navegador web con vision), LlamaIndex (agentes, componentes, herramientas y workflows) y LangGraph (agente y clasificacion de correo); las unidades bonus tratan ajuste fino (SFT) de Gemma con function calling en modo "thinking" y monitorizacion y evaluacion de agentes.

Es relevante para desarrolladores e investigadores que quieran reproducir los ejemplos practicos del curso de agentes en local o adaptarlos a sus propios proyectos, pero no debe tratarse como un modelo desplegable: no hay pesos, configuracion de arquitectura ni pipeline de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo; es un repositorio de notebooks) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (el repositorio contiene cuadernos `.ipynb` y un script `.py`) |

## Arquitectura y entrenamiento

No aplica: el repositorio no define una arquitectura de red neuronal ni contiene un proceso de entrenamiento propio. Su contenido son cuadernos de Jupyter que ilustran el uso de bibliotecas y frameworks de agentes (smolagents, LlamaIndex y LangGraph) sobre modelos externos que el usuario debe cargar o invocar durante la ejecucion de los ejemplos.

La unica actividad de entrenamiento mencionada aparece en la unidad bonus 1, "Gemma SFT & Thinking Function Call", que documenta un procedimiento de ajuste fino supervisado (SFT) de un modelo Gemma para function calling con etiquetas think. No se especifican en la informacion disponible el numero de tokens, la composicion del dataset ni si se emplean tecnicas de RLHF o DPO.

## Capacidades

- Ejecucion de ejemplos de agentes basados en codigo con smolagents.
- Construccion de agentes multiagente y agentes de recuperacion (retrieval).
- Implementacion de agentes con tool calling y definicion de herramientas.
- Agentes de vision y navegador web basado en vision.
- Flujos de agentes con LlamaIndex: componentes, herramientas y workflows.
- Grafos de agentes con LangGraph, incluido un ejemplo de clasificacion de correo.
- Ajuste fino supervisado (SFT) de Gemma con function calling en modo "thinking".
- Monitorizacion y evaluacion de agentes.
- No es un modelo: no tiene capacidades propias de generacion de texto, razonamiento o codigo.

## Casos de uso

- Formacion y autoaprendizaje en agentes: usar los cuadernos como material guiado para aprender a construir agentes con smolagents, LlamaIndex y LangGraph ejecutandolos paso a paso en Jupyter.
- Prototipado rapido de agentes de codigo: partir del cuaderno `code_agents.ipynb` para adaptar un agente que genere y ejecute codigo en un entorno controlado.
- Diseno de sistemas multiagente: reutilizar `multiagent_notebook.ipynb` como plantilla para coordinar varios agentes con roles diferenciados.
- Integracion de herramientas externas: emplear `tool_calling_agents.ipynb` y `tools.ipynb` como base para conectar APIs y funciones propias mediante function calling.
- Automatizacion documental con retrieval: adaptar `retrieval_agents.ipynb` para construir agentes que consulten bases de conocimiento o indices vectoriales.
- Automatizacion de vision: usar `vision_agents.ipynb` y `vision_web_browser.py` como punto de partida para agentes que interpreten imagenes o naveguen por interfaces web.
- Orquestacion de flujos con grafos: reutilizar los cuadernos de LangGraph (`agent.ipynb`, `mail_sorting.ipynb`) para implementar clasificacion y enrutado de correo o tareas similares.
- Ajuste fino de modelos para function calling: seguir `bonus-unit1.ipynb` para entrenar un Gemma con SFT y etiquetas think orientado a llamadas a herramientas.
- Evaluacion y observabilidad de agentes: aplicar `monitoring-and-evaluating-agents.ipynb` para instrumentar y medir el comportamiento de agentes en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende de los modelos externos que se carguen al ejecutar los cuadernos (por ejemplo, Gemma en la unidad bonus), no del repositorio en si.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no aplica como modelo; los cuadernos se ejecutan en Jupyter o entornos equivalentes (Google Colab, JupyterLab local) y pueden invocar modelos mediante APIs o cargarlos con bibliotecas como `transformers`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Repositorio | Tipo de contenido | Licencia | Modelo desplegable | Disponibilidad |
|---|---|---|---|---|
| hoainam82/notebooks | Cuadernos del curso de agentes de Hugging Face | Apache 2.0 | No | Hugging Face |
| agents-course/notebooks | Repositorio oficial de cuadernos del curso (referenciado en la model card) | no disponible en la informacion | No | Hugging Face |
| Modelos Gemma | Modelos de lenguaje usados en la unidad bonus | no disponible en la informacion | Si | Hugging Face |

No se dispone de informacion suficiente para comparar este repositorio con modelos de la misma categoria, ya que no es un modelo.

## Limitaciones y advertencias

- No es un modelo: no contiene pesos, tokenizador, configuracion ni pipeline; no puede desplegarse ni invocarse como tal.
- El repositorio parece una copia o espejo del material oficial del curso; conviene verificar que los enlaces y cuadernos esten actualizados respecto al repositorio original `agents-course/notebooks`.
- Los cuadernos dependen de bibliotecas externas (smolagents, LlamaIndex, LangGraph, transformers) cuyas versiones pueden haber cambiado y provocar errores de ejecucion.
- Algunos ejemplos requieren acceso a modelos externos, claves de API o recursos de GPU no incluidos en el repositorio.
- La licencia Apache 2.0 permite uso comercial del contenido, pero no exime de respetar las licencias de los modelos y bibliotecas que se utilicen al ejecutar los cuadernos.
- No hay informacion sobre sesgos, alucinacion o limitaciones de idioma propias, al no tratarse de un modelo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/hoainam82/notebooks
- Curso de agentes de Hugging Face: https://huggingface.co/learn/agents-course/unit0/introduction
- Repositorio oficial de cuadernos del curso: https://huggingface.co/agents-course/notebooks
- Cuaderno unidad 1 (Dummy Agent Library): https://huggingface.co/agents-course/notebooks/blob/main/unit1/dummy_agent_library.ipynb
- Cuaderno unidad 2.1 (Code Agents): https://huggingface.co/agents-course/notebooks/blob/main/unit2/smolagents/code_agents.ipynb
- Cuaderno unidad 2.1 (Multi-agent Notebook): https://huggingface.co/agents-course/notebooks/blob/main/unit2/smolagents/multiagent_notebook.ipynb
- Cuaderno unidad 2.1 (Retrieval Agents): https://huggingface.co/agents-course/notebooks/blob/main/unit2/smolagents/retrieval_agents.ipynb
- Cuaderno unidad 2.1 (Tool Calling Agents): https://huggingface.co/agents-course/notebooks/blob/main/unit2/smolagents/tool_calling_agents.ipynb
- Cuaderno unidad 2.1 (Tools): https://huggingface.co/agents-course/notebooks/blob/main/unit2/smolagents/tools.ipynb
- Cuaderno unidad 2.1 (Vision Agents): https://huggingface.co/agents-course/notebooks/blob/main/unit2/smolagents/vision_agents.ipynb
- Script unidad 2.1 (Vision Web Browser): https://huggingface.co/agents-course/notebooks/blob/main/unit2/smolagents/vision_web_browser.py
- Cuaderno unidad 2.2 (LlamaIndex Agents): https://huggingface.co/agents-course/notebooks/blob/main/unit2/llama-index/agents.ipynb
- Cuaderno unidad 2.2 (LlamaIndex Components): https://huggingface.co/agents-course/notebooks/blob/main/unit2/llama-index/components.ipynb
- Cuaderno unidad 2.2 (LlamaIndex Tools): https://huggingface.co/agents-course/notebooks/blob/main/unit2/llama-index/tools.ipynb
- Cuaderno unidad 2.2 (LlamaIndex Workflows): https://huggingface.co/agents-course/notebooks/blob/main/unit2/llama-index/workflows.ipynb
- Cuaderno unidad 2.3 (LangGraph Agent): https://huggingface.co/agents-course/notebooks/blob/main/unit2/langgraph/agent.ipynb
- Cuaderno unidad 2.3 (LangGraph Mail Sorting): https://huggingface.co/agents-course/notebooks/blob/main/unit2/langgraph/mail_sorting.ipynb
- Cuaderno unidad bonus 1 (Gemma SFT & Thinking Function Call): https://huggingface.co/agents-course/notebooks/blob/main/bonus-unit1/bonus-unit1.ipynb
- Cuaderno unidad bonus 2 (Monitoring & Evaluating Agents): https://huggingface.co/agents-course/notebooks/blob/main/bonus-unit2/monitoring-and-evaluating-agents.ipynb

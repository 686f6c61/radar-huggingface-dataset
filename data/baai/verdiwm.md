# BAAI/VerdiWM

## Resumen

VerdiWM es un espacio de trabajo local de investigación (research workbench) publicado por BAAI (Beijing Academy of Artificial Intelligence) bajo el identificador `BAAI/VerdiWM`. No se trata de un modelo de lenguaje en sentido estricto, sino de una herramienta de software que conecta un modelo, sus datos, un método de evaluación y un objetivo de investigación en un flujo de trabajo reproducible, orientado a mejorar proyectos de world models. Permite operar mediante línea de comandos para automatización o abrir una interfaz local (Workbench) para visualizar proyectos, tareas y resultados.

La herramienta se distribuye como repositorio instalable con `uv` (versión 1.0.4), requiere Linux o WSL2 y Python 3.12, y expone comandos para inicializar proyectos (`verdi init`), validar entradas (`verdi check`), planificar y ejecutar campañas de investigación (`verdi research plan`, `verdi research run`), y consultar o reproducir resultados (`verdi status`, `verdi cancel`, `verdi reproduce`). Incluye además una integración opcional con LLM compatibles con la API de OpenAI (o con servicios locales como Ollama o vLLM) para organizar diagnósticos, buscar métodos relacionados y proponer ideas.

Su relevancia radica en que propone un marco estructurado para experimentación con world models —desde la incorporación del modelo y su diagnóstico hasta la búsqueda de métodos, evaluación de candidatos y seguimiento de resultados—, con presupuestos de cómputo explícitos (por ejemplo, `4gpu-hours` u `8gpu-hour`) y modos de ejecución (`hybrid`). La licencia es Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (no es un modelo de red neuronal; es una herramienta de software de investigación) |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (la herramienta trabaja con directorios de modelo y checkpoints `.pt` proporcionados por el usuario) |

## Arquitectura y entrenamiento

VerdiWM no es un modelo entrenado, sino un framework de orquestación de experimentos para world models. Su arquitectura de software se organiza en torno a cuatro entradas obligatorias: el directorio del modelo, el directorio del código fuente, el directorio de datos y un objetivo de investigación expresado en lenguaje natural (por ejemplo, "improve long-horizon prediction stability"). A partir de ellas genera una configuración de proyecto junto al directorio de trabajo, sin modificar los directorios de modelo ni de datos, y permite validar el estado de las entradas con `verdi check`.

El flujo de investigación cubre la incorporación del modelo (onboarding), diagnósticos, búsqueda de métodos, evaluación de candidatos y seguimiento de resultados, con control de campañas mediante identificadores y operaciones de estado, cancelación y reproducción. Soporta presupuestos de cómputo en horas de GPU y modos de ejecución configurables (`hybrid`). La integración opcional con LLM (compatible con OpenAI, Ollama o vLLM) permite organizar resultados de diagnóstico, buscar métodos relacionados, proponer ideas y preparar un espacio de trabajo para adaptadores. No se dispone de información sobre datos de entrenamiento, número de tokens ni técnicas de ajuste como RLHF o DPO, porque la herramienta no entrena un modelo base propio.

## Capacidades

- Orquestación de proyectos de investigación con world models: incorporación del modelo, diagnóstico, búsqueda de métodos, evaluación de candidatos y seguimiento de resultados.
- Interfaz de línea de comandos para automatización (`verdi init`, `verdi check`, `verdi research plan`, `verdi research run`, `verdi status`, `verdi cancel`, `verdi reproduce`).
- Interfaz visual local (Workbench) en `http://127.0.0.1:8765` con configuración de proyectos, modos de investigación, control de tareas, detalles de tareas y grafo interactivo.
- Gestión de presupuestos de cómputo expresados en horas de GPU y modos de ejecución (`hybrid`).
- Integración opcional con LLM compatibles con OpenAI (por ejemplo, `gpt-4.1`) o servicios locales (Ollama, vLLM) para diagnóstico asistido y propuesta de ideas.
- Cuestionario guiado de incorporación de modelos (`verdi guide-model`) para modelos que requieren adaptador o configuración de evaluación.
- Ejemplo ejecutable en CPU incluido en el repositorio (`examples/portrait_first_minimal_loop_v1/run.py`) que ejercita el flujo sin instalación de modelo.
- Ejecución de experimentos directos con checkpoints como activo (`--asset=--ckpt_path=/path/to/checkpoint.pt`).
- No se ha documentado soporte de tool calling, agentes multi-paso, capacidades multilingües específicas ni vision/audio como capacidades del modelo, porque VerdiWM no es un modelo generativo.

## Casos de uso

- Investigación en world models con objetivos de estabilidad a largo plazo: el flujo `verdi research plan` con un objetivo como "improve long-horizon prediction stability" y un presupuesto de `4gpu-hours` permite planificar y ejecutar campañas de mejora de forma reproducible, con seguimiento de resultados por identificador de campaña.
- Automatización de pipelines de experimentación: los comandos `verdi init`, `verdi check` y `verdi research run --confirm` se pueden encadenar en scripts para lanzar campañas desde CI o desde un planificador de trabajos, dejando trazabilidad de cada ejecución.
- Reproducción de resultados: `verdi reproduce CAMPAIGN_ID` permite regenerar una campaña concreta para auditar hallazgos o comparar configuraciones, algo útil en entornos de investigación con revisión por pares.
- Diagnóstico asistido por LLM: configurando un proveedor compatible con OpenAI (o un Ollama/vLLM local con `auth_required = false`), la herramienta organiza resultados de diagnóstico y propone métodos relacionados, reduciendo el trabajo manual de revisión de experimentos.
- Preparación de adaptadores y evaluación: `verdi guide-model --output ./.verdiwm/onboarding-questions.json` genera un cuestionario para modelos que necesitan adaptador o configuración de evaluación, útil al incorporar checkpoints nuevos al banco de pruebas.
- Visualización y control de campañas en equipo: el Workbench local en el puerto 8765 ofrece vista de proyectos, tareas y resultados con autenticación por token de inicio, adecuado para sesiones de revisión conjunta en un mismo equipo.
- Experimentación sin GPU: el ejemplo en CPU del repositorio permite validar el flujo completo de VerdiWM antes de invertir horas de GPU en campañas reales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (VerdiWM no ejecuta inferencia de un modelo propio; el consumo depende del modelo y checkpoint que el usuario conecte).
- GPU recomendadas: no disponibles de forma específica; la herramienta gestiona presupuestos en horas de GPU (`4gpu-hours`, `8gpu-hour`) para las campañas que el usuario lance sobre sus propios modelos.
- Cabe en consumer GPU: no disponible; el ejemplo incluido en el repositorio se ejecuta en CPU sin instalación de modelo.
- Opciones de despliegue: instalación local con `uv sync --locked --group dev`; interfaz Workbench local (`verdi workbench --port 8765`); integración opcional con servicios LLM locales como Ollama o vLLM.
- Latencia y throughput estimados: no disponibles.
- Requisitos de sistema: Linux o WSL2, Python 3.12 y `uv`; la interfaz local escucha en loopback y usa un token de inicio por sesión.

## Comparativa con modelos similares

No se dispone de información sobre herramientas comparables en la documentación proporcionada. VerdiWM pertenece a la categoría de frameworks de orquestación de experimentos para world models, no a la de modelos de lenguaje, por lo que una comparativa directa con modelos como los publicados por BAAI (por ejemplo, `bge-m3`) no sería homogénea.

| Herramienta | Tipo | Licencia | Requisitos | Disponibilidad |
|---|---|---|---|---|
| VerdiWM | Workbench de investigación para world models | Apache 2.0 | Linux/WSL2, Python 3.12, uv | Repositorio GitHub y Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- VerdiWM no es un modelo de lenguaje ni un modelo de world model entrenado: es una herramienta de software, por lo que no debe evaluarse con métricas de benchmarks de modelos.
- Requiere Linux o WSL2 y Python 3.12; no se documenta soporte nativo en Windows ni en macOS.
- La integración con LLM es opcional y requiere configuración manual de credenciales en un fichero con permisos `600`; un manejo incorrecto de ese fichero puede exponer la clave de API.
- La interfaz local escucha en loopback y usa un token de inicio por sesión; no está pensada para exposición en red.
- Los directorios de modelo y datos no se modifican, pero la herramienta escribe configuración junto al directorio de trabajo, lo que conviene tener en cuenta en entornos compartidos.
- Los datasets externos, pesos de modelos y proyectos upstream conservan sus propias licencias, distintas de la Apache 2.0 de VerdiWM.
- No se dispone de información sobre sesgos, riesgo de alucinación o limitaciones de idioma porque la herramienta no genera texto por sí misma; esos riesgos dependen del LLM opcional que se conecte.
- El proyecto se encuentra en versión 1.0.4 y su madurez en producción no está documentada.

## Enlaces

- Hugging Face: https://huggingface.co/BAAI/VerdiWM
- Repositorio GitHub: https://github.com/littlamber/VerdiWM
- Documentación de incorporación de modelos: docs/ONBOARDING.md (en el repositorio)
- Ciclo de vida de investigación: docs/RUN_LIFECYCLE.md (en el repositorio)
- Autenticación HTTP local: docs/LOCAL_HTTP_AUTH.md (en el repositorio)
- Arquitectura: docs/ARCHITECTURE.md (en el repositorio)
- Contribución: CONTRIBUTING.md (en el repositorio)
- Seguridad: SECURITY.md (en el repositorio)
- Citación: docs/CITATION.md (en el repositorio)
- README en chino: README_zh.md (en el repositorio)
- BAAI en Wikipedia: https://en.wikipedia.org/wiki/Beijing_Academy_of_Artificial_Intelligence
- Web de BAAI: https://www.baai.ac.cn/
- Perfil de BAAI en Hugging Face: https://huggingface.co/BAAI

# Bilal24122/codebert-outdated-api-detector

## Resumen

CodeBERT outdated API detector es un modelo de clasificación de texto obtenido por ajuste fino de `microsoft/codebert-base` (124,6 millones de parámetros, arquitectura RoBERTa) para decidir si una llamada en código Python emplea una API de librería obsoleta o eliminada. Lo desarrolla Bilal24122 en el contexto de un proyecto de la asignatura CS 6120, con el objetivo práctico de alimentar una extensión de VS Code que marque llamadas desactualizadas en código generado por IA.

El modelo aborda un problema concreto: las herramientas basadas en reglas detectan bien las APIs obsoletas cuando el fichero conserva las líneas de `import`, pero fallan cuando estas se eliminan o cuando el nombre del método aparece en un objeto de otro tipo (por ejemplo, un `.append` sobre una lista en lugar de un DataFrame de pandas). El detector recibe un par de textos (nombre de la API candidata y contexto de código alrededor de la llamada) y devuelve una probabilidad de obsolescencia, con un umbral operativo de 0,3.

Es relevante para equipos que construyen asistentes de código o linters semánticos, porque demuestra que un encoder pequeño (unos 125 millones de parámetros, 0,5 GB en el repositorio) puede superar a un conjunto de 43 reglas en escenarios adversos, con una latencia de aproximadamente 0,2 segundos por fichero en CPU de portátil. Cubre exclusivamente pandas, NumPy, scikit-learn y PyTorch, y su licencia MIT facilita la integración comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (RoBERTa), base `microsoft/codebert-base` |
| Parámetros totales | 124.647.170 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens (truncado por la izquierda del contexto) |
| Tipos de cuantización | no disponible (pesos en safetensors; admite cuantización estándar de PyTorch/transformers, no documentada por el autor) |
| Idiomas soportados | código (Python; etiqueta `code`) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un encoder RoBERTa de 12 capas y 124,6 millones de parámetros, inicializado desde `microsoft/codebert-base` y con una cabeza de clasificación de secuencia sobre dos etiquetas (0 = API vigente, 1 = API obsoleta). La entrada es un par de secuencias: el nombre de la API candidata como primer texto y un fragmento de contexto de aproximadamente 6 líneas antes y 2 después de la llamada como segundo texto, con la línea marcada mediante el prefijo `# >>> `. El truncado se aplica solo al segundo texto y desde la izquierda, de modo que la línea marcada nunca se pierde dentro de la ventana de 256 tokens.

El conjunto de entrenamiento procede del trabajo de Wang et al. (ICSE 2025, "How and Why LLMs Use Deprecated APIs in Code Completion?"): funciones reales de GitHub cortadas justo antes de una línea que usa una API obsoleta o su reemplazo, más unas 300 casos difíciles generados por plantilla (por ejemplo, un nombre de método obsoleto aplicado a un objeto que no es de pandas). La partición se hizo por función para evitar fugas entre train y test: 12.410 ejemplos de entrenamiento, 1.535 de validación y 1.448 de test. No se documenta en la información disponible el uso de RLHF, DPO ni una fase de instrucción; se trata de un ajuste fino supervisado convencional para clasificación.

## Capacidades

- Clasificación binaria de llamadas a API como obsoletas o vigentes, con salida de probabilidad calibrada mediante umbral (0,3) configurable en `detector.json`.
- Detección robusta a la ausencia de líneas de `import`: mantiene un macro-F1 de 0,996 frente a 0,391 del sistema de reglas cuando se eliminan los imports.
- Discriminación por tipo de objeto receptor: distingue un método obsoleto de pandas de un método homónimo en otro tipo (casos difíciles con `.append` sobre listas).
- Cobertura de APIs de pandas, NumPy, scikit-learn y PyTorch según las tablas de mapeo de Wang et al.
- Integración como componente de un pipeline mayor (extensión de VS Code), no como generador de texto: no produce código ni explicaciones.
- Ejecución en CPU: aproximadamente 0,2 segundos por fichero de test en un portátil con PyTorch, con 29 segundos de carga del modelo.
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento; es un clasificador de texto puro.

## Casos de uso

- Extensión de VS Code para marcar APIs obsoletas en código generado por IA: el modelo se invoca sobre cada llamada candidata con su contexto y se subraya la línea cuando P(obsoleta) ≥ 0,3, con latencia de 0,2 segundos por fichero que permite feedback casi instantáneo.
- Puerta de calidad en CI/CD para repositorios que migran de versión: se ejecuta como paso previo al merge sobre los ficheros modificados y bloquea cambios que introduzcan llamadas a APIs obsoletas de pandas, NumPy, scikit-learn o PyTorch.
- Linter semántico en pipelines de revisión de código: complementa a herramientas basadas en reglas en los casos en que los imports se han eliminado o el análisis estático no resuelve el tipo del receptor.
- Limpieza de deuda técnica en bases de código heredadas: se recorre el repositorio y se priorizan los ficheros con mayor concentración de llamadas obsoletas para planificar la migración de versión de librería.
- Filtrado de datos de entrenamiento para modelos de código: se descartan funciones de un corpus que contienen APIs obsoletas, reduciendo el riesgo de que un modelo generativo aprenda patrones desactualizados.
- Evaluación de asistentes de autocompletado: se mide la tasa de APIs obsoletas en las sugerencias de un modelo generativo antes de desplegarlo, usando este detector como juez automático y barato en CPU.
- Formación y revisión de código en entornos docentes: se señalan automáticamente prácticas desactualizadas en las entregas de alumnos sin necesidad de GPU.

## Benchmarks y rendimiento

Resultados publicados por el autor (macro-F1, evaluación sobre ficheros completos):

| Conjunto de test | Reglas (43 reglas) | Este modelo |
|---|---|---|
| Wang test, limpio (1.448) | 0,997 | 0,999 |
| Wang test, líneas de import eliminadas (1.448) | 0,391 | 0,996 |
| 24 casos difíciles escritos a mano | 0,496 | 0,917 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible; el modelo no es un generador y esas métricas no aplican.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 0,5 GB en fp32 (124,6 millones de parámetros) y aproximadamente 0,25 GB en fp16; el repositorio ocupa 0,5 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de memoria sirve; una RTX 4090, A100 o H100 está sobredimensionada para este modelo y solo aporta ventaja en lotes grandes.
- Cabe en cualquier GPU de consumo, incluida una GTX 1650 o una iGPU con suficiente memoria compartida; también funciona en CPU.
- Opciones de despliegue: `transformers` con PyTorch (uso documentado por el autor), exportación a ONNX Runtime, TorchScript o integración en servicios de clasificación; no se documenta soporte específico de vLLM, llama.cpp, Ollama o TGI, que están orientados a modelos generativos.
- Latencia y throughput: mediana de aproximadamente 0,2 segundos por fichero de test en CPU de portátil con PyTorch y 29 segundos de carga del modelo; el throughput en GPU no está documentado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CodeBERT outdated API detector | 124,6 M | 256 tokens | Clasificación de APIs obsoletas (pandas, NumPy, scikit-learn, PyTorch) | MIT | Hugging Face |
| `microsoft/codebert-base` | 124,6 M | 512 tokens | Representaciones de código y NL-PL, sin cabeza de clasificación específica | MIT | Hugging Face |
| Sistema de reglas del autor (43 reglas) | no aplica | no aplica | Detección de APIs obsoletas por patrones | no disponible | Interno del proyecto |
| Modelo alternativo entrenado con split por API (mencionado en la model card) | no disponible | no disponible | Detección de APIs no vistas en entrenamiento | no disponible | No publicado |

La comparación con `codebert-base` es de referencia: este detector añade una cabeza de clasificación y un ajuste fino específico, a costa de reducir la ventana efectiva a 256 tokens. Frente al sistema de reglas, la ventaja se concentra en escenarios sin imports y en casos difíciles, donde la diferencia de macro-F1 es de 0,605 y 0,421 puntos respectivamente. No se dispone de datos de otros detectores de APIs obsoletas publicados para una comparación cuantitativa adicional.

## Limitaciones y advertencias

- Las etiquetas siguen los mapeos de Wang et al., no una comprobación contra las versiones más recientes de las librerías: algunas APIs de la tabla (por ejemplo `torch.svd` o `torch.norm`) siguen funcionando en torch 2.x con solo un aviso, por lo que el modelo puede marcar como obsoletas llamadas aún válidas.
- Solo conoce APIs presentes en sus datos de entrenamiento; las APIs nuevas o fuera de pandas, NumPy, scikit-learn y PyTorch no están cubiertas. El autor menciona un modelo alternativo con split por API que detectó 408 de 410 llamadas obsoletas a APIs no vistas, pero ese test solo incluía 3 APIs, por lo que la evidencia es débil.
- El umbral de 0,3 es una decisión operativa del autor y no está calibrado para otros dominios; en producción conviene reajustarlo sobre datos propios.
- Ventana de 256 tokens con truncado por la izquierda: contextos más largos pierden información previa a la llamada, lo que puede degradar la detección cuando la resolución del tipo depende de código lejano.
- Riesgo de falsos positivos en nombres de método homónimos sobre objetos de otros tipos; los 300 casos templados de entrenamiento mitigan pero no eliminan este problema.
- No es un generador: no produce explicaciones ni correcciones, solo una probabilidad; la utilidad depende de un pipeline externo que traduzca la salida en acciones.
- Licencia MIT, sin restricciones conocidas para uso comercial; aun así, conviene revisar las condiciones de los datos de origen de Wang et al. si se redistribuye el modelo con fines comerciales.
- Sin métricas publicadas de sesgo ni de robustez ante código ofuscado o generado por modelos concretos; la evaluación se limita a los conjuntos descritos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Bilal24122/codebert-outdated-api-detector
- Modelo base: https://huggingface.co/microsoft/codebert-base
- Paper de referencia de los datos: Wang et al., "How and Why LLMs Use Deprecated APIs in Code Completion?", ICSE 2025 (no se proporciona URL en la información disponible)
- Repositorio, demo o blog del autor: no disponible

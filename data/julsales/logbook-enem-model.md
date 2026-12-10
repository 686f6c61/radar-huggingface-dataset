# julsales/logbook-enem-model

## Resumen

`julsales/logbook-enem-model` es un artefacto de clasificación tabular publicado en Hugging Face por el usuario julsales, no un modelo de lenguaje en sentido estricto. Se distribuye como un bundle descargable para la aplicación de escritorio de estudio Logbook y contiene un banco de preguntas ENEM (Exame Nacional do Ensino Médio, Brasil) en formato solo texto, extraído del dataset `maritaca-ai/enem` con preguntas de 2009 a 2025, junto con dos clasificadores Random Forest calibrados.

El propósito del artefacto es estimar la validez de preguntas ENEM servidas a estudiantes dentro de la app, usando como señal las salidas de modelos LLM locales que actúan como jueces. Los dos clasificadores se ajustaron sobre las predicciones de dos jueces LLM distintos (ADR 0064): uno basado en `gemma4:e4b` y otro en `qwen3:14b`, con 17 características "lean" en ambos casos. En tiempo de ejecución la aplicación ejecuta únicamente un juez de familia distinta a la del modelo generador que haya elegido el usuario.

La relevancia es acotada y muy específica: no es un modelo fundacional ni un LLM, sino un componente de filtrado de calidad dentro de un producto concreto. Su licencia MIT y su tamaño reducido (716 KB el artefacto JSON comprimido) lo hacen trivial de empaquetar, pero sus métricas de rendimiento son modestas y su alcance se limita al dominio ENEM en portugués.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Random Forest (clasificador tabular calibrado); no es un transformer |
| Parametros totales | no disponible (el artefacto es un JSON comprimido de 716 KB con los bosques serializados) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificación tabular sobre 17 características) |
| Tipos de cuantizacion | no aplica (no hay pesos neuronales; el artefacto es JSON gzip) |
| Idiomas soportados | portugués (pt) |
| Licencia | MIT |
| Formato de pesos | `enem-model.json.gz` (JSON comprimido con gzip) |

## Arquitectura y entrenamiento

El artefacto no contiene una red neuronal sino dos clasificadores Random Forest calibrados, cada uno ajustado sobre un conjunto de 17 características "lean" derivadas de las salidas de un juez LLM local. El primer clasificador se entrenó con las salidas de `gemma4:e4b` usando un prompt ciego explícito de Inep; el segundo, con las salidas de `qwen3:14b`. La calibración de probabilidades permite que la app use el score como probabilidad de invalidez y decida si sirve o descarta una pregunta.

El banco de preguntas subyacente proviene del dataset `maritaca-ai/enem`, que cubre los exámenes de 2009 a 2025 en texto. No se documentan en la información disponible el número exacto de muestras de entrenamiento, la composición del split, ni detalles del proceso de calibración más allá de las métricas reportadas. El diseño de ejecución indica que la app corre solo un juez, de familia distinta al generador seleccionado por el usuario, lo que sugiere un esfuerzo por evitar sesgos correlacionados entre generador y evaluador.

## Capacidades

- Clasificación binaria de validez de preguntas ENEM a partir de 17 características tabulares.
- Scoring calibrado: devuelve una probabilidad de invalidez que la app usa para filtrar preguntas servidas.
- Integración con dos jueces LLM locales (`gemma4:e4b` y `qwen3:14b`) como fuente de características.
- Funcionamiento offline dentro de la app de escritorio Logbook, sin dependencia de API externa.
- Soporte de un único idioma de trabajo: portugués.
- No soporta generación de texto, tool calling, agentes, visión, audio ni razonamiento multi-paso.

## Casos de uso

- Filtrado de calidad en la app Logbook: el clasificador descarta preguntas ENEM con baja validez antes de servirlas al estudiante, reduciendo la tasa de invalidez servida del 34,3 % al 30,2 % con el juez `gemma4:e4b` y al 29,3 % con `qwen3:14b`.
- Empaquetado offline en escritorio: al ser un JSON gzip de 716 KB, se embebe en la aplicación sin dependencias de red ni GPU, lo que simplifica la distribución.
- Evaluación de pipelines de generación de preguntas: sirve como filtro de segunda etapa para descartar ítems sintéticos que no cumplan criterios de validez ENEM.
- Investigación sobre jueces LLM: el bundle documenta dos configuraciones de juez con métricas comparables, útil para estudiar la variabilidad entre familias de modelos al evaluar ítems educativos.
- Control de sesgo generador-evaluador: la regla de ejecutar un juez de familia distinta al generador permite auditar si las preguntas generadas por un modelo concreto pasan el filtro de otro.
- Prototipado rápido de clasificadores tabulares sobre señales de LLM: el artefacto sirve como referencia reproducible de un pipeline "LLM-as-judge + Random Forest calibrado" en dominio educativo.

## Benchmarks y rendimiento

| Juez | Caracteristicas | CV ROC-AUC | Test ROC-AUC | Test PR-AUC | Invalidez servida |
|---|---|---|---|---|---|
| `gemma4:e4b` | 17 lean | 0,665 | 0,626 | 0,570 | 34,3 % → 30,2 % |
| `qwen3:14b` | 17 lean | 0,623 | 0,634 | 0,511 | 34,3 % → 29,3 % |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible, lo cual es esperable al no tratarse de un modelo de lenguaje.

## Requisitos de hardware

- VRAM para inferencia del clasificador: prácticamente nula; el Random Forest se ejecuta en CPU sobre 17 características.
- VRAM adicional si se ejecuta el juez LLM asociado: `gemma4:e4b` y `qwen3:14b` requieren GPU o CPU con suficiente memoria, pero esos requisitos corresponden a los jueces, no al artefacto.
- GPU recomendadas: no aplica para el clasificador; para los jueces, se remite a las fichas de `gemma4:e4b` y `qwen3:14b`.
- Cabe en cualquier GPU consumer e incluso en CPU, dado el tamaño del artefacto (716 KB).
- Opciones de despliegue: carga directa del JSON gzip en la app Logbook; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI para este artefacto.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No disponible. No se conocen en la información proporcionada artefactos comparables de clasificación tabular específicos para validez de preguntas ENEM, ni se ofrecen alternativas con las que contrastar parámetros, contexto o licencia.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no admite prompts; cualquier expectativa de uso como LLM es incorrecta.
- Rendimiento modesto: ROC-AUC en test de 0,626 y 0,634, con PR-AUC de 0,570 y 0,511, lo que indica capacidad discriminativa limitada y riesgo de falsos positivos y negativos.
- La reducción de invalidez servida es pequeña (del 34,3 % al 30,2 % o 29,3 %), por lo que el filtro no elimina el problema de raíz.
- Dominio muy restringido: solo preguntas ENEM en portugués de 2009 a 2025; no generaliza a otros exámenes ni idiomas.
- Dependencia de los jueces LLM: las características se derivan de salidas de `gemma4:e4b` y `qwen3:14b`, por lo que cambios en esos modelos alteran la distribución de entrada y pueden degradar el clasificador.
- Riesgo de sesgo heredado de los jueces y del propio dataset `maritaca-ai/enem`; no se documentan auditorías de sesgo en la información disponible.
- Licencia MIT permite uso comercial, pero la licencia del dataset subyacente (`maritaca-ai/enem`) debe verificarse por separado antes de redistribuir el banco de preguntas.
- Artefacto con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria ni evidencia de uso en producción más allá de la app Logbook.
- No se documentan versiones posteriores ni hoja de ruta; el tag `v1` y el SHA-256 permiten verificar integridad, pero no hay garantía de mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/julsales/logbook-enem-model
- Dataset base citado: `maritaca-ai/enem` (referenciado en la model card; no se proporciona URL directa en la información disponible)
- Paper relacionado con logbooks e IA (resultado de búsqueda, no específico de este modelo): https://arxiv.org/abs/2406.12881

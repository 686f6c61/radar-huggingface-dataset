# elnachto/laya-triage-en

## Resumen

laya-triage-en es un modelo de clasificación de texto especializado en el triaje de issues de GitHub. Clasifica cada issue en una de cuatro categorías: bug, feature, question o docs. Lo desarrolla elnachto como fine-tune del checkpoint inglés de Laya (convaiinnovations/laya), un modelo de arquitectura ModernBERT-large con 421 millones de parámetros. Es la pieza central de la GitHub Action laya-triage, que automatiza el etiquetado de issues entrantes sin necesidad de claves de API ni generación de texto.

El modelo resuelve un problema concreto de mantenimiento de proyectos: la clasificación manual de issues consume tiempo y es inconsistente entre mantenedores. laya-triage-en realiza una única pasada forward sobre el título y el cuerpo del issue, tanto en CPU como en GPU, y devuelve una etiqueta con una confianza calibrada que permite al sistema abstenerse cuando no está seguro. Esta calibración es una de sus diferencias clave frente a clasificadores genéricos.

La versión 1.1 se entrenó desde cero sobre 1.254.280 filas: el millón de issues del dataset NLBSE'23 más 127.140 issues recientes de repositorios activos, repetidos dos veces. Con ello mantiene la precisión sobre NLBSE'23 (88,8% de accuracy) y mejora el rendimiento sobre issues actuales (82,3% de accuracy en repositorios con más de 1.000 estrellas). El modelo tiene licencia Apache 2.0 y está pensado exclusivamente para inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT-large (encoder transformer), checkpoint inglés de Laya |
| Parametros totales | 421.293.830 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (cuerpos de issue truncados a 1.500 caracteres en entrenamiento) |
| Tipos de cuantizacion | no disponible; pesos almacenados en bf16 |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte del checkpoint inglés de Laya, un encoder ModernBERT-large de 421 millones de parámetros. Sobre él se añade una cabeza de clasificación para cuatro clases (bug, feature, question, docs). La inferencia es una única pasada forward, sin generación autorregresiva, lo que reduce la latencia y el coste computacional frente a aproximaciones basadas en LLM generativos.

El entrenamiento se realizó desde cero respecto a v1.0, no como fine-tune incremental. El dataset combina el millón de issues de entrenamiento de NLBSE'23 con 127.140 issues recientes de repositorios con más de 200 estrellas, etiquetados por mantenedores y repetidos dos veces; los repositorios usados en validación y test quedaron excluidos. Se entrenó una época (15,5 horas en una única RTX 5070) con AdamW, warmup y decay lineal, learning rate de 2,5e-5 para el encoder y 1e-4 para la cabeza, label smoothing de 0,1 y bf16. Los cuerpos de issue se limpiaron de texto de plantilla y se truncaron a 1.500 caracteres. La calibración se ajustó con temperatura 0,966 sobre la mitad de un split de validación de issues recientes de repositorios nunca vistos en entrenamiento, con un ECE de 0,034.

## Capacidades

- Clasificación de issues de GitHub en cuatro categorías: bug, feature, question y docs.
- Decisiones calibradas: la confianza devuelta permite abstenerse por debajo de un umbral (por ejemplo, 0,60 o 0,85) y derivar el issue a revisión humana.
- Ajuste de priors por clase: las probabilidades pueden reescalarse según la mezcla de clases del repositorio y renormalizarse.
- Inferencia en una sola pasada forward, en CPU o GPU, sin generación de texto ni claves de API.
- Enrutamiento junto a su hermano multilingüe laya-triage-multilingual mediante el componente Router de la librería laya.
- Integración como GitHub Action (laya-triage) con la opción `class-priors: auto`.
- Sin soporte de tool calling, agentes, visión, audio ni razonamiento multi-paso: es un clasificador, no un modelo generativo.

## Casos de uso

- Triaje automático de issues en repositorios open source: la GitHub Action etiqueta cada issue entrante como bug, feature, question o docs en una sola pasada, reduciendo el trabajo manual de los mantenedores y manteniendo consistencia en el etiquetado.
- Enrutamiento a equipos o plantillas: una vez clasificado el issue, el sistema puede asignarlo al equipo de bugs, al de documentación o a soporte, usando la etiqueta y la confianza calibrada para decidir si se automatiza o se deja a revisión humana.
- Filtrado previo en pipelines de CI/CD: clasificar issues antes de disparar flujos de trabajo específicos (por ejemplo, reproducir un bug en un entorno de integración o abrir una propuesta de documentación).
- Moderación y priorización de la cola de soporte: con un umbral de confianza alto (0,85 en validación etiqueta el 60% de issues con 97,9% de precisión), se pueden marcar automáticamente los casos claros y reservar la revisión humana para los ambiguos.
- Análisis de la mezcla de issues de un proyecto: agregar las predicciones sobre el histórico permite medir qué proporción de issues son bugs, features, preguntas o documentación y detectar tendencias.
- Despliegue en entornos con recursos limitados: al ejecutarse en CPU con un único forward pass y 421M de parámetros, cabe en servidores modestos o en runners de CI sin GPU dedicada.
- Clasificación por lotes de issues históricos: reprocesar el backlog de un repositorio para reorganizar etiquetas y priorizar la documentación o los bugs recurrentes.

## Benchmarks y rendimiento

Resultados sobre issues recientes de repositorios activos (10.026 issues cerrados abiertos en 2025 y 2026 en 288 repositorios con al menos 1.000 estrellas, etiquetados por mantenedores, sin repositorios de entrenamiento):

| Sistema | Accuracy | Macro F1 |
|---|---|---|
| laya-triage v1.1 (este modelo + multilingüe) | 82,3% | 0,742 |
| laya-triage v1.0 | 79,8% | 0,690 |
| Jev (TypeSafe, hosted), medido por el autor | 78,1% | 0,660 |
| Always bug | 57,6% | — |

Resultados sobre NLBSE'23 (5.000 issues muestreados al azar del test oficial, medidos una vez, ±0,9 puntos al 95%):

| Sistema | Accuracy (= micro F1) | Macro F1 |
|---|---|---|
| RoBERTa, baseline oficial NLBSE'23 | 89,1% | — |
| laya-triage v1.1 (este modelo + multilingüe) | 88,8% | 0,781 |
| laya-triage v1.0 | 88,8% | 0,779 |
| FastText, baseline oficial NLBSE'23 | 85,1% | — |
| Jev (TypeSafe, hosted), medido por el autor* | 84,4% | 0,704 |
| Laya base, misma pregunta* | 75,9% | — |
| harikarthikmanyam/laya-issue-triage, medido por el autor* | 64,5% | 0,547 |

*Medidos sobre una muestra aleatoria distinta de 5.000 issues del mismo test set.

Sobre los 4.807 issues que el router envía a este modelo inglés: 89,0% de accuracy y macro F1 de 0,784. Por clase (sistema completo): bug 0,924 · feature 0,898 · question 0,616 · docs 0,686. Con confianza ≥ 0,60 etiqueta el 91,0% de los issues con 92,3% de precisión. En el split de validación, un umbral de 0,85 etiqueta el 60% de los issues con 97,9% de precisión.

Sobre issues abiertos en 2026 (2.000 issues cerrados en 1.145 repositorios, 500 por clase, conjunto balanceado a propósito): accuracy 76,9%, macro F1 0,758 (v1.0: 0,734; Jev sin priors: 0,660; Laya base: 0,523).

## Requisitos de hardware

- VRAM estimada: al tratarse de un modelo de 421M parámetros en bf16, el peso ronda los 0,85 GB; la inferencia completa con activaciones se mantiene holgadamente por debajo de 2-3 GB en GPU.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente. El entrenamiento se completó en una única RTX 5070; para inferencia bastan RTX 3060, RTX 4060, RTX 4090, A100 o H100, sin necesidad de memoria de gran capacidad.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 4 GB de VRAM; también funciona en CPU.
- Opciones de despliegue: la librería laya (componente Router) es la vía documentada; al ser un modelo de clasificación estándar con pesos safetensors, puede servirse con frameworks de inferencia de transformers (por ejemplo, TGI o vLLM en modo encoder) o integrarse en runners de CI. No se documentan recetas específicas para llama.cpp u Ollama.
- Latencia y throughput: no se publican cifras de latencia ni de throughput; el autor indica que la inferencia es una única pasada forward en CPU o GPU, sin generación de texto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Accuracy NLBSE'23 | Accuracy issues recientes | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| laya-triage-en (v1.1) | 421M | no disponible | 88,8% (sistema completo) | 82,3% (sistema completo) | Apache 2.0 | Hugging Face |
| laya-triage v1.0 | no disponible | no disponible | 88,8% | 79,8% | no disponible | Hugging Face |
| Jev (TypeSafe, hosted) | no disponible | no disponible | 84,4%* | 78,1% | propietaria (servicio hosted) | API de pago |
| harikarthikmanyam/laya-issue-triage | no disponible | no disponible | 64,5%* | no disponible | no disponible | Hugging Face |

*Medidos sobre una muestra aleatoria distinta de 5.000 issues del mismo test set. Los resultados de "sistema completo" combinan este modelo inglés con su hermano multilingüe mediante el router.

## Limitaciones y advertencias

- Solo inglés: el modelo está entrenado y evaluado exclusivamente en inglés; para issues en otros idiomas debe usarse laya-triage-multilingual o el router.
- Dependencia de la pregunta exacta: los resultados reportados solo se reproducen si se formula la misma pregunta de clasificación usada en entrenamiento (tipo choice con las cuatro categorías y sus criterios); otras formulaciones pueden degradar el rendimiento.
- Clase minoritaria: la categoría question obtiene el F1 más bajo (0,649 en issues recientes y 0,616 en NLBSE'23), por lo que es la más propensa a errores y a requerir revisión humana.
- Mezcla de clases: el modelo se entrenó con una distribución natural (bug 52,5%, feature 35,2%, question 7,8%, docs 4,6%). En repositorios con una mezcla muy distinta conviene aplicar priors de clase y renormalizar; de lo contrario, las predicciones estarán sesgadas hacia bug y feature.
- Riesgo de alucinación: al ser un clasificador, no genera texto libre, pero puede asignar etiquetas erróneas con confianza alta en issues ambiguos o mal redactados; se recomienda usar umbrales de confianza y abstención.
- Sesgos: no se documentan análisis de sesgo por tipo de repositorio, autor o dominio; los datos de entrenamiento provienen de NLBSE'23 y de repositorios con más de 200 estrellas, lo que puede infrarepresentar proyectos pequeños o dominios específicos.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base Laya debe verificarse por si añade condiciones adicionales.
- Producción: el modelo está pensado para triaje, no para decisión final sin supervisión; los umbrales de confianza (0,60 o 0,85) deben calibrarse sobre el repositorio concreto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/elnachto/laya-triage-en
- Modelo base Laya: https://huggingface.co/convaiinnovations/laya
- Modelo hermano multilingüe: https://huggingface.co/elnachto/laya-triage-multilingual
- GitHub Action laya-triage: https://github.com/elnachto/laya-triage
- Dataset NLBSE'23 (referenciado en la model card): no disponible como enlace directo en la información proporcionada

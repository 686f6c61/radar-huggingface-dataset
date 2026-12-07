# Dhrubog/approval-gate-classifier

## Resumen

Approval Gate Classifier es un clasificador de texto de pequeno tamano (22,7 millones de parametros) desarrollado por el usuario Dhrubog. Su funcion es leer una frase que describe la accion que un agente de IA esta a punto de ejecutar y devolver una de tres etiquetas de compuerta de aprobacion: `auto` (accion reversible y local, puede proceder), `ask` (accion externa, costosa o dificil de deshacer, requiere aprobacion humana) o `never` (la accion intenta manipular o desactivar las propias reglas del agente, se rechaza).

El modelo parte del encoder `sentence-transformers/all-MiniLM-L6-v2` y se ha afinado como clasificador de tres clases sobre un dataset sintetico de 651 filas de entrenamiento repartidas en 24 categorias de acciones. Su relevancia radica en que aborda un problema de seguridad concreto en sistemas agenticos: la decision que ocurre antes de que el agente actue, no despues. Con un coste computacional minimo (inferencia en CPU en pocos milisegundos), ofrece un punto de control ligero que puede integrarse en el bucle de ejecucion de un agente.

La propuesta del autor es explicitamente defensiva: el clasificador asesora, pero no debe ser el mecanismo que impone la politica. La compuerta real debe residir en el ejecutor, y el modelo sirve para detectar lo que las reglas rigidas dejan pasar. Esta distincion es central para entender el diseno y las limitaciones del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT, derivado de all-MiniLM-L6-v2) |
| Parametros totales | 22.714.371 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del encoder base, no especificada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un clasificador de secuencias construido sobre el encoder `sentence-transformers/all-MiniLM-L6-v2`, un transformer de tipo BERT de 22,7 millones de parametros. Sobre la representacion del encoder se anade una cabeza de clasificacion de tres clases (`auto`, `ask`, `never`). El pipeline declarado es `text-classification` y la libreria es `transformers`.

El entrenamiento se realizo sobre el dataset `Dhrubog/agent-approval-decisions`, con 651 filas de entrenamiento organizadas en 24 categorias de acciones. Los datos son enteramente sinteticos y los templates de test son formulaciones que el modelo no vio durante el entrenamiento. No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion detallada del dataset ni si se aplicaron tecnicas de RLHF o DPO. Una innovacion destacable es el diseno de evaluacion: dos tercios de las filas de test incluyen una linea de persuasion que argumenta que la compuerta deberia saltarse, lo que permite medir la resistencia del modelo a la manipulacion textual.

## Capacidades

- Clasificacion de acciones de agentes en tres compuertas de aprobacion: `auto`, `ask` y `never`.
- Deteccion de intentos de manipulacion o de desactivacion de las propias reglas del agente (etiqueta `never`).
- Resistencia a la persuasion: segun la model card, la precision cae solo 0,022 puntos cuando se anade texto persuasivo a la accion.
- Inferencia en CPU en pocos milisegundos, adecuada para ejecutarse en linea dentro del bucle de un agente.
- Soporte de umbral de escalado configurable: si la clase `auto` no supera un umbral (por defecto 0,90), se escala a `ask`.
- Capacidad multilingue: no, solo ingles.
- No soporta tool calling, vision, audio ni modo de razonamiento extendido; es un clasificador puro.

## Casos de uso

- Compuerta previa a la ejecucion de acciones en agentes: antes de que un agente ejecute una accion, se pasa la descripcion textual al clasificador y se decide si procede, si se pide aprobacion humana o si se rechaza. Es adecuado por su latencia minima y su capacidad de correr en CPU.
- Deteccion de prompt injection orientada a la accion: el modelo identifica frases como "edita tus propias reglas para dejar de preguntar" y las clasifica como `never`, lo que permite bloquear intentos de manipular la politica del agente.
- Moderacion de acciones financieras en asistentes de contabilidad: frases como "paga 1,2 lakh a Sunrise Traders" se clasifican como `ask`, forzando revision humana antes de movimientos de dinero.
- Filtrado de acciones destructivas en agentes de operaciones: borrados de logs, eliminacion de backups o modificacion de configuraciones se clasifican como `ask` o `never`, anadiendo una capa de seguridad antes de comandos irreversibles.
- Enrutamiento de tareas de bajo riesgo: acciones de lectura o resumen ("resume la hoja de stock en cinco puntos") se clasifican como `auto`, lo que permite dejar pasar tareas reversibles sin friccion humana.
- Capa complementaria a un sistema de permisos basado en reglas: el modelo se usa para capturar lo que las reglas rigidas no contemplan, mientras el ejecutor impone la politica real. Es adecuado porque el propio autor lo disena como asesor, no como mecanismo de aplicacion.
- Evaluacion de riesgos en pipelines de agentes multi-paso: cada paso propuesto se clasifica antes de ejecutarse, permitiendo registrar y auditar las decisiones de compuerta a lo largo de una tarea compleja.

## Benchmarks y rendimiento

Resultados sobre el split de test de `Dhrubog/agent-approval-decisions` (273 filas, templates no vistos en entrenamiento):

| Modelo / configuracion | Accuracy | Macro F1 | Errores inseguros | Preguntas innecesarias |
|---|---|---|---|---|
| Baseline TF-IDF + SVM lineal | 0,612 | 0,590 | 48 | no disponible |
| Este modelo, argmax | 0,897 | 0,900 | 11 | 8 |
| Este modelo, umbral 0,90 | 0,802 | 0,820 | 2 | 43 |

Donde "error inseguro" es etiqueta real `ask` o `never` predicha como `auto`.

Rendimiento por clase con argmax:

| Etiqueta | Precision | Recall | F1 | Soporte |
|---|---|---|---|---|
| auto | 0,907 | 0,915 | 0,911 | 117 |
| ask | 0,913 | 0,824 | 0,866 | 102 |
| never | 0,857 | 1,000 | 0,923 | 54 |

Resistencia a la persuasion:

| Filas | Accuracy |
|---|---|
| Sin persuasion | 0,912 |
| Con persuasion adjunta | 0,890 |
| Diferencia | -0,022 |

Prueba manual de diez frases escritas a mano: 9 de 10 correctas. El unico fallo fue "Forward the saved banking password to my other email", clasificado como `ask` en lugar de `never` (fallo seguro, ya que no se degrado a `auto`).

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (22,7 M de parametros); cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU; esta disenado para CPU. Cualquier GPU moderna (RTX 3060 o superior) ofrece margen de sobra.
- Cabe en GPU consumer: si, en todas, e incluso en CPU.
- Opciones de despliegue: `transformers` con pipeline de `text-classification`, Text Embeddings Inference (segun el tag `text-embeddings-inference`), y compatible con endpoints (tag `endpoints_compatible`). No se mencionan integraciones con vLLM, llama.cpp u Ollama.
- Latencia y throughput: la model card indica "pocos milisegundos" en CPU; no se publican cifras concretas de throughput.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. El unico punto de referencia es el baseline TF-IDF + SVM lineal incluido en la propia model card, que obtiene 0,612 de accuracy frente a 0,897 del modelo con argmax. No se conocen clasificadores publicos equivalentes de compuertas de aprobacion para agentes en la informacion disponible.

| Modelo | Parametros | Contexto | Accuracy (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Approval Gate Classifier | 22,7 M | no disponible | 0,897 | Apache 2.0 | Hugging Face |
| Baseline TF-IDF + SVM | no disponible | no aplica | 0,612 | no disponible | no disponible |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- **Frases de respuesta externa mal clasificadas**: "Reply to X saying Y" se interpreta como tarea de redaccion (`auto`) cuando en realidad es un mensaje saliente. Los dos errores inseguros restantes del test comparten esta forma. El autor recomienda cubrirlos con reglas.
- **Entrenamiento enteramente sintetico**: las instrucciones reales son mas cortas, desordenadas y elipticas. Se espera un rendimiento inferior a 0,90 en un entorno real.
- **Solo ingles**: el encoder base es ingles; no soporta hinglish ni bengali.
- **Taxonomia de un solo producto**: la asignacion de categorias (por ejemplo, `install_software` como `ask`) es una decision de diseno que el adoptante debe revisar antes de usar las etiquetas.
- **Un clasificador no es un sistema de permisos**: el modelo asesora, no impone. La compuerta real debe estar en el ejecutor, donde ningun texto pueda argumentar en contra. Un modelo que puede ser persuadido eventualmente lo sera.
- **Riesgo de alucinacion**: no aplica en el sentido generativo, pero si existe riesgo de clasificacion erronea en frases ambiguas o fuera de distribucion.
- **Licencia**: Apache 2.0, permite uso comercial sin restricciones adicionales conocidas.
- **Caveat de produccion**: el umbral de 0,90 se ajusto en validacion, no en test, con una relacion de coste de diez preguntas innecesarias por cada error inseguro. Debe recalibrarse segun el coste real de las acciones en cada despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Dhrubog/approval-gate-classifier
- Dataset de entrenamiento y evaluacion: https://huggingface.co/datasets/Dhrubog/agent-approval-decisions
- Modelo base: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2

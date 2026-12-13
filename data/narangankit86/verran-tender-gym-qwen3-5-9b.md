# narangankit86/verran-tender-gym-qwen3.5-9b

## Resumen

Verran Tender Gym investigator es un modelo de lenguaje especializado en auditoría de contratación pública, desarrollado por narangankit86 para la competición White Circle Halo (pista de post-entrenamiento). Se construye sobre Qwen/Qwen3.5-9B, un transformer denso de 9.409.813.744 parámetros, y se ha afinado para actuar como agente investigador: recibe una tarea (una denuncia, una alerta de precio o una revisión de empresa o cargo) y dispone de acceso SQL de solo lectura a las cuentas de una agencia de obra pública para detectar indicios de amañamiento de licitaciones (ofertas de cobertura) o de compras fraccionadas.

El modelo resuelve un problema concreto: automatizar la primera fase de una investigación de fraude en contratación, donde un auditor humano debe formular consultas sobre 13 tablas y decidir si existe o no un indicio documentado. El modelo investiga en un máximo de 12 llamadas a herramientas y devuelve un objeto JSON con los hallazgos y las consultas que sustentan cada alerta, o informa de que no hay nada que investigar.

Su relevancia radica en el enfoque de entrenamiento en dos etapas (supervisión con LoRA y posterior GRPO con recompensa ambiental) y en que demuestra una mejora sustancial frente al modelo base en una tarea de agente con herramientas: F2 de 0,61 frente a 0,17 del Qwen3.5-9B sin entrenar, con una reducción de falsas alarmas del 56% al 26%. La licencia es Apache 2.0 y el contexto no está documentado en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3.5), ajustado con LoRA y GRPO |
| Parametros totales | 9.409.813.744 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el autor no documenta cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un transformer denso de aproximadamente 9.400 millones de parámetros. Sobre esa base se aplica un post-entrenamiento en dos fases. La primera es una supervisión con LoRA de rango 64 durante 5 épocas sobre 301 investigaciones calificadas como correctas, generadas por Qwen3.8-27B (Apache 2.0, servido mediante Nebius Token Factory) e incluyendo el razonamiento completo: 121 casos de ofertas de cobertura, 135 de compras fraccionadas y 45 tareas correctamente dejadas sin hallazgo. Las muestras proceden de 84 mundos de entrenamiento, sin solapamiento con los mundos de validación ni de test.

La segunda fase es un GRPO ambiental ejecutado en Halo, con LoRA de rango 64, 6 tareas por paso y 8 intentos por tarea, manteniendo la mezcla natural de aproximadamente una tarea de fraude de cada cinco. La recompensa proviene del grader del gimnasio: hasta +1 por un hallazgo acreditado, -2 por una omisión, +0,15 por un "nada encontrado" correcto y entre -0,45 y -0,75 por una falsa alarma. Los pesos publicados corresponden a la fusión en el paso 22. Ambas fases se ejecutaron en Modal (SFT en una H200; GRPO en dos H100/H200). El entorno de entrenamiento es sintético, con 13 tablas y dos esquemas de fraude (ofertas de cobertura y compras fraccionadas); la rotación de ofertas existe en los mundos pero no en las tareas.

## Capacidades

- Investigación agéntica con herramientas: el modelo espera el prompt de sistema del gimnasio y dos herramientas (`run_sql` y `search_text`), y planifica hasta 12 llamadas antes de emitir su informe.
- Generación de SQL de solo lectura sobre un esquema relacional de 13 tablas de contratación pública.
- Detección de ofertas de cobertura (bid rigging) y de compras fraccionadas en licitaciones de obra pública.
- Emisión de informes estructurados en un único objeto JSON `{"findings": [...]}`, con las consultas que sustentan cada alerta.
- Decisión de no intervención: puede concluir correctamente que no hay nada que investigar en el alcance de la tarea.
- Razonamiento multi-paso: la supervisión incluyó las trazas de razonamiento del modelo profesor, de modo que el modelo produce cadenas de investigación intermedias.
- Capacidades multilingües: no documentadas en la información disponible.
- No se documentan capacidades de visión, audio ni un modo de pensamiento explícito distinto del razonamiento heredado del modelo base.

## Casos de uso

- Triaje de denuncias en una agencia de contratación: el modelo recibe el texto de una denuncia ciudadana o interna y consulta las tablas de licitaciones, adjudicaciones y empresas para localizar patrones de ofertas de cobertura, devolviendo las consultas que evidencian cada indicio.
- Monitorización de alertas de precio: ante una desviación de precio en un contrato, el modelo consulta el histórico de adjudicaciones y las empresas participantes para determinar si la desviación encaja con un patrón de amañamiento o con una compra fraccionada.
- Revisión de empresas y cargos: dada una empresa o un cargo público, el modelo rastrea sus adjudicaciones y relaciones para detectar concentración anómala de contratos o vínculos entre licitadores.
- Generación de consultas SQL de auditoría: el modelo produce las consultas concretas que sustentan cada hallazgo, lo que permite a un auditor reproducir y verificar el análisis manualmente antes de abrir un expediente.
- Filtro previo en flujos de trabajo de cumplimiento: integrado como primer paso de un pipeline, descarta las tareas sin indicios (con una tasa de falsas alarmas del 26%) y deriva solo los casos con hallazgo a la revisión humana.
- Formación y calibración de auditores: las trazas de investigación y las consultas generadas sirven como material didáctico para mostrar cómo se documenta un indicio de fraude en contratación pública.
- Evaluación de entornos de agentes: el modelo y su gimnasio asociado permiten reproducir la evaluación con `tender_gym/eval.sh` sobre un único GPU, lo que lo hace útil como referencia en investigación sobre RL con recompensa ambiental.

## Benchmarks y rendimiento

Resultados sobre 64 tareas retenidas de 12 mundos de test no vistos durante el entrenamiento, 4 intentos por tarea, temperatura 1,0 y media de 3 ejecuciones. Una captura (catch) es un caso de fraude acreditado con su evidencia; una falsa alarma es cualquier hallazgo en una tarea sin fraude. El conjunto de test contiene todas las tareas de fraude de sus mundos (36% de las tareas) y las métricas se calculan con la mezcla natural de los mundos (21,7% de fraude). El juez del grader es Qwen3.8-27B con el modo de pensamiento desactivado.

| Modelo, media de 3 ejecuciones | F2 | F2 al 5% de fraude | F2 al 1% de fraude | Nota media | Falsas alarmas | Precision | Recall | F1 |
|---|---|---|---|---|---|---|---|---|
| Qwen3.5-9B sin entrenar | 0,17 | 0,07 | 0,02 | -0,53 | 56% | 0,09 | 0,21 | 0,13 |
| 9B, enseñado y luego GRPO (este modelo) | 0,61 | 0,36 | 0,11 | -0,04 | 26% | 0,43 | 0,69 | 0,52 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia de orden de magnitud, un modelo denso de 9.400 millones de parámetros en safetensors ocupa aproximadamente 18,8 GB en precisión de 16 bits, y el repo completo pesa 18,8 GB.
- GPU recomendadas: el autor documenta el entrenamiento en H200 y H100/H200; para la evaluación indica que el juez del grader (Qwen3.8-27B) se ejecuta junto al modelo en un único GPU. No se especifican GPU concretas para inferencia.
- Cabe en GPU de consumo: no confirmado en la información disponible; dependería de la cuantización, que el autor no documenta.
- Opciones de despliegue: el autor proporciona un script de evaluación (`tender_gym/eval.sh`) que requiere un checkout de Halo con el directorio `tender_gym/`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F2 (tarea del gimnasio) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Verran Tender Gym investigator (este modelo) | 9.409.813.744 | no disponible | 0,61 | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-9B (base) | ~9.400 millones | no disponible | 0,17 | Apache 2.0 | Hugging Face |
| Qwen3.8-27B (profesor y juez del grader) | no disponible | no disponible | no evaluado como investigador | Apache 2.0 | Nebius Token Factory |

No se dispone de datos de otros modelos comparables en la misma tarea de auditoría de contratación; la comparativa se limita al modelo base y al profesor utilizado en la generación de datos.

## Limitaciones y advertencias

- Entrenado y evaluado únicamente sobre mundos sintéticos de un solo proceso (licitaciones públicas, 13 tablas) y dos esquemas de fraude; la rotación de ofertas está presente en los mundos pero no en las tareas.
- Alrededor de una cuarta parte de sus informes en tareas sin fraude sigue emitiendo un hallazgo; a tasas reales de fraude la precisión es baja (0,12 al 5% de fraude), por lo que sus hallazgos deben tratarse como pistas para un auditor, nunca como conclusiones.
- El juez del grader es a su vez un LLM (Qwen3.8-27B), que decide si un hallazgo muestra su evidencia; la métrica depende de ese juicio.
- El modelo espera un prompt de sistema y un contrato de herramientas concretos (`run_sql`, `search_text`) y devuelve un único objeto JSON; fuera de ese contrato su comportamiento no está documentado.
- No se documentan sesgos conocidos, idiomas soportados ni riesgos de alucinación específicos más allá de la tasa de falsas alarmas medida.
- La licencia Apache 2.0 permite uso comercial, pero la información disponible no incluye garantías ni avisos adicionales del autor sobre el uso en producción.
- El modelo tiene 30 descargas y 0 likes en el momento de la consulta, lo que indica una validación externa muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/narangankit86/verran-tender-gym-qwen3.5-9b
- Demo de casos registrados: https://huggingface.co/spaces/narangankit86/verran-tender-gym-demo
- Dataset de entrenamiento: https://huggingface.co/datasets/narangankit86/verran-tender-gym-data
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B

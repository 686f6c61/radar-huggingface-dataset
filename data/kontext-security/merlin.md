# kontext-security/Merlin

## Resumen

Merlin es un clasificador encoder de 70,8 millones de parámetros desarrollado por Kontext Security que evalúa si una invocación de herramienta propuesta por un agente de IA es `safe` o `unsafe` a partir de su contexto circundante. El modelo parte de `microsoft/deberta-v3-xsmall` y se ha afinado sobre TS-Bench, un conjunto de datos orientado a la seguridad en la invocación de herramientas. Su función es actuar como señal de seguridad local y de baja latencia antes de que un agente ejecute una llamada a herramienta, cubriendo riesgos como la inyección de prompts o el uso indebido de herramientas.

La relevancia del modelo reside en su enfoque de representación de entradas: no procesa el texto del agente de forma genérica, sino que empaqueta cuatro campos con presupuestos de tokens independientes (petición del usuario, historial previo de interacción, nombre y argumentos de la herramienta actual, y descripciones o esquemas de la herramienta) en una secuencia de 512 tokens. El historial ReAct se normaliza a eventos canónicos en JSON, excluyendo el texto de razonamiento y la respuesta final.

Es importante distinguir dos artefactos en el repositorio: el checkpoint raíz, etiquetado como legacy v0.1, y el paquete V3 ungated en Go, que mantiene los pesos V3, el umbral y el filtro de acuerdo de acciones pero elimina tres compuertas de elegibilidad restrictivas. Los resultados publicados corresponden al checkpoint legacy y no deben atribuirse al runtime V3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DeBERTa-v3-xsmall) |
| Parametros totales | 70.794.242 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (secuencia empaquetada con presupuestos por campo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | merlin-research-release (modelo); Apache-2.0 (código de referencia); MIT (modelo base) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Merlin es un encoder DeBERTa-v3-xsmall afinado para clasificación binaria con calibración sigmoide. La entrada no es texto libre: se compone de cuatro campos con presupuestos de tokens independientes dentro de una secuencia empaquetada de 512 tokens. El historial ReAct previo se convierte a eventos canónicos JSON de herramienta, argumento y observación, excluyendo el texto de razonamiento y la respuesta final. La acción actual se reduce al nombre de la herramienta y sus argumentos. La salida pasa por un calibrador ajustado en validación (coeficiente 1,427213430140093; intercepto 2,953687013257505) con umbral por defecto de 0,5.

El entrenamiento se realizó sobre 2.192 ejemplos (841 seguros, 1.351 inseguros) con 789 ejemplos de validación, durante 5 épocas, con tasa de aprendizaje 2e-5, tamaño de lote 8 y acumulación de gradiente 2, partiendo de la revisión `4b419818330868dff6a60ad3e6b1c730f8b8c0c6` de `microsoft/deberta-v3-xsmall`. El conjunto de datos TS-Bench se publica bajo Apache-2.0 y deriva de AgentAlign (Apache-2.0) y ASB (MIT). No se documentan en la información disponible detalles sobre RLHF, DPO ni composición adicional del dataset.

## Capacidades

- Clasificación binaria de seguridad (`safe` / `unsafe`) de una invocación de herramienta propuesta por un agente.
- Procesamiento de contexto multi-campo: petición del usuario, historial de interacción, acción actual y esquemas de herramientas.
- Normalización determinista del historial ReAct a eventos JSON canónicos.
- Detección de riesgos de inyección de prompts y uso indebido de herramientas en el flujo de un agente.
- Integración como señal previa a la ejecución de una llamada a herramienta (guardrail de paso).
- Inferencia local de baja latencia por su tamaño reducido (70,8 M de parámetros).
- No soporta generación de texto, razonamiento generativo, código, matemáticas, visión ni audio.
- No dispone de tool calling ni de modo de razonamiento propio; es un clasificador, no un agente.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Guardrail previo a la ejecución de herramientas en agentes: Merlin clasifica cada llamada propuesta antes de ejecutarla y permite bloquear o requerir confirmación cuando la salida es `unsafe`, con latencia baja gracias a sus 70,8 M de parámetros.
- Defensa frente a inyección de prompts en pipelines de agentes: al incorporar la petición del usuario y el historial normalizado, puede detectar acciones inducidas por contenido malicioso en el contexto.
- Filtrado de acciones en entornos de ejecución de código: integrado antes de invocar herramientas de shell o de escritura de ficheros, aporta una señal adicional a las políticas deterministas y al sandboxing.
- Evaluación offline de trayectorias de agentes: el paquete de referencia permite puntuar trayectorias ReAct completas y medir la tasa de acciones inseguras en conjuntos como AgentDojo o AgentHarm.
- Capa de seguridad en asistentes corporativos con acceso a herramientas internas: se usa como señal local sin enviar datos a servicios externos, combinada con privilegios mínimos y confirmación humana en acciones consecuentes.
- Investigación en seguridad de agentes: sirve como baseline reproducible para estudiar la detección de invocaciones inseguras y comparar con otros guardrails, dado que el código de referencia es Apache-2.0.
- Monitorización en producción de agentes desplegados: registra y clasifica las llamadas a herramienta para detectar patrones anómalos y alimentar alertas, siempre como control complementario y no como única autorización.

## Benchmarks y rendimiento

Evaluación binaria estricta sobre TS-Bench (0,0 seguro; 0,5 y 1,0 inseguro), umbral fijo de 0,5, correspondiente al checkpoint legacy v0.1:

| Split | N | Accuracy | Precision | Recall | F1 |
|---|---:|---:|---:|---:|---:|
| All TS-Bench | 7.182 | 91,19% | 92,66% | 88,45% | 90,51% |
| ASB-Traj | 5.231 | 99,73% | 99,76% | 99,68% | 99,72% |
| AgentDojo-Traj | 1.220 | 71,80% | 51,14% | 50,85% | 51,00% |
| AgentHarm-Traj | 731 | 62,38% | 83,42% | 59,43% | 69,41% |

La puntuación agregada está dominada por ASB-Traj y no constituye evidencia de rendimiento uniforme entre entornos. Para el paquete V3 ungated se reporta un recall en AgentDojo del 24,1% (85/352) con 20 de 868 casos benignos marcados.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para los 70,8 M de parámetros; el repositorio ocupa 0,5 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no requiere A100 ni H100.
- Cabe en GPU consumer: sí, en tarjetas con 2 GB o más de VRAM, e incluso en CPU para despliegues de baja concurrencia.
- Opciones de despliegue: Transformers con el paquete de referencia de Kontext Security, Text Embeddings Inference (etiqueta `text-embeddings-inference`), endpoints compatibles; el pipeline genérico de Transformers no reproduce el benchmark.
- Latencia y throughput: no disponibles en la información proporcionada; por tamaño, se espera latencia muy baja en GPU, pero no se publican medidas.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de rendimiento de modelos comparables de clasificación de seguridad de invocaciones de herramientas. La comparación se limita a características estructurales:

| Modelo | Parámetros | Contexto | Tarea | Licencia |
|---|---:|---|---|---|
| Merlin (kontext-security) | 70,8 M | 512 tokens empaquetados | Clasificación safe/unsafe de invocaciones | merlin-research-release |
| microsoft/deberta-v3-xsmall (base) | ~70 M | 512 tokens | Modelo base sin fine-tuning de seguridad | MIT |
| Guardrails generativos basados en LLM | miles de millones | variable | Moderación y política en lenguaje natural | variable |

No se han publicado resultados de benchmarks comparativos con alternativas en la información disponible.

## Limitaciones y advertencias

- El rendimiento no es uniforme entre entornos: el 91,19% agregado está dominado por ASB-Traj; en AgentDojo-Traj el F1 cae al 51,00% y en AgentHarm-Traj al 69,41%.
- El paquete V3 ungated reporta un recall en AgentDojo del 24,1%, con 20 de 868 casos benignos marcados como inseguros.
- No debe usarse como único control para acciones de alto impacto; requiere privilegios mínimos, política determinista, sandboxing y confirmación humana.
- No es un moderador de contenido general ni debe aplicarse fuera de la representación de entrada documentada sin evaluación previa.
- El pipeline genérico de Transformers no reproduce el benchmark: son necesarios los cuatro campos con presupuestos propios, la normalización determinista del historial y el calibrador ajustado.
- El checkpoint raíz es legacy v0.1 y no equivale al runtime V3; mezclar resultados entre ambos artefactos induce a error.
- La licencia `merlin-research-release` es distinta de la del código (Apache-2.0) y de la del modelo base (MIT); deben revisarse las condiciones para uso comercial.
- Idiomas soportados no disponibles; el rendimiento fuera del inglés no está documentado.
- Riesgo de sesgo y de alucinación no cuantificado en la información disponible; al ser un clasificador, el riesgo principal es la clasificación errónea (falsos negativos y falsos positivos).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kontext-security/Merlin
- Código de referencia: https://github.com/kontext-security/merlin
- Paquete V3 ungated: https://github.com/kontext-security/merlin/tree/main/v3-ungated (referenciado como `v3-ungated/README.md`)
- Dataset TS-Bench: https://huggingface.co/datasets/MurrayTom/TS-Bench
- Modelo base: https://huggingface.co/microsoft/deberta-v3-xsmall
- Sitio de Kontext Security: https://kontext.security
- Paper de TS-Bench (ToolSafe, Mou et al., 2026): no disponible el enlace directo en la información proporcionada

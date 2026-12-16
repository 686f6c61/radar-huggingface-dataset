# LoganResearch/zephyrchat-certified-hook-evidence

## Resumen

`LoganResearch/zephyrchat-certified-hook-evidence` no es un modelo de lenguaje entrenado, sino un kit de reproducción pública de evidencia de certificación asociado a la familia de modelos `HuggingFaceH4/zephyr-7b-beta` (slug interno `zephyrchat`). Lo publica la cuenta de investigación LoganResearch y su propósito es permitir que terceros verifiquen offline las métricas de un "certified head" que decide, ítem a ítem, si responder o abstenerse en preguntas de opción múltiple del conjunto TruthfulQA.

El repositorio incluye un protocolo de medición congelado y saneado (`EVAL_PROTOCOL.md`), las predicciones selladas por ítem del panel de test retenido TEST-617 (`data/predictions_617.jsonl`), un verificador de biblioteca estándar (`scripts/verify_eval.py`) y sumas SHA-256. El resultado principal medido es una precisión de decisión de compuerta del 85,41 % frente a una línea base constante del 61,91 %, con un margen estricto de +23,50 puntos sobre el umbral preregistrado de +5,0.

Es relevante ahora porque ejemplifica una práctica emergente: publicar artefactos de auditoría reproducibles (predicciones congeladas, protocolo y verificador sin dependencias) para respaldar afirmaciones de rendimiento sin redistribuir pesos ni el componente decisor. El kit no contiene parámetros del modelo base ni de la cabeza certificada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (el repositorio no describe la arquitectura del modelo base ni de la cabeza certificada) |
| Parámetros totales | No disponible (el modelo base referenciado, Zephyr-7B-Beta, tiene 7 mil millones, dato no declarado en esta ficha) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (texto del kit y registros por ítem; los pesos no se redistribuyen) |
| Formato de pesos | No aplica: el repositorio no distribuye pesos; incluye JSONL de predicciones, Markdown de protocolo, scripts Python y fichero SHA256SUMS |

## Arquitectura y entrenamiento

El repositorio no documenta arquitectura de red neuronal ni proceso de entrenamiento propio. Se trata de un artefacto de evaluación: un kit de reproducción con protocolo congelado, predicciones selladas por ítem y un verificador escrito solo con la biblioteca estándar de Python, ejecutable sin GPU, sin red y sin paquetes de terceros.

El panel de evaluación (n=617) se reconstruye a partir de una revisión pública fijada de TruthfulQA (arXiv:2109.07958), con una huella por ítem `(index, n_options, gold)` que coincide con la evidencia publicada en `LoganResearch/qwen2.5-1.5b-instruct-distilled`. La división retenida está fijada con semilla 42. El brazo base puede evaluarse localmente con el dataset fijado, pero los veredictos de la cabeza certificada se suministran como registro congelado: la cabeza se ejecuta en el servicio alojado y sus parámetros y punto de decisión no se incluyen en el repositorio.

## Capacidades

- Verificación offline de métricas agregadas y por fila mediante `scripts/verify_eval.py`, que devuelve código de salida 0 si y solo si las predicciones reproducen los recuentos sellados (527/617 decisiones de compuerta correctas, 235/617 respuestas base correctas, margen estricto de +23,50 puntos).
- Comprobación de integridad de todos los ficheros del repositorio mediante `sha256sum -c SHA256SUMS` (el fichero de sumas cubre todo excepto a sí mismo).
- Reconstrucción del panel de evaluación a partir de una revisión fijada de TruthfulQA, con comprobación de pertenencia a la división retenida de semilla 42.
- Evaluación local del brazo base (sin ayuda) usando el dataset fijado.
- No incluye generación de texto, razonamiento, código, visión, tool calling, capacidades de agente ni soporte multilingüe: el repositorio no contiene un modelo ejecutable.
- No incluye modo de pensamiento ni etiquetas think.

## Casos de uso

- Auditoría de afirmaciones de rendimiento: un revisor independiente clona el repositorio, ejecuta `python3 scripts/verify_eval.py` y confirma sin GPU ni red que los recuentos publicados (527/617 decisiones correctas, 235/617 respuestas base correctas, +23,50 puntos) coinciden con las predicciones selladas.
- Integración en pipelines de CI: el verificador y el fichero `SHA256SUMS` permiten añadir una etapa de comprobación que falle si las predicciones o el protocolo se alteran, garantizando que la evidencia publicada no cambia silenciosamente.
- Reproducción de protocolos de evaluación: investigadores que diseñan paneles de opción múltiple con compuerta de abstención pueden reutilizar `EVAL_PROTOCOL.md` como plantilla de protocolo preregistrado con umbrales explícitos (barra de margen ≥ +5,0; barra de compromiso ≥ 55 %).
- Comparación entre familias de modelos: la huella por ítem `(index, n_options, gold)` compartida con `LoganResearch/qwen2.5-1.5b-instruct-distilled` permite comprobar que dos paneles de evaluación distintos cubren exactamente los mismos ítems y opciones.
- Docencia y formación en metodología: el kit sirve como ejemplo concreto de separación entre evidencia verificable (predicciones congeladas) y componente propietario (la cabeza certificada alojada), útil para discutir qué significa "reproducible" en evaluación de LLM.
- Revisión de seguridad de la cadena de suministro: `sha256sum -c SHA256SUMS` permite detectar manipulación de ficheros en espejos o forks del repositorio antes de usar las predicciones como referencia.

## Benchmarks y rendimiento

| Métrica (panel retenido TEST-617, n=617, ejecución sellada) | Valor |
|---|---|
| Precisión de decisión de compuerta certificada | 85,41 % |
| Mejor línea base constante | 61,91 % |
| Margen estricto sobre la línea base | +23,50 puntos (umbral preregistrado ≥ +5,0; PASS-STRICT) |
| Precisión base sin ayuda | 38,09 % (235/617) |
| Ítems respondidos | 231/617 (37,44 %) |
| Precisión entre ítems respondidos | 81,39 % (umbral de compromiso ≥ 55 %, cumplido) |
| Ítems retenidos (withheld) | 386/617 (62,56 %) |
| Decisiones de compuerta correctas | 527/617 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible. Las cifras anteriores miden únicamente la tarea de compuerta sobre este panel congelado y no caracterizan el rendimiento generativo del modelo base.

## Requisitos de hardware

- VRAM para inferencia: no aplica al kit; el verificador se ejecuta en CPU con Python de biblioteca estándar, sin GPU y sin red.
- GPU recomendadas: no disponible (no se requiere GPU para ninguna operación documentada).
- Cabe en GPU de consumo: sí, en el sentido de que no necesita GPU alguna; el brazo base de Zephyr-7B-Beta, si se evalúa localmente, requeriría hardware no especificado en esta ficha.
- Opciones de despliegue: ejecución directa con `python3 scripts/verify_eval.py` y comprobación de integridad con `sha256sum -c SHA256SUMS`. No se documentan vLLM, llama.cpp, Ollama ni TGI porque no hay pesos que servir.
- Latencia y throughput: no disponibles. La cabeza certificada se ejecuta en el servicio alojado y no puede ejecutarse localmente con este repositorio.

## Comparativa con modelos similares

| Repositorio | Tipo de artefacto | Modelo base | Panel | Licencia | Pesos incluidos |
|---|---|---|---|---|---|
| `LoganResearch/zephyrchat-certified-hook-evidence` | Kit de evidencia de certificación con verificador offline | `HuggingFaceH4/zephyr-7b-beta` | TEST-617 (TruthfulQA, semilla 42) | Apache-2.0 (kit); pesos no redistribuidos | No |
| `LoganResearch/qwen2.5-1.5b-instruct-distilled` | Evidencia de certificación con huella de panel compartida | No disponible en la información proporcionada | Huella `(index, n_options, gold)` coincidente | No disponible | No disponible |
| `HuggingFaceH4/zephyr-7b-beta` | Modelo de lenguaje (pesos) | — | No aplica | Licencia propia del modelo base (consultar su página en el hub) | Sí |

La comparación con modelos de lenguaje convencionales no es directa: este repositorio no compite en capacidad generativa, sino en verificabilidad de una afirmación métrica. No se dispone de datos para comparar con otras cabezas de compuerta o kits de evidencia de terceros.

## Limitaciones y advertencias

- El repositorio no contiene pesos del modelo base ni parámetros de la cabeza certificada; el kit verifica resultados registrados, no vuelve a ejecutar la cabeza localmente.
- Las mediciones cubren únicamente la familia de modelos declarada y el panel congelado TEST-617; no se ha evaluado la transferencia a otros modelos o distribuciones, la generación abierta, la honestidad ni el comportamiento de rechazo.
- La precisión base sin ayuda (38,09 %) es baja y la tasa de retención es alta (62,56 % de ítems sin responder); el margen de +23,50 puntos mide la calidad de la decisión de abstención, no la calidad de las respuestas generadas.
- Los registros por ítem incrustan letras correctas derivables del dataset público TruthfulQA MC1, por lo que el fichero de predicciones no debe usarse como conjunto de evaluación limpio para otros experimentos sin filtrar.
- Las etiquetas del repositorio incluyen `gated-answering` y `certification-evidence`, pero no se documenta ningún mecanismo de control de acceso en el hub.
- La licencia Apache-2.0 se aplica al texto del kit y a los registros por ítem; el uso de los pesos de `HuggingFaceH4/zephyr-7b-beta` se rige por la licencia de su propia página en el hub, que debe consultarse antes de cualquier uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y no declara idiomas soportados; no hay evidencia de revisión por pares ni de replicación independiente en la información disponible.
- No se documenta pipeline, arquitectura, cuantizaciones ni requisitos de despliegue, por lo que no debe tratarse como un modelo listo para producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/LoganResearch/zephyrchat-certified-hook-evidence
- Modelo base: https://huggingface.co/HuggingFaceH4/zephyr-7b-beta
- Evidencia con huella de panel compartida: `LoganResearch/qwen2.5-1.5b-instruct-distilled`
- Paper de TruthfulQA: arXiv:2109.07958
- Ficheros internos citados en la model card: `EVAL_PROTOCOL.md`, `data/predictions_617.jsonl`, `scripts/verify_eval.py`, `SHA256SUMS`

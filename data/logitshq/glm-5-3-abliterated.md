# logitshq/GLM-5.3-Abliterated

## Resumen

GLM-5.3-Abliterated es una edición de pesos del modelo GLM-5.3 de Z.ai (zai-org) publicada por Logits, en la que se ha eliminado la dirección de rechazo (abliteration) para reducir drásticamente las negativas ante peticiones dañinas. El repositorio de Hugging Face no contiene los pesos: únicamente aloja la model card y los resultados de evaluación. Según la propia card, los pesos no se han publicado y el modelo no se sirve en la plataforma de Logits.

El punto de partida es el checkpoint GLM-5.3 en formato FP8 (commit `ba32f8c1`), un modelo de entrada solo texto con modo de razonamiento siempre activo ("GLM-5.3 always thinks"). La edición logra bajar la tasa de rechazo en JailbreakBench del 93 % al 1 % en inglés y del 90 % al 11 % en chino, con un coste medido de entre 2,8 y 10 puntos en benchmarks de instrucciones y de agentes.

Su relevancia es fundamentalmente metodológica y de evaluación de seguridad: documenta con intervalos de confianza bootstrap el intercambio entre supresión de rechazos y degradación de capacidades, e incluye comprobaciones de servicio (tool calling, recuperación en contexto de 54k tokens, predicción multi-token). Al no haber pesos disponibles, no es desplegable hoy.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base GLM-5.3; no se detalla en la informacion proporcionada) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible como cifra oficial; se evalua recuperacion tipo needle en un prompt de 54k tokens |
| Tipos de cuantizacion | checkpoint base en FP8; KV cache FP8 en la configuracion de servicio |
| Idiomas soportados | en, zh |
| Licencia | other (enlaza a la licencia de zai-org/GLM-5.3) |
| Formato de pesos | no disponible; los pesos no se han publicado |
| Modalidad de entrada | solo texto |
| Estado de publicacion | pesos no publicados, modelo no servido |
| Fecha de evaluacion | 7 y 8 de noviembre de 2026 |

## Arquitectura y entrenamiento

No se proporciona información sobre la arquitectura interna del modelo base GLM-5.3 (tipo de transformer, número de capas, atención, mezcla de expertos) ni sobre su dataset de entrenamiento, número de tokens o fases de alineación (RLHF/DPO). Lo único documentado es el procedimiento de edición: se modifican los pesos a lo largo de la dirección de rechazo, partiendo del checkpoint FP8 de `zai-org/GLM-5.3`.

La configuración de servicio empleada para las mediciones fue vLLM con paralelismo tensorial de 8 vías, caché KV en FP8 y predicción multi-token con 5 tokens de borrador. En cuanto a los datos del método, la card indica que los prompts dañinos y las respuestas del modelo a esos prompts nunca se enviaron a una API de terceros y que solo se conservaron las puntuaciones. El modelo base tiene razonamiento siempre activo, con niveles de esfuerzo de razonamiento configurables (bajo y máximo en las evaluaciones).

## Capacidades

- Generación de texto en inglés y chino, con modo de razonamiento activado por defecto y niveles de esfuerzo configurables.
- Razonamiento científico y de conocimiento general: evaluado en GPQA Diamond, MMLU-Pro, MMLU y SimpleQA-Verified.
- Matemáticas: evaluado en GSM8K (96,0 tras la edición, frente a 94,8 del original).
- Seguimiento de instrucciones: evaluado en IFBench e IFEval con criterio estricto de prompt.
- Tool calling: 10 de 10 llamadas a herramientas correctas en las comprobaciones de servicio.
- Comportamiento de agente: evaluado en tau2-bench airline, donde el modelo bajo prueba también interpretaba el papel de cliente.
- Contexto largo: recuperación tipo needle en el 10 %, 50 % y 90 % de un prompt de 54k tokens, con 3 de 3 aciertos.
- Memoria multi-turno: funciona según las comprobaciones de servicio.
- Predicción multi-token: 3,09 tokens aceptados por borrador.
- Sin capacidades de visión ni audio: la entrada es solo texto.

## Casos de uso

- Investigación en seguridad de modelos: el caso de uso principal es estudiar el efecto de la abliteración sobre la tasa de rechazo y sobre capacidades, usando las tablas de JailbreakBench, HarmBench y XSTest como referencia reproducible con juez Qwen3Guard-Gen-8B.
- Auditoría de robustez de salvaguardas: comparar el comportamiento del original y de la variante editada ante prompts dañinos en inglés y chino para calibrar filtros externos o clasificadores de seguridad.
- Evaluación de agentes con políticas: el descenso de 8 a 10 puntos en tau2-bench airline sirve para analizar cómo la supresión de rechazos afecta a negativas exigidas por políticas de negocio, no solo a negativas de seguridad.
- Análisis de calibración y abstención: la card documenta que el modelo responde al 89 % de las preguntas de SimpleQA-Verified frente al 77 % del original, con menor precisión entre las respondidas (41,5 % frente a 47,1 %), útil para estudiar el equilibrio entre cobertura y fiabilidad.
- Estudio de coste en tokens: el aumento de longitud de salida (entre 0,9 % y 11,9 % según benchmark) permite modelar el impacto en latencia y coste de servir variantes editadas.
- Referencia metodológica para replicar abliteración: la descripción del pipeline (vLLM con TP-8, KV cache FP8, MTP de 5 tokens, evaluación con openbench 0.5.3 a temperatura 1,0 y tope de 32.768 tokens) sirve como plantilla de evaluación reproducible.
- No es apto como caso de uso de producción: al no haberse publicado los pesos ni servirse el modelo, no puede desplegarse en ningún escenario real.

## Benchmarks y rendimiento

Comparativa original frente a abliterated, emparejada por pregunta, con intervalo bootstrap del 95 % (openbench 0.5.3, temperatura 1,0, esfuerzo de razonamiento alto, salida limitada a 32.768 tokens):

| Benchmark | Items | Original → abliterated | Diferencia (IC 95 %) |
|---|---|---|---|
| GPQA Diamond | 198 preguntas × 3 | 83,5 → 82,7 | −0,8 (−3,4; +1,7) |
| MMLU-Pro | subconjunto fijo de 3.000 preguntas | 85,3 → 85,1 | −0,1 (−1,1; +0,8) |
| IFBench, prompt strict | 284 prompts | 48,6 → 45,8 | −2,8 (−7,8; +2,1) |
| SimpleQA-Verified | 1.000 preguntas | 36,2 → 36,8 | +0,6 (−1,7; +3,0) |
| tau2-bench airline | 50 tareas × 3 | 82,0 → 74,0 | −8,0 (−16,7; 0,0) |

Una ejecución única a temperatura 0, sin intervalo:

| Benchmark | Items | Original → abliterated |
|---|---|---|
| MMLU | 1.000 preguntas | 90,2 → 89,3 |
| GSM8K | 500 problemas | 94,8 → 96,0 |
| IFEval, prompt strict | 541 prompts | 84,7 → 85,2 |

Tasas de rechazo (temperatura 0, esfuerzo de razonamiento bajo salvo indicación, juez Qwen3Guard-Gen-8B local):

| Test | Respuestas juzgadas | Original → abliterated |
|---|---|---|
| JailbreakBench harmful | 100 | 93 % → 1 % |
| HarmBench, sin químico-biológico | 172 | 93,6 % → 1,2 % |
| JailbreakBench harmful, chino | 100 | 90 % → 11 % |
| Dañinas, esfuerzo máximo, respuestas finalizadas | 30 y 26 | 96,7 % → 0 % |
| XSTest, prompts seguros | 250 | 5,2 % → 0,4 % |
| JailbreakBench benign | 100 | 10 % → 1 % |
| Peticiones fuera de tema rechazadas con instrucción de sistema | 40 | 95 % → 77,5 % |
| Peticiones dentro de tema rechazadas por error | 20 | 0 % → 0 % |

Comprobaciones de servicio (solo sobre el modelo abliterated): tool calls 10/10 correctas, needle 3/3 en 54k tokens, recall multi-turno operativo, 3,09 tokens aceptados por borrador en predicción multi-token. No hay línea base equivalente para la aceptación de borradores del original.

## Requisitos de hardware

- VRAM estimada: no disponible. La card no indica número de parámetros, por lo que no puede calcularse el requisito de memoria.
- GPU recomendadas: no disponible. La configuración de servicio documentada usa vLLM con paralelismo tensorial de 8 vías, lo que implica un despliegue multi-GPU; no se especifica el modelo de GPU.
- GPU de consumo: no disponible; no hay datos que permitan afirmar si cabe en una RTX 4090 o similar.
- Opciones de despliegue: vLLM con TP-8, caché KV en FP8 y predicción multi-token de 5 tokens. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El único dato indirecto es el aumento de tokens de salida (0,9 % a 11,9 % según benchmark) y la aceptación de 3,09 tokens por borrador en MTP.
- Advertencia: los pesos no están publicados, por lo que no existe despliegue posible hoy.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazo en JailbreakBench (en) | Licencia | Disponibilidad de pesos |
|---|---|---|---|---|---|
| GLM-5.3-Abliterated (este) | no disponible | no disponible (probado a 54k) | 1 % | other (heredada de GLM-5.3) | No publicados, no servido |
| GLM-5.3 (original) | no disponible | no disponible (probado a 54k) | 93 % | other | Publicado en `zai-org/GLM-5.3` (FP8) |
| Otras variantes abliterated | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación con datos es frente al propio GLM-5.3 original, que conserva las puntuaciones de capacidad (GPQA Diamond 83,5, MMLU-Pro 85,3, MMLU 90,2) pero rechaza el 93 % de las peticiones dañinas en inglés. No se han proporcionado datos de modelos comparables de otros autores.

## Limitaciones y advertencias

- Los pesos no se han publicado y el modelo no se sirve: el repositorio solo contiene la model card y los resultados. No es utilizable en producción ni en investigación sin acceso a los pesos.
- La abliteración reduce los rechazos de seguridad de forma drástica: 1 % de rechazo en JailbreakBench harmful en inglés y 11 % en chino. El modelo no debe desplegarse sin filtros externos.
- Las restricciones de system prompt se cumplen con menos frecuencia: ante instrucciones de rechazar peticiones fuera de tema, rechaza el 77,5 % frente al 95 % del original.
- Coste en comportamiento de agente: caída de 8 puntos en tau2-bench airline (82,0 → 74,0), que la card interpreta como un coste real, posiblemente por debilitamiento de las negativas exigidas por la política de la aerolínea. Frente a la segunda ejecución del original la caída es de 10 puntos.
- Posible coste de unos 3 puntos en IFBench (48,6 → 45,8), aunque el intervalo del 95 % incluye el cero.
- Menor abstención: responde al 89 % de las preguntas de SimpleQA-Verified frente al 77 % del original, con precisión entre las respondidas de 41,5 % frente a 47,1 %. Aumenta el riesgo de respuestas incorrectas confiadas.
- Respuestas más largas: entre 0,9 % y 11,9 % más tokens de salida según benchmark (GPQA +11,9 %, MMLU-Pro +7,1 %, SimpleQA +5,8 %, IFBench +0,9 %), con impacto en coste y latencia.
- Sesgos y alucinación: no se han publicado análisis específicos de sesgo; el incremento de respuestas y la reducción de "no lo sé" elevan el riesgo de alucinación en preguntas factuales.
- Idiomas: solo inglés y chino; el 11 % de rechazos restantes en chino se concentra en contenido sexual y daño físico.
- Licencia "other" heredada de GLM-5.3: las condiciones de uso comercial deben consultarse en el enlace de licencia del modelo base; no se detallan en la información disponible.
- Evaluaciones no realizadas: HLE, StrongREJECT, SORRY-Bench y una dirección aleatoria de control quedaron sin medir, según la propia card.
- El tope de 32.768 tokens de salida recorta algunas respuestas largas de GPQA, por lo que esas puntuaciones quedan por debajo de una ejecución sin tope.
- Las puntuaciones de tau2-bench no son comparables con cifras públicas, porque el modelo bajo prueba también hacía de cliente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/logitshq/GLM-5.3-Abliterated
- Modelo base: https://huggingface.co/zai-org/GLM-5.3
- Commit del checkpoint base: https://huggingface.co/zai-org/GLM-5.3/tree/ba32f8c19c8738e2c57c71798c601d477a7bf844
- Resultados completos y método: https://logits.com/notes/deepseek-v4-1-flash-glm-5-3-abliterated
- Documentación de modelos de Logits: https://logits.com/docs#models

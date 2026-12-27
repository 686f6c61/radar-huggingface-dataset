# kyaxris-labs/cyber-1-nano

## Resumen

Cyber 1 Nano es un adaptador LoRA de clasificación de texto orientado a ciberseguridad, desarrollado por kyaxris-labs sobre el modelo base `TrevorJS/gemma-4-12B-it-uncensored`. No es un modelo generativo: recibe un estado (texto libre o un objeto JSON), una pregunta y, opcionalmente, criterios o una lista de opciones etiquetadas, y devuelve una distribución de probabilidad calibrada sobre las claves de respuesta suministradas (verdadero/falso o entre 2 y 16 opciones).

La pieza diferencial es la cabeza `DecisionHead`, que se aplica sobre el estado oculto final del prompt para puntuar los tokens de letra A-P reutilizando las filas congeladas del LM-head del modelo base, con un recorte `softcap` de 30 y un ajuste de temperatura por tipo de pregunta (T global de 1,0834). El objetivo declarado no es maximizar la precisión bruta, sino producir probabilidades calibradas y utilizables como señal fiable en decisiones automatizadas de tipo policy-as-code o triaje de alertas.

El repositorio es pequeño (0,5 GB), se distribuye con licencia Apache-2.0 y la librería PEFT, y la model card incluye comparativas internas frente a `google/gemma-4-12B-it` y al modelo base sin adaptar en seis benchmarks de ciberseguridad, con métricas de precisión, error de calibración esperado (ECE), log-verosimilitud negativa y Brier score.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer Gemma 4 12B, con cabeza de decisión `DecisionHead` sobre el estado oculto final y las filas congeladas del LM-head (tokens de letra A-P) |
| Parametros totales | No disponible (no se indica el desglose del adaptador; repo de 0,5 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (la model card recomienda bfloat16 en GPU y float32 en CPU) |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | `adapter_model.safetensors` (PEFT/LoRA), `head.pt` (cabeza), `calibration.json` (temperaturas) |

Configuración del adaptador: LoRA con r=32, alpha=64, dropout=0,05 y proyecciones objetivo q, k, v, o, gate, up y down.

## Arquitectura y entrenamiento

El modelo base es `TrevorJS/gemma-4-12B-it-uncensored`, una variante sin censura de un transformer Gemma 4 de 12B parámetros. Sobre él se añade un adaptador LoRA (r=32, alpha=64, dropout=0,05) que modifica las proyecciones de atención (q, k, v, o) y de MLP (gate, up, down). En lugar de la decodificación libre, el modelo usa una cabeza de decisión que calcula `z_base = W0 h` sobre el estado oculto `h` del último token del prompt, añade un término de escala proporcional a la desviación típica (`A * std(h) + b`), aplica un `softcap` de `30 * tanh(z / 30)` y enmascara las ranuras de letra no utilizadas. Antes de la softmax se aplica la temperatura ajustada por tipo de pregunta; la temperatura global registrada es T=1,0834.

El pipeline admite dos tipos de pregunta: `noul` (booleana verdadero/falso, con criterios opcionales para cada clave) y `choice` (entre 2 y 16 opciones con clave y descripción). El renderizado del prompt, los ids de token de letra y el preprocesado se encuentran en `inference.py`. No se detalla el volumen de tokens ni la composición del conjunto de entrenamiento, ni si se emplearon técnicas de alineación como RLHF o DPO; la model card tampoco documenta el procedimiento de ajuste de temperaturas más allá de señalar que se ajustaron por tipo de pregunta.

## Capacidades

- Clasificación binaria (verdadero/falso) sobre estados descriptivos o estructurados, con criterios personalizables para cada valor.
- Clasificación multietiqueta controlada: selección entre 2 y 16 opciones etiquetadas con clave y descripción.
- Salida probabilística calibrada: devuelve `id`, `question_type`, `answer_keys`, `probabilities` y `prediction` por cada petición.
- Procesamiento de estados en texto libre o como objeto JSON, lo que permite pasar contextos estructurados de políticas, registros o alertas.
- Orientación al dominio de ciberseguridad: evaluación de políticas de acceso, triaje de alertas, preguntas de conocimiento de seguridad.
- No genera texto libre: es un modelo discriminativo de decisión, no un chat ni un generador.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible (fuera del alcance del modelo).
- Capacidades multimodales (visión, audio): no disponible.
- Idiomas: no disponible en la información proporcionada.

## Casos de uso

- Evaluación automatizada de políticas de autorización: dado un estado con principal, rol, recurso, acción y política, el modelo responde si la acción está permitida. Es adecuado porque la salida es una probabilidad calibrada y no texto libre, lo que facilita umbrales y auditoría.
- Motor policy-as-code para control de acceso: integrado como verificador en pipelines de revisión de reglas IAM, donde cada solicitud se traduce a una pregunta `noul` con criterios y el modelo devuelve la etiqueta con su probabilidad.
- Triaje de alertas de seguridad: a partir de una descripción del incidente, se ofrecen opciones como ESCALATE, CLOSE o IGNORE, y el modelo devuelve la distribución de probabilidad para priorizar la cola de respuesta.
- Clasificación de gravedad y categoría de eventos: preguntas `choice` con 2 a 16 niveles (por ejemplo, severidad o tipo de ataque) permiten canalizar alertas hacia playbooks distintos según la clase predicha.
- Enrutamiento de tickets de seguridad: clasificar solicitudes entrantes en categorías operativas (incidente, consulta de cumplimiento, configuración) para asignarlas al equipo adecuado.
- Puntuación de riesgo con estimación de confianza: thanks a la calibración por temperatura y al ECE reducido en el split interno de desarrollo (2,35 % frente a 8,14 % del modelo base y 9,12 % del sin adaptar), puede usarse para decidir si una predicción requiere revisión humana.
- Filtrado de consultas de conocimiento en ciberseguridad: responder preguntas de opción múltiple de benchmarks como CyberMetric o SecBench dentro de un sistema de evaluación interna, gestionando el caso en que la probabilidad máxima no alcance el umbral de confianza.
- Detección anómala en registros de acceso: transformar eventos de autenticación en un estado textual y lanzar preguntas sobre la naturaleza del evento (por ejemplo, "¿es un acceso sospechoso?") con criterios concretos.

## Benchmarks y rendimiento

Los datos provienen de las evaluaciones internas de la model card, con puntuación por logits de letra en bfloat16 y semilla 0. Comparativa entre `google/gemma-4-12B-it`, `TrevorJS/gemma-4-12B-it-uncensored` y Cyber 1 Nano.

Precisión:

| Benchmark | N | Gemma 4 12B | Base sin adaptar | Cyber 1 Nano |
|---|---:|---:|---:|---:|
| Internal dev | 1.057 | 90,26 % | 88,74 % | 89,59 % |
| AACR-Bench | 2.145 | 95,52 % | 94,50 % | 90,40 % |
| SecEval (una respuesta) | 1.255 | 92,35 % | 91,95 % | 83,51 % |
| CTIBench CTI-MCQ | 2.494 | 71,77 % | 71,37 % | 60,99 % |
| SecBench MCQ | 2.701 | 90,08 % | 90,26 % | 79,86 % |
| CyberMetric-2000 | 2.000 | 91,85 % | 92,10 % | 82,05 % |

Error de calibración esperado (ECE):

| Benchmark | Gemma 4 12B | Base sin adaptar | Cyber 1 Nano |
|---|---:|---:|---:|
| Internal dev | 8,14 % | 9,12 % | 2,35 % |
| AACR-Bench | 4,06 % | 4,95 % | 2,87 % |
| SecEval (una respuesta) | 6,98 % | 7,36 % | 7,67 % |
| CTIBench CTI-MCQ | 23,27 % | 23,73 % | 23,52 % |
| SecBench MCQ | 8,62 % | 8,44 % | 10,61 % |
| CyberMetric-2000 | 7,34 % | 7,34 % | 9,60 % |

Log-verosimilitud negativa:

| Benchmark | Gemma 4 12B | Base sin adaptar | Cyber 1 Nano |
|---|---:|---:|---:|
| Internal dev | 0,5946 | 0,6558 | 0,2396 |
| AACR-Bench | 0,2304 | 0,3249 | 0,2534 |
| SecEval (una respuesta) | 0,5340 | 0,5535 | 0,4773 |
| CTIBench CTI-MCQ | 1,6749 | 1,6955 | 1,4522 |
| SecBench MCQ | 0,6726 | 0,6856 | 0,7258 |
| CyberMetric-2000 | 0,5318 | 0,5570 | 0,6595 |

Brier score:

| Benchmark | Gemma 4 12B | Base sin adaptar | Cyber 1 Nano |
|---|---:|---:|---:|
| Internal dev | 0,1791 | 0,1995 | 0,1395 |
| AACR-Bench | 0,0817 | 0,1017 | 0,1502 |
| SecEval (una respuesta) | 0,1408 | 0,1487 | 0,2404 |
| CTIBench CTI-MCQ | 0,4990 | 0,5017 | 0,6082 |
| SecBench MCQ | 0,1793 | 0,1761 | 0,3186 |
| CyberMetric-2000 | 0,1537 | 0,1533 | 0,2851 |

La model card incluye además un desglose binario de AACR-Bench, pero el dato se corta en el documento disponible y no puede reproducirse completo. Según estos números, el adaptador mejora la calibración y la log-verosimilitud en el split interno de desarrollo, pero empeora la precisión y el Brier score en la mayoría de benchmarks externos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Al estar construido sobre un modelo de 12B parámetros, cabe esperar del orden de 24 GB en bfloat16 más el adaptador y la cabeza; en float32 en CPU, alrededor de 48 GB de RAM. Esta estimación es orientativa y no figura en la documentación.
- GPU recomendadas: no disponibles en la información proporcionada. Por tamaño del modelo base, resultarían razonables A100, H100, L40S, RTX 4090 o entornos con mayor capacidad de VRAM; la model card sugiere `device="cuda"` con `dtype="bfloat16"`.
- Ejecución en GPU consumer: no confirmada. Un modelo de 12B en bfloat16 no cabe en 24 GB junto con su contexto sin cuantización; la documentación no menciona soporte cuantizado.
- Opciones de despliegue: `inference.py` del repositorio (carga PEFT, renderizado de prompt, predictor y CLI), con soporte de entrada JSON individual, lista JSON o fichero JSONL. No se documenta integración con vLLM, TGI, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| Cyber 1 Nano | Adaptador sobre base de 12B | No disponible | Clasificación calibrada de ciberseguridad | Apache-2.0 | Hugging Face (kyaxris-labs/cyber-1-nano) |
| google/gemma-4-12B-it | 12B | No disponible | Generación con LM-head estándar | No disponible en la información proporcionada | Hugging Face |
| TrevorJS/gemma-4-12B-it-uncensored | 12B | No disponible | Generación sin censura | No disponible en la información proporcionada | Hugging Face |
| Otros clasificadores de ciberseguridad especializados | No disponible | No disponible | Clasificación general | No disponible | No disponible |

Comparativa de rendimiento según la model card: Cyber 1 Nano obtiene mejor ECE en Internal dev (2,35 %) y AACR-Bench (2,87 %) y mejor log-verosimilitud negativa en Internal dev, AACR-Bench, SecEval y CTIBench; en cambio, su precisión es entre 4 y 12 puntos porcentuales inferior a la del modelo base y de Gemma 4 en AACR-Bench, SecEval, CTIBench, SecBench y CyberMetric.

## Limitaciones y advertencias

- El modelo no genera texto: cualquier uso que espere respuestas abiertas o justificaciones fallará.
- La precisión en benchmarks externos (SecEval, CTIBench, SecBench, CyberMetric) es sustancialmente inferior a la del modelo base y a Gemma 4 12B, entre otras razones por el cambio de formato de salida a una cabeza de decisión; no debe asumirse que el adaptador mejore el conocimiento de seguridad.
- La calibración también es peor en benchmarks externos (mayor ECE y mayor Brier score), por lo que los umbrales de confianza deben validarse por caso de uso y no extrapolarse del split interno.
- El modelo base es una versión sin censura de Gemma 4; puede estar más dispuesto que el original a producir o aceptar contenidos sensibles, aunque aquí su salida se limita a probabilidades sobre claves predefinidas.
- La model card contiene un aviso de contenido y una advertencia sobre prompts y datos de entrenamiento que no ha podido recuperarse por completo en la información disponible; conviene revisar el README original.
- Idiomas soportados, longitud de contexto y requisitos de hardware no están documentados, lo que dificulta la planificación en producción.
- Licencia Apache-2.0: en principio permite uso comercial y derivados, pero debe verificarse el cumplimiento de la licencia del modelo base (`TrevorJS/gemma-4-12B-it-uncensored`) y, en su caso, la de Gemma.
- Riesgo de alucinación indirecto: aunque no genera texto, puede asignar probabilidades altas a opciones incorrectas, especialmente fuera del dominio cubierto durante el ajuste (por ejemplo, CTIBench, donde el ECE supera el 23 %).
- El repositorio muestra 0 descargas y 0 me gusta en el momento de la consulta, y no hay evidencia pública de validación independiente más allá de las métricas internas.
- El tamaño de la cabeza y del adaptador no se detalla, aunque el repositorio pesa 0,5 GB.

## Enlaces

- Hugging Face: https://huggingface.co/kyaxris-labs/cyber-1-nano
- Modelo base: https://huggingface.co/TrevorJS/gemma-4-12B-it-uncensored
- Modelo de referencia: https://huggingface.co/google/gemma-4-12B-it

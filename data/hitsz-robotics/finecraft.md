# hitsz-robotics/FineCraft

## Resumen

FineCraft es un paquete de políticas de inferencia (no un modelo de lenguaje generativo) publicado por HITSZ Robotics como entrada final al MetaFine Challenge, una competición de manipulación robótica de precisión. El bundle reúne las cinco políticas que obtuvieron la cuarta posición en la clasificación oficial, con una puntuación global de 0,878 sobre 1,000. Cada política resuelve una tarea concreta de manipulación fina: mover una taza, pulsar un interruptor, colocar bloques en cajas, insertar una letra y una combinación de acabado y corrección.

El modelo subyacente es una arquitectura VLA (vision-language-action): recibe dos vistas RGB de 512 x 512 píxeles, nueve posiciones articulares, un identificador de tarea y una instrucción en lenguaje natural, y devuelve siete comandos de brazo más un comando de pinza a través de la interfaz HTTP oficial del desafío. La implementación combina checkpoints pi0.5 en formato nativo Orbax/JAX con políticas T1/T5 en PyTorch, además de un codificador visual DINOv2-large y el tokenizador de PaliGemma.

El interés del release es fundamentalmente práctico para investigación en robótica: se distribuyen los pesos exactos que se evaluaron en el leaderboard, verificados byte a byte contra su lista sellada de SHA256, lo que permite reproducir los resultados y estudiar las técnicas de ajuste fino (LoRA sobre pi0.5, currículos de cobertura, combinaciones de etapas) que llevaron al equipo a la cuarta plaza. No es un modelo para generación de texto ni para uso conversacional general.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | VLA (vision-language-action); pi0.5 con LoRA y políticas propias en T1/T5; codificador visual DINOv2-large |
| Parámetros totales | no disponible (el bundle pesa 23,49 GB en 79 assets de inferencia) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (entrada: 2 vistas RGB 512x512, 9 posiciones articulares, task ID e instrucción) |
| Tipos de cuantización | no disponible (pesos nativos Orbax/JAX y PyTorch, sin cuantización documentada) |
| Idiomas soportados | en (inglés) |
| Licencia | other / component-licenses (ver LICENSES.md; sin relicencia global de pesos preentrenados externos) |
| Formato de pesos | Orbax/JAX (pi0.5) y PyTorch nativo (T1/T5); tokenizador PaliGemma; no compatible con `from_pretrained` genérico |

## Arquitectura y entrenamiento

FineCraft no entrena un modelo desde cero, sino que parte de pi0.5, un VLA preentrenado, y lo adapta mediante LoRA a las tareas del desafío. Las políticas T2 y T4 son checkpoints pi0.5 con LoRA en el paso 29.999; T3 emplea una etapa de cobertura de 3.000 muestras (coverage3000); T1 combina un cuerpo en la revisión r25 con una cabeza en r3 y continuidad v4; y T5 integra siete checkpoints en una combinación de etapas general, acabado y corrección. La percepción se apoya en DINOv2-large para las políticas T1/T5.

Los detalles de composición del dataset de entrenamiento, número de tokens, uso de RLHF o DPO y cualquier innovación de decodificación no están disponibles en la información proporcionada. El release excluye explícitamente datos de entrenamiento, variantes históricas, ejecuciones de optimizador, logs, vídeos y semillas de evaluación ocultas. La verificación del bundle se realiza sin deserializar los tensores, comprobando tamaños y SHA256 contra la lista sellada.

## Capacidades

- Control robótico de manipulación fina: genera siete comandos de brazo y un comando de pinza a partir de observaciones visuales y posiciones articulares.
- Percepción visual multimodal: procesa dos vistas RGB de 512 x 512 píxeles mediante DINOv2-large.
- Condicionamiento por instrucción en lenguaje natural y por identificador de tarea.
- Ejecución de cinco tareas específicas: mover una taza (T1), pulsar un interruptor (T2), colocar bloques en cajas (T3), insertar una letra (T4) y una combinación de acabado y corrección (T5).
- Servidor de inferencia HTTP compatible con la interfaz oficial MetaFine (`policy_server.py`).
- No soporta tool calling, function calling, agentes multi-paso ni generación de texto libre; no es un modelo conversacional.
- Capacidades multilingües: solo inglés en las instrucciones.

## Casos de uso

- Reproducción de resultados de competición: cargar el bundle con `FINECRAFT_MODEL_DIR` y ejecutar `policy_server.py` para replicar las puntuaciones del leaderboard (0,796 a 1,000 por tarea) y validar la metodología.
- Investigación en ajuste fino de VLA: estudiar la receta LoRA sobre pi0.5 con 29.999 pasos y comparar con las etapas de cobertura de T3 para entender qué estrategia de datos mejora la manipulación fina.
- Benchmark de manipulación fina: usar las cinco políticas como línea base contra la que evaluar nuevos métodos en las mismas tareas del MetaFine Challenge.
- Desarrollo de sistemas de control con percepción visual: integrar el servidor HTTP en un stack robótico que ya hable la interfaz MetaFine, sustituyendo la política por variantes propias.
- Estudio de combinaciones de checkpoints: analizar la mezcla de etapas general, acabado y corrección de T5 (siete checkpoints) para entender cómo se compone una política multi-etapa.
- Docencia y divulgación en robótica: demostrar un pipeline completo de VLA con pesos reales evaluados, sin necesidad de reentrenar desde cero.
- Verificación de integridad de artefactos: emplear `manifest.json` y `SHA256SUMS` como ejemplo de empaquetado reproducible de pesos de inferencia.

## Benchmarks y rendimiento

Resultados oficiales del MetaFine Challenge publicados en la model card:

| Tarea | Política final | Revisión evaluada | Puntuación oficial |
|---|---|---|---:|
| T1 | body r25 + cap r3, continuity v4 | `cf5b770c0608` | 0,796 |
| T2 | pi0.5 LoRA, paso 29999 | `25cb20a04623` | 1,000 |
| T3 | pi0.5 stage4 coverage3000 | `cf5b770c0608` | 0,925 |
| T4 | pi0.5 LoRA, paso 29999 | `25cb20a04623` | 0,987 |
| T5 | combinación general/finishing/correction | `cf5b770c0608` | 0,681 |
| Global | — | — | 0,878 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el bundle completo ocupa 23,49 GB en disco, pero no se documenta el consumo en memoria por política.
- GPU recomendadas: NVIDIA GPU con CUDA; el autor no especifica modelos concretos (A100, H100, RTX 4090 u otros).
- Compatibilidad con GPU de consumo: no confirmada en la documentación.
- Sistema operativo: Linux, con Python 3.11.
- Opciones de despliegue: servidor propio `policy_server.py` sobre la interfaz HTTP oficial MetaFine; no se contemplan vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tareas | Puntuación MetaFine | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FineCraft (HITSZ Robotics) | VLA pi0.5 + LoRA y políticas propias | 5 tareas de manipulación fina | 0,878 global (4.º puesto) | component-licenses | Pesos en Hugging Face |
| pi0.5 (base) | VLA preentrenado | Manipulación general | no disponible | no disponible | no disponible en esta información |
| Resto de entradas del MetaFine Challenge | VLA | Mismas 5 tareas | no disponible | no disponible | Leaderboard oficial |

No se dispone de datos de rendimiento de las alternativas en la información proporcionada; la comparación se limita a la posición en el leaderboard oficial.

## Limitaciones y advertencias

- No es un modelo de propósito general: solo ejecuta las cinco tareas del MetaFine Challenge y no genera texto ni responde a instrucciones arbitrarias.
- Requiere los cargadores propios del repositorio; no funciona con un `from_pretrained` genérico de Transformers.
- Los metadatos Orbax pequeños son imprescindibles para leer los shards; eliminarlos por tamaño o extensión rompe la carga.
- Los nombres de los checkpoints conservan etiquetas de desarrollo y no equivalen a puntuaciones oficiales individuales de la combinación final.
- El bundle excluye datos de entrenamiento, logs y semillas de evaluación, lo que limita la reproducibilidad completa del entrenamiento.
- Riesgo de sobreajuste a las condiciones del desafío: el rendimiento en entornos reales distintos no está validado.
- Licencia restrictiva de componentes: no se reclama relicencia global de los pesos preentrenados externos ni del tokenizador; revisar `LICENSES.md` antes de cualquier uso comercial.
- Idiomas: instrucciones únicamente en inglés.
- Sesgos y riesgo de alucinación en el sentido de los LLM no aplican directamente, pero no se documentan sesgos de percepción ni fallos sistemáticos de las políticas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hitsz-robotics/FineCraft
- Paper (arXiv): https://arxiv.org/abs/2611.03163
- PDF del paper: https://arxiv.org/pdf/2611.03163
- Código en GitHub: https://github.com/eqcy/FineCraft
- Leaderboard oficial: https://robofinemani2026.github.io/leaderboard.html
- Licencias de componentes: https://huggingface.co/hitsz-robotics/FineCraft/blob/main/LICENSES.md

# Mr-Shmoo/sonda-1.0-4B

## Resumen

Sonda-1.0-4B es un modelo de decisión de 4.205.751.296 parámetros desarrollado por Mr-Shmoo, afinado a partir de Qwen3.5-4B mediante una cadena de fine-tuning con LoRA sobre el modelo intermedio JevK5 de alibiserikbay. A diferencia de un modelo conversacional, no genera texto: recibe un conjunto de evidencias (`state`) y una pregunta tipada (sí/no, elección múltiple o puntuación) junto con sus opciones, y devuelve en un único forward pass una probabilidad calibrada para cada opción, leyendo los logits de las letras que identifican las respuestas. Está orientado a la clasificación y a la toma de decisiones automática en polaco e inglés, y se sirve mediante el proyecto sonda-server, que aplica temperaturas de calibración por tipo de pregunta.

El modelo es relevante porque aborda un nicho concreto —la inferencia de decisiones binarias o multietiqueta con probabilidades calibradas y sin coste de decodificación autorregresiva—, lo que reduce la latencia frente a un LLM generativo que deba producir una respuesta textual y parsearla después. Su licencia Apache-2.0 y su compatibilidad con vLLM lo hacen desplegable en infraestructura propia.

La información pública disponible es limitada: la model card no detalla la composición exacta del dataset de entrenamiento ni los hiperparámetros del fine-tuning, y las descargas registradas son 32. Se trata de un modelo de nicho, con evaluación centrada en benchmarks propios de decisión (PriorBench Jev, conjunto bilingüe propio y Decision Index 0.2.1).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3.5-4B), tag `qwen3_5_text` |
| Parametros totales | 4.205.751.296 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Versión NVFP4 publicada (generada con AutoRound 0.16); otros formatos no disponibles |
| Idiomas soportados | Polaco (pl) e inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (librería transformers); repo de 8,4 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3.5-4B, un transformer decoder-only de aproximadamente 4.200 millones de parámetros, según el tag `qwen3_5_text` y la lineage declarada en la model card. Sobre esa base se aplicó primero un LoRA y se fusionó para dar JevK5 v0.2 (`alibiserikbay/JevK5`), después otro LoRA para sonda-0.1 y un tercero para sonda-1.0. Todas las etapas mantienen licencia Apache-2.0.

El entrenamiento de sonda-0.1 empleó 34.901 registros con preguntas en inglés y polaco; sonda-1.0 se afinó sobre 1.929 registros adicionales, también en ambos idiomas. La innovación principal no está en la arquitectura sino en el uso: el modelo se explota como clasificador de opciones, extrayendo los logits de las letras de respuesta en un único paso y aplicando temperaturas de calibración por tipo de pregunta definidas en `sonda.json`/`sonda.conf`. No se documentan en la información disponible el número total de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Clasificación binaria tipada (`noul`): devuelve P(sí) para una pregunta concreta dado un estado de evidencia.
- Elección múltiple (`choice`): devuelve una distribución de probabilidades sobre las opciones proporcionadas.
- Puntuación ordinal (`score`): devuelve el nivel esperado junto con la distribución de probabilidades.
- Probabilidades calibradas por tipo de pregunta mediante temperaturas específicas.
- Inferencia en un solo forward pass, sin generación de tokens de respuesta.
- Soporte bilingüe polaco e inglés.
- Integración con tool calling implícita vía API TypeSafe `/v1/systemone` del servidor sonda-server.
- Despliegue compatible con vLLM (modo `--typesafe-compat`) y con transformers.
- No es un modelo de chat ni de generación de texto libre.

## Casos de uso

- Moderación de contenido con criterios tipados: dado un texto como `state`, formular preguntas sí/no sobre si infringe cada política y usar la probabilidad calibrada para fijar umbrales de revisión humana.
- Triaje de tickets de soporte en polaco e inglés: clasificar cada incidencia en categorías (facturación, envío, devolución) mediante preguntas `choice` sobre el texto del ticket, aprovechando la calibración para priorizar casos ambiguos.
- Enrutamiento de solicitudes en atención al cliente: decidir con `noul` si un cliente pide reembolso, cambio o información, como en el ejemplo de la model card, y derivar al flujo adecuado.
- Puntuación de riesgo o severidad: usar preguntas `score` para asignar niveles ordinales (por ejemplo, gravedad de una reclamación) con distribución de probabilidad asociada.
- Extracción de decisiones en pipelines de datos: clasificar registros estructurados o semiestructurados con evidencia textual y obtener etiquetas probabilísticas aptas para agregación posterior.
- Evaluación automática de respuestas: comprobar con preguntas sí/no si una respuesta generada cumple criterios definidos, usando la probabilidad calibrada como señal de calidad.
- Filtrado previo en sistemas RAG: decidir si un documento recuperado es relevante para una consulta antes de pasarlo a un LLM generativo, reduciendo coste de contexto.

## Benchmarks y rendimiento

Resultados publicados en la model card (fecha de ejecución indicada en cada caso; no se han verificado de forma independiente).

PriorBench Jev cases (2.853 peticiones; subconjunto de 120 registros en inglés):

| Modelo | Idioma | Registros | Accuracy | NLL | ECE |
|---|---|---|---|---|---|
| jev | Inglés | 120 | 98,3% | 0,048 | 0,027 |
| sonda-1.0 | Inglés | 120 | 97,5% | 0,096 | 0,025 |

Conjunto bilingüe propio (327 + 327 preguntas, mismas para todos los modelos):

| Modelo | Accuracy EN | Accuracy PL | NLL EN / PL | ECE EN / PL | Score |
|---|---|---|---|---|---|
| Jev (`jev-latest`) | 99,1% | 97,9% | 0,068 / 0,082 | 0,046 / 0,047 | 95,9 |
| sonda-pl-1.0 (este modelo) | 97,2% | 95,4% | 0,101 / 0,138 | 0,028 / 0,027 | 93,4 |
| JevK5 v0.3.3 | 93,3% | 92,4% | 0,159 / 0,213 | 0,073 / 0,065 | 87,7 |

Decision Index 0.2.1 (38 benchmarks públicos en inglés, ~120.000 peticiones, corregido por azar; ejecutado el 3 de octubre de 2026 con pesos NVFP4):

| Modelo | Decision Index | Conocimiento y razonamiento | Lenguaje | Recuperación y clasificación | Herramientas y automatización | Artes y gusto |
|---|---|---|---|---|---|---|
| Jev 1.13 (TypeSafe) | 57,9 | 51,4 | 62,0 | 55,4 | 75,1 | 37,7 |
| JPT-4B | 43,0 | 28,7 | 52,5 | 45,0 | 57,2 | 25,8 |
| sonda-1.0 (NVFP4) | 42,6 | 27,2 | 48,0 | 45,7 | 61,3 | 28,0 |
| Jet v6.2 | 42,6 | 28,7 | 43,9 | 48,2 | 62,9 | 27,0 |
| Decider 4B | 40,7 | 25,7 | 46,0 | 44,7 | 58,6 | 25,0 |
| JevK5 v0.3.3 | 38,8 | 23,5 | 43,3 | 46,2 | 52,1 | 27,8 |

## Requisitos de hardware

- VRAM estimada: aproximadamente 10 GB de memoria de GPU para el servidor sonda-server con los pesos en precisión estándar, según la model card.
- GPU recomendadas: GPU NVIDIA con CUDA; no se especifican modelos concretos en la información disponible.
- Cabe en GPU de consumo: no confirmado explícitamente; 10 GB de VRAM encajan en tarjetas de 12 GB o más, pero la model card no lo certifica.
- Despliegue: sonda-server (Apache-2.0, Python 3.11+, PyTorch + transformers) o vLLM en Docker con `--typesafe-compat`; el modo vLLM reserva por defecto el 25% de la memoria de GPU (`SONDA_GPU_MEMORY_UTILIZATION`) y tarda varios minutos en arrancar por el tuning de kernels y CUDA graphs.
- Throughput: vLLM ofrece varias veces el rendimiento del servidor estándar con muchos clientes concurrentes; no se publican cifras concretas de latencia ni tokens por segundo (no aplica generación de tokens).
- El modo vLLM requiere NVIDIA Container Toolkit (CDI) o `--gpus all`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Decision Index | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sonda-1.0 | 4,2B | No disponible | 42,6 (NVFP4) | Apache-2.0 | Hugging Face + sonda-server |
| Jev 1.13 (TypeSafe) | No disponible | No disponible | 57,9 | No disponible (servicio hospedado) | API TypeSafe |
| JPT-4B | 4B (por nombre) | No disponible | 43,0 | No disponible | No disponible |
| Jet v6.2 | No disponible | No disponible | 42,6 | No disponible | No disponible |
| Decider 4B | 4B (por nombre) | No disponible | 40,7 | No disponible | No disponible |
| JevK5 v0.3.3 | No disponible | No disponible | 38,8 | Apache-2.0 | Hugging Face |

Sonda-1.0 se sitúa en la zona media del Decision Index, por debajo del modelo hospedado Jev 1.13 pero por delante de JevK5 v0.3.3, su antecesor directo. Destaca en calibración (ECE de 0,028/0,027 en el conjunto bilingüe propio), el mejor valor de la comparativa en ese eje.

## Limitaciones y advertencias

- No es un modelo de chat ni de generación de texto: usarlo como LLM conversacional produce resultados incorrectos por diseño.
- Solo entrenado en polaco e inglés; el francés y otros idiomas quedan fuera de su ámbito, como reconoce la propia model card.
- Riesgo de alucinación en el sentido de asignar probabilidades altas a opciones incorrectas cuando la evidencia es ambigua o está fuera de distribución; la calibración se midió en conjuntos propios y puede no transferir a dominios nuevos.
- Los benchmarks publicados proceden del propio autor o de kits vinculados al ecosistema Jev; no hay evaluación independiente disponible.
- La versión NVFP4 usada en el Decision Index puede diferir en precisión de los pesos safetensors originales.
- El rendimiento depende de las temperaturas de calibración de `sonda.conf`/`sonda.json`; un despliegue sin ellas pierde la calibración declarada.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar la licencia de la base Qwen3.5-4B y de JevK5, ambas declaradas Apache-2.0 en la lineage.
- Existe una versión posterior, Sonda 1.1, publicada por el mismo autor; la 1.0 puede quedar sin mantenimiento.
- El proyecto tiene muy poca tracción (32 descargas, 0 likes), lo que reduce la probabilidad de soporte comunitario y de corrección de errores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mr-Shmoo/sonda-1.0-4B
- Versión posterior Sonda 1.1: https://huggingface.co/Mr-Shmoo/sonda-1.1-4B
- Servidor sonda-server: https://github.com/sonda-ml/sonda-server
- Modelo base JevK5: https://huggingface.co/alibiserikbay/JevK5
- PriorBench Jev: https://github.com/priorbench/jev
- Decision Index (board): https://huggingface.co/spaces/multimodalart/jev-decision-index
- Decision Index (kit): https://github.com/apolinario/decision-index
- vLLM: https://github.com/vllm-project/vllm
- AutoRound: https://github.com/intel/auto-round

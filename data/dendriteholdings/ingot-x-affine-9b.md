# dendriteholdings/Ingot-X-Affine-9B

## Resumen

Ingot-X-Affine-9B es un modelo de generación de texto en formato GGUF de aproximadamente 9.000 millones de parámetros, publicado por dendriteholdings como espejo público de una cuantización ganadora en Ingot, una subred de Bittensor en la que los mineros compiten por cuantizar un modelo profesor fijo y el validador premia la copia que se mantiene más cerca de él. El modelo deriva de dendriteholdings/Affine-9B-head y fue enviado por el minero con hotkey `5EqaLkTtYHY1DKvna5kSyFTsvufeF8FJ86z4cmkyLYnz6ppv` (uid 236).

Su relevancia es doble: por un lado, demuestra un mecanismo descentralizado de evaluación de cuantizaciones basado en la divergencia KL entre las distribuciones de siguiente token del profesor en BF16 y las del modelo cuantizado (0,06742 frente a 0,07048 del anterior campeón en la misma evaluación); por otro, sirve como referencia práctica de cuantización de 9B en menos de 4,1 GB de pesos.

No requiere llama.cpp estándar: necesita el fork de Dendrite de llama.cpp de PrismML en un commit concreto, lo que condiciona su despliegue en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (arquitectura base no detallada; modelo derivado de Affine-9B-head) |
| Parametros totales | 8.953.803.264 (aproximadamente 8,95B) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (un único archivo `Ingot-X-Affine-9B.gguf`, ~4,1 GB de repo); esquema de bits exacto no disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | GGUF (layout y tokenizador de `dendriteholdings/Ingot-genesis-Affine-9B-4GB`) |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna del modelo base `dendriteholdings/Affine-9B-head`: solo se confirma que tiene 8.953.803.264 parámetros y que se distribuye como GGUF compatible con el layout y el tokenizador de `Ingot-genesis-Affine-9B-4GB`. No hay información sobre número de capas, dimensión de atención, mecanismo de atención (posible GQA/MQA) ni función de activación.

El entrenamiento no es un entrenamiento desde cero: el proceso es una cuantización competitiva. Los mineros de la subred Ingot (Bittensor) cuantizan un modelo profesor fijo y el validador selecciona la copia con menor divergencia respecto al profesor. La métrica empleada es KL(profesor ‖ modelo) por token de respuesta, calculada sobre las distribuciones de siguiente token de cada dominio y ponderando los dominios por su cuota de muestras. El modelo presentado obtuvo 0,06742 frente a 0,07048 del rey al que superó en la misma evaluación. No se detallan datos de entrenamiento, dataset de calibración, ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Compatible con endpoints (tag `endpoints_compatible`).
- Inferencia vía `llama-server` del fork de Dendrite con soporte de chat templates Jinja (`--jinja`).
- Capacidad multilingüe: no confirmada en la documentación disponible.
- Razonamiento, código, matemáticas, tool calling, agentes y visión: no documentados en la información disponible.

## Casos de uso

- Auditoría de cuantizaciones: usar el modelo como línea base para comparar nuevas cuantizaciones del mismo profesor midiendo KL por token de respuesta, replicando el protocolo de evaluación de Ingot.
- Investigación sobre subredes de Bittensor: analizar cómo evoluciona la fidelidad al profesor entre rondas y qué técnicas de cuantización minimizan la divergencia en 9B.
- Despliegue en GPU de gama media: con ~4,1 GB de pesos, cabe en tarjetas con 8 GB de VRAM y permite servir un 9B conversacional en entornos con presupuesto de memoria ajustado.
- Servicio conversacional local: `llama-server` expone una API compatible con OpenAI y con chat templates Jinja, adecuada para prototipos de asistente en estación de trabajo.
- Evaluación de fidelidad de tokenizador: al heredar el tokenizador de `Ingot-genesis-Affine-9B-4GB`, permite estudiar el impacto del vocabulario en la divergencia respecto al profesor.
- Referencia reproducible en CI de cuantización: fijar el commit `40e2018` del fork de llama.cpp y ejecutar pruebas de regresión de perplejidad/KL sobre un conjunto reducido antes de publicar nuevas cuantizaciones.

## Benchmarks y rendimiento

La única métrica publicada es la divergencia KL frente al profesor BF16:

| Metrica | Ingot-X-Affine-9B | Rey anterior |
|---|---|---|
| KL(profesor ‖ modelo) por token de respuesta (ponderada por dominio) | 0,06742 | 0,07048 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: los pesos ocupan ~4,1 GB; con caché KV y contexto moderado, la inferencia cabe en torno a 5-6 GB de VRAM.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM; RTX 3060 Ti / 4060 Ti / 4070 / 4090 funcionan, y A100/H100 sobran para este tamaño.
- Cabe en GPU de consumo: sí, en tarjetas de 8 GB o más.
- Opciones de despliegue: exclusivamente el fork de Dendrite de llama.cpp (`github.com/DendriteLabs/llama.cpp`) en el commit `40e2018879d328e41cb0695ecaa862755172612c`, compilado con `-DGGML_CUDA=ON`; llama.cpp estándar, Ollama, vLLM y TGI no están soportados según la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ingot-X-Affine-9B | ~8,95B | No disponible | KL 0,06742 vs profesor | No disponible | GGUF, requiere fork de llama.cpp |
| Ingot-genesis-Affine-9B-4GB | ~9B (mismo layout) | No disponible | No disponible | No disponible | GGUF, mismo fork |
| Dendriteholdings/Affine-9B-head | ~9B | No disponible | No disponible | No disponible | Pesos base del que deriva |

No se dispone de información suficiente para comparar con alternativas de código abierto de 9B (por ejemplo, familias Llama o Qwen) en parámetros, contexto y licencia.

## Limitaciones y advertencias

- Licencia no especificada: no se puede asumir uso comercial sin consultar al autor.
- Idiomas soportados no confirmados: no hay garantía de cobertura multilingüe.
- Longitud de contexto desconocida: no se pueden planificar aplicaciones con ventanas largas.
- Dependencia de un fork no estándar de llama.cpp en un commit concreto; actualizaciones del fork pueden romper la carga del GGUF.
- Es una cuantización: introduce pérdida de fidelidad respecto al profesor (KL 0,06742), con posible degradación en dominios minoritarios del conjunto de evaluación.
- Riesgo de alucinación no evaluado en la documentación disponible.
- Sesgos no documentados.
- Está pensado como espejo de una competición; no hay garantía de mantenimiento ni de soporte por parte del autor.

## Enlaces

- Hugging Face: https://huggingface.co/dendriteholdings/Ingot-X-Affine-9B
- Modelo base: https://huggingface.co/dendriteholdings/Affine-9B-head
- Referencia de layout y tokenizador: https://huggingface.co/dendriteholdings/Ingot-genesis-Affine-9B-4GB
- Fork de llama.cpp: https://github.com/DendriteLabs/llama.cpp
- Commit de evaluación: https://github.com/DendriteLabs/llama.cpp/commit/40e2018879d328e41cb0695ecaa862755172612c

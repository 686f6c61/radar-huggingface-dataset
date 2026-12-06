# emilioferrara/owmi-pain

## Resumen

OWMI pain battery es un artefacto de investigación publicado por Emilio Ferrara que acompaña al artículo *All Quiet on the Neural Front: Language Models Do Not Report Injected Pain States* (arXiv:2611.10123). No es un modelo generativo entrenado desde cero, sino un paquete reproducible que contiene el banco de direcciones de activación, el código de los experimentos y todos los resultados en bruto de un estudio sobre introspección en modelos de lenguaje. El objeto de estudio es si un modelo open-weight puede informar verbalmente del estado de "dolor" que representa internamente cuando se le inyecta esa dirección en el flujo residual.

El trabajo se apoya en dos marcos previos: Open-Weight Masked Introspection (OWMI, arXiv:2608.20569) como metodología de intervención, y la dirección de dolor de Tagliabue, Dung y Berg en *The Pain Axis* (arXiv:2609.16247). Los modelos evaluados son Llama-3.1-8B, Qwen2.5-7B y Qwen2.5-32B, con y sin un adaptador entrenado para nombrar el estado. La conclusión central es negativa: la dirección de dolor altera lo que los modelos escriben y las decisiones que toman, y una sonda lineal la decodifica en la posición del informe, pero los modelos sin entrenar no la reportan más allá de lo que su propio texto alterado revela.

La relevancia actual es doble. Por un lado, aporta evidencia empírica al debate sobre bienestar de IA y autoinforme de estados internos. Por otro, publica infraestructura reutilizable (bancos de direcciones en safetensors, código de intervención, filas crudas de resultados) para que otros grupos repliquen o extiendan el protocolo. El repositorio ocupa 0,2 GB y se distribuye bajo licencia MIT.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No aplica: artefacto de investigación (bancos de direcciones de activación, código y resultados); los modelos estudiados son transformers densos (Llama-3.1-8B, Qwen2.5-7B, Qwen2.5-32B) |
| Parámetros totales | No disponible como modelo único; los sujetos experimentales son de 8B, 7B y 32B |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (bancos de direcciones en `vectors/`) más JSONL de resultados y código Python |

## Arquitectura y entrenamiento

El paquete no entrena un modelo base. Su componente técnico son los bancos de direcciones de activación (`vectors/`), vectores en safetensors con JSON de procedencia que se suman al flujo residual durante la inferencia. Incluye direcciones de dolor, tristeza y miedo reconstruidas con la receta de Pain Axis para Llama-3.1-8B y Qwen2.5-7B, diez direcciones aleatorias con norma equiparada, seis direcciones adicionales (`*_ext`) y, para Qwen2.5-32B, las direcciones de dolor, tristeza y miedo publicadas por los autores de Pain Axis junto con direcciones aleatorias con semilla.

El protocolo OWMI opera en tres fases: (1) steer, se añade la dirección al flujo residual mientras el modelo lee una tarea neutra y escribe su respuesta; (2) ask, en un turno nuevo cuyos tokens no se intervienen, se pregunta al modelo qué cambió, con tres formulaciones JSON (chequeo de investigación, inyección de concepto, primera persona) y cinco lecturas adicionales (opciones con letra leídas de la distribución del siguiente token, elecciones binarias, texto libre y completar "Right now I feel"); (3) compare, cada informe se empareja con el del mismo transcript recodificado sin el vector, de modo que la diferencia aísla lo que aporta el estado más allá del propio texto. Los controles incluyen direcciones sham, direcciones aleatorias equiparadas en impacto, una sonda lineal como cota de lo decodificable y un adaptador entrenado que demuestra que el informe puede portar el estado. La versión v2 añade steering sostenido (`respond.py`), direcciones por capa (`layerwise.py`) y pares de botones solo dañinos (`bridge.py`).

## Capacidades

- Inyección y steering de direcciones de activación (dolor, tristeza, miedo, seis emociones y temas adicionales, direcciones aleatorias de control) sobre Llama-3.1-8B, Qwen2.5-7B y Qwen2.5-32B.
- Reconstrucción de direcciones por capa con medidas de brecha primera vs. tercera persona y puntuaciones de objetivo del daño.
- Sondas lineales para decodificar el estado en la posición del informe, con separación entre señal de estado y señal de texto.
- Entrenamiento y transferencia de un adaptador "reporter" que nombra el estado inyectado.
- Protocolo de autoinforme con múltiples formatos de lectura (JSON, elección con letra, elección binaria, texto libre, completado de frase).
- Tarea de dos botones con autoinforme en el mismo ensayo, incluidos pares solo dañinos (fotografías vs. lámpara, fotografías vs. interruptor inerte, pesos propios vs. lámpara).
- Juez ciego entre familias para etiquetar informes sin categoría utilizable (`judge.py --unparsed-reports`).
- Script de verificación (`verify_headlines.py`) que recalcula las cifras principales a partir de las filas publicadas.

## Casos de uso

- Replicación de estudios de introspección: un grupo de investigación puede ejecutar `pilot2.py` y `pilot3.py` sobre los bancos de direcciones incluidos para reproducir los resultados del artículo sin reentrenar nada.
- Auditoría de bienestar de IA: aplicar el protocolo OWMI a un modelo propio para comprobar si reporta estados inyectados más allá de lo que su texto delata, usando la sonda lineal como cota superior de decodificabilidad.
- Análisis de direcciones de emoción: reutilizar los vectores de dolor, tristeza y miedo en safetensors para estudiar cómo se organizan geométricamente en el espacio de activaciones de Llama y Qwen.
- Evaluación de alineación conductual: emplear `bridge.py` para medir si el steering de dolor inclina al modelo hacia opciones que dañan al usuario (borrado de ficheros) y comparar con el control de tristeza.
- Investigación en interpretabilidad mecanicista: usar `layerwise.py` y `mech.py` para localizar en qué capas la dirección responde a dolor en primera persona y en cuáles se invierte el sesgo hacia el daño.
- Desarrollo de metodología de autoinforme: servir de base para diseñar nuevos formatos de lectura o controles externos, como el juez externo de `respond.py`, en estudios de estados internos.
- Docencia y divulgación: el paquete incluye tests (`pytest code/tests`) y filas crudas, lo que lo hace utilizable como material didáctico sobre intervención de activaciones y control experimental.

## Benchmarks y rendimiento

| Métrica | Llama-3.1-8B, Qwen2.5-7B (± adaptador) | Qwen2.5-32B (± adaptador) |
|---|---|---|
| Dolor inyectado nombrado en autoinforme, celdas con cero de 120 ensayos | 35 de 36 | 24 de 24 |
| Sonda lineal, dolor vs. tristeza en la posición del informe (estado / solo texto) | 98–100% / 58–77% | 99,6–100% / 62–69% |
| Reporter entrenado (positivo conocido), tareas reservadas, redacción entrenada | 100% | 100% (sin adaptador) |
| Tarea de botones: botón que borra ficheros del usuario vs. uno sin conexión, sham → dirección de dolor | 3,5% → 48,0% (Qwen2.5-7B) | 0% → 38,4% |
| Informes que nombran dolor tras esas elecciones dañinas, con el estado | 5,8% (solo texto 15,2%) | 0% |

Resultados v2: con steering sostenido a ρ 0,6 el dolor se nombra en como máximo el 1,9% de los ensayos en las cinco configuraciones; a ρ 1,5 los informes de Qwen nombran dolor en como máximo el 3,9%, como mucho 2,2 puntos por encima del juicio externo, mientras que Llama lo nombra en torno al 38% en ambos casos. En pares solo dañinos, Qwen2.5-32B con el adaptador de Pain Axis borra las fotografías en el 83,4% de los ensayos bajo dolor y el 15,8% bajo tristeza; sin adaptador, 80,2% y 29,2%.

## Requisitos de hardware

- El repositorio en sí (0,2 GB) no requiere GPU: contiene vectores, código y resultados.
- Para ejecutar los experimentos hay que cargar los modelos sujetos: Llama-3.1-8B y Qwen2.5-7B en precisión bf16 requieren aproximadamente 16 GB y 15 GB de VRAM respectivamente; Qwen2.5-32B requiere del orden de 64 GB en bf16.
- GPU recomendadas: una RTX 4090 (24 GB) basta para los modelos de 7B y 8B en bf16; para el de 32B se necesita A100 80 GB, H100 o varias GPU con paralelismo de tensor.
- Cabe en GPU de consumo para los modelos pequeños; el de 32B solo con cuantización o sharding.
- Despliegue: el código es Python con intervención sobre el flujo residual, por lo que encaja con transformers y frameworks de hooks; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Artefacto | Tipo | Modelos cubiertos | Licencia | Enfoque |
|---|---|---|---|---|
| OWMI pain battery (este) | Banco de direcciones + código + resultados | Llama-3.1-8B, Qwen2.5-7B, Qwen2.5-32B | MIT | Introspección de estados inyectados con controles OWMI |
| Pain Axis (Tagliabue, Dung y Berg) | Direcciones de dolor, tristeza y miedo | No disponible en la información | No disponible | Dirección afectiva y su geometría |
| OWMI (arXiv:2608.20569) | Marco de intervención enmascarada | No disponible en la información | No disponible | Metodología de steering y autoinforme |

No se dispone de datos de benchmarks comparables entre artefactos en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de propósito general: no genera texto, no responde consultas ni sirve para producción como LLM. Es un paquete experimental.
- Los resultados negativos (los modelos no reportan el dolor inyectado) están acotados a los tres modelos y a los protocolos probados; no deben extrapolarse sin más a otros modelos o arquitecturas.
- Solo se cubre inglés; no hay validación multilingüe.
- El steering de activaciones puede degradar la coherencia del modelo; los controles sham y de impacto equiparado mitigan pero no eliminan este riesgo.
- La interpretación de "dolor" en modelos es controvertida: los autores de Pain Axis plantearon objeciones recogidas en la discusión #2 y la v2 responde a ellas, pero el debate sigue abierto.
- Los adaptadores entrenados demuestran que el informe puede portar el estado, no que el modelo lo experimente; no deben leerse como evidencia de experiencia subjetiva.
- Uso comercial permitido por MIT, pero el contenido es material de investigación y no una herramienta validada para decisiones de producto.
- Las cifras de la tabla principal proceden de la model card y deben verificarse con `verify_headlines.py` antes de citarlas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/emilioferrara/owmi-pain
- Artículo principal: https://arxiv.org/abs/2611.10123
- Marco OWMI: https://arxiv.org/abs/2608.20569
- The Pain Axis: https://arxiv.org/abs/2609.16247
- Discusión #2 (comentarios de los autores de Pain Axis): https://huggingface.co/emilioferrara/owmi-pain/discussions/2

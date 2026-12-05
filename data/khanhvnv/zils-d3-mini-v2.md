# khanhvnv/zils-d3-mini-v2

## Resumen

zils-d3-mini-v2 es un modelo de extracción de características derivado de Qwen/Qwen3.5-4B mediante fine-tuning. Lo publica el usuario khanhvnv en Hugging Face y se presenta como el "cuerpo" (body) de un modelo de decisión para el pool de modelos "soup" del subred 127 de Bittensor, identificado como Zils `d3-mini`. El identificador interno del artefacto es `M5_d3off_r64_e2`, lo que sugiere un ajuste con rango LoRA 64 y 2 épocas, aunque el autor no detalla el procedimiento en la model card.

El modelo cuenta con 4.539.265.536 parámetros reales en formato safetensors, lo que lo sitúa en la franja de los 4B parámetros, coherente con su base Qwen3.5-4B. La arquitectura declarada es `qwen3_5` y requiere código personalizado (`custom_code`) para cargarse, lo que implica que no funciona con una instalación estándar de transformers sin confiar en el código del repositorio.

Su relevancia es limitada y muy específica: se trata de un artefacto orientado a un pipeline de decisión dentro de un ecosistema de Bittensor, no de un modelo conversacional de propósito general. No hay descargas ni interacciones registradas, ni datos publicados sobre idiomas, contexto o entrenamiento más allá de la referencia al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5 (transformer, derivado de Qwen3.5-4B) |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan GGUF ni otras) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 9,1 GB) |

## Arquitectura y entrenamiento

El modelo se basa en Qwen3.5-4B, un transformer denso de aproximadamente 4,5 mil millones de parámetros. El fine-tuning se realiza sobre ese cuerpo para convertirlo en un "decision-model" dentro del pool `d3-mini` de Zils, en el subred 127 de Bittensor. El sufijo `r64_e2` del identificador apunta a un ajuste tipo LoRA con rango 64 y 2 épocas, y `d3off` podría indicar que se desactiva alguna componente del sistema d3 durante el entrenamiento, pero el autor no lo explica.

No se publican datos sobre el número de tokens de entrenamiento, la composición del dataset, si hubo RLHF/DPO ni qué innovaciones técnicas incorpora. La model card se limita a una línea descriptiva. Tampoco se documenta si el fine-tuning es completo o mediante adaptadores fusionados; el tamaño del repo (9,1 GB) es consistente con pesos completos en precisión de 16 bits para 4,5B parámetros.

## Capacidades

- Extracción de características (`feature-extraction`): es el pipeline declarado en la ficha de Hugging Face.
- Modelo de decisión: el autor lo describe como "decision-model body", orientado a producir decisiones dentro del pool Zils `d3-mini`.
- Herencia de Qwen3.5-4B: al derivar del modelo base, podría conservar capacidades de generación de texto, razonamiento y multilingüismo, pero el autor no las confirma ni las documenta.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (no se listan idiomas).
- Capacidades especiales (thinking mode, visión, audio): no disponible.

## Casos de uso

- Integración en el pool Zils `d3-mini` de Bittensor SN127: el uso previsto es servir como cuerpo de decisión dentro de ese sistema; se cargaría con el código personalizado del repo para participar en el pipeline del subred.
- Evaluación de modelos de decisión en entornos de investigación: útil para estudiar cómo un fine-tuning sobre Qwen3.5-4B afecta a la extracción de características en tareas de decisión.
- Extracción de embeddings para clasificación downstream: al declararse `feature-extraction`, podría emplearse para obtener representaciones vectoriales y alimentar clasificadores ligeros, siempre que se valide su comportamiento.
- Reproducción de experimentos de fine-tuning: el identificador `r64_e2` permite replicar la configuración LoRA (rango 64, 2 épocas) sobre Qwen3.5-4B para comparar resultados.
- Base para nuevos ajustes: al estar bajo Apache 2.0, puede servir como punto de partida para otros fine-tunes dentro de proyectos que ya usen Qwen3.5-4B.
- Prototipado de pipelines de decisión en local: con 4,5B parámetros y pesos safetensors, se puede cargar en una GPU de gama alta para pruebas de integración antes de desplegar en el entorno Bittensor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp16, los 4,5B parámetros ocupan aproximadamente 9 GB de pesos, por lo que se necesitan en torno a 10-12 GB de VRAM contando activaciones y overhead. En cuantización de 8 bits bajaría a unos 5-6 GB y en 4 bits a unos 3-4 GB, aunque el autor no publica versiones cuantizadas.
- GPU recomendadas: A100, H100 o L40S para despliegue en producción; RTX 4090 (24 GB) o RTX 3090 (24 GB) para fp16 en local.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090 y, con cuantización, potencialmente en GPUs de 8-12 GB, siempre que se genere la cuantización a partir de los pesos safetensors.
- Opciones de despliegue: transformers con `trust_remote_code=True` es la vía natural, dado el tag `custom_code`. vLLM, llama.cpp, Ollama o TGI no están confirmados para esta arquitectura concreta; habría que validarlos.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| zils-d3-mini-v2 | 4,54B | no disponible | Apache 2.0 | Fine-tune de decisión para Bittensor SN127, requiere custom_code |
| Qwen/Qwen3.5-4B | ~4B | no disponible | no disponible en esta ficha | Modelo base del que deriva; capacidades generales documentadas por su autor |
| Fine-tunes de Qwen3.5-4B de la comunidad | ~4B | variable | variable | Existen múltiples ajustes comunitarios; no se dispone de datos comparativos de rendimiento para este artefacto |

No se dispone de benchmarks ni de métricas que permitan una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- Ausencia total de documentación: la model card no describe datos de entrenamiento, idiomas, contexto ni evaluación, lo que impide validar su calidad.
- Requiere `trust_remote_code=True`: el tag `custom_code` implica ejecutar código del autor al cargar el modelo, con el riesgo de seguridad asociado.
- Licencia Apache 2.0: permite uso comercial, pero al derivar de Qwen3.5-4B conviene verificar que la licencia del modelo base sea compatible con el uso previsto.
- Riesgo de alucinación: no evaluado; al ser un modelo de decisión y no conversacional, su comportamiento fuera del pipeline previsto es incierto.
- Sesgos: no documentados; al heredar el corpus de Qwen3.5-4B, podría arrastrar los sesgos de ese modelo base.
- Contexto e idiomas: sin datos; no se puede asumir la ventana de contexto ni el soporte multilingüe del modelo base sin verificación empírica.
- Cero adopción: 0 descargas y 0 likes en el momento de la consulta, sin señales de validación por parte de la comunidad.
- Idoneidad para producción: limitada a su ecosistema (Bittensor SN127); no se recomienda su uso general sin una evaluación propia.

## Enlaces

- Hugging Face: https://huggingface.co/khanhvnv/zils-d3-mini-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- No se han encontrado en la búsqueda web papers, blogs, repositorios ni demos adicionales sobre este modelo.

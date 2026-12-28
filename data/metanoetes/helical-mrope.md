# metanoetes/helical-mrope

## Resumen

Helical M-RoPE es un conjunto de checkpoints entrenados en PyTorch para modelos del mundo de vídeo causal, publicados por el usuario metanoetes. El artefacto principal es el repositorio de Hugging Face metanoetes/helical-mrope, que acompaña al artículo "Helical M-RoPE: Event-Clock Temporal Indexing and Trainable Physical KV Eviction for Causal Video World Models" y a su repositorio de GitHub. No es un modelo de lenguaje: es una familia de modelos de mundo para robótica, con pesos de 81,6 M a 197,0 M de parámetros entrenados sobre el conjunto DROID con condicionamiento por acciones.

El repositorio incluye 18 checkpoints (variantes Jacobian helical, M-RoPE estándar, FoX, CoPE, EMA-FoX y helical de una sola capa, con 2 o 3 semillas) más un split de validación de DROID en eval_data. Técnicamente, el trabajo propone un indexado temporal por reloj de eventos para el embedding posicional rotatorio (M-RoPE) y un mecanismo entrenable de evicción física de KV cache, orientado a modelar dinámica de vídeo de forma causal y eficiente en memoria.

Su relevancia es acotada pero específica: es material reproducible y verificado con SHA256 para investigar la evicción de KV cache y el indexado temporal en modelos de mundo robóticos, con 7,9 GB de repo y licencia MIT. No hay información sobre idiomas, cuantización ni benchmarks publicados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal para modelado de vídeo (video-world-model) con M-RoPE; indexado temporal helical por reloj de eventos y evicción de KV cache entrenable |
| Parametros totales | 81,6 M / 81,8 M / 81,9 M (variantes 2-tier) y 197,0 M / 197,3 M (variantes de mayor tamaño) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoints en PyTorch .pt; el manifiesto menciona w4 y w2 como configuraciones de ventana, no como cuantización de pesos) |
| Idiomas soportados | no aplica (modelo de vídeo/robótica) |
| Licencia | MIT |
| Formato de pesos | PyTorch (.pt), 19 archivos publicados con SHA256 en manifest.json |

## Arquitectura y entrenamiento

La arquitectura es un transformer causal para modelado de vídeo con codificación posicional rotatoria multimodal (M-RoPE). Sobre esa base se introduce el indexado temporal "helical", basado en un reloj de eventos, y una evicción de KV cache de tipo "física" entrenable. El repositorio permite comparar ablaciones: Jacobian helical de 2 tier, M-RoPE estándar de 2 tier, FoX (Fox/Dekker), CoPE por frame, EMA-FoX y una variante helical ingenua de 1 tier con rotación media. Las variantes llevan identificadores de configuración como w4 y w2, además de etapas de entrenamiento s3000 y s3500, lo que indica brazos controlados frente a líneas base.

El entrenamiento usa DROID con condicionamiento por acciones: los checkpoints del grupo droid_82m_act se entrenaron durante 3000 pasos y los de droid_197m_act durante 3500 pasos, con semillas 42, 101 y 202 en el caso de 81,6 M. No se indica el número de tokens, la composición del dataset ni si hubo RLHF o DPO. El split de validación incluido cubre n=128 a 15 fps, ref128 y n=32 a 5 fps con Pause64 tokens y acciones de 16 dimensiones, lo que confirma que las acciones son vectores de 16 componentes.

## Capacidades

- Modelado y predicción de vídeo causal condicionado por acciones para robótica.
- Indexado temporal por reloj de eventos (helical) sobre M-RoPE, con varias líneas base para comparar.
- Evicción de KV cache entrenable, pensada para reducir memoria en secuencias largas.
- Variantes con distintos esquemas posicionales: helical 2-tier, M-RoPE estándar, FoX, CoPE y EMA-FoX.
- Verificación reproducible de checkpoints mediante SHA256 y script de validación.
- No soporta generación de texto, código, matemáticas ni diálogo multilingüe: no es un modelo de lenguaje.
- No se documenta soporte de tool calling, agentes, visión general ni modo thinking.

## Casos de uso

- Investigación en modelos del mundo de vídeo: utilidad para replicar el artículo sobre indexado temporal helical y evicción de KV cache usando los checkpoints con semillas fijas.
- Benchmarking de esquemas posicionales: comparar directamente Jacobian helical frente a M-RoPE, FoX y CoPE en la misma configuración DROID act-cond y así aislar el efecto del indexado temporal.
- Planificación robótica basada en modelo: usar los checkpoints de 81,6 M y 197,0 M para predecir rollouts condicionados por acciones de 16 dimensiones sobre trayectorias del dominio DROID.
- Evaluación de eficiencia de memoria: medir el impacto de la evicción física de KV cache frente a la variante base en ventanas de contexto controladas (w4 frente a w2).
- Reproducibilidad de experimentos: validar integridad de pesos con manifest.json y el script scripts/verify_hf_checkpoint.py antes de entrenar o evaluar.
- Prototipado en investigación con presupuesto de cómputo limitado: los tamaños de 82 M y 197 M permiten iteraciones rápidas en GPU de gama media frente a modelos de vídeo de miles de millones de parámetros.
- Docencia sobre atención y memoria en modelos generativos de vídeo: el abanico de líneas base sirve para ilustrar diferencias entre esquemas posicionales y estrategias de evicción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; por tamaño de checkpoint, los pesos en fp32 ocupan del orden de 312 MB (81,6 M) a 752 MB (197 M). Con estado de KV cache, estado de optimizador o procesamiento de vídeo a 15 fps, el consumo real será mayor y no está documentado.
- GPU recomendadas: no disponibles. Los checkpoints se distribuyen como PyTorch .pt para manipulación en entrenamiento y evaluación, no como GGUF o safetensors de despliegue.
- Cabe en GPU de consumo: sí en términos de peso (menos de 1 GB), pero no hay datos sobre VRAM real con lotes de vídeo.
- Opciones de despliegue: no se documentan servidores de inferencia (vLLM, TGI, Ollama, llama.cpp). El flujo indicado es instalar el repositorio de GitHub y ejecutar scripts/verify_hf_checkpoint.py.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Helical M-RoPE (este) | 81,6 M / 197,0 M | no disponible | Modelo de mundo de vídeo con M-RoPE helical y evicción de KV cache entrenable | MIT | PyTorch .pt en Hugging Face y GitHub |
| M-RoPE estándar (incluido como línea base) | 81,9 M / 197,3 M | no disponible | M-RoPE convencional en la misma configuración DROID | MIT | Mismo repo |
| FoX / CoPE (incluidos como líneas base) | 81,8 M | no disponible | Codificación posicional alternativa en la misma configuración | MIT | Mismo repo |
| Modelos de mundo basados en vídeo de gran escala | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han identificado en la información disponible modelos externos comparables con los que contrastar parámetros, contexto y rendimiento.

## Limitaciones y advertencias

- No es un modelo generalista: está entrenado específicamente sobre DROID con condicionamiento por acciones y no cubre tareas de lenguaje, código o diálogo.
- Descargas 0 y likes 0 en el momento de la consulta; no hay evidencia de uso de terceros ni evaluación independiente.
- No se documentan métricas de rendimiento, ni número de tokens de entrenamiento, ni composición del dataset; la reproducibilidad de la calidad del modelo no está verificada más allá del hash de los pesos.
- El tamaño del repositorio es de 7,9 GB repartido en 19 archivos de hasta 752 MB, lo que implica requisitos de almacenamiento y descarga relevantes.
- Riesgo de alucinación: no aplica directamente al tratarse de un modelo de vídeo, pero no hay garantía documentada sobre fidelidad física de los rollouts generados.
- Sesgos: desconocidos; dependen del dataset DROID, cuya composición demográfica y de escenarios no se detalla aquí.
- El mecanismo de evicción de KV cache es una contribución experimental (variantes w4 y w2) y no hay evidencia publicada de comportamiento en producción.
- La licencia MIT permite uso comercial y modificación, pero el material se presenta como checkpoints de investigación; no se ofrece soporte ni mantenimiento.
- Las etiquetas indican region:us y no se informa de restricciones geográficas adicionales.

## Enlaces

- Repositorio de Hugging Face: https://huggingface.co/metanoetes/helical-mrope
- Repositorio de GitHub: https://github.com/metanoetes/helical-mrope
- Script de verificación: scripts/verify_hf_checkpoint.py (en el repositorio de GitHub)
- Manifiesto de checksums: manifest.json (en el repositorio de Hugging Face)
- Paper, blog y demo: no disponibles en la información proporcionada

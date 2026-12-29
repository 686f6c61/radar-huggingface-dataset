# fedegr/zl1

## Resumen

`fedegr/zl1`, publicado en Hugging Face como "Zils d3-lite Calibrated Decision Body", es un ajuste fino (fine-tune) del modelo base Qwen/Qwen3.5-0.8B realizado por el usuario `fedegr`. Se presenta como un "decision-model", lo que sugiere un enfoque orientado a tareas de decision y calibracion de respuestas sobre resultados del mundo real con multiples dominios.

El modelo cuenta con 852.985.920 parametros (aproximadamente 0,85 mil millones), lo que lo situa en la categoria de modelos pequenos aptos para hardware modesto o despliegue en local. El repositorio tiene un tamano de 1,7 GB y los pesos se distribuyen en formato safetensors.

El modelo se publica bajo licencia Apache 2.0 a fecha 29 de diciembre de 2026, sin descargas ni likes registrados en el momento de la consulta. La informacion disponible del autor es muy escasa: apenas una linea descriptiva y las etiquetas del Hub, por lo que muchas especificaciones quedan sin documentar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen/Qwen3.5-0.8B (no se detalla configuracion de capas, atencion o dimensiones en la informacion disponible) |
| Parametros totales | 852.985.920 |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponibles (se publican pesos en safetensors; no se listan versiones cuantizadas) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se presenta como un ajuste fino del modelo base Qwen/Qwen3.5-0.8B, identificado por el autor con las etiquetas `zils`, `d3-lite` y `decision-model`. El sufijo "d3-lite" que aparece en la model card y en los tags indica que el autor trabaja con una familia propia de modelos ligeros, aunque no se documenta la arquitectura interna especifica mas alla de heredar la del modelo base.

El autor describe el entrenamiento como un "fine-tuned d3-lite (0.8B) body on multi-domain resolved real-world outcomes", es decir, un ajuste sobre resultados resueltos y reales de multiples dominios. No se aportan detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, si hubo RLHF, DPO u otras tecnicas de alineacion, ni innovaciones tecnicas adicionales como decodificacion especulativa o mecanismos de atencion alternativos. Tampoco se indica el hardware, la duracion ni la metodologia de evaluacion.

## Capacidades

- Generacion de texto y razonamiento de proposito general, heredados del modelo base Qwen/Qwen3.5-0.8B.
- Enfoque declarado como "decision-model", orientado a tareas de decision y calibracion.
- Capacidades de codigo, matematicas, tool calling o agentes: no disponibles en la informacion proporcionada.
- Soporte multilingue: no disponible (los metadatos del Hub no listan idiomas).
- Otras capacidades especiales (vision, audio, modo de razonamiento explicito): no disponibles.

## Casos de uso

- Clasificacion y puntuacion de decisiones sobre dominios concretos: dado que el autor lo describe como "decision-model" entrenado sobre resultados reales, puede integrarse en un pipeline de enrutado o priorizacion donde deba asignar una puntuacion o clasificacion a cada entrada.
- Prototipado de agentes en local con hardware limitado: al tener 0,85 mil millones de parametros, es viable ejecutarlo en una GPU de consumo para experimentar con prompts y flujos de decision antes de escalar a modelos mayores.
- Filtrado previo en pipelines de datos: puede servir como clasificador o modelo de segunda pasada para descartar entradas antes de enviarlas a un modelo grande, reduciendo coste de inferencia.
- Investigacion de calibracion de respuestas: el termino "calibrated" en el nombre sugiere utilidad para estudiar calibracion de probabilidades o de confianza en modelos pequenos.
- Ajuste adicional (fine-tuning) sobre una base pequena: al ser un fine-tune de Qwen3.5-0.8B bajo Apache 2.0 y en safetensors, puede reutilizarse como punto de partida de nuevos experimentos de ajuste en entornos academicos.
- Evaluacion comparativa de fine-tunes comunitarios: sirve como referencia cuando se comparan modelos derivados del mismo Qwen3.5-0.8B en benchmarks propios o en tareas de decision.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con 0,85 mil millones de parametros, en FP16 se necesitan del orden de 1,7 GB solo para pesos; en 8 bits aproximadamente 0,9 GB; en 4 bits alrededor de 0,5 GB. A ello debe sumarse la memoria del contexto y la caché KV, no cuantificada porque no se indica la longitud de contexto.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (GTX 1650, RTX 3050 en adelante) en cuantizacion de 8 o 4 bits; en FP16 se recomienda al menos 6-8 GB (RTX 2060, RTX 3060, RTX 4060). Para despliegue en produccion con vLLM o TGI podria usarse una A100, L4 o L40S, aunque la informacion proporcionada no especifica configuraciones de servidor.
- Cabe en GPU de consumo: si, en el rango de 0,5-1,7 GB de pesos mas el overhead de contexto.
- Opciones de despliegue: llama.cpp y Ollama si se generan o publican conversiones GGUF (no listadas en el repositorio); vLLM/TGI no son necesarios dado el tamano, pero podrian usarse en entornos servidos. Transformers (Hugging Face) es la via mas directa al estar en safetensors.
- Latencia y throughput estimados: no disponibles (no se han publicado mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| fedegr/zl1 (este) | 852.985.920 | No disponible | Apache 2.0 | Fine-tune de Qwen/Qwen3.5-0.8B, etiquetado como decision-model |
| Qwen/Qwen3.5-0.8B | No disponible en la informacion | No disponible | No disponible en la informacion | Modelo base del que deriva zl1 |
| Otros fine-tunes de Qwen3.5-0.8B | No disponible | No disponible | No disponible | No se han identificado alternativas concretas en la informacion proporcionada |

No se dispone de datos comparativos adicionales. El modelo base Qwen/Qwen3.5-0.8B constituye la referencia natural, pero la informacion proporcionada no incluye sus especificaciones completas ni resultados de benchmarks.

## Limitaciones y advertencias

- Informacion documental muy escasa: la model card original consta de una sola frase, sin detalles de entrenamiento, datos, idiomas ni evaluaciones.
- Sin benchmarks publicados: no es posible verificar las capacidades declaradas del modelo.
- Riesgo de alucinacion: inherente a los modelos de 0,85 mil millones de parametros; sin datos de entrenamiento ni evaluacion, no se puede acotar.
- Sesgos y cobertura de idiomas desconocidos: los metadatos no declaran idiomas soportados.
- Contexto desconocido: no se documenta la ventana maxima, lo que complica planificar despliegues en produccion.
- Licencia Apache 2.0: permite uso comercial, pero el usuario debe verificar obligaciones de atribucion y de trato del modelo base Qwen/Qwen3.5-0.8B.
- Popularidad nula en el momento de la consulta (0 descargas, 0 likes): no hay evidencia publica de uso en produccion ni de validacion externa.
- La calibracion sugerida por el nombre ("Calibrated") no ha sido verificada por terceros ni documentada con metricas.

## Enlaces

- Hugging Face: https://huggingface.co/fedegr/zl1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B (referencia indicada en los metadatos del Hub)

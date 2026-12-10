# delawn/Qwen-3.8-Abliterated-Post-Trained-For-PentAGI

## Resumen

El modelo `delawn/Qwen-3.8-Abliterated-Post-Trained-For-PentAGI` es un derivado comunitario publicado en Hugging Face por el usuario "delawn", construido a partir de la familia Qwen (presumiblemente Qwen3, dado el nombre). El identificador "Abliterated" sugiere que se han aplicado técnicas de eliminación o atenuación de rechazos (abliteration) sobre el modelo base, y "Post-Trained-For-PentAGI" indica un ajuste posterior orientado a un propósito concreto no documentado públicamente. El repositorio contiene pesos en formato GGUF, lo que lo hace directamente desplegable en llama.cpp y herramientas compatibles.

El dato objetivo disponible es el número de parámetros: 27.320.697.856, es decir, aproximadamente 27,3 mil millones de parámetros. Este tamaño lo sitúa en la franja de modelos tipo 27B-32B, coherente con arquitecturas densas de la familia Qwen. El repositorio ocupa 16,8 GB, lo que corresponde a una cuantización de los pesos en GGUF (no a los pesos originales en precisión completa).

La información pública es muy escasa: cero descargas, un único "like", sin model card descriptiva, sin licencia declarada y sin idiomas especificados. Cualquier evaluación rigurosa debe tratar este modelo como un artefacto experimental de procedencia incierta y no auditado, adecuado solo para experimentación controlada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (presumiblemente familia Qwen3; no confirmado en la model card) |
| Parametros totales | 27.320.697.856 (~27,3 B) |
| Parametros activos | no disponible (no hay indicios de que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (el repo contiene pesos cuantizados; niveles concretos no disponibles) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se dispone de información publicada sobre la arquitectura interna más allá de lo inferible del nombre y del recuento de parámetros. Por el identificador "Qwen-3.8" y el tamaño (~27,3 B), lo más plausible es que se trate de un transformer decoder-only de la familia Qwen3, pero la model card no confirma ni la arquitectura exacta, ni el número de capas, ni la dimensión de los embeddings, ni la ventana de contexto nativa.

Respecto al entrenamiento, el sufijo "Abliterated" indica que se ha aplicado abliteration, una técnica que modifica los pesos (típicamente proyectando fuera la dirección de rechazo en el espacio de activaciones) para reducir las negativas del modelo a peticiones que el modelo base rechazaría. El sufijo "Post-Trained-For-PentAGI" sugiere un ajuste fino posterior con un objetivo no documentado. No hay información sobre el volumen de tokens de entrenamiento, la composición del dataset, ni si se usaron RLHF, DPO u otras técnicas de alineación. No se han publicado detalles técnicos verificables.

## Capacidades

- Generación de texto conversacional: los tags del repo incluyen "conversational", lo que indica que está orientado a diálogo multi-turno.
- Razonamiento y generación de código: presumiblemente heredadas del modelo base Qwen, aunque no verificadas en este derivado.
- Modo "sin rechazos" (abliterated): se espera que responda a peticiones que el modelo base declinaría; esto es una capacidad declarada por el nombre, no verificada empíricamente.
- Tool calling / function calling: no disponible (no confirmado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no confirmado).
- Capacidades multilingües: no disponible (los idiomas no están declarados).
- Capacidades especiales (visión, audio, thinking mode): no disponible.

## Casos de uso

- Experimentación en investigación sobre abliteration: el modelo sirve como sujeto de estudio para medir cómo la eliminación de la dirección de rechazo afecta a la calidad general, la coherencia y la seguridad de las respuestas, comparándolo con el Qwen base.
- Pruebas de robustez y red-teaming controlado: útil en entornos de laboratorio para evaluar la eficacia de filtros de seguridad externos, dado que el modelo está deliberadamente desalineado en materia de rechazos.
- Evaluación de pipelines GGUF: al estar empaquetado en GGUF, permite probar el rendimiento de llama.cpp, Ollama o servidores compatibles con un modelo de ~27 B en cuantización.
- Generación de texto creativo sin restricciones temáticas: en contextos de ficción o escritura donde el modelo base podría ser más conservador, aunque con la advertencia de que la calidad no está verificada.
- Benchmarking comparativo de derivados comunitarios: sirve para contrastar con otros fine-tunes de la misma base y medir degradación por abliteration.
- Despliegue local en hardware de gama alta para pruebas de latencia y throughput con cuantizaciones GGUF de 27 B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 27,3 B de parámetros, una cuantización Q4_K_M ronda los 16-17 GB (coincide con el tamaño del repo de 16,8 GB); Q5_K_M ~19-20 GB; Q8_0 ~29 GB; FP16 ~55 GB.
- GPU recomendadas: para Q4 en adelante, una RTX 4090 (24 GB) o RTX 3090 (24 GB) es suficiente; para Q8 o contexto largo conviene A100 40/80 GB o H100.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 con cuantizaciones Q4/Q5; en GPUs de 16 GB solo con cuantizaciones más agresivas (Q3 o inferiores) o descarga parcial a RAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, servidores compatibles con GGUF; vLLM y TGI requerirían pesos en safetensors, no incluidos en el repo.
- Latencia y throughput estimados: no disponibles (no hay mediciones publicadas).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| delawn/Qwen-3.8-Abliterated-Post-Trained-For-PentAGI | ~27,3 B | no disponible | no disponible | GGUF en HF, 0 descargas |
| Qwen3 (base oficial, familia ~27-32 B) | ~27-32 B | hasta 128K en variantes oficiales | Apache 2.0 (variantes Qwen3) | Amplia, con model card y benchmarks |
| Gemma 2 27B | 27 B | 8K | Gemma Terms | Amplia, con benchmarks oficiales |
| Mistral Small 24B | 24 B | 128K | Apache 2.0 | Amplia, con benchmarks oficiales |

La comparación directa con el Qwen base es la más relevante: este derivado no aporta documentación ni métricas, mientras que el modelo oficial sí publica benchmarks, licencia y contexto. Frente a Gemma 2 27B y Mistral Small 24B, el derivado carece de garantías de calidad y de licencia clara.

## Limitaciones y advertencias

- Procedencia y autoría no verificadas: el repo no incluye model card, paper ni detalles de entrenamiento; no es posible auditar qué se hizo exactamente al modelo.
- Licencia ausente: sin licencia declarada, el uso comercial es jurídicamente incierto y potencialmente no permitido; además, la licencia del modelo base Qwen podría imponer condiciones que este derivado no aclara.
- Abliteration: la eliminación de la dirección de rechazo degrada típicamente la coherencia y puede aumentar respuestas inseguras, sesgadas o dañinas; no apto para producción sin filtros externos.
- Riesgo de alucinación: no evaluado en este derivado; se desconoce si el post-entrenamiento lo agrava.
- Contexto e idiomas desconocidos: no hay datos sobre la ventana de contexto efectiva ni sobre el rendimiento multilingüe.
- Cero adopción: 0 descargas y 1 like indican ausencia de validación por la comunidad; no hay evidencia de calidad.
- Formato GGUF únicamente: limita el despliegue a motores compatibles y dificulta el ajuste fino posterior.
- Sin benchmarks: no se puede comparar objetivamente con el modelo base ni con alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/delawn/Qwen-3.8-Abliterated-Post-Trained-For-PentAGI
- Modelo base Qwen (referencia, familia oficial): https://huggingface.co/Qwen
- llama.cpp (motor GGUF): https://github.com/ggerganov/llama.cpp
- Ollama (despliegue GGUF): https://ollama.com

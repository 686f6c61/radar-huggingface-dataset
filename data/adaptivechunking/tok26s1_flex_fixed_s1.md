# AdaptiveChunking/tok26s1_flex_fixed_s1

## Resumen

tok26s1_flex_fixed_s1 es un modelo de investigación desarrollado por el colectivo AdaptiveChunking, centrado en el estudio de la tokenización dinámica a nivel de byte mediante una arquitectura H-Net. No es un modelo de lenguaje conversacional al uso, sino un artefacto experimental de tokenización y representación: procesa flujos de bytes y aprende a segmentarlos dinámicamente (dynamic chunking) en lugar de depender de un vocabulario BPE predefinido. El modelo se entrenó con el framework beetle-hnet bajo el objetivo "flex" y un esquema de dechunking basado en media móvil exponencial (ema).

Con 22.516.992 parámetros totales (unos 22,5 millones), es un modelo pequeño orientado a validar hipótesis sobre segmentación adaptativa de bytes, no a competir en tareas generativas de propósito general. El entrenamiento cubrió 5090 pasos con lotes de 32 secuencias de 1024 bytes y seis idiomas (inglés, turco, ruso, hindi, tailandés y chino), lo que sugiere un interés explícito en lenguas con sistemas de escritura diversos y sin separadores claros.

Su relevancia actual reside en la línea de investigación sobre tokenización libre de vocabulario y modelos byte-level, donde la longitud de contexto efectiva y la eficiencia dependen de cómo se agrupan los bytes. Este checkpoint concreto (semilla 1, variante "fixed") forma parte de una familia de experimentos comparables alojados bajo el mismo autor, y su licencia Apache 2.0 facilita la reproducibilidad y la inspección del estado del entrenador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | H-Net (beetle-hnet), procesamiento a nivel de byte con chunking dinámico |
| Parametros totales | 22.516.992 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenado con secuencias de 1024 bytes) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | en, tr, ru, hi, th, zh (según datos de entrenamiento) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (con tensores tied almacenados una sola vez), checkpoint.pt del entrenador |

## Arquitectura y entrenamiento

La arquitectura es una H-Net, una variante de red jerárquica orientada a operar sobre bytes y aprender fronteras de segmentación de forma dinámica. El objetivo declarado es "flex" con un esquema de dechunking "ema", lo que implica que el modelo aprende a agrupar bytes en unidades de longitud variable y a reconstruirlos mediante un decodificador guiado por media móvil exponencial. Los tensores están atados (tied weights): `model.safetensors` almacena cada tensor compartido una sola vez y `config.json` incluye un mapa `tied_weights` que relaciona los nombres eliminados con los almacenados.

El entrenamiento consistió en 5090 pasos con lotes de 32 secuencias de 1024 bytes, sobre un corpus multilingüe de seis idiomas (inglés, turco, ruso, hindi, tailandés y chino), seleccionados probablemente para cubrir alfabetos latino, cirílico, devanagari, tailandés (sin espacios) y hanzi. No se documentan fases de RLHF ni DPO, ni el número total de tokens vistos más allá de la aritmética derivada de los pasos (5090 × 32 × 1024 ≈ 166,8 millones de bytes). El repositorio conserva ramas `step-N` con checkpoints intermedios en una programación logarítmica por fases (0, 1, 2, 4, 6, 8, 16, ...), además de la rama `main` con los pesos finales, `log.jsonl`, `final.json` y sondas de frontera FLORES+ en `probe/`.

## Capacidades

- Procesamiento y segmentación de flujos de bytes con chunking dinámico aprendido.
- Reconstrucción/decodificación de bytes mediante dechunking con media móvil exponencial.
- Modelado multilingüe a nivel de byte en seis idiomas (en, tr, ru, hi, th, zh).
- Evaluación de fronteras de segmentación mediante sondas FLORES+ (`probe/`), orientadas a medir calidad de chunking.
- Inspección y reanudación del entrenamiento gracias al estado completo del entrenador (`training_state/checkpoint.pt`).
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Investigación en tokenización sin vocabulario: usar el modelo para estudiar cómo emergen fronteras de segmentación en corpus multilingües y comparar con BPE o SentencePiece sobre los mismos datos.
- Análisis de lenguas sin separadores: aplicar el modelo a tailandés o chino para evaluar si el chunking dinámico captura unidades morfológicas mejor que la tokenización estadística.
- Reproducción de experimentos: cargar las ramas `step-N` y el `checkpoint.pt` para reanudar el entrenamiento exactamente donde se dejó, útil en trabajos de ablación con semillas controladas.
- Evaluación de fronteras con FLORES+: emplear las sondas `probe/` para medir la calidad de segmentación sobre textos paralelos y comparar entre checkpoints intermedios.
- Baseline para modelos byte-level: servir como referencia de 22,5 M de parámetros en comparativas de eficiencia frente a transformers byte-level con vocabulario fijo.
- Estudio de compresión y eficiencia: analizar la relación entre longitud de chunk aprendida y tasa de compresión efectiva sobre flujos de bytes, con vistas a reducir el coste de contexto en modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo referencia sondas de frontera FLORES+ en el directorio `probe/`, sin cifras numéricas publicadas.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para los 22,5 M de parámetros (≈90 MB de pesos), más overhead de activaciones y estado del chunker.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no requiere A100 ni H100.
- Cabe holgadamente en GPU consumer (RTX 3060, RTX 4090, e incluso iGPU con suficiente memoria compartida).
- Opciones de despliegue: PyTorch nativo con `huggingface_hub` y `torch.load`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; al ser un modelo de 22,5 M de parámetros sobre secuencias de 1024 bytes, la latencia esperada es muy baja, pero no se aportan medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| tok26s1_flex_fixed_s1 | 22,5 M | 1024 bytes (entrenamiento) | H-Net byte-level con chunking dinámico | Apache 2.0 |
| Otros checkpoints de AdaptiveChunking (misma familia) | ~22,5 M (presumible) | no disponible | Variantes de objetivo/semilla | Apache 2.0 |
| Modelos byte-level tipo ByT5 | 300 M–13 B | hasta 1024 bytes típicamente | Transformer byte-level con vocabulario fijo | Apache 2.0 |
| Tokenizadores BPE (p. ej. tiktoken) | no aplica (no es modelo) | no aplica | Segmentación estadística predefinida | MIT/Apache |

La comparación con ByT5 es la más directa en filosofía (operar sobre bytes sin vocabulario), pero las diferencias de escala y de objetivo (segmentación adaptativa frente a modelado de lenguaje) hacen que no sean intercambiables. No se dispone de datos de rendimiento comparables publicados para este checkpoint.

## Limitaciones y advertencias

- No es un modelo de lenguaje generativo: no se documenta pipeline, chat template ni capacidad de respuesta conversacional.
- Ausencia total de benchmarks publicados; no hay evidencia cuantitativa de calidad de segmentación más allá de las sondas FLORES+ sin cifras.
- Contexto de entrenamiento limitado a 1024 bytes por secuencia; no se garantiza comportamiento fuera de esa longitud.
- Cobertura lingüística restringida a seis idiomas; el rendimiento en otras lenguas es desconocido.
- Riesgo de sobreajuste a los corpus de entrenamiento dado el tamaño reducido (22,5 M de parámetros) y el número de pasos (5090).
- Sin datos sobre sesgos; al entrenar sobre corpus multilingües no documentados, no puede descartarse la presencia de sesgos de dominio.
- La licencia Apache 2.0 permite uso comercial, pero el modelo no está diseñado para producción como componente generativo; su uso comercial realista sería como componente de tokenización, extremo no validado por el autor.
- El repositorio incluye estado del entrenador (`checkpoint.pt`) que puede contener información del dataset; conviene revisarlo antes de redistribuirlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AdaptiveChunking/tok26s1_flex_fixed_s1
- Repositorio beetle-hnet: https://github.com/suchirsalhan/beetle-hnet
- Perfil del autor en Hugging Face: https://huggingface.co/AdaptiveChunking

# LiamCarter/Qwen3-8B-SliceGPT-50pct-aligned-20261224

## Resumen

Qwen3-8B-SliceGPT-50pct-aligned-20261224 es un checkpoint derivado de Qwen/Qwen3-8B al que se le ha aplicado una poda estructurada (structured pruning) mediante la técnica SliceGPT. El resultado es un modelo con un 50,19 % menos de parámetros que el original, lo que reduce el recuento total de 8.190.735.360 a 4.079.994.304 parámetros, incluyendo embeddings y cabeza de salida. La poda no se limita a recortar pesos, sino que modifica la arquitectura: el flujo residual se estrecha, con una lista de anchura (width sparsity) de 0,5752, y se reconstruye un stream residual de anchura 1736.

La ficha está orientada a desarrolladores e investigadores que necesitan evaluar modelos comprimidos para despliegue con menos memoria y cómputo, manteniendo la familia Qwen3. El checkpoint está publicado en Hugging Face por el usuario LiamCarter, con licencia Apache 2.0, y se distribuye en formato safetensors FP16 con un tamaño de repositorio de 8,2 GB. No hay datos de benchmarks, idiomas, pipeline ni métricas de calidad asociadas al checkpoint en la información disponible.

Un punto crítico es la carga: el modelo no funciona con auto-loading estándar de Transformers. Requiere un adaptador externo QwenBaselines y la librería TransformerCompression (con el módulo `slicegpt_qwen`) para reconstruir la arquitectura podada. Sin ese adaptador y sus dependencias, el checkpoint es inutilizable. Esta dependencia, junto con la falta de validación publicada de rendimiento, limita su uso inmediato en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de decodificación (familia Qwen3) con poda estructurada SliceGPT; anchura residual reconstruida de 1736 |
| Parametros totales | 4.079.994.304 (original: 8.190.735.360; reducción medida: 50,18769 %) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (heredada de Qwen/Qwen3-8B; no especificada en la model card) |
| Tipos de cuantizacion | Pesos en FP16 safetensors; no se publican cuantizaciones GGUF/AWQ/GPTQ |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors FP16, con múltiples shards, `model.safetensors.index.json` y `slicing_config.json` |
| Modelo base | Qwen/Qwen3-8B (revisión b968826d9c46dd6066d109eabc6255188de91218) |
| Poda objetivo | 50 % del total de parámetros |
| Width sparsity | 0,5752 |
| Dataset de calibración | WikiText2 (split de entrenamiento) |
| Fecha de guardado de pesos originales | 2026-12-19T18:23:12+00:00 |
| Transformers registrado | 4.51.0 |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-8B, un transformer de decodificación de 8.190.735.360 parámetros. Sobre ese checkpoint se aplica SliceGPT, una técnica de poda estructurada que proyecta los pesos de atención y MLP sobre un subespacio de menor dimensión, recortando el flujo residual en lugar de eliminar filas o columnas de forma aislada. La poda modificó tanto la arquitectura como los pesos, y la model card indica que la configuración guarda la anchura recursiva a 1736 mientras el `config.json` mantiene la anchura base del modelo original.

La calibración se realizó con el split de entrenamiento de WikiText2. No se han publicado detalles sobre tokens de entrenamiento, composición del dataset, ajuste con RLHF/DPO, ni fine-tuning posterior a la poda. El autor describe el checkpoint como "aligned", pero no se proporciona información sobre qué alineamiento se aplicó. Una innovación técnica destacable es el uso de TransformerCompression y de un adaptador QwenBaselines para reconstruir los shortcuts de atención y MLP al cargar el modelo, lo que permite recuperar la semántica de la red tras la proyección.

## Capacidades

No hay información específica publicada sobre las capacidades efectivas del checkpoint podado. Por herencia del modelo base Qwen3-8B, cabría esperar las siguientes habilidades, aunque no están verificadas en este checkpoint:

- Generación de texto, razonamiento, código y matemáticas (heredado del base, no validado tras la poda).
- Soporte de tool calling y function calling (heredado, no confirmado).
- Razonamiento multi-step y uso en agentes (heredado, no confirmado).
- Capacidades multilingües (no se listan idiomas en la ficha del Hub).
- Modo "thinking" con etiquetas think (característica típica de Qwen3, no confirmada en este checkpoint).

## Casos de uso

- Despliegue con VRAM reducida: el checkpoint tiene 4.080 M de parámetros frente a 8.191 M del base, por lo que permite cargar el modelo en un entorno con aproximadamente la mitad de memoria para pesos, siempre que se instale el adaptador de carga.
- Investigación en compresión de modelos: sirve como caso de estudio reproducible de poda estructurada SliceGPT sobre Qwen3, con métricas de reducción (50,19 %), width sparsity (0,5752) y dataset de calibración (WikiText2) documentadas.
- Evaluación de degradación tras poda: permite comparar el rendimiento del base frente al podado al 50 % en tareas de generación y razonamiento, siempre que se construya un pipeline de evaluación manual, ya que no se publican benchmarks.
- Experimentos de fine-tuning posterior a poda: al conservar la licencia Apache 2.0 y el formato safetensors, puede usarse como punto de partida para recuperar capacidades mediante fine-tuning.
- Integración en entornos de prototipado con Transformers 4.51.0: útil para validar el adaptador `slicing_config.json` y el flujo de carga con `slicegpt_qwen` en entornos de desarrollo.
- Comparación de arquitecturas podadas: como referencia para estudios que midan cómo afecta la reducción de anchura residual (1736 frente a la original) a la calidad de la salida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas de poda: reducción objetivo del 50 %, reducción medida del 50,18769 %, parámetros originales 8.190.735.360, parámetros restantes 4.079.994.304 y width sparsity 0,5752. No hay datos de MMLU, HumanEval, GSM8K, perplejidad ni latencia.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 8-9 GB para pesos (4.080 M de parámetros × 2 bytes) más overhead de activaciones y KV cache; no se ha publicado una medición oficial.
- GPUs recomendadas: no disponible; no hay recomendaciones del autor. En términos generales, el tamaño de pesos de 8,2 GB encaja en GPUs consumer de 12-16 GB o superiores, y en A100/H100 de forma holgada, pero esto no está validado por el autor.
- Opciones de despliegue: no se publica soporte para vLLM, llama.cpp, Ollama ni TGI. La carga requerida es mediante el adaptador `slicegpt_qwen` de TransformerCompression y las dependencias de QwenBaselines, con Transformers 4.51.0. El auto-loading estándar de Transformers no es suficiente.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| LiamCarter/Qwen3-8B-SliceGPT-50pct-aligned-20261224 | 4.079.994.304 | No disponible | Apache 2.0 | Hugging Face, requiere adaptador | Poda estructurada SliceGPT del 50,19 % |
| Qwen/Qwen3-8B (base) | 8.190.735.360 | No disponible en la información | Apache 2.0 (heredada) | Hugging Face, carga estándar | Modelo original sin podar |
| Otros checkpoints podados de Qwen3 | No disponible | No disponible | No disponible | No disponible | No consta ningún modelo comparable en la información proporcionada |

No se dispone de benchmarks para comparar el rendimiento efectivo frente al base Qwen3-8B ni frente a alternativas equivalentes en tamaño o tarea.

## Limitaciones y advertencias

- Dependencia crítica de carga: el checkpoint no se puede cargar con Transformers estándar. Requiere el adaptador externo QwenBaselines, la librería TransformerCompression y el paquete `slicegpt_qwen`. Sin ellos, el modelo es inutilizable.
- Ausencia total de benchmarks: no hay evidencia publicada de que la poda del 50 % conserve la calidad del modelo base en generación, razonamiento, código o matemáticas.
- Riesgo de alucinación: no se ha evaluado el efecto de la poda sobre la tendencia a alucinar; al tratarse de un modelo comprimido sin validación, el riesgo es desconocido.
- Idiomas no declarados: la ficha del Hub no lista idiomas soportados, lo que impide garantizar el multilingüismo heredado del base.
- Sesgos no evaluados: no se han publicado análisis de sesgos ni evaluaciones de seguridad tras la poda.
- Licencia Apache 2.0: permite uso comercial y modificación, siempre que se respeten las condiciones de la licencia (incluida la atribución y el aviso correspondiente).
- Integridad de artefactos: es necesario conservar juntos todos los shards, `model.safetensors.index.json` y `slicing_config.json` en la raíz; la separación o renombrado de archivos rompe la reconstrucción.
- Contexto: la longitud de contexto no está documentada en la información proporcionada, por lo que no debe asumirse la del base sin verificación empírica.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/LiamCarter/Qwen3-8B-SliceGPT-50pct-aligned-20261224
- Modelo base Qwen/Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Revisión base referenciada: https://huggingface.co/Qwen/Qwen3-8B/tree/b968826d9c46dd6066d109eabc6255188de91218
- Archivos citados en la model card: `./pruning_metrics.json`, `./provenance.json`, `./SHA256SUMS`, `./LICENSE` (rutas relativas al repositorio del modelo)
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.

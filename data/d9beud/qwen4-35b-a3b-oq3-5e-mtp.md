# d9beuD/Qwen4-35B-A3B-oQ3.5e-mtp

## Resumen

Qwen4-35B-A3B-oQ3.5e-mtp es una cuantizacion MLX del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario d9beuD mediante la herramienta oQe (oMLX v0.8.5) con cuantizacion de precision mixta ponderada por matriz de importancia (imatrix). El modelo base es un transformer de tipo mixture-of-experts (MoE) de Qwen con 35B parametros nominales y 3B activos por token, orientado a tareas multimodales de imagen y texto (pipeline image-text-to-text).

La cuantizacion aplica un nivel "oQ 3.5" con 3 bits por defecto y tamano de grupo 64, alcanzando un tamano efectivo de aproximadamente 4,47 bits por peso y un total de 32 GB en disco. Se preservan componentes clave del modelo original: la cabeza de prediccion multi-token (MTP) para decodificacion especulativa, el codificador de vision y la tabla de embeddings N-gram.

Es relevante porque permite ejecutar un modelo MoE multimodal de 35B en un Mac con memoria unificada de 48 GB o superior, algo imposible con los pesos en bfloat16. La licencia Apache 2.0 heredada del modelo base facilita su uso comercial, aunque la compatibilidad esta limitada al runtime oMLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con codificador de vision y cabeza MTP |
| Parametros totales | 56.823.261.843 (segun safetensors) |
| Parametros activos | 3B (nominal, segun nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ 3.5 (3 bits por defecto, grupo 64; algunos modulos en grupo 32 o 128); mezcla 8/6/5/4/3 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (bfloat16 para pesos no cuantizados, escalas y sesgos) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) con atencion estandar y un codificador de vision integrado, disenado para entrada image-text-to-text. Incluye una cabeza de prediccion multi-token (MTP) con `mtp_num_hidden_layers: 1`, que permite decodificacion especulativa y acelera la generacion. El tokenizador es el oficial de Qwen4 (`tokenization_qwen4.py`, `encoding_qwen4.py`, `tiktoken.model`), que requiere `trust_remote_code=True`.

La cuantizacion se realizo con oQe (oMLX v0.8.5) usando una matriz de importancia calibrada sobre el conjunto `oqe_code_multilingual` (1.024 muestras de 512 tokens, con ajuste adaptativo de 128 a 1.024 muestras en 8 rondas). La recoleccion se hizo capa a capa desde el checkpoint bf16, sin modelo proxy, y se activaron 31.476 de 31.488 expertos enrutados (99,96%). La distribucion de parametros cuantizados es: 57,6% a 4 bits, 39,2% a 3 bits, 1,6% a 6 bits, 1,1% a 8 bits y 0,5% a 5 bits. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base ni sobre el uso de RLHF/DPO.

## Capacidades

- Generacion de texto y razonamiento en el modelo base Qwen4.
- Procesamiento de imagenes y texto conjuntamente (pipeline image-text-to-text).
- Decodificacion especulativa mediante la cabeza MTP preservada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.
- Tabla de embeddings N-gram incluida.

## Casos de uso

- Inferencia local en Mac: ejecutar un MoE multimodal de 35B en un equipo con 48 GB de memoria unificada, sin GPU dedicada, gracias a la cuantizacion a ~32 GB.
- Prototipado de asistentes multimodales: usar el codificador de vision y el motor de texto para responder preguntas sobre imagenes en entornos de desarrollo con Apple Silicon.
- Decodificacion especulativa acelerada: aprovechar la cabeza MTP para reducir la latencia en generacion de texto largo en oMLX v0.8.5 o superior.
- Evaluacion de cuantizaciones: comparar esta variante oQe (imatrix) con la version estandar oQ del mismo autor para medir el impacto de la matriz de importancia en calidad.
- Investigacion sobre cuantizacion mixta: analizar la distribucion 8/6/5/4/3 bits y el efecto del grupo 64 frente a 32/128 en modelos MoE.
- Despliegue experimental en pipelines de vision-lenguaje: integrar el modelo en flujos de descripcion de imagenes o extraccion de informacion visual, siempre sobre oMLX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: ~32 GB de pesos; se recomienda Mac con mas de 32 GB de memoria unificada (por ejemplo, 48 GB).
- GPU recomendadas: no aplica GPU dedicada; requiere Apple Silicon con memoria unificada suficiente.
- Cabe en consumer GPU: no disponible; el formato MLX esta orientado a Apple Silicon.
- Opciones de despliegue: oMLX v0.8.5 o superior (unico runtime compatible segun el autor); `mlx-lm` y `mlx-vlm` estandar no soportan esta arquitectura.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Runtime |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ3.5e-mtp | 56,8B totales / 3B activos | no disponible | MLX safetensors (oQ 3.5) | Apache 2.0 | oMLX >= 0.8.5 |
| d9beuD/Qwen4-35B-A3B-oQ3.5-mtp | 56,8B totales / 3B activos | no disponible | MLX safetensors (oQ 3.5 estandar) | Apache 2.0 | oMLX >= 0.8.5 |
| Qwen/Qwen4-35B-A3B (base) | 56,8B totales / 3B activos | no disponible | safetensors bf16 | Apache 2.0 | multiple |

## Limitaciones y advertencias

- Compatibilidad restringida: solo funciona en oMLX v0.8.5 o superior; `mlx-lm` y `mlx-vlm` estandar no soportan la arquitectura.
- Requiere `trust_remote_code=True` para cargar el tokenizador oficial de Qwen4.
- La cuantizacion a 3-4 bits puede degradar la calidad respecto al modelo base bf16; no se han publicado evaluaciones que lo cuantifiquen.
- El modelo base Qwen4-35B-A3B no esta documentado en la informacion proporcionada; sesgos y riesgo de alucinacion no disponibles.
- Uso comercial permitido por Apache 2.0, pero sujeto a las condiciones del modelo base.
- 12 expertos enrutados no recibieron tokens de calibracion y usan cuantizacion oQ estandar, lo que puede introducir heterogeneidad en su precision.
- Idiomas soportados no disponibles; verificar comportamiento multilingue antes de produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/d9beuD/Qwen4-35B-A3B-oQ3.5e-mtp
- Version oQ estandar: https://huggingface.co/d9beuD/Qwen4-35B-A3B-oQ3.5-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Herramienta oQe / oMLX: https://github.com/jundot/omlx
- Informe de imatrix: `oq_imatrix_report.json` (en el repositorio del modelo)
- Guia del tokenizador: `README-tokenizer.md` (en el repositorio del modelo)

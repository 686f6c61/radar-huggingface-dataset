# d9beuD/Qwen4-35B-A3B-oQ3.5e-mtp

## Resumen

Qwen4-35B-A3B-oQ3.5e-mtp es una cuantización MLX del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario d9beuD. Se trata de una compresión de tipo mixto (mixed-precision) realizada con la herramienta oQe de oMLX v0.8.5, que aplica una matriz de importancia (imatrix) para decidir cuántos bits asignar a cada módulo. El resultado ocupa unos 32 GB con un tamaño efectivo de aproximadamente 4,47 bits por peso, lo que permite ejecutar un modelo MoE de gran tamaño en un Mac con memoria unificada de 48 GB o más.

El modelo base es un transformer de mezcla de expertos (MoE) con arquitectura qwen4_moe, capacidades de imagen y texto (pipeline image-text-to-text) y una cabeza de predicción multi-token (MTP) que se conserva en la cuantización. Incluye el codificador visual y la tabla de embeddings N-gram del modelo original. Su relevancia radica en que permite desplegar localmente en Apple Silicon un modelo multimodal de escala media-alta con decodificación especulativa MTP, algo que las librerías estándar mlx-lm y mlx-vlm todavía no soportan.

La licencia es Apache 2.0, heredada del modelo base, lo que facilita el uso comercial. La ficha siguiente se centra en los datos verificables de la model card; los detalles del modelo original (número de tokens de entrenamiento, composición del dataset, benchmarks) no se incluyen en la información disponible y se marcan como tales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen4_moe (transformer MoE multimodal con cabeza MTP) |
| Parametros totales | 56.823.261.843 (≈56,8 mil millones, dato real de safetensors) |
| Parametros activos | no disponible (el nombre A3B sugiere ~3 mil millones activos, pero no se confirma en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX mixed-precision oQ nivel 3.5; 3 bits por defecto, grupo 64 (algunos módulos 32 o 128); tamaño efectivo ~4,47 bits por peso |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (bfloat16 en pesos no cuantizados, escalas y sesgos) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) con arquitectura qwen4_moe, que combina procesamiento de texto e imagen (pipeline image-text-to-text) e incorpora una cabeza de predicción multi-token (MTP) con `mtp_num_hidden_layers: 1`, destinada a decodificación especulativa. La cuantización conserva el codificador visual, la tabla de embeddings N-gram y la cabeza MTP. El tokenizador es el oficial de Qwen4 (codificación de chat personalizada que requiere `trust_remote_code=True`).

El proceso de cuantización oQe utiliza una matriz de importancia calculada con el conjunto de calibración `oqe_code_multilingual` (1.024 muestras de 512 tokens, con ajuste adaptativo de 128 a 1.024 muestras en 8 rondas). La recolección se hace capa a capa directamente desde el checkpoint bf16, sin modelo proxy. La cobertura de expertos enrutados alcanza 31.476 de 31.488 (99,96%); los 12 expertos sin tokens de calibración usan cuantización oQ estándar. El mapa de sensibilidad por capa se midió también sobre el checkpoint bf16 original. La distribución de parámetros cuantizados es: 1,1% a 8 bits, 1,6% a 6 bits, 0,5% a 5 bits, 57,6% a 4 bits y 39,2% a 3 bits.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en el modelo base dentro de la información proporcionada.

## Capacidades

- Generación de texto y razonamiento multimodal: acepta entradas de imagen y texto (pipeline image-text-to-text).
- Procesamiento de imágenes: incluye el codificador visual del modelo base.
- Decodificación especulativa mediante la cabeza MTP conservada, que acelera la generación.
- Codificación de chat oficial de Qwen4 con plantilla Jinja y tokenizador rápido en `tokenizer-compat/` para herramientas que no ejecutan el codificador Python.
- Capacidades multilingües: no confirmadas explícitamente en la model card (el conjunto de calibración se denomina `oqe_code_multilingual`, lo que sugiere cobertura de código en varios idiomas).
- Tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Inferencia local en Apple Silicon: el modelo está pensado para ejecutarse en oMLX v0.8.5 o superior sobre Macs con 48 GB o más de memoria unificada, lo que permite disponer de un MoE multimodal de ~56,8 mil millones de parámetros sin GPU dedicada.
- Análisis de documentos con imágenes: al aceptar entradas image-text-to-text, puede procesar capturas, diagramas o páginas escaneadas junto con instrucciones de texto en un flujo local.
- Prototipado de asistentes multimodales: la inclusión del codificador visual y del tokenizador de chat oficial facilita construir demos de conversación con imágenes en entornos de desarrollo sobre macOS.
- Evaluación de cuantizaciones: sirve como referencia para comparar la variante oQe (imatrix) frente a las versiones oQ y oQh del mismo autor, útiles para estudiar el impacto de la cuantización mixta en calidad.
- Generación de código asistida: el conjunto de calibración orientado a código multilingüe sugiere un uso razonable en tareas de programación, aunque no hay benchmarks que lo confirmen.
- Investigación en decodificación especulativa: la cabeza MTP preservada permite experimentar con decodificación multi-token en oMLX para medir ganancias de throughput.
- Despliegue en pipelines de CI o entornos aislados: al ser pesos MLX safetensors con licencia Apache 2.0, puede integrarse en flujos locales sin dependencia de servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: unos 32 GB de pesos; se recomienda un Mac con más de 32 GB de memoria unificada (por ejemplo, 48 GB).
- GPU recomendadas: no aplica GPU dedicada; el formato MLX está orientado a Apple Silicon (memoria unificada).
- ¿Cabe en GPU consumer? No en el sentido habitual (NVIDIA/AMD); requiere un Mac con memoria unificada suficiente. No se indica compatibilidad con CUDA.
- Opciones de despliegue: oMLX v0.8.5 o superior (motor Qwen4 con texto, imagen y decodificación especulativa MTP). Las librerías estándar mlx-lm y mlx-vlm no soportan esta arquitectura todavía.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| d9beuD/Qwen4-35B-A3B-oQ3.5e-mtp (este) | 56,8 mil millones | no disponible | MLX safetensors, ~4,47 bits/peso | Apache 2.0 | Cuantización oQe con imatrix, MTP y visión |
| d9beuD/Qwen4-35B-A3B-oQ3.5-mtp | mismo base | no disponible | MLX safetensors | Apache 2.0 | Variante oQ estándar, mismo tamaño |
| d9beuD/Qwen4-35B-A3B-oQ3.5h-mtp | mismo base | no disponible | MLX safetensors | Apache 2.0 | Variante con rotación Hadamard, mismo tamaño |
| Qwen/Qwen4-35B-A3B (base) | 56,8 mil millones | no disponible | safetensors bf16 | Apache 2.0 | Modelo original sin cuantizar |

## Limitaciones y advertencias

- La cuantización a ~4,47 bits efectivos (39,2% de parámetros a 3 bits) puede degradar la calidad frente al modelo bf16 original; no se aportan métricas que cuantifiquen esa pérdida.
- Requiere oMLX v0.8.5 o superior; no funciona con mlx-lm ni mlx-vlm estándar, lo que limita la portabilidad.
- El tokenizador exige `trust_remote_code=True`, con el riesgo de seguridad que implica ejecutar código remoto.
- Solo está disponible para Apple Silicon con memoria unificada; no hay soporte CUDA ni despliegue en GPU convencional.
- Doce expertos enrutados no recibieron tokens de calibración y usan cuantización oQ estándar, lo que puede introducir heterogeneidad de calidad.
- Riesgo de alucinación y sesgos: no documentados en la información proporcionada.
- Idiomas soportados: no confirmados; la model card no detalla la cobertura lingüística.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar el LICENSE del modelo base para condiciones adicionales.
- El número de descargas (122) y likes (1) es bajo, lo que sugiere poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/d9beuD/Qwen4-35B-A3B-oQ3.5e-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante oQ estándar: https://huggingface.co/d9beuD/Qwen4-35B-A3B-oQ3.5-mtp
- Variante oQh (Hadamard): https://huggingface.co/d9beuD/Qwen4-35B-A3B-oQ3.5h-mtp
- Herramienta oQe / oMLX: https://github.com/jundot/omlx
- Informe de imatrix: `oq_imatrix_report.json` (en el repositorio)
- Guía del tokenizador: `README-tokenizer.md` (en el repositorio)
- Compatibilidad de tokenizador: `tokenizer-compat/` (en el repositorio)

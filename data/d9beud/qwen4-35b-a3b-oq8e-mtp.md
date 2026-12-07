# d9beuD/Qwen4-35B-A3B-oQ8e-mtp

## Resumen

Qwen4-35B-A3B-oQ8e-mtp es una cuantización de 8 bits en formato MLX del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario d9beuD. No se trata de un modelo entrenado desde cero, sino de una conversión del checkpoint original en bfloat16 a pesos MLX safetensors mediante la herramienta oQe (oMLX v0.8.5), que aplica cuantización de precisión mixta ponderada por matriz de importancia (imatrix). El resultado conserva la arquitectura MoE del modelo base, su codificador de visión y la cabeza de predicción multi-token (MTP).

El modelo base es un transformer de mezcla de expertos (tipo qwen4_moe) con 35B parámetros nominales y 3B activos por token, según indica su nombre. El checkpoint cuantizado ocupa 62,1 GB en disco y declara 56.823.261.843 parámetros reales en los safetensors, lo que incluye el codificador de visión y la tabla de embeddings N-gram además de los pesos del decodificador. Está pensado para ejecutarse en Apple Silicon con memoria unificada suficiente (96 GB o más) a través del motor Qwen4 de oMLX.

La relevancia de esta ficha es práctica: permite ejecutar localmente un modelo multimodal con capacidad de decodificación especulativa MTP en hardware de Apple, algo que las librerías estándar mlx-lm y mlx-vlm todavía no soportan para esta arquitectura. La licencia Apache 2.0 heredada del modelo base facilita su uso comercial, aunque las limitaciones de compatibilidad y el tamaño de los pesos restringen su despliegue a equipos de gama alta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tipo qwen4_moe), con codificador de visión y cabeza MTP |
| Parametros totales | 56.823.261.843 (dato real de safetensors; nominal 35B en el nombre del modelo base) |
| Parametros activos | 3B (según nomenclatura A3B del modelo base; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (100% de los parámetros cuantizados), tamaño de grupo 64 por defecto con módulos a 32 o 128; ~8,74 bits efectivos por peso |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (dtype bfloat16 para pesos no cuantizados, escalas y sesgos) |

## Arquitectura y entrenamiento

El modelo es una cuantización, no un entrenamiento nuevo. La arquitectura subyacente es un transformer de mezcla de expertos con 31.488 expertos enrutados distribuidos en las capas del decodificador, según se deduce del informe de cobertura de la matriz de importancia. Incorpora además un codificador de visión (pipeline image-text-to-text), una tabla de embeddings N-gram y una cabeza de predicción multi-token con `mtp_num_hidden_layers: 1`, que habilita decodificación especulativa. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

La innovación técnica de esta publicación es el proceso de cuantización oQe: se midió un mapa de sensibilidad por capa directamente sobre el checkpoint bf16, transmitiendo una capa del decodificador cada vez sin modelo proxy. La matriz de importancia se calibró con el conjunto `oqe_code_multilingual` (1.024 muestras de 512 tokens, con ajuste adaptativo de 128 a 1.024 muestras en 8 rondas), logrando activar 31.476 de los 31.488 expertos enrutados (99,96%); los 12 expertos sin tokens de calibración usan cuantización oQ estándar. El resultado son pesos de 8 bits con precisión mixta ponderada por importancia, conservando el codificador de visión, la cabeza MTP y la tabla N-gram.

## Capacidades

- Generación de texto y razonamiento multimodal: el pipeline image-text-to-text indica entrada de imagen junto con texto, aunque la model card no detalla tareas concretas de visión.
- Decodificación especulativa mediante la cabeza MTP preservada, que acelera la generación al predecir varios tokens por paso.
- Procesamiento de código y multilingüismo: el conjunto de calibración se denomina `oqe_code_multilingual`, lo que sugiere cobertura de código y varios idiomas, aunque no se documenta el alcance exacto.
- Tokenizador oficial Qwen4 con codificación de chat propia (`tokenization_qwen4.py`, `encoding_qwen4.py`, `tiktoken.model`), que requiere `trust_remote_code=True`.
- Plantilla de chat Jinja y tokenizador rápido en `tokenizer-compat/` para herramientas que no pueden ejecutar el codificador Python.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Inferencia local en Apple Silicon: el modelo está empaquetado en MLX safetensors y se sirve con oMLX v0.8.5 o superior, por lo que encaja en flujos de trabajo de desarrollo sobre Mac con 96 GB de memoria unificada o más, sin depender de GPU dedicadas.
- Análisis de documentos con imagen y texto: al conservar el codificador de visión, puede procesar capturas, diagramas o páginas escaneadas junto con instrucciones textuales en un mismo prompt, útil para extracción de información en entornos de escritorio.
- Generación asistida de código en local: el conjunto de calibración orientado a código multilingüe sugiere un rendimiento razonable en tareas de programación; se integraría en editores o scripts de automatización que requieran privacidad de datos.
- Prototipado de asistentes conversacionales multimodales: la plantilla de chat Jinja y el tokenizador rápido facilitan montar un servidor de chat compatible con clientes OpenAI-like a través de oMLX.
- Evaluación de cuantizaciones: al publicarse junto a las variantes oQ8 y oQ8h, sirve para comparar el efecto de la ponderación imatrix y la rotación Hadamard sobre la calidad en tareas de código y visión.
- Aceleración de la decodificación en producción: la cabeza MTP preservada permite decodificación especulativa dentro del motor Qwen4 de oMLX, reduciendo la latencia por token en comparación con una generación autoregresiva estándar.
- Investigación sobre cuantización de MoE: el informe `oq_imatrix_report.json` y la cobertura del 99,96% de expertos permiten estudiar cómo afecta la calibración a los expertos poco activados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: aproximadamente 62 GB de pesos, por lo que se necesita un Mac con más de 62 GB de memoria unificada; la model card sugiere 96 GB como configuración práctica.
- GPU recomendadas: no se documentan GPU dedicadas; el formato MLX está orientado a Apple Silicon (M-series con memoria unificada).
- ¿Cabe en GPU de consumo? No en tarjetas con 24 GB o menos. En Apple Silicon, requiere equipos con 96 GB o más de memoria unificada (por ejemplo, configuraciones de gama alta de M2/M3/M4 Max o Ultra).
- Opciones de despliegue: oMLX v0.8.5 o superior a través de su motor Qwen4 (texto, entrada de imagen y decodificación especulativa MTP). Las librerías estándar mlx-lm y mlx-vlm no soportan esta arquitectura todavía.
- Latencia y throughput: no disponibles en la información proporcionada; la decodificación especulativa MTP debería reducir la latencia frente a generación estándar, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ8e-mtp (este) | 56,8B reales, 3B activos | no disponible | 8 bits MLX, ~8,74 bits efectivos | Apache 2.0 | Hugging Face, MLX |
| Qwen4-35B-A3B-oQ8-mtp | no disponible | no disponible | 8 bits MLX estándar | Apache 2.0 | Hugging Face, MLX |
| Qwen4-35B-A3B-oQ8h-mtp | no disponible | no disponible | 8 bits MLX con rotación Hadamard | Apache 2.0 | Hugging Face, MLX |
| Qwen/Qwen4-35B-A3B (base) | 35B nominales, 3B activos | no disponible | bf16 sin cuantizar | Apache 2.0 | Hugging Face |

Las tres variantes cuantizadas comparten tamaño (62 GB) y licencia; la diferencia principal es el método de cuantización (imatrix ponderada en oQe, estándar en oQ8 y con rotación Hadamard en oQ8h). No se dispone de benchmarks comparativos entre ellas en la información proporcionada.

## Limitaciones y advertencias

- Es una cuantización de 8 bits: aunque la precisión mixta pondera por importancia, puede haber degradación frente al checkpoint bf16 en tareas sensibles, especialmente en los 12 expertos sin calibración.
- Compatibilidad restringida: requiere oMLX v0.8.5 o superior; mlx-lm y mlx-vlm estándar no soportan la arquitectura qwen4_moe.
- El tokenizador exige `trust_remote_code=True`, lo que implica ejecutar código Python del repositorio; conviene auditar los archivos antes de usarlo en producción.
- Requisito de memoria elevado (más de 62 GB, recomendado 96 GB), lo que excluye la mayoría de equipos de consumo.
- No se documentan sesgos conocidos, riesgo de alucinación, idiomas soportados ni longitud de contexto; estos datos deben consultarse en la model card del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero se hereda del modelo base; conviene verificar los términos del checkpoint original Qwen/Qwen4-35B-A3B.
- El número de descargas (123) y la ausencia de likes indican un uso limitado; no hay validación comunitaria extensa del comportamiento del modelo cuantizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/d9beuD/Qwen4-35B-A3B-oQ8e-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante oQ8 estándar: https://huggingface.co/d9beuD/Qwen4-35B-A3B-oQ8-mtp
- Variante oQ8h con rotación Hadamard: https://huggingface.co/d9beuD/Qwen4-35B-A3B-oQ8h-mtp
- Herramienta oQe / oMLX: https://github.com/jundot/omlx
- Informe de matriz de importancia: `oq_imatrix_report.json` (en el repositorio del modelo)
- Documentación del tokenizador: `README-tokenizer.md` (en el repositorio del modelo)
- Compatibilidad de tokenizador: carpeta `tokenizer-compat/` (en el repositorio del modelo)

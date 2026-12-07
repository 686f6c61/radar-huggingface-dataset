# HagridEFF/Qwen3.8-4B-Distill-ARA-Abliterated-W4A16

## Resumen

Qwen3.8-4B-Distill-ARA-Abliterated-W4A16 es una cuantización de 4 bits del modelo denso Qwen3.8 4B, destilado por el usuario Austriani y posteriormente "abliterado" (eliminación de la dirección de rechazo en el espacio de activaciones) para producir una variante sin censura. El autor de esta ficha, HagridEFF, publica en un único repositorio dos formatos de inferencia: pesos W4A16 en `compressed-tensors` para vLLM sobre GPU NVIDIA y una conversión MLX 4-bit para Apple Silicon. El modelo base declara 4.539.265.536 parámetros reales en safetensors y una ventana nativa de 262.144 tokens, aunque la versión servida en W4A16 se limita a 32.768 tokens.

La arquitectura es un transformer denso híbrido de 32 capas: 24 capas de "gated delta net" (atención lineal con estado recurrente) y 8 capas de atención completa, con tamaño oculto 2.560 y 16 cabezas de consulta frente a 4 de clave/valor. Esta mezcla reduce el coste de caché KV en contextos largos, algo que el autor aprovecha para servir 32K tokens en una tarjeta de 16 GB.

Su relevancia práctica es doble: por un lado, demuestra un flujo de cuantización AutoRound reproducible con validación funcional explícita; por otro, ofrece una variante sin restricciones de contenido bajo licencia Apache-2.0, lo que la hace atractiva para experimentación con prompts que los modelos alineados rechazan, a costa de asumir riesgos de seguridad y calidad. El modelo está pensado para texto únicamente: la torre de visión existe en el checkpoint pero no se sirve.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso híbrido (24 capas gated delta net + 8 capas de atención), Qwen3.8 |
| Parametros totales | 4.539.265.536 (4,54 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 nativos; 32.768 en la versión servida W4A16 |
| Tipos de cuantizacion | W4A16 (AutoRound, group size 128, compressed-tensors) y MLX affine 4-bit (group size 64, 4,503 bits por peso) |
| Idiomas soportados | Inglés, francés y multilingüe (base Qwen) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors pack-quantized) y safetensors MLX en subcarpeta `mlx-4bit/` |
| Tamano del repositorio | 6,2 GB (W4A16 ~3,6 GB; MLX 4-bit ~2,2 GB) |
| Hidden size | 2.560 |
| Cabezas | 16 de consulta / 4 de clave-valor |
| Capas | 32 (24 gated delta net + 8 atención) |
| Método de cuantización | AutoRound 0.14.2, 200 iteraciones, 384 muestras de 2.048 tokens |
| Dataset de calibración | NeelNanda/pile-10k (público, sin datos de clientes) |
| Capas en BF16 | Torre de visión, `linear_attn.in_proj_a/b`, cabeza MTP, embeddings y normalizaciones |

## Arquitectura y entrenamiento

El modelo base es un destilado de Qwen3.8 4B, una arquitectura híbrida que combina atención lineal con estado recurrente (gated delta net) en 24 de sus 32 capas y atención completa en las 8 restantes. Esta elección reduce el crecimiento de la caché KV con la longitud de contexto y permite servir ventanas largas con memoria acotada; el autor lo explota con `--mamba-ssm-cache-dtype bfloat16` en vLLM. El hidden size es 2.560 con 16 cabezas de consulta y 4 de clave-valor, una ratio 4:1 típica de las arquitecturas con GQA.

Sobre el proceso de entrenamiento del modelo base no hay información en la documentación disponible: no se especifican tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO. Lo que sí está documentado es el pipeline de cuantización: AutoRound 0.14.2 con W4A16, group size 128, 200 iteraciones sobre 384 muestras de 2.048 tokens extraídas de `NeelNanda/pile-10k`, exportado a `compressed-tensors` y cargado automáticamente por vLLM con kernels Marlin. Se mantienen en BF16 la torre de visión (desactivada en serving), las proyecciones `linear_attn.in_proj_a/b`, la cabeza MTP, los embeddings y las normalizaciones. La variante MLX se obtuvo descomprimiendo los pesos W4A16 a BF16, eliminando la torre de visión y recuantizando con `mlx_lm.convert -q --q-bits 4 --q-group-size 64`; el autor advierte que no es bit-idéntica al checkpoint W4A16.

La "abliteración" del modelo base consiste en eliminar la dirección de rechazo del espacio de activaciones, lo que produce una variante sin censura. No se documenta el método exacto ni el conjunto de datos usado para calcular esa dirección.

## Capacidades

- Generación de texto conversacional multi-turno en inglés y francés, con soporte multilingüe heredado de la base Qwen.
- Razonamiento con modo "thinking" activado por defecto en la plantilla de chat de Qwen3.8; se puede desactivar con `enable_thinking: false` para respuestas directas.
- Generación de código Python y salida estructurada en JSON, verificadas en las pruebas funcionales del autor.
- Tool calling y function calling en vLLM mediante `--enable-auto-tool-choice` y el parser `qwen3_coder`.
- Recuperación en contexto largo: el autor reporta una prueba de "needle" superada con 51.000 tokens de contexto, por encima de la ventana servida de 32.768.
- Capacidad de seguir instrucciones exactas y de producir respuestas en francés de calidad aceptable según las pruebas del autor.
- Sin capacidad de visión en esta versión: la torre visual está en el checkpoint pero no se sirve.
- Sin capacidad de audio documentada.

## Casos de uso

- Asistente conversacional autoalojado en GPU de gama media: con 12,7 GB de VRAM a 32.768 tokens, cabe en una RTX A4000 de 16 GB y permite desplegar un chatbot multi-turno con caché de prefijo activada, sin depender de APIs externas.
- Generación de código en pipelines internos: el modelo produce Python funcional y admite tool calling con el parser `qwen3_coder`, lo que permite integrarlo en flujos de CI/CD para autocompletar tests o generar parches, siempre con revisión humana.
- Procesamiento de documentos largos: la ventana nativa de 262.144 tokens y la mezcla de atención lineal permiten resumir o extraer información de contratos, informes o expedientes que superan los 50.000 tokens, aunque en W4A16 el serving se limite a 32.768.
- Experimentación con prompts sensibles en investigación: al estar abliterado, no rechaza consultas legítimas que los modelos alineados bloquean; útil para estudiar comportamiento, sesgos y robustez en entornos controlados.
- Atención al cliente en francés e inglés: el modelo cubre ambos idiomas y mantiene contexto multi-turno, adecuado para un primer nivel de soporte con filtrado posterior a nivel de aplicación.
- Inferencia local en Apple Silicon: la variante MLX 4-bit ocupa ~2,2 GB y consume ~2,6 GB de memoria en un M3 Pro de 18 GB, con 43-80 tok/s de generación, lo que permite prototipado en portátil sin GPU dedicada.
- Extracción de datos estructurados: la salida JSON verificada lo hace apto para convertir texto libre en registros estructurados dentro de un pipeline ETL, con validación de esquema aguas abajo.

## Benchmarks y rendimiento

El autor no publica benchmarks académicos (MMLU, HumanEval, GSM8K). Los únicos datos medidos son de rendimiento de serving y pruebas funcionales cualitativas.

Rendimiento en vLLM 0.32 sobre RTX A4000 14 GB, contexto 32.768, peticiones cortas (200 tokens de entrada / 128 de salida):

| Versión | Concurrencia | Throughput agregado | TTFT p50 | Latencia p50 |
|---|---|---:|---:|---:|
| BF16 | c=8 | 254 tok/s | 0,34 s | 4,03 s |
| W4A16 | c=8 | 550 tok/s | 0,33 s | 1,86 s |
| W4A16 | c=16 | 866 tok/s | 0,61 s | 2,36 s |

Rendimiento en Apple Silicon (MacBook Pro M3 Pro, 11 núcleos, 18 GB unificados, MLX 4-bit):

| Métrica | Valor |
|---|---|
| Memoria pico durante generación | ~2,6 GB |
| Velocidad de generación | 43-80 tok/s |
| Velocidad de prefill | 105-165 tok/s |

Pruebas funcionales del checkpoint W4A16: 0 % de rechazos en 12 prompts legítimos variados; 6/6 sondas superadas (seguimiento exacto de instrucciones, salida JSON, código Python, calidad en francés, tool calling y needle en contexto de 51.000 tokens). La conversión MLX solo se comprobó con prompts cortos en francés, JSON, Python e inglés.

## Requisitos de hardware

- VRAM estimada W4A16: 12,7 GB a 32.768 tokens incluyendo caché KV, medido en RTX A4000 de 16 GB con `--gpu-memory-utilization 0.92`.
- GPU recomendadas: RTX A4000 16 GB (validada), RTX 4090 24 GB, L4 24 GB, A100 40/80 GB y H100 para mayor concurrencia. Cabe en tarjetas consumer de 16 GB o más.
- Apple Silicon: MLX 4-bit con ~2,6 GB de pico en un M3 Pro de 18 GB; cabe en Macs con 8 GB o más de memoria unificada.
- Despliegue en GPU: vLLM 0.32 o superior (probado con imagen CUDA 13), con kernels Marlin para `compressed-tensors`; requiere `--language-model-only` para omitir la torre de visión y `--mamba-ssm-cache-dtype bfloat16` para la caché de estado.
- Despliegue en Apple: `mlx-lm`, descargando la subcarpeta `mlx-4bit/` a disco local porque `mlx-lm` no carga subcarpetas directamente desde el ID del repositorio.
- Latencia y throughput: ver tabla de benchmarks; a concurrencia 16 se alcanzan 866 tok/s agregados con TTFT p50 de 0,61 s en A4000.
- No se documenta soporte para llama.cpp, Ollama ni TGI en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Enfoque |
|---|---|---|---|---|---|
| Qwen3.8-4B-Distill-ARA-Abliterated-W4A16 | 4,54 B | 262.144 nativos / 32.768 servidos | W4A16 y MLX 4-bit | Apache-2.0 | Sin censura, texto, híbrido |
| Austriani/Qwen3.8-4B-Distill-ARA-Abliterated (base) | 4,54 B | 262.144 | BF16 | Apache-2.0 | Sin censura, sin cuantizar |
| Qwen3.8 4B (original) | ~4 B | 262.144 | BF16 y múltiples | Apache-2.0 | Alineado, con rechazos |
| Qwen3 4B (generación anterior) | ~4 B | 32.768-131.072 según variante | BF16, GGUF, AWQ | Apache-2.0 | Alineado, denso |

La comparación directa con el modelo base sin cuantizar es la más relevante: misma arquitectura y licencia, pero BF16 ocupa aproximadamente el doble de VRAM y rinde 254 tok/s frente a 550 tok/s en la misma GPU. Frente al Qwen3.8 4B original, la diferencia principal es el comportamiento ante prompts sensibles y la disponibilidad de pesos cuantizados listos para vLLM. No hay datos de benchmarks que permitan comparar calidad entre estas variantes.

## Limitaciones y advertencias

- Modelo sin censura: puede generar contenido sensible, inexacto o inseguro. El autor recomienda filtrado a nivel de aplicación y revisión humana en flujos delicados.
- Tamaño reducido (4,5 B): menos fiable que modelos de 27 B en razonamiento complejo; los benchmarks publicados son sondas funcionales, no evaluaciones exhaustivas.
- La torre de visión no se sirve en ninguno de los dos formatos; el modelo es solo texto.
- Tool calling y function calling estructurado no se han validado en la conversión MLX.
- La versión MLX no es bit-idéntica al checkpoint W4A16: la recuantización introduce diferencias numéricas no cuantificadas.
- El contexto servido en W4A16 es 32.768 tokens, muy por debajo de los 262.144 nativos; usar ventanas mayores requiere reconfigurar y más VRAM.
- La abliteración puede degradar capacidades de razonamiento o coherencia respecto al modelo original; no se documenta el impacto medido.
- Licencia Apache-2.0 permite uso comercial, pero el autor distribuye el modelo "as-is", sin garantía ni soporte.
- El repositorio tiene 228 descargas y 0 likes en el momento de la consulta, lo que sugiere validación comunitaria escasa.
- Riesgo de alucinación inherente a modelos pequeños, agravado por la falta de benchmarks de fidelidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/HagridEFF/Qwen3.8-4B-Distill-ARA-Abliterated-W4A16
- Subcarpeta MLX 4-bit: https://huggingface.co/HagridEFF/Qwen3.8-4B-Distill-ARA-Abliterated-W4A16/tree/main/mlx-4bit
- Modelo base: https://huggingface.co/Austriani/Qwen3.8-4B-Distill-ARA-Abliterated
- API Effrenus (proveedor del autor): https://effrenus.com/en
- Dataset de calibración: https://huggingface.co/datasets/NeelNanda/pile-10k

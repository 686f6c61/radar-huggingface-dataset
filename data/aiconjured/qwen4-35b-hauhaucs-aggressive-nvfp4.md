# AIconjured/Qwen4-35b-HauhauCS-Aggressive-NVFP4

## Resumen

Qwen4-35b-HauhauCS-Aggressive-NVFP4 es una recuantización a NVFP4 del modelo Qwen4-35B-A3B en su variante sin censura HauhauCS-Aggressive, realizada por el usuario AIconjured. Se trata de un modelo de arquitectura MoE (Mixture of Experts) de tipo `qwen4exp` con 56.376.754.192 parámetros totales y aproximadamente 3.000 millones de parámetros activos, lo que lo sitúa en la categoría de modelos de gran capacidad con coste de inferencia reducido por token generado.

El modelo base es Qwen/Qwen4-35B-A3B, un modelo experimental de Qwen con capacidades de procesamiento de imagen y texto (pipeline `image-text-to-text`), ventana de contexto de hasta 1.048.576 tokens y dimensión de embedding de 2048. La variante HauhauCS-Aggressive es un fine-tune comunitario sin censura, estructuralmente idéntico al base, que se recuantiza aquí desde una fuente Q8_K_P de 64,2 GB a un archivo GGUF NVFP4 de aproximadamente 40 GB (42.683.354.848 bytes), una reducción del 33 % en tamaño.

La relevancia de esta ficha radica en que combina tres elementos poco habituales: cuantización NVFP4 nativa para GPU Blackwell (sm_120), recuantización con imatrix derivada del propio modelo fuente y una receta de tipos de tensor («engram-q8») que mantiene a 8 bits los tensores críticos (`per_layer_token_embd`, embeddings de entrada y salida) para preservar la calidad. El resultado es un modelo desplegable en Ollama y llama.cpp con un tamaño manejable para hardware de consumo de gama alta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE `qwen4exp` con capa MTP inline (`blk.40`, `nextn_predict_layers=1`) |
| Parametros totales | 56.376.754.192 (~56,4 B) |
| Parametros activos | ~3 B (A3B) |
| Longitud de contexto | Hasta 1.048.576 tokens (máximo del modelo) |
| Tipos de cuantizacion | NVFP4 (4 bits float, 1 signo + 2 exponente + 1 mantisa, con escala compartida por tensor y `input_scale` por tensor derivada de imatrix); Q8_0 para `per_layer_token_embd`, `token_embd.weight` y `output.weight` |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo único de 42.683.354.848 bytes, ~40 GB) |
| Dimension de embedding | 2048 |
| Tamano del repositorio | 43,8 GB |
| SHA-256 del archivo | `1e598d46e6010f6aca8c0c7d299db78be68d92d8d4e0a8b6a44053244f0d6982` |
| Pipeline | `image-text-to-text` |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura `qwen4exp`, una variante experimental de Qwen4 con mezcla de expertos: 56,4 B de parámetros totales con aproximadamente 3 B activos por token. Incluye 912 tensores y un tensor `per_layer_token_embd` de 20,75 GB, denominado «engram» en la receta de cuantización. Conserva una capa MTP (multi-token prediction) inline en `blk.40` con `nextn_predict_layers=1`, que permite decodificación especulativa. La dimensión de embedding es 2048 y la ventana de contexto máxima alcanza 1.048.576 tokens.

El proceso de cuantización, documentado en la model card, consta de tres pasos. Primero se generó una matriz de importancia (imatrix) nueva a partir del propio modelo fuente Q8_K_P, con un corpus de calibración de texto general de 1.293.436 bytes (145 fragmentos), 14 puntos de guardado y unas 1,5 horas de cómputo en CPU con 16 hilos y `--device none` para garantizar determinismo. Después se cuantizó con `llama-quantize` usando `--nvfp4-input-scale-policy imatrix-rms`, `--tensor-type-file agg-engram-q8.types`, `--token-embedding-type q8_0` y `--output-tensor-type q8_0`, con tipo de salida `nvfp4 16`. Finalmente se verificó la estructura: 451 pesos NVFP4 con sus 451 `.scale` y 451 `.input_scale`, más la capa MTP presente.

La receta `agg-engram-q8.types` asigna NVFP4 a la mayoría de tensores de peso (atención q/k/v/qkv_gate/output, expertos FFN gate/up/down_exps, expertos compartidos shexp, salida SSM, proyecciones del indexer, claves y valores PLE, y proyecciones de la cabeza MTP: `eh_proj`, `hc_head_up/down` y capas nextn). En cambio, `per_layer_token_embd` se mantiene en Q8_0 porque Ollama y llama.cpp no soportan NVFP4 para ese tensor y forzarlo rompe la carga; `output.weight` y `token_embd.weight` también permanecen en Q8_0 por calidad. La cuantización se realizó con un fork de advanced-gguf-quantizer (AGQ) que incluye el parche «Fix A» (asignación de slots de escala NVFP4 guiada por tipo de destino, commit `4b7c9cadd`), sin el cual faltaban 110 tensores de escala y el modelo no cargaba en Ollama.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Procesamiento de imagen y texto combinados (pipeline `image-text-to-text`), con proyector multimodal (`mmproj`) en la fuente.
- Razonamiento multi-paso y conversaciones multi-turno gracias a la ventana de contexto de hasta 1.048.576 tokens.
- Decodificación especulativa mediante la capa MTP inline (`blk.40`), que acelera la generación.
- Variante sin censura («uncensored», perfil «Aggressive»), orientada a reducir rechazos en contenidos que el modelo base filtraría.
- Compatibilidad con Ollama (versión 0.40.23, llama.cpp b13085) y llama.cpp.
- Ejecución nativa en GPU Blackwell (sm_120) sin sobrecoste de dequantización, al ser NVFP4 un tipo de cómputo de primera clase en RTX 50.
- Soporte de etiquetas think no confirmado explícitamente en la información disponible.
- Soporte de tool calling y function calling no documentado en la información disponible.

## Casos de uso

- Asistente conversacional de contexto largo: con hasta 1.048.576 tokens de ventana, el modelo puede mantener conversaciones o análisis sobre documentos extensos (manuales, expedientes, código de un repositorio completo) sin truncar el contexto, algo útil en atención al cliente técnica o análisis documental.
- Generación de código en local: al ser un MoE con ~3 B activos, el coste por token es bajo y puede integrarse en editores o pipelines de revisión de código en máquinas con GPU Blackwell, manteniendo calidad de modelo grande.
- Procesamiento de imagen y texto: el pipeline `image-text-to-text` permite describir imágenes, extraer texto de capturas o responder preguntas sobre diagramas, útil en herramientas de accesibilidad o digitalización de documentos.
- Investigación sobre alineación y censura: la variante «uncensored» sirve para estudiar el comportamiento de modelos sin filtros de rechazo y comparar respuestas frente al base, en entornos controlados de investigación.
- Despliegue en estación de trabajo con dos RTX 5060 Ti: el tamaño de ~40 GB encaja en configuraciones de doble GPU de 16 GB (32 GB totales) con offload parcial, permitiendo inferencia local sin servidor dedicado, según el propio autor.
- Evaluación de cuantización NVFP4: como caso de estudio reproducible de recuantización con imatrix y receta de tipos de tensor, útil para equipos que quieran aplicar la misma metodología a otros modelos MoE.
- Prototipado de agentes multi-paso: la ventana larga y la decodificación especulativa favorecen bucles de razonamiento con muchas iteraciones, aunque el soporte de tool calling no está documentado y habría que validarlo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo GGUF ocupa 42.683.354.848 bytes (~40 GB); con overhead de contexto y KV cache, se necesita aproximadamente 42-48 GB de VRAM para cargar el modelo completo en GPU.
- GPU recomendadas: NVIDIA Blackwell (RTX 50-series, sm_120) para aprovechar NVFP4 nativo; el autor lo ejecutó en 2× RTX 5060 Ti de 16 GB (32 GB totales) con 16 hilos de CPU, lo que implica offload parcial a CPU/RAM.
- Cabe en consumer GPU: sí, en configuraciones de doble GPU de 16 GB (p. ej. 2× RTX 5060 Ti o 2× RTX 4060 Ti) con offload; en una sola GPU consumer de 24 GB (RTX 4090) no cabe completo y requeriría offload considerable.
- Opciones de despliegue: Ollama 0.40.23 (llama.cpp b13085), llama.cpp con soporte NVFP4 `get_rows`; vLLM y TGI no están documentados para este formato en la información disponible.
- Latencia y throughput estimados: no disponibles; el autor indica que las pruebas de carga en CPU y generación pasaron, pero no publica cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35b-HauhauCS-Aggressive-NVFP4 (este) | 56,4 B totales / ~3 B activos | 1.048.576 | GGUF NVFP4 + Q8_0 | Apache 2.0 | Hugging Face, Ollama, llama.cpp |
| Qwen/Qwen4-35B-A3B (base) | 56,4 B totales / ~3 B activos | 1.048.576 | safetensors (original) | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-Uncensored-HauhauCS-Aggressive-Q8_K_P (fuente) | 56,4 B totales / ~3 B activos | 1.048.576 | GGUF Q8_K_P (~64,2 GB) | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparado (benchmarks) en la información proporcionada, por lo que la comparativa se limita a parámetros, contexto, formato y licencia. El modelo base y el fuente comparten arquitectura y licencia; la diferencia principal es el formato de cuantización (NVFP4 frente a Q8_K_P) y el perfil de fine-tune (sin censura).

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al ser un fine-tune «uncensored» de perfil agresivo, es previsible una menor adherencia a directrices de seguridad y mayor probabilidad de generar contenido sensible.
- Riesgo de alucinación: no evaluado; la cuantización a 4 bits introduce pérdida de precisión frente a Q8_K_P, aunque la imatrix y las escalas por tensor buscan mitigarla.
- Limitaciones de contexto o idioma: solo inglés y chino declarados; el rendimiento en castellano no está garantizado ni documentado. El contexto máximo de 1.048.576 tokens es el del modelo, pero el uso real dependerá de la VRAM disponible para KV cache.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la variante «uncensored» puede entrar en conflicto con políticas de contenido de plataformas o con requisitos regulatorios; conviene revisar el cumplimiento antes de producción.
- Caveats para producción: el modelo depende de Ollama 0.40.23 / llama.cpp b13085 con soporte NVFP4; versiones anteriores no cargarán el archivo. El parche «Fix A» del cuantizador es local y no está fusionado upstream, lo que afecta a la reproducibilidad. `per_layer_token_embd` no puede convertirse a NVFP4 sin romper la carga. El repositorio tiene 0 descargas y 1 like, por lo que no hay validación comunitaria extensa. La fecha de creación (2026-12-22) y el carácter experimental de `qwen4exp` añaden incertidumbre sobre soporte a largo plazo.

## Enlaces

- Hugging Face: https://huggingface.co/AIconjured/Qwen4-35b-HauhauCS-Aggressive-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizador AGQ (fork): https://github.com/michaelw9999/advanced-gguf-quantizer
- Ollama: https://ollama.com
- llama.cpp: https://github.com/ggml-org/llama.cpp

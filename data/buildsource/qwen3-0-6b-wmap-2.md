# buildsource/Qwen3-0.6B-WMAP

## Resumen

Qwen3-0.6B-WMAP es un repositorio de buildsource que redistribuye los pesos de Qwen/Qwen3-0.6B (Alibaba Cloud / Qwen Team) compilados en el formato propietario `.wmap` con codec WXE1, sin cuantización con pérdida. No es un modelo nuevo ni un fine-tuning: los valores de los pesos son idénticos bit a bit a los originales en BF16, verificado mediante SHA-256, y el repositorio solo cambia el formato de empaquetado.

El interés está en la eficiencia de despliegue: el bundle ocupa 815,20 MiB en un único archivo frente a los 1.433,66 MiB del original en safetensors (-43,14 %), se carga por `mmap` en 0,58 s y alcanza 296,87 tok/s de decodificación en BF16 con kernels Rust + CUDA, frente a ~95 tok/s en modo eager y 149,70 tok/s con grafo en PyTorch. La arquitectura subyacente es la de Qwen3-0.6B, un transformer denso de 0,6 mil millones de parámetros con contexto nativo de 32.768 tokens.

La relevancia es práctica: permite servir un modelo pequeño en BF16 exacto con menos VRAM residente (808,80 MiB frente a 1.136,89 MiB) y mayor throughput, y restaurar los safetensors originales cuando se necesite. La contrapartida es la dependencia total del runtime `wmap`, un proyecto de un único autor con 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3, base Qwen/Qwen3-0.6B) |
| Parametros totales | 0,6 mil millones (según el nombre del modelo base) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens en el modelo base; el ejemplo de servicio usa `--max-seq 4096` |
| Tipos de cuantizacion | BF16 sin pérdida (bit-exact); no se ofrecen variantes cuantizadas en este repositorio |
| Idiomas soportados | Inglés (en), portugués (pt), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.wmap` (codec WXE1, archivo único); restaurable a safetensors |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-0.6B, un transformer denso de la familia Qwen3 con atención por grupos de consultas y modo de razonamiento con etiquetas think. Este repositorio no modifica ni reentrena nada: empaqueta los pesos BF16 originales mediante el codec WXE1, que aplica empaquetado de exponentes para reducir el tamaño en disco y en memoria residente sin alterar el valor de ningún peso.

El runtime `wmap` está escrito en Rust con kernels CUDA fusionados, carga el archivo por `mmap` sin copia y expone una proyección `lm_head` (151.936 × 1024) implementada con Tensor Core MMA que resulta un 16,1 % más rápida que cuBLAS BF16 (573,44 µs frente a 665,54 µs). La fidelidad numérica se verificó con 0 diferencias de bit en 602.832 llamadas y una comprobación SHA-256 completa, y el comando `wmap restore` reconstruye los safetensors originales.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens, ni sobre fases de RLHF o DPO en la información proporcionada; corresponden al modelo base Qwen3-0.6B, no a este repositorio.

## Capacidades

- Generación de texto en inglés, portugués y chino.
- Razonamiento en modo pensamiento con etiquetas think, heredado de Qwen3.
- Generación de código y tareas de matemáticas básicas propias de un modelo de 0,6B.
- Conversación multi-turno dentro de la ventana de contexto del modelo base.
- Servicio compatible con API de Ollama y API de OpenAI a través de `wmap serve`.
- Verificación de integridad bit-exacta y restauración a safetensors mediante `wmap verify` y `wmap restore`.
- No se documentan capacidades de visión, audio, tool calling ni uso de agentes en la información disponible.

## Casos de uso

- Inferencia local en equipos sin GPU dedicada o con GPU de gama baja: el bundle de 815,20 MiB y los 808,80 MiB de VRAM residente permiten ejecutar el modelo en BF16 exacto en portátiles y estaciones de trabajo modestas, donde el formato safetensors original de 1,40 GiB resulta más pesado de cargar.
- Servicio de API compatible con OpenAI en local: `wmap serve` levanta un endpoint en `http://127.0.0.1:11434/` que acepta clientes OpenAI y Ollama, útil para prototipos de aplicaciones de chat sin depender de la nube.
- Clasificación y etiquetado de texto en portugués, inglés y chino: el soporte trilingüe declarado permite usarlo como filtro o clasificador de contenidos en pipelines de datos con requisitos de latencia bajos.
- Generación de borradores y autocompletado en editores: con ~297 tok/s de decodificación en BF16 y carga en 0,58 s, es viable como modelo de autocompletado interactivo en local.
- Evaluación comparativa de runtimes: al ser bit-exacto respecto al original, sirve como banco de pruebas para medir el impacto de kernels y formatos de peso sin confundir el efecto con cambios de precisión.
- Distribución de modelos en entornos con ancho de banda limitado: el archivo único un 43,14 % más pequeño reduce el coste de descarga y almacenamiento en despliegues reproducibles, y `wmap verify` permite comprobar la integridad tras la transferencia.
- Restauración y auditoría de pesos: `wmap restore` devuelve safetensors idénticos por SHA-256, lo que facilita pipelines de auditoría o migración entre herramientas.

## Benchmarks y rendimiento

Los datos publicados en la model card comparan el modelo original en PyTorch BF16 con el bundle `.wmap`:

| Metrica | Qwen3-0.6B BF16 (PyTorch) | Qwen3-0.6B-WMAP |
|---|---:|---:|
| Tamano en disco | 1.433,66 MiB (~1,40 GiB) | 815,20 MiB (-43,14 %, archivo unico) |
| VRAM residente de pesos | 1.136,89 MiB | 808,80 MiB (-28,86 %, carga mmap en 0,58 s) |
| Velocidad de decodificacion (BF16) | ~95 tok/s (Eager) · 149,70 tok/s (Graph) | 296,87 tok/s (~3,1x Eager · ~2,0x Graph) |
| Proyeccion `lm_head` (151936x1024) | 665,54 µs (cuBLAS BF16) | 573,44 µs (+16,1 %, Tensor Core MMA) |
| Fidelidad numerica y restauracion | Referencia | 0 diferencias de bit (602.832 llamadas) · 100 % SHA-256 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. El propio autor advierte que las mediciones cubren las entradas probadas y no garantizan la misma precisión en todos los benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia: 808,80 MiB de pesos residentes en BF16 según la model card; hay que sumar la caché KV, que no se cuantifica y crece con la longitud de secuencia (el ejemplo usa `--max-seq 4096`).
- GPU recomendadas: no se especifican modelos concretos; el runtime requiere CUDA y kernels propios, por lo que se necesita una GPU NVIDIA compatible.
- Cabe en GPU de consumo: sí, con menos de 1 GiB de pesos en BF16 cualquier GPU NVIDIA con al menos 2-3 GiB de VRAM libre es suficiente para secuencias cortas; no se detallan modelos concretos como RTX 4090.
- Opciones de despliegue: runtime `wmap` (Rust + CUDA) con `wmap serve`, que expone API de Ollama y de OpenAI; también `wmap studio` como interfaz web. No se menciona soporte para vLLM, llama.cpp, Ollama nativo ni TGI.
- Latencia y throughput: 296,87 tok/s de decodificación en BF16 y 0,58 s de carga por `mmap` en el entorno de prueba del autor; la latencia por petición no se publica.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-0.6B-WMAP | 0,6B | 32.768 (base) | `.wmap` / `wmap` (Rust + CUDA) | Apache-2.0 | 0 descargas, 0 likes |
| Qwen/Qwen3-0.6B | 0,6B | 32.768 | safetensors / PyTorch, vLLM, llama.cpp | Apache-2.0 | Modelo base oficial de Alibaba |
| Qwen3-1.7B | 1,7B | 32.768 | safetensors / múltiples runtimes | Apache-2.0 | Familia oficial Qwen3 |
| Gemma 3 1B | 1B | no disponible en esta ficha | safetensors / múltiples runtimes | Términos propios de Google | Amplia disponibilidad |

La comparación relevante es con el propio Qwen3-0.6B: mismos pesos y misma licencia, con menor tamaño en disco y mayor throughput a cambio de depender de un runtime específico. Frente a alternativas de tamaño similar de otras familias, la ventaja de WMAP es el empaquetado sin pérdida, no la capacidad del modelo.

## Limitaciones y advertencias

- Dependencia de un runtime propietario: el archivo `.wmap` solo se carga con `wmap`; sin él no hay forma de usar los pesos, y no se documenta compatibilidad con vLLM, llama.cpp, Ollama nativo ni TGI.
- Madurez del proyecto: 0 descargas y 0 likes en Hugging Face, un único autor y un formato no estandarizado; el riesgo de mantenimiento y de continuidad es alto para producción.
- Requisito de GPU NVIDIA con CUDA: no se documenta backend CPU, ROCm ni Metal.
- El modelo base es de 0,6B parámetros: capacidad limitada de razonamiento, matemáticas y código, con mayor propensión a alucinaciones que modelos de mayor tamaño.
- Cobertura lingüística declarada solo para inglés, portugués y chino; el rendimiento en castellano no está documentado.
- La caché KV no se cuantiza ni se comprime, por lo que el ahorro de memoria se limita a los pesos y se diluye en contextos largos.
- Las cifras de rendimiento provienen del autor y cubren las entradas probadas; no hay benchmarks de calidad independientes publicados.
- Licencia Apache-2.0 heredada del modelo base: permite uso comercial, pero conviene conservar la atribución a Alibaba Cloud / Qwen Team incluida en `LICENSE`.
- El repositorio solo reempaqueta pesos; cualquier limitación de seguridad, sesgo o alineación del modelo base se mantiene intacta.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/buildsource/Qwen3-0.6B-WMAP
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Runtime `wmap` (releases): https://github.com/build-source/wmap/releases
- Repositorio `wmap`: https://github.com/build-source/wmap
- Script de instalación Linux: https://raw.githubusercontent.com/build-source/wmap/main/scripts/install-release.sh
- Script de instalación Windows: https://raw.githubusercontent.com/build-source/wmap/main/scripts/install-release.ps1
- Gráfica de benchmark: https://huggingface.co/buildsource/Qwen3-0.6B-WMAP/resolve/main/benchmark_qwen3_06b_wmap.svg

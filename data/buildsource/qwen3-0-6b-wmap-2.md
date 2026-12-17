# buildsource/Qwen3-0.6B-WMAP

## Resumen

Qwen3-0.6B-WMAP es un repositorio de buildsource que contiene una recompilación sin pérdidas (lossless) del modelo Qwen/Qwen3-0.6B de Alibaba Cloud / Qwen Team en un formato propietario denominado `.wmap` (códec WXE1). No se trata de un modelo nuevo ni de un ajuste fino: los pesos BF16 originales se empaquetan en un único fichero autocontenido de 815,20 MiB, un 43,14 % más pequeño que el repositorio original (1.433,66 MiB), sin cuantización con pérdida y con reversibilidad bit a bit verificada por SHA-256.

El interés del proyecto es de infraestructura de despliegue: según el autor, la carga mediante `mmap` sin copia tarda 0,58 s, la VRAM residente de pesos baja de 1.136,89 MiB a 808,80 MiB (-28,86 %) y la decodificación en BF16 puro alcanza 296,87 tok/s frente a los ~95 tok/s en modo eager (3,1×) y 149,70 tok/s en modo grafo (2,0×) de PyTorch. La inferencia se ejecuta con kernels fusionados en Rust y CUDA, sin Python ni compilación por parte del usuario.

El modelo subyacente, Qwen3-0.6B, es un transformer denso de 0,6 mil millones de parámetros con modo de razonamiento y soporte multilingüe (en, pt, zh), bajo licencia Apache-2.0. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y fue creado el 16 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-0.6B); empaquetado en formato `.wmap` con códec WXE1 |
| Parametros totales | 0,6 mil millones (modelo base Qwen3-0.6B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la información proporcionada; el ejemplo de servicio usa `--max-seq 4096` |
| Tipos de cuantizacion | BF16 sin pérdida (lossless, reversible bit a bit); no se documentan cuantizaciones con pérdida |
| Idiomas soportados | Inglés (en), portugués (pt), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.wmap` (único fichero autocontenido, códec WXE1); restaurable a safetensors |

Datos adicionales del repositorio: tamaño del repo 0,9 GB; fichero principal `qwen3-0.6b-wmap.wmap` de 815,20 MiB; modelo base `Qwen/Qwen3-0.6B`; pipeline `text-generation`; tags `wmap`, `wxe1`, `bf16`, `lossless`, `rust`, `cuda`, `qwen3`.

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-0.6B, un transformer denso de la familia Qwen3 de Alibaba Cloud / Qwen Team, entrenado por dicho equipo. La información proporcionada no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO; esos datos deben consultarse en la model card original de `Qwen/Qwen3-0.6B`. Se sabe que el modelo base incorpora un modo de razonamiento (etiquetas think) y soporte para tool calling, según la documentación habitual de la familia Qwen3.

La aportación técnica de este repositorio no está en el entrenamiento sino en el formato de almacenamiento y en el runtime. El códec WXE1 aplica empaquetado de exponentes sobre los pesos BF16 para reducir el tamaño en disco y en memoria sin alterar ningún valor, y el runtime `wmap` implementa kernels fusionados en Rust y CUDA, incluida una proyección `lm_head` (151936×1024) que pasa de 665,54 µs con cuBLAS BF16 a 573,44 µs (+16,1 %) usando Tensor Core MMA. El autor reporta 0 bits de divergencia frente a PyTorch BF16 en 602.832 llamadas a kernels fusionados y verificación de integridad SHA-256 al 100 %, con restauración exacta a safetensors.

## Capacidades

- Generación de texto en inglés, portugués y chino.
- Razonamiento en modo explícito mediante etiquetas think (heredado de Qwen3-0.6B).
- Generación de código y resolución de problemas matemáticos básicos, limitada por el tamaño de 0,6B parámetros.
- Soporte de tool calling / function calling según las capacidades del modelo base Qwen3.
- Capacidad de agentes y razonamiento multi-paso, acotada por la ventana de contexto efectiva y el tamaño del modelo.
- Inferencia en BF16 puro sin pérdida de precisión respecto al modelo original.
- Servicio compatible con API de Ollama y API de OpenAI a través de `wmap serve` en el puerto 11434.
- Interfaz web (WMap Studio) y CLI para descarga, verificación y restauración del fichero `.wmap`.
- No se documentan capacidades de visión, audio ni multimodalidad.

## Casos de uso

- Despliegue en entornos sin Python: `wmap serve` expone el modelo con API compatible con OpenAI y Ollama sin instalar Python ni compilar nada, lo que simplifica la distribución en máquinas de escritorio y contenedores mínimos.
- Prototipado de agentes con tool calling en local: el modelo base Qwen3 soporta function calling y el runtime ofrece una API estándar, adecuado para probar flujos de agente en una GPU de consumo antes de escalar a modelos mayores.
- Generación de texto multilingüe ligera (en, pt, zh): útil para clasificación, resumen o respuestas cortas en aplicaciones donde el coste por token y la huella de memoria importan más que la calidad máxima.
- Servicio de chat de bajo consumo en GPU de gama media: con 808,80 MiB de pesos residentes en VRAM y ~297 tok/s en BF16, cabe holgadamente en tarjetas de 8 GB o menos y permite atender peticiones de baja latencia.
- Distribución de modelos en entornos con ancho de banda limitado: el fichero único de 815,20 MiB (-43,14 % frente al repo original) reduce el tiempo de descarga y el espacio en disco, con verificación SHA-256 para integridad en la cadena de suministro.
- Reproducibilidad y auditoría de pesos: `wmap restore` reconstruye los safetensors originales bit a bit, lo que permite usar el modelo en pipelines que exigen comparación exacta contra la referencia de PyTorch.
- Evaluación comparativa de runtimes: el repositorio sirve como banco de pruebas para medir la ganancia de kernels Rust+CUDA frente a PyTorch eager y con grafo en un modelo pequeño y bien acotado.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son los del autor, comparando Qwen3-0.6B BF16 en PyTorch con el mismo modelo en formato `.wmap`:

| Metrica | Qwen3-0.6B BF16 (PyTorch) | Qwen3-0.6B-WMAP (Rust + CUDA) |
|---|---:|---:|
| Tamano en disco | 1.433,66 MiB (~1,40 GiB) | 815,20 MiB (-43,14 %, fichero único) |
| VRAM residente de pesos | 1.136,89 MiB | 808,80 MiB (-28,86 %, carga mmap en 0,58 s) |
| Velocidad de decodificación (BF16 puro) | ~95 tok/s (eager) · 149,70 tok/s (grafo) | 296,87 tok/s (~3,1× eager · ~2,0× grafo) |
| Proyección `lm_head` (151936×1024) | 665,54 µs (cuBLAS BF16) | 573,44 µs (+16,1 %, Tensor Core MMA) |
| Fidelidad numérica y restauración | Referencia | 0 bits de divergencia (602.832 llamadas) · SHA-256 100 % |

No se han publicado en la información disponible resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros). Al ser una recompilación sin pérdida del modelo base, cabría esperar los mismos resultados que `Qwen/Qwen3-0.6B`, pero esos datos no aparecen en la documentación proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: 808,80 MiB solo de pesos residentes en BF16 según el autor; hay que sumar la caché KV, que no se cuantifica en la documentación (depende de la longitud de secuencia, con `--max-seq 4096` en el ejemplo).
- GPU recomendadas: no se especifican modelos concretos; el runtime requiere CUDA y kernels con Tensor Core MMA, por lo que se necesita una GPU NVIDIA compatible con CUDA.
- GPU de consumo: por la huella de pesos (<1 GB en BF16) cabe en cualquier GPU NVIDIA con al menos 2-4 GB de VRAM efectiva, incluidas RTX de gama de entrada; no se confirma compatibilidad con GPUs AMD, Apple Silicon ni CPU.
- Opciones de despliegue: runtime `wmap` (Rust + CUDA) con `wmap serve`, que expone API compatible con Ollama y OpenAI en el puerto 11434, además de WMap Studio (interfaz web). No se documenta soporte para vLLM, llama.cpp, Ollama nativo ni TGI con este formato.
- Latencia y throughput: 296,87 tok/s de decodificación en BF16 puro y 0,58 s de carga por `mmap` según el autor; la latencia de prefill no se reporta.
- Plataformas del cliente: paquetes `.deb` para Ubuntu/Debian, instalador `.exe` para Windows y archivos `.tar.gz`/`.zip`, más scripts de instalación de una línea.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Formato / disponibilidad |
|---|---|---|---|---|---|
| Qwen3-0.6B-WMAP | 0,6B denso | No disponible (ejemplo con 4096) | 296,87 tok/s BF16 (autor); calidad no reportada | Apache-2.0 | `.wmap` único, runtime Rust+CUDA; 0 descargas |
| Qwen/Qwen3-0.6B (original) | 0,6B denso | No disponible en la información | ~95 tok/s eager, 149,70 tok/s grafo (autor) | Apache-2.0 | Safetensors, ecosistema estándar (PyTorch, vLLM, llama.cpp) |
| Modelos de ~0,5B de otras familias (p. ej. Qwen2.5-0.5B) | ~0,5B denso | No disponible en la información | No disponible | Apache-2.0 en la familia Qwen | Safetensors, amplio soporte de runtimes |

La comparación relevante es contra el propio Qwen3-0.6B original: misma arquitectura, mismos pesos y misma licencia, con ventajas declaradas en tamaño en disco (-43,14 %), VRAM residente (-28,86 %) y velocidad de decodificación (hasta 3,1× en eager). La contrapartida es la dependencia de un runtime propietario y de un formato no estándar, frente al ecosistema amplio que soporta safetensors. No se dispone de datos para comparar la calidad de salida con otras familias de modelos de tamaño similar.

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos específicos en la información proporcionada; al ser Qwen3-0.6B un modelo pequeño entrenado con datos web, es esperable que herede sesgos del modelo base, pero no hay evaluación publicada en este repositorio.
- Alucinación: con 0,6B parámetros la tasa de alucinación en tareas de conocimiento factual es alta; no se recomienda para respuestas de dominio sin verificación externa.
- Contexto e idiomas: la longitud de contexto no se especifica; el ejemplo de servicio limita a 4096 tokens. Los idiomas declarados son en, pt y zh; el rendimiento en castellano no está garantizado ni evaluado.
- Licencia: Apache-2.0 permite uso comercial, pero el runtime `wmap` y el formato WXE1 son software del autor con su propia licencia en GitHub, que debe revisarse antes de uso en producción.
- Madurez del proyecto: 0 descargas y 0 likes, creado en diciembre de 2026; es un proyecto muy reciente sin adopción pública demostrable.
- Dependencia de plataforma: requiere CUDA y GPU NVIDIA; no hay soporte documentado para CPU, AMD, Apple Silicon ni para runtimes estándar como vLLM o llama.cpp con este formato.
- Verificación de las cifras: todos los datos de rendimiento y fidelidad provienen del autor del repositorio y no han sido replicados de forma independiente en la información disponible.
- Los pesos son idénticos al modelo base, por lo que las limitaciones de Qwen3-0.6B (capacidad de razonamiento, matemáticas, código) se mantienen intactas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/buildsource/Qwen3-0.6B-WMAP
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Repositorio del runtime `wmap`: https://github.com/build-source/wmap
- Releases del runtime: https://github.com/build-source/wmap/releases
- Script de instalación Linux: https://raw.githubusercontent.com/build-source/wmap/main/scripts/install-release.sh
- Script de instalación Windows: https://raw.githubusercontent.com/build-source/wmap/main/scripts/install-release.ps1
- Gráfica de benchmark: https://huggingface.co/buildsource/Qwen3-0.6B-WMAP/resolve/main/benchmark_qwen3_06b_wmap.svg

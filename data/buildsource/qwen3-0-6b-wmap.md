# buildsource/Qwen3-0.6B-WMap

## Resumen

Qwen3-0.6B-WMap es una reempaquetacion del modelo Qwen/Qwen3-0.6B de Alibaba Cloud (Qwen Team) en el formato `.wmap` con codec WXE1, publicado por el usuario buildsource. No se trata de un modelo nuevo ni de un finetune: los pesos BF16 originales se preservan bit a bit y se compilan en un unico fichero autocontenido, con verificacion de integridad mediante SHA-256 y capacidad de restauracion reversible a safetensors.

El binario resultante reduce el espacio en disco un 43,14% (de 1.433,66 MiB a 815,20 MiB) y la VRAM residente un 28,86% (de 1.136,89 MiB a 808,80 MiB), con una carga por `mmap` en 0,58 s. Segun las mediciones del autor, la decodificacion en BF16 puro alcanza 296,87 tok/s frente a los ~95 tok/s en modo eager de PyTorch, es decir, unas 3,1 veces mas rapida, gracias a kernels fusionados en Rust + CUDA.

Su relevancia radica en que demuestra una via de despliegue de modelos pequenos en BF16 sin perdida numerica ni cuantizacion, con un unico fichero portatil y sin dependencia de Python. El modelo base mantiene su licencia Apache-2.0 y la arquitectura Qwen3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 (transformer, modelo base: Qwen/Qwen3-0.6B) |
| Parametros totales | no disponible (el modelo base es Qwen3-0.6B, ~0,6 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la ficha; el ejemplo de servicio usa `--max-seq 4096` |
| Tipos de cuantizacion | no aplica: BF16 lossless, sin cuantizacion con perdida (formato `.wmap` / codec WXE1) |
| Idiomas soportados | en, pt, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | `.wmap` (WXE1, fichero unico); restaurable a safetensors |

## Arquitectura y entrenamiento

La arquitectura del modelo es la de Qwen3-0.6B de Alibaba Cloud, un transformer denso de la familia Qwen3 publicado bajo licencia Apache-2.0. La ficha no aporta informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni proceso de alineamiento (RLHF/DPO) del modelo base, por lo que esos datos quedan como no disponibles.

La innovacion tecnica del repositorio no reside en el modelo sino en su empaquetado: un codec denominado WXE1 que empaqueta los exponentes de los pesos BF16, junto con kernels fusionados escritos en Rust y CUDA. El resultado es un fichero autocontenido cargable por `mmap` en modo zero-copy en 0,58 s, con transferencia numerica verificada (0 diferencias de bits en 602.832 llamadas segun el autor) y restauracion SHA-256 al formato safetensors original. Las operaciones destacadas incluyen una proyeccion `lm_head` (151936×1024) implementada con Tensor Core MMA, un 16,1% mas rapida que cuBLAS BF16 segun las mediciones reportadas.

## Capacidades

- Generacion de texto autoregresiva en BF16 sin perdida numerica respecto al modelo base.
- Razonamiento y generacion de codigo heredados de Qwen3-0.6B (el modelo base incluye etiquetas think; la ficha no las detalla).
- Capacidades multilingues limitadas a ingles, portugues y chino segun la metadata.
- Servicio compatible con APIs OpenAI y Ollama mediante `wmap serve` en local.
- Verificacion de integridad bit-exacta con `wmap verify` y restauracion a safetensors con `wmap restore`.
- No se documentan tool calling, function calling, soporte de agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Despliegue local sin Python: `wmap serve` expone un endpoint compatible con OpenAI y Ollama, lo que permite sustituir un servidor Python por un binario unico en maquinas con recursos limitados.
- Prototipado rápido en portatiles: el fichero de 815,20 MiB carga en 0,58 s por `mmap`, ideal para iterar sobre prompts en estaciones de trabajo sin GPU dedicada de gran capacidad.
- Almacenamiento y distribucion de pesos: la reduccion del 43,14% en disco con restauracion SHA-256 hace viable empaquetar modelos en artefactos de despliegue de CI/CD con verificacion de integridad.
- Inferencia de alta velocidad por token: los 296,87 tok/s en BF16 puro permiten servir respuestas de baja latencia en demonios locales o integraciones embebidas.
- Auditoria reproducible de modelos: la verificacion bit-exacta y la restauracion a safetensors permiten demostrar que el binario contiene exactamente los pesos originales de Qwen3-0.6B.
- Educacion e investigacion en formatos de peso: el codec WXE1 sirve de base para estudiar empaquetado sin perdida y kernels CUDA personalizados como alternativa a cuantizacion.
- Aplicaciones de generacion de texto en ingles, portugues y chino: tareas de redaccion asistida o completado de codigo en esos idiomas con la calidad del modelo base.

## Benchmarks y rendimiento

| Metrica | Qwen3-0.6B BF16 (PyTorch) | WMap `.wmap` (Rust + CUDA) |
|---|---:|---:|
| Tamano en disco | 1.433,66 MiB (~1,40 GiB) | 815,20 MiB (-43,14%, fichero unico) |
| VRAM residente de pesos | 1.136,89 MiB | 808,80 MiB (-28,86%, carga mmap 0,58 s) |
| Velocidad de decodificacion (BF16 puro) | ~95 tok/s (Eager) · 149,70 (Graph) | 296,87 tok/s (~3,1x Eager · ~2,0x Graph) |
| Proyeccion `lm_head` (151936×1024) | 665,54 µs (cuBLAS BF16) | 573,44 µs (+16,1%, Tensor Core MMA) |
| Fidelidad numerica y restauracion | Referencia | 0 diferencias de bits (602.832 llamadas) · 100% SHA-256 |

El autor advierte que estas comparativas cubren las entradas probadas y no garantizan la misma precision en cualquier benchmark. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 808,80 MiB solo de pesos residentes en BF16; hay que sumar activaciones y cache KV, no cuantificadas en la ficha.
- GPU: no se especifican modelos recomendados; los kernels usan CUDA y Tensor Core MMA, por lo que se requiere GPU NVIDIA compatible con CUDA.
- Cabe en GPU de consumo: si, por el tamano de pesos (< 1 GiB); no se detalla la lista de tarjetas probadas.
- Opciones de despliegue: `wmap serve` (Web UI + Ollama + OpenAI APIs en `http://127.0.0.1:11434/`), `wmap verify`, `wmap restore`; descarga via CLI `hf download`. No se documenta vLLM, llama.cpp ni TGI.
- Latencia y throughput: 296,87 tok/s en decodificacion BF16 puro y carga mmap en 0,58 s, segun el autor.
- Instalacion: `.deb` para Ubuntu/Debian, `.exe` para Windows, `.tar.gz`/`.zip` y script de una linea para Linux y PowerShell para Windows.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen3-0.6B-WMap (buildsource) | ~0,6B (no disponible exacto) | no disponible (ejemplo 4096) | 296,87 tok/s BF16; 815,20 MiB en disco | Apache-2.0 | `.wmap` |
| Qwen3-0.6B original (Alibaba Cloud) | ~0,6B | no disponible | ~95 tok/s Eager · 149,70 Graph (BF16) | Apache-2.0 | safetensors |
| Otros reempaquetados de Qwen3-0.6B (GGUF, AWQ, etc.) | no disponible | no disponible | no disponible | Apache-2.0 | no disponible |

La comparativa con otras alternativas de la misma categoria no dispone de datos en la informacion proporcionada, salvo la contra el modelo base original. La diferencia principal frente a cuantizaciones con perdida (GGUF, AWQ) es que WMap mantiene los pesos BF16 exactos, sacrificando la reduccion adicional que aportaria una cuantizacion.

## Limitaciones y advertencias

- El modelo base Qwen3-0.6B tiene ~0,6 mil millones de parametros; su calidad en razonamiento avanzado y codigo es limitada en comparacion con modelos mucho mayores.
- Riesgo de alucinacion propio de modelos pequenos; la ficha no reporta evaluaciones de fidelidad factual.
- Idiomas soportados declarados: en, pt y zh; el castellano no figura en la lista de idiomas.
- La licencia Apache-2.0 proviene del modelo base de Alibaba Cloud; el autor declara que solo reempaqueta los pesos sin modificarlos, pero no hay auditoria independiente publicada en la ficha.
- Las cifras de velocidad y reduccion de tamano son mediciones del autor sobre entradas concretas; no garantizan el mismo comportamiento en otros benchmarks.
- El despliegue depende de `wmap`, un runtime externo en Rust + CUDA; no hay soporte documentado en ecosistemas habituales como vLLM, llama.cpp, Ollama nativo o TGI.
- Requiere GPU NVIDIA con CUDA para los kernels fusionados; no se detalla comportamiento en CPU.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; madurez y soporte de la comunidad no verificables.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/buildsource/Qwen3-0.6B-WMap
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Repositorio `wmap` en GitHub: https://github.com/build-source/wmap
- Releases de `wmap`: https://github.com/build-source/wmap/releases
- Script de instalacion Linux: https://raw.githubusercontent.com/build-source/wmap/main/scripts/install-release.sh
- Script de instalacion Windows: https://raw.githubusercontent.com/build-source/wmap/main/scripts/install-release.ps1
- Grafico de benchmark: https://huggingface.co/buildsource/Qwen3-0.6B-WMAP/resolve/main/benchmark_qwen3_06b_wmap.svg

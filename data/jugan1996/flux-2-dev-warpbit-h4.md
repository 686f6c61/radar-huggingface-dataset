# Jugan1996/FLUX.2-dev-WarpBit-H4

## Resumen

FLUX.2-dev-WarpBit-H4 es una cuantización de 4 bits del modelo de generación de texto a imagen FLUX.2-dev de Black Forest Labs, desarrollada por Jugan1996 (Lishu Technologies) mediante el formato propietario WarpBit v0.6 en su variante H4-Chirp. Reduce el transformador MMDiT de 32.200 millones de parámetros de 60,02 GiB en BF16 a 15,72 GiB, un factor de compresión de 3,82x, con una cobertura cuantizada del 99,47% sobre 199 capas lineales y un RMSE ponderado del 10,12%, sin datos de calibración ni destilación.

El objetivo es habilitar inferencia sin descarga a CPU (zero-offload) de FLUX.2-dev en una única GPU de consumo de 24 GB (RTX 3090, 4090 o 5090), algo inviable con los pesos BF16 originales. El paquete se distribuye en formato diffusers, con runtime específico de WarpBit para CUDA y ROCm, e incluye kernels SDPA tipo Sage para acelerar la atención.

Es relevante porque demuestra que un modelo de difusión de 32,2B puede ejecutarse en hardware de consumo con pérdida mínima de calidad y sin necesidad de calibración con datos, lo que simplifica su reproducción y despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MMDiT (transformer de difusión multimodal, base Flux2Transformer2DModel) |
| Parametros totales | 32.200 millones (upstream; 199 capas lineales cuantizadas) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo texto-a-imagen; sin ventana de contexto textual publicada) |
| Tipos de cuantizacion | WarpBit v0.6 H4-Chirp, 4,125 bits/peso (F2-Chirp + 4-bit), 99,47% de cobertura en 199 lineales, 132 protegidas |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | other (pesos derivados de FLUX.2-dev, licencia no comercial; runtime WarpBit AGPL-3.0 o comercial) |
| Formato de pesos | safetensors en 4 shards, cargable con diffusers (Flux2Transformer2DModel) y runtime WarpBit |
| Tamano del repositorio | 16,9 GB (transformador cuantizado 15,72 GiB) |
| Pipeline | text-to-image |
| Fecha de creacion / actualizacion | 2026-12-14 / 2026-12-17 |

## Arquitectura y entrenamiento

El modelo base, FLUX.2-dev, emplea una arquitectura MMDiT (Multimodal Diffusion Transformer) de 32,2B parámetros que procesa de forma conjunta representaciones de texto e imagen mediante mecanismos de atención. La cuantización de WarpBit sustituye los pesos BF16 de 199 capas lineales por representaciones de 4,125 bits/peso con el esquema H4-Chirp, que combina un prefijo "F2-Chirp" con cuantización de 4 bits. No se utilizó ningún conjunto de calibración ni proceso de destilación: la conversión es completamente data-free, y 132 de las 199 lineales quedan protegidas para preservar la precisión de las capas sensibles.

El resultado son cuatro shards safetensors que suman 15,72 GiB, con un error cuadrático medio normalizado del 10,12% sobre los pesos, descrito por el autor como "near-lossless". El runtime WarpBit proporciona kernels optimizados para atención SDPA tipo Sage y aceleración FP16, con soporte nativo para NVIDIA (sm_80 a sm_120) y AMD ROCm/HIP (gfx1100, gfx1201). No se dispone de información detallada sobre los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO) en el material proporcionado.

## Capacidades

- Generación de texto a imagen de alta resolución (hasta 1024x1024 sin descarga a CPU, con 24 GB de VRAM).
- Condicionamiento textual en inglés y chino según los idiomas declarados.
- Inferencia de un único paso de difusión por iteración mediante el transformer cuantizado cargado en diffusers.
- Aceleración opcional con kernels de atención Sage SDPA y precisión FP16 en operaciones intermedias.
- Ejecución nativa en GPUs NVIDIA Ampere, Ada, Hopper y Blackwell y en GPUs AMD ROCm (RX 7900 XTX, W7900D, RX 9070 XT).
- No se documentan capacidades de tool calling, agentes, visión, audio ni modos de razonamiento adicionales.

## Casos de uso

- Generación de imágenes en estaciones con una RTX 4090 o 3090: permite ejecutar FLUX.2-dev con 32,2B de parámetros sin offload a memoria RAM o CPU, ocupando 15,71 GiB residentes y un pico de 17,62 GiB, con 6,37 GiB de margen sobre los 24 GB.
- Prototipado local de pipelines de texto a imagen: desarrolladores individuales pueden experimentar con un modelo de la gama de FLUX.2 sin acceso a H100 ni A100 de 80 GB, dado que los pesos cuantizados caben en una tarjeta de consumo.
- Evaluación comparativa de métodos de cuantización: la métrica de RMSE ponderado (10,12%) y el número de capas cuantizadas y protegidas permiten reproducir y contrastar frente al modelo BF16 de referencia en tareas de generación.
- Despliegue en servidores con AMD ROCm: el mismo checkpoint funciona en GPUs como RX 7900 XTX o W7900D de 48 GB mediante la compilación HIP unificada, útil en entornos que no disponen de CUDA.
- Investigación sobre ruido de cuantización en transformadores de difusión: el esquema data-free (sin calibración) sirve como línea base para estudiar cuánta degradación introduce una cuantización agresiva en modelos MMDiT grandes.
- Integración en flujos de creación visual en chino e inglés: los idiomas declarados permiten prompts en ambos idiomas, útil para equipos que trabajan con contenido localizado.
- Generación de assets para juegos o ilustración en estudios pequeños: siempre que se respete la licencia no comercial de FLUX.2-dev, es viable para producción interna o investigación sin infraestructura dedicada.
- Banco de pruebas de kernels custom: el repositorio WarpBit incluye scripts de verificación de rendimiento (por ejemplo, tests/verify_24gb_h4_suite.py) que sirven para medir latencia, VRAM y tiempo de carga en hardware propio.

## Benchmarks y rendimiento

El autor publica métricas técnicas de compresión e inferencia en una RTX 4090 de 24 GB (sm_89, CUDA 12.6, PyTorch 2.6, 1024x1024, zero-offload), no métricas de calidad visual comparadas con el original:

| Metrica | Resultado medido (WarpBit-H4, 32.2B) |
|---|---|
| Tiempo de carga / lineales intercambiadas | 8,43 s (199 lineales, 99,47% cuantizado, RMSE 10,116%) |
| VRAM residente / pico (zero-offload) | 15,711 GiB / 17,618 GiB |
| Margen libre sobre 24 GB | 6,37 GiB |
| Reduccion del transformador | 60,02 GiB -> 15,72 GiB (3,82x) |
| Cobertura cuantizada | 99,47% (132 lineales protegidas) |
| RMSE ponderado de pesos | 10,12% |

Para la variante hermana T2.5 (12 GB) el autor cita 8,97 GiB y 11,35 s/paso en una RTX 3060. No se han publicado resultados de benchmarks de calidad (FID, CLIP-score, MMLU o similares) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 15,71 GiB residentes y 17,62 GiB de pico en zero-offload con el transformador cuantizado; el repositorio completo ocupa 16,9 GB en disco.
- GPU recomendadas: NVIDIA RTX 4090 o 3090 de 24 GB, RTX 5090, y GPUs de centro de datos con arquitectura Ampere, Ada, Hopper o Blackwell (sm_80 a sm_120).
- GPUs AMD compatibles: RX 7900 XTX y W7900D de 48 GB (gfx1100) y RX 9070 XT (gfx1201), compilando el kernel HIP con csrc/build_hip.sh.
- Cabe en GPU de consumo: sí, en cualquier GPU de 24 GB o superior; para 12 GB existe la variante FLUX.2-dev-WarpBit-T2.5 (8,97 GiB).
- Opciones de despliegue: runtime WarpBit con diffusers (Flux2Transformer2DModel y load_warpbit_dit_into_module), con build CUDA o HIP; no se documenta soporte para llama.cpp, Ollama, vLLM ni TGI en la información disponible.
- Latencia y throughput: no se proporciona una cifra de latencia por paso para la variante H4 en RTX 4090 en el material disponible; la T2.5 cita 11,35 s/paso en RTX 3060. El tiempo de carga medido en RTX 4090 es de 8,43 s.

## Comparativa con modelos similares

| Modelo | Parametros | Tamaño en disco | Bit-width | VRAM objetivo | Licencia |
|---|---|---|---|---|---|
| FLUX.2-dev (BF16, upstream) | 32.200 millones | 60,02 GiB | 16,0 b/w | 80 GB H100 / multi-GPU | no comercial |
| FLUX.2-dev-WarpBit-H4 (este) | 32.200 millones | 15,72 GiB | 4,125 b/w | 24 GB | no comercial (pesos) / AGPL-3.0 o comercial (runtime) |
| FLUX.2-dev-WarpBit-T2.5 | 32.200 millones | 8,97 GiB | 2,391 b/w | 12 GB | no comercial (pesos) / AGPL-3.0 o comercial (runtime) |

La comparativa muestra el compromiso entre tamaño y fidelidad: el modelo original BF16 no cabe en 24 GB, mientras que H4 reduce el peso 3,82x con un RMSE del 10,12%; T2.5 reduce 6,69x pero eleva el RMSE a 25,05%. No se dispone de datos de referencia frente a otros métodos de cuantización (GPTQ, AWQ, bitsandbytes) ni frente a otros modelos texto a imagen en la información proporcionada.

## Limitaciones y advertencias

- La licencia de los pesos deriva de FLUX.2-dev, de uso no comercial; cualquier uso comercial requiere contactar con los titulares y obtener licencia aparte.
- El runtime WarpBit está dual-licenciado bajo AGPL-3.0 o licencia comercial; usar el software internamente en productos propietarios puede requerir adquirir la licencia comercial.
- La cuantización a 4,125 bits introduce un RMSE de pesos del 10,12%; el autor la describe como nearly lossless, pero no se publican métricas objetivas de calidad de imagen (FID, CLIP-score, evaluación humana) frente al modelo original.
- La cuantización es data-free, sin calibración; no se ofrecen garantías de conservación de casos límite o estilos poco representados en la evaluación.
- Los prompts solo se han documentado en inglés y chino; el soporte de otros idiomas no está garantizado.
- Solo se han verificado tiempos y calidad en GPUs NVIDIA concretas (RTX 4090, RTX 3060); el rendimiento en ROCm u otras arquitecturas está respaldado por telemetría, pero no por cifras de rendimiento completas en la información disponible.
- No se documenta soporte en llama.cpp, Ollama, vLLM ni TGI, lo que limita las opciones de despliegue a encuadres personalizados con diffusers y WarpBit.
- La fecha de creación es diciembre de 2026 y el modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que su adopción y mantenimiento comunitario son inciertos.
- El modelo base FLUX.2-dev es un generador de imágenes susceptible de sesgos de representación y de generar contenido inapropiado si no se aplican filtros de contenido adecuados.

## Enlaces

- Hugging Face: https://huggingface.co/Jugan1996/FLUX.2-dev-WarpBit-H4
- Modelo base: https://huggingface.co/black-forest-labs/FLUX.2-dev
- Repositorio WarpBit: https://github.com/Lishu-Technologies/WarpBit
- Licencia comercial de WarpBit: https://github.com/Lishu-Technologies/WarpBit/blob/main/COMMERCIAL_LICENSE.md
- Documentación de hardware WarpBit: https://github.com/Lishu-Technologies/WarpBit/blob/main/docs/HARDWARE.md
- Telemetría de verificación RTX 4090: https://github.com/Lishu-Technologies/WarpBit/blob/main/results/v0.6/verify_24gb_h4_rtx4090.json
- ModelScope (espejo): https://modelscope.cn/models/jugan96/FLUX.2-dev-WarpBit-H4
- Variante 12 GB (T2.5): https://huggingface.co/Jugan1996/FLUX.2-dev-WarpBit-T2.5

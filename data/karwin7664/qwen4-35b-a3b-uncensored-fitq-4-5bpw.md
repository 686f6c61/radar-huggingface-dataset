# karwin7664/Qwen4-35B-A3B-Uncensored-FITQ-4.5bpw

## Resumen

`Qwen4-35B-A3B-Uncensored-FITQ-4.5bpw` es un checkpoint cuantizado en formato FITQ 1.0 (Fewest-Instruction Trellis Quantization, extensión `.fitq`) del modelo `OpenUncensored/Qwen4-35B-A3B-Uncensored`, a su vez derivado del MoE multimodal `Qwen/Qwen4-35B-A3B` de Alibaba. Lo publica el usuario `karwin7664` y está orientado a despliegue portable: el mismo fichero `model.fitq` (42,13 GB / 39,24 GiB) funciona sin reconversión en CUDA `sm_70` a `sm_120` y en Apple Metal mediante el runtime CUDAXceed.

El modelo conserva la arquitectura MoE del Qwen4 con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, además de un codificador de visión cuantizado a `int8` para tareas `image-text-to-text`. La cuantización a 4,5 bits por peso (trunk) reduce el peso del repositorio a 42,1 GB frente al original en precisión completa, con una receta reproducible (`--bpw 4.5 --quality fast --effort keep256 --vision int8 --allow-lowbit`).

Su interés actual es doble: por un lado, ofrece una variante sin censura del Qwen4 multimodal, lo que interesa a investigadores que necesitan evaluar sesgos sin filtros de rechazo; por otro, la portabilidad hardware de FITQ evita mantener artefactos específicos por arquitectura de GPU, algo habitual con GGUF/AWQ/GPTQ en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) multimodal, derivada de Qwen4-35B-A3B; codificador de visión incluido |
| Parámetros totales | ≈35.000 millones (modelo base `Qwen4-35B-A3B`) |
| Parámetros activos | ≈3.000 millones por token (MoE A3B) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantización | FITQ 1.0 con tasa media de 4,5 bpw en el trunk y codificador de visión en int8 |
| Idiomas soportados | inglés, coreano, chino y japonés |
| Licencia | Apache-2.0 (heredada de `OpenUncensored/Qwen4-35B-A3B-Uncensored`) |
| Formato de pesos | FITQ 1.0 (`model.fitq`), con tokenizer tiktoken y scripts de procesamiento Qwen4 |

## Arquitectura y entrenamiento

El checkpoint es una cuantización directa del MoE multimodal Qwen4-35B-A3B en su variante `Uncensored`. La arquitectura subyacente es un transformer disperso (MoE) con unos 35.000 millones de parámetros totales y unos 3.000 millones activos por token, más un codificador de visión que alimenta la pipeline `image-text-to-text`. La conversión a `.fitq` aplicó una tasa media de 4,5 bpw con modo `--quality fast`, esfuerzo `keep256` y cuantización int8 del encoder visual, generando 33.166 tensores empaquetados en un `model.fitq` de 42.133.014.336 bytes.

La innovación destacada no está en el entrenamiento sino en el formato: FITQ 1.0 define checkpoints deterministas y neutrales en hardware, ejecutables con el runtime CUDAXceed sobre CUDA `sm_70`, `sm_80`, `sm_86`, `sm_89`, `sm_90`, `sm_100` y `sm_120`, además de Apple Metal. Se distribuye con verificación end-to-end (`python -m fitq.verify --write-sha256`, `vx inspect` y `SHA256SUMS.txt`). No se publican datos sobre tokens de entrenamiento, composición del dataset ni proceso de alineamiento (RLHF/DPO) en la información disponible.

## Capacidades

- Comprensión de imagen y texto (`image-text-to-text`) con generación de texto multimodal.
- Generación de texto en inglés, coreano, chino y japonés.
- Razonamiento y generación de código y matemáticas (capacidades heredadas del MoE Qwen4-35B-A3B, sin benchmarks publicados en esta ficha).
- Variante "uncensored": sin filtros de rechazo del ajuste, lo que permite evaluar el modelo sin capas de moderación incorporadas.
- Despliegue portable en CUDA y Apple Metal con un único artefacto `.fitq`.
- Soporte de tool calling y modo agente: no confirmado en la información proporcionada (depende del modelo base).

## Casos de uso

- Investigación sobre sesgos y alineamiento: la variante Uncensored permite estudiar respuestas sin rechazo, útil para analizar comportamiento en dominios sensibles y calibrar filtros posteriores en la propia aplicación.
- Despliegue multimodal en estaciones de trabajo con GPU heterogéneas: al ser FITQ neutral en hardware, un mismo fichero sirve para flotas con A100, RTX 4090 o Apple Silicon sin regenerar cuantizaciones por arquitectura.
- Asistentes de documentación con imágenes: el pipeline `image-text-to-text` permite describir capturas de pantalla, diagramas o gráficos técnicos e integrar la descripción en flujos de soporte.
- Análisis de contenido multilingüe (inglés, chino, japonés, coreano) en un único modelo, reduciendo el número de despliegues por idioma.
- Prototipado de agentes de visión con costes de VRAM contenidos, gracias a la combinación de MoE (3B activos) y 4,5 bpw, que reduce el tamaño en memoria.
- Evaluación académica reproducible de cuantización: los hashes SHA-256 publicados por tensor y fichero permiten auditar integridad y reproducir la conversión con `fitq v1.0.2`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Peso del checkpoint: 42,13 GB (`model.fitq`), correspondiente a 4,5 bpw en el trunk y 4,5–8 bits efectivos en el encoder visual.
- VRAM estimada para inferencia: ~42 GB solo para pesos; con KV-cache y buffers se recomienda al menos 48–64 GB en un único dispositivo.
- GPU recomendadas: A100 80 GB, H100 80 GB, RTX 6000 Ada (48 GB) o RTX 8000 con 48 GB; en consumer, RTX 3090/4090 (24 GB) no encajan en un solo dispositivo y requieren offloading o sharding en dos GPUs.
- Apple Silicon: viable en Mac Studio con 64 GB o más de memoria unificada mediante Metal, según el runtime CUDAXceed.
- Opciones de despliegue: runtime FITQ (`vx serve ./model.fitq`, `vx inspect`), con soporte en CUDAXceed sobre CUDA `sm_70` a `sm_120` y Metal. No se documenta integración directa con vLLM, llama.cpp, Ollama ni TGI en la información proporcionada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-FITQ-4.5bpw | 35B totales / 3B activos | no disponible | FITQ 1.0, 4,5 bpw | Apache-2.0 | Hugging Face (`karwin7664`) |
| Qwen4-35B-A3B-Uncensored | 35B totales / 3B activos | no disponible | peso completo (presin cuantizar) | Apache-2.0 | Hugging Face (`OpenUncensored`) |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | peso completo | Apache-2.0 | Hugging Face (`Qwen`) |

Los dos primeros son la misma familia salvo por la cuantización FITQ; el tercero es el modelo base oficial sin el ajuste "uncensored". No se dispone de otros modelos comparables con datos verificados en la información proporcionada.

## Limitaciones y advertencias

- Al ser la variante "Uncensored", el modelo es menos propenso a rechazar peticiones sensibles; no debe ponerse en producción sin filtros de entrada/salida propios.
- Riesgo de alucinación propio de un MoE de 3B activos: puede confabular en tareas factuales sin contexto.
- Contexto máximo no documentado en la información proporcionada; conviene verificarlo antes de usarlo con ventanas largas.
- Soporte de idiomas limitado a inglés, coreano, chino y japonés; no se garantiza español.
- Licencia Apache-2.0 heredada, sin restricciones comerciales adicionales conocidas, pero conviene revisar el fichero `LICENSE` incluido.
- El formato `.fitq` exige el runtime FITQ/CUDAXceed; no es compatible directamente con ecosistemas estándar como safetensors, GGUF o vLLM.
- El repo tiene 0 descargas y 0 likes en el momento de la ficha; validación comunitaria limitada.
- El tamaño de 42 GB exige hardware por encima del consumo típico (no cabe en 24 GB sin offloading).

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/Qwen4-35B-A3B-Uncensored-FITQ-4.5bpw
- Modelo base Uncensored: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo oficial Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B

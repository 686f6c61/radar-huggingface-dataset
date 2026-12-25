# karwin7664/NemoChonk-Nano-95B-A7B-Uncensored-FITQ-4.0bpw

## Resumen
`NemoChonk-Nano-95B-A7B-Uncensored-FITQ-4.0bpw` es un checkpoint cuantizado en formato FITQ 1.0 (Fewest-Instruction Trellis Quantization, extensión `.fitq`) del modelo `OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored`, derivado a su vez de `mistralai/NemoChonk-Nano-95B-A7B-Preview`. Lo publica el usuario `karwin7664` y está pensado para ejecutar un modelo de tipo mixture-of-experts de 95B parámetros totales con unos 7B activos en entornos con memoria limitada gracias a una tasa de bits media de 4,0 bpw.

El modelo es multimodal (pipeline `image-text-to-text`) con encoder de visión de tipo Pixtral cuantizado a int8, y está orientado a generación de texto e imagen-texto. La conversión se realizó con `fitq v1.0.2` en modo `--quality fast`, y la model card destaca que el formato `.fitq` es neutral en hardware: el mismo archivo `model.fitq` funciona en CUDA (`sm_70` a `sm_120`) y Apple Metal mediante CUDAXceed sin reconvertir.

La relevancia actual es doble: por un lado, permite desplegar una familia MoE de ~95B con 4 bpw en GPUs de gama alta consumer y profesional; por otro, el checkpoint es una variante "uncensored" que elimina las restricciones de contenido del modelo original, lo que exige revisar el marco legal y de uso antes de llevarlo a producción. La licencia es `mistral-5-ecosystem-open-weight-license`, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) de tipo transformer, con encoder de visión Pixtral; etiquetas `moe` y `pixtral` |
| Parametros totales | 95B (según denominación del modelo) |
| Parametros activos | 7B (según denominación A7B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FITQ 1.0, trellis quantization, 4,0 bpw en el trunk y int8 en el encoder de visión |
| Idiomas soportados | inglés, coreano, chino simplificado y japonés |
| Licencia | mistral-5-ecosystem-open-weight-license (`license: other`) |
| Formato de pesos | `.fitq` (un único `model.fitq` de 50.448.747.782 bytes), más `config.json`, `params.json`, `tekken.json` y `fitq_stats.json` |

## Arquitectura y entrenamiento
El modelo sigue una arquitectura MoE: 95B parámetros totales con 7B activos por token, lo que reduce el coste de inferencia frente a un denso equivalente. Incorpora un encoder de visión de tipo Pixtral para la tarea `image-text-to-text`. El checkpoint publicado es una cuantización del base, no un entrenamiento nuevo: se generó con `fitq quantize --model OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored --bpw 4.0 --quality fast --vision int8`, con tasa objetivo media de 4,0 bpw y el encoder de visión en int8.

El formato FITQ 1.0 es determinista y neutral en hardware: el propio `.fitq` se ejecuta en CUDA `sm_70`, `sm_80`, `sm_86`, `sm_89`, `sm_90`, `sm_100` y `sm_120`, y en Metal de Apple, a través de CUDAXceed, sin reconversión por arquitectura. La verificación se documenta con `python -m fitq.verify --write-sha256`, `vx inspect` y `SHA256SUMS.txt`, con PASS en cabecera, SHA-256 del payload, códigos FITQ y escalas finitas no nulas. El `model.fitq` contiene 44.513 tensores. El tokenizador es Tekken v15 (`tekken.json`, 31,98 MiB).

No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF/DPO o ajuste de seguridad posterior. La variante base está etiquetada como `uncensored`, pero no se especifica el procedimiento.

## Capacidades
- Generación de texto en inglés, coreano, chino simplificado y japonés.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`) con encoder de visión Pixtral cuantizado a int8.
- Razonamiento y respuesta multi-turno en conversación.
- Capacidad deductiva derivada de la arquitectura MoE de 7B activos; no se detallan modos específicos como "thinking mode".
- Soporte de tool calling / function calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado).
- Capacidad "uncensored": el modelo base elimina parte de las restricciones de contenido del original, según la etiqueta del repositorio.
- No se documentan capacidades de audio, vídeo ni generación de imagen.

## Casos de uso
- Atención al cliente multimodal: el modelo puede atender conversaciones en las que el usuario adjunta una imagen (captura de pantalla, factura o producto) y pedir una respuesta textual gracias al pipeline `image-text-to-text` y al encoder Pixtral.
- Automatización de back-office con documentos escaneados: extracción y resumen de formularios, tickets o informes a partir de imágenes, usando el bloque de visión int8 y una ventana de contexto que habrá que validar en pruebas porque no está publicada.
- Despliegue en GPU consumer y estaciones de trabajo: con 4,0 bpw y 50,45 GB de peso, encaja en GPUs de 48 GB o 64 GB (por ejemplo, RTX 6000 Ada, RTX 5090 de 32 GB en configuraciones cuantizadas adicionales) y permite prototipar un MoE de 95B/A7B sin clúster.
- Portabilidad entre CUDA y Apple Silicon: el mismo `model.fitq` se ejecuta en CUDA `sm_70`/`sm_80`/`sm_86`/`sm_89`/`sm_90`/`sm_100`/`sm_120` y en Metal, lo que simplifica pipelines de desarrollo en portátiles Mac y producción en servidor.
- Investigación sobre cuantización: el checkpoint incluye `fitq_stats.json` y verificaciones reproducibles, por lo que sirve para evaluar la pérdida de calidad de FITQ a 4,0 bpw frente al base en tareas de visión y texto.
- Procesamiento multilingüe en mercados asiáticos: al cubrir inglés, coreano, chino y japonés, es aplicable a soporte y localización en esos idiomas.
- Experimentación con modelos sin filtros de contenido: en entornos de investigación controlados, permite estudiar el comportamiento de modelos "uncensored" y sus riesgos, con las advertencias legales pertinentes.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card no aporta cifras de MMLU, HumanEval, GSM8K ni de evaluación multimodal para este checkpoint cuantizado ni para el base.

## Requisitos de hardware
- VRAM estimada para inferencia: el payload `model.fitq` ocupa 50.448.747.782 bytes (46,98 GiB); a 4,0 bpw el modelo necesita al menos ~50 GB de memoria, más la sobrecarga de KV cache y activaciones, por lo que en la práctica se recomienda disponer de 64 GB o repartir en varias GPUs.
- GPUs recomendadas: A100 80 GB, H100 80 GB, H200, o configuraciones multi-GPU en GPU de 48 GB (L40S, RTX 6000 Ada). El formato soporta CUDA `sm_70`, `sm_80`, `sm_86`, `sm_89`, `sm_90`, `sm_100` y `sm_120`.
- GPU consumer: no cabe en GPUs de 24 GB ni de 32 GB en una sola tarjeta a 4,0 bpw sin cuantización adicional o técnicas de offload; sí es viable en RTX 5090 de 32 GB solo con estrategias de reparto fuera de núcleo, rendimiento no disponible.
- Opciones de despliegue: `vx serve ./model.fitq` (runtime CUDAXceed) en CUDA y Apple Metal; integración vía librería `fitq` (`vx inspect`, `python -m fitq.verify`). No se documentan recetas para vLLM, llama.cpp, Ollama ni TGI porque el formato `.fitq` no es safetensors ni GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| `karwin7664/NemoChonk-Nano-95B-A7B-Uncensored-FITQ-4.0bpw` | 95B totales / 7B activos | no disponible | mistral-5-ecosystem-open-weight-license | `.fitq` (FITQ 1.0, 4,0 bpw) | Cuantización FITQ de la variante uncensored; pipeline image-text-to-text |
| `mistralai/NemoChonk-Nano-95B-A7B-Preview` | 95B / 7B | no disponible | no disponible | no disponible | Modelo base original de Mistral |
| `OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored` | 95B / 7B | no disponible | no disponible | no disponible | Variante uncensored del base, usada como origen de la cuantización |
| `OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored-FITQ-4.0bpw` | 95B / 7B | no disponible | heredaría la misma licencia | `.fitq` | Es el propio checkpoint comparado consigo mismo; los modelos comparables adicionales no están disponibles en la información proporcionada |

No se dispone de datos públicos de rendimiento ni de otros modelos del mismo tamaño en la información proporcionada para establecer una comparativa de calidad frente a alternativas.

## Limitaciones y advertencias
- Sesgos: no documentados, pero un modelo "uncensored" puede reproducir contenido sensible o inapropiado sin filtros; es obligatorio revisar y superponer capas de moderación.
- Riesgo de alucinación: no cuantificado en la información disponible; el checkpoint está cuantizado a 4,0 bpw y no se aportan métricas de degradación respecto al base.
- Contexto e idioma: la longitud de contexto no está publicada; los idiomas soportados son inglés, coreano, chino y japonés, sin cobertura documentada de castellano.
- Licencia: `mistral-5-ecosystem-open-weight-license`, con `license: other`. Es necesario leer el texto íntegro (`LICENSE.md`) para conocer las obligaciones de atribución, restricciones de uso y términos comerciales antes de desplegar el modelo.
- Formato no estándar: `.fitq` no es safetensors, GGUF ni TensorRT, lo que limita el ecosistema de herramientas (vLLM, llama.cpp, Ollama, TGI); requiere el runtime CUDAXceed y la librería `fitq`.
- Hardware: con ~47 GiB de payload no cabe en GPUs de 24 GB; el despliegue requiere hardware profesional o multi-GPU.
- Estado del repositorio: 0 descargas y 0 likes, creado y actualizado el 2026-12-25; no hay señales de adopción ni de pruebas comunitarias independientes.
- Modo de calidad: se cuantizó con `--quality fast`, la opción más agresiva de la receta documentada; puede haber pérdida de calidad frente a modos superiores que no se han probado ni documentado.

## Enlaces
- Hugging Face: https://huggingface.co/karwin7664/NemoChonk-Nano-95B-A7B-Uncensored-FITQ-4.0bpw
- Modelo base uncensored: https://huggingface.co/OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored
- Modelo original de Mistral: `mistralai/NemoChonk-Nano-95B-A7B-Preview` (referenciado en la model card como base_model; no se incluye URL explícita en la información disponible)
- Archivo de licencia en el repositorio: `LICENSE.md` (SHA-256 `6fe2ba6703c7530629e338d7e6cbb5e31a3bce8140872798fd75f21f2f70d38b`)
- Checksums del repositorio: `SHA256SUMS.txt` y `model.fitq.sha256`
- Documentación del formato y runtime: librería `fitq` (v1.0.2) y CUDAXceed, según la model card; no se proporcionan URLs externas adicionales en la información disponible.

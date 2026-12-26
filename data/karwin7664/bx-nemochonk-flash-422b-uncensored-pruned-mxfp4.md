# karwin7664/BX-NemoChonk-Flash-422B-Uncensored-Pruned-MXFP4

## Resumen
BX-NemoChonk-Flash-422B-Uncensored-Pruned-MXFP4 es una conversión a GGUF v3 (13 archivos, 207,49 GB / 193,24 GiB) del modelo multimodal de tipo mixto (MoE) `Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored`, derivado a su vez de `mistralai/NemoChonk-Flash-422B-A24B-Preview`. La publicación la firma el usuario `karwin7664` y se distribuye dentro del ecosistema de motores de inferencia CUDAXceed / BlackwellXceed, orientados a GPUs NVIDIA Blackwell (`sm_120a` / `sm_121a`). El modelo cubre la tarea `image-text-to-text`.

La variante aplica poda exacta de neuronas muertas por experto con alineación `pad64` (`ragged-moe`) y cuantización mixta MXFP4 para los expertos y `Q8_0` para las capas densas. La licencia declarada es la Mistral 5 Ecosystem Open Weight License (`other`), y los idiomas listados son inglés, coreano, chino y japonés. El repositorio incluye además un sidecar MTP de 5,85 GiB para decodificación especulativa, lo que resulta relevante para desplegar modelos MoE de gran tamaño en hardware Blackwell con requisitos de memoria reducidos.

La ficha se basa únicamente en la información pública del repositorio y de la model card; no hay datos de benchmarks, entrenamiento ni evaluaciones publicadas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (tags: `moe`, `pixtral`, `ragged-moe`, poda `dead-neuron-pruned`), con sidecar MTP |
| Parámetros totales | 422B en el nombre del modelo; recuento sin verificar según Hugging Face |
| Parámetros activos | 24B en el nombre del modelo (A24B); no verificado |
| Longitud de contexto | No disponible |
| Tipos de cuantización | MXFP4 (expertos MoE) + Q8_0 (capas densas), GGUF v3 |
| Idiomas soportados | Inglés (`en`), coreano (`ko`), chino (`zh`), japonés (`ja`) |
| Licencia | `other` — Mistral 5 Ecosystem Open Weight License (`mistral-5-ecosystem-open-weight-license`) |
| Formato de pesos | GGUF v3 en 13 archivos (11 shards principales + 1 sidecar MTP + 1 archivo adicional listado en la model card); repo de 207,5 GB |
| Tamaño del repositorio | 207,5 GB (193,24 GiB) |
| Librería / runtime | `cudaxceed`; compatibilidad declarada con CUDAXceed, BlackwellXceed (nativo) y forks AdaXceed, AmpereXceed, TuringXceed, VoltaXceed (portátil) |
| Pipeline | `image-text-to-text` |
| Modelo base | `Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored`, `mistralai/NemoChonk-Flash-422B-A24B-Preview` |
| Fecha de creación | 2026-12-26 |

## Arquitectura y entrenamiento
El modelo base es un transformer MoE multimodal de la familia NemoChonk / Mistral 5 con torre de visión de tipo Pixtral (según los tags `pixtral` y `moe`). Esta variante aplica una poda exacta de neuronas muertas por experto con alineación `pad64` para conformar un MoE "ragged", lo que reduce la huella de memoria y permite empaquetar los expertos en bloques alineados. Los tensores de los expertos se cuantizan en MXFP4 y las capas densas en Q8_0, generando 11 shards GGUF v3 de entre 16 y 18 GiB cada uno, más un sidecar MTP de 5,85 GiB destinado a decodificación especulativa.

La receta de conversión citada es `convert_mistral5_flash_blackwell.py --uncensored --ragged-align 64`, ejecutada sobre el checkpoint "uncensored" de Xylolabs. La model card menciona controles independientes de cabecera GGUF v3, alineación y escalas de bloque finitas no nulas, además de un `SHA256SUMS.txt`. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO; la variante "uncensored" sugiere un ajuste que elimina o relaja filtros de rechazo, pero no se detalla el procedimiento.

## Capacidades
- Generación de texto y razonamiento en inglés, coreano, chino y japonés.
- Comprensión de imágenes y texto (pipeline `image-text-to-text`), coherente con la torre de visión Pixtral declarada en los tags.
- Ejecución de MoE con 24B parámetros activos sobre 422B totales, lo que reduce el coste de inferencia por token respecto a un modelo denso del mismo tamaño.
- Decodificación especulativa mediante el sidecar MTP incluido en el repositorio.
- Compatibilidad con el ecosistema CUDAXceed / BlackwellXceed y con los forks para Ada, Ampere, Turing y Volta.
- Modo "uncensored": presumiblemente menos rechazos ante solicitudes sensibles, sin documentación adicional.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente o razonamiento multi-paso: no disponible.
- Soporte de audio: no disponible.

## Casos de uso
- Atención al cliente multimodal: un asistente que recibe capturas de pantalla, fotos de productos o documentos escaneados junto con texto y responde en inglés, coreano, chino o japonés. La ventana de contexto no está documentada, pero el tamaño del modelo y la arquitectura MoE permiten conversaciones multi-turno ricas.
- Procesamiento de documentos con imágenes: extracción de información de facturas, formularios o tickets en cualquiera de los cuatro idiomas soportados, usando el pipeline `image-text-to-text` sobre el GGUF MXFP4.
- Asistentes de código y razonamiento técnico: con 24B parámetros activos se obtiene un coste por token acotado, adecuado para generar explicaciones técnicas, revisar fragmentos de código o analizar imágenes de errores en IDE.
- Despliegue en clústeres Blackwell: al estar empaquetado para `sm_120a` / `sm_121a` con CUDAXceed / BlackwellXceed, encaja en infraestructuras con B200, RTX PRO 6000 o RTX 50 Series donde se busque aprovechar Tensor Cores nativos con MXFP4.
- Investigación sobre decodificación especulativa: el sidecar MTP incluido permite estudiar y medir la aceleración de generación en modelos MoE grandes frente a generación autorregresiva clásica.
- Evaluación de modelos "uncensored" en entornos de investigación: útil para estudiar sesgos, robustez o comportamiento sin filtros, siempre bajo revisión ética y con las precauciones descritas más abajo.
- Prototipado de asistentes visuales en idiomas asiáticos: al cubrir coreano, chino y japonés, es adecuado para demos de OCR, descripción de imágenes o asistentes de accesibilidad en esos mercados.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- El repositorio completo ocupa 207,5 GB (193,24 GiB) en disco; para cargarlo en memoria se necesita una huella similar, dado que no se dispone de la activación de parámetros exacta por token.
- Con 422B totales en MXFP4 (~4 bits por peso en los expertos) y Q8_0 en capas densas, la VRAM mínima estimada para cargar todos los tensores ronda los 200 GB; el sidecar MTP añade unos 6 GB.
- GPU recomendadas: NVIDIA Blackwell B200 / GB200, RTX PRO 6000 Blackwell, RTX 50 Series y DGX Spark (build nativo `sm_100a/120a/121a`). En GPUs Ada (RTX 40, L40S, RTX 6000 Ada), Ampere (A100, RTX 30), Turing y Volta, el modelo puede ejecutarse mediante los forks correspondientes en modo "portable CUDA" (Q8-act), pero el rendimiento será inferior.
- En consumer GPU individual (RTX 4090 con 24 GB): no cabe en memoria completa; sería imprescindible descarga parcial (`mmap`/offloading) y pérdida severa de rendimiento. No se recomienda para uso interactivo.
- Opciones de despliegue: principalmente CUDAXceed y BlackwellXceed; los forks AdaXceed, AmpereXceed, TuringXceed y VoltaXceed cubren otras arquitecturas. La model card no menciona vLLM, llama.cpp, Ollama ni TGI como runtimes soportados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Formato | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| BX-NemoChonk-Flash-422B-Uncensored-Pruned-MXFP4 (este) | 422B / 24B (según nombre, sin verificar) | No disponible | GGUF v3, MXFP4 + Q8_0 | Mistral 5 Ecosystem Open Weight License (`other`) | Hugging Face (0 descargas, 0 likes en la fecha) | Poda de neuronas muertas + sidecar MTP, orientado a Blackwell |
| `Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored` | 422B / 24B (nombre) | No disponible | No disponible | No disponible | Hugging Face | Versión sin poda ni cuantización de este modelo |
| `mistralai/NemoChonk-Flash-422B-A24B-Preview` | 422B / 24B (nombre) | No disponible | No disponible | Mistral 5 Ecosystem Open Weight License | Hugging Face | Modelo base original de Mistral |

## Limitaciones y advertencias
- No hay benchmarks publicados que permitan estimar la calidad tras la poda de neuronas muertas: es plausible una degradación de capacidades respecto al modelo original, pero no está cuantificada.
- El "recuento de parámetros sin verificar" que indica Hugging Face implica que los 422B totales / 24B activos provienen únicamente del nombre del checkpoint.
- La variante "uncensored" relaja los mecanismos de rechazo; en producción implica riesgos legales y reputacionales y debe acompañarse de filtros propios.
- Licencia `other` (Mistral 5 Ecosystem Open Weight License): es imprescindible revisar `LICENSE.md` para confirmar términos de uso comercial, atribución y redistribución.
- La cuantización MXFP4 requiere hardware que soporte FP4 (Blackwell) para un rendimiento realista; en arquitecturas anteriores, los forks portátiles pueden degradar la precisión o la velocidad.
- El tamaño (200+ GB) excluye su despliegue en GPUs consumer individuales; requiere infraestructura de clúster o GPUs de servidor.
- La ausencia de documentación sobre tool calling, agentes y contexto máximo limita la planificación de despliegues que dependan de esas funciones.
- El autor tiene 0 descargas y 0 likes en la fecha de publicación; conviene auditar la integridad con `SHA256SUMS.txt` antes de usarlo en entornos productivos.
- Idiomas distintos del inglés, coreano, chino y japonés no están declarados; no se garantiza un rendimiento razonable en otros idiomas, incluido el castellano.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/karwin7664/BX-NemoChonk-Flash-422B-Uncensored-Pruned-MXFP4
- Modelo base (Xylolabs): https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored
- Modelo base (Mistral): https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Licencia: LICENSE.md en el repositorio de Hugging Face
- Hub CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Fork BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- Fork AdaXceed: https://github.com/wjsghk7664/AdaXceed
- Fork AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- Fork TuringXceed: https://github.com/wjsghk7664/TuringXceed
- Fork VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- Simulador y guía de configuración GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- X (Twitter) del autor del runtime: https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664

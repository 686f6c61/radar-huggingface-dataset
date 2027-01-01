# karwin7664/G4-MeroMero-v2-31B-FITQ-3.25bpw

## Resumen
G4-MeroMero-v2-31B-FITQ-3.25bpw es un checkpoint cuantizado del modelo base zerofata/G4-MeroMero-v2-31B, publicado en Hugging Face por el usuario karwin7664 y generado con el formato propietario FITQ 1.0 (Fewest-Instruction Trellis Quantization) mediante la cadena de herramientas EPYC2 / fitq-Volta. El modelo resuelve un problema de despliegue: reducir un transformer de 31B parámetros a un fichero de 15,36 GB a 3,25 bits por peso, de modo que pueda ejecutarse en GPUs de consumo con 18 GiB de VRAM y una cuantización de caché KV q8, manteniendo una ventana de contexto objetivo de 128k. Es relevante ahora porque combina una tasa de compresión agresiva (3,25 bpw) con portabilidad entre arquitecturas CUDA (sm_70, sm_80 y superiores) y Metal, algo poco habitual frente a GGUF/llama.cpp o bitsandbytes. El contexto de desarrollo apunta al ecosistema CUDAXceed, que proporciona los motores de inferencia compatibles para el formato FITQ. La información disponible no detalla la arquitectura interna del modelo base ni los idiomas soportados.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base zerofata/G4-MeroMero-v2-31B; tipo exacto no disponible) |
| Parametros totales | 31B (según nombre del modelo base) |
| Parametros activos | No disponible |
| Longitud de contexto | 128k (objetivo de calidad 'fast' declarado en FITQ) |
| Tipos de cuantizacion | FITQ 1.0 trellis quantization a 3,25 bpw; caché KV q8 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | .fitq (formato propio FITQ 1.0); sin safetensors ni GGUF publicados |

## Arquitectura y entrenamiento
El modelo es una cuantización del checkpoint base zerofata/G4-MeroMero-v2-31B, realizada con FITQ 1.0, un esquema de cuantización trellis a 3,25 bits por peso que reduce el tamaño a 15,36 GB y declara portabilidad entre GPUs CUDA sm_70+, sm_80+ y Apple Metal. La verificación de integridad se realiza con `fitq verify` (SHA-256 reflejado en SHA256SUMS.txt). No se dispone de detalles sobre el proceso de entrenamiento del modelo base: no se indican tokens de entrenamiento, composición del dataset ni uso de RLHF/DPO.

El autor proporciona motores de inferencia especializados en el ecosistema CUDAXceed (hub unificado, forks por arquitectura —Volta, Turing, Ampere, Ada, Hopper, Blackwell— y el cuantizador fitq-Volta). No se mencionan innovaciones como decodificación especulativa, atención lineal ni técnicas de atención distintas a la estándar.

## Capacidades
- Generación de texto con pipeline `text-generation` y etiqueta `conversational`.
- Ejecución sobre múltiples arquitecturas CUDA (sm_70 a sm_121a) y Metal según CUDAXceed.
- Ventana de contexto objetivo de 128k tokens (modo `--quality fast`).
- Soporte de cuantización de caché KV a q8 para reducir huella de memoria.
- No hay información disponible sobre razonamiento matemático, generación de código, visión, tool calling, agentes o modo de pensamiento explícito.

## Casos de uso
- Despliegue en estaciones de trabajo con GPUs de 24 GB (RTX 3090/4090): el modelo cabe en 18 GiB de VRAM a 3,25 bpw y permite servir un 31B en local sin depender de la nube.
- Evaluación rápida de un modelo conversacional de gran tamaño con contexto de hasta 128k sin necesidad de clúster multi-GPU.
- Prototipado de asistentes conversacionales en entornos de investigación donde se requiere reproducibilidad (verificación SHA-256 incluida).
- Ejecución portátil en GPU de generación anterior (Volta V100, Turing T4) mediante los forks de CUDAXceed correspondientes.
- Integración en pipelines de generación de texto por lotes en infraestructura propia, usando el motor CUDAXceed como runtime.
- Pruebas comparativas de cuantización (3,25 bpw trellis frente a alternativas GGUF Q4/Q5) en escenarios reales de despliegue.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada: 18 GiB para inferencia con caché KV q8 según la model card; el tamaño del repositorio es 15,4 GB.
- GPUs recomendadas: cualquier GPU NVIDIA con arquitectura entre Volta (sm_70) y Blackwell (sm_121a), incluyendo V100, T4, A100, L40S, H100, H200, B200 y RTX 30/40/50; Apple Silicon vía Metal.
- Cabe en GPUs de consumo: sí, en tarjetas con 24 GB o más (RTX 3090, RTX 4090, RTX PRO 6000) dado el presupuesto de 18 GiB.
- Opciones de despliegue: motores CUDAXceed (hub unificado y forks por arquitectura); no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor menciona ejecución a "velocidad nativa de Tensor-Core" con CUDAXceed v1.1.0 sin cifras concretas.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Formato | Licencia | Comentarios |
|---|---|---|---|---|---|
| G4-MeroMero-v2-31B-FITQ-3.25bpw | 31B | 128k (objetivo) | .fitq | Apache 2.0 | Cuantización trellis 3,25 bpw, 15,36 GB, runtime CUDAXceed |
| zerofata/G4-MeroMero-v2-31B | 31B | No disponible | No disponible | Apache 2.0 | Modelo base sin cuantizar |
| Modelos 30B cuantizados a ~4 bpw GGUF | ~30B | No disponible | GGUF | Variable | Compatibles con llama.cpp; no son comparables directamente por formato y runtime |

No se identifican otros modelos en la misma familia FITQ ni comparables con datos de rendimiento publicados; la comparación se limita a disponibilidad, formato y licencia.

## Limitaciones y advertencias
- No se dispone de evaluación de calidad tras la cuantización a 3,25 bpw; la degradación frente al modelo base es desconocida.
- Ausencia de datos sobre sesgos, idiomas o dominio de entrenamiento del modelo base.
- Riesgo de alucinación no evaluado; sin benchmarks no se recomienda su uso en producción sin validación previa.
- Licencia Apache 2.0 heredada del modelo base: uso comercial permitido en principio, pero conviene revisar los términos completos del modelo base (enlace en la model card).
- Dependencia de un ecosistema de runtime propietario (CUDAXceed) y de un formato propio (.fitq); no hay soporte documentado en vLLM, llama.cpp, Ollama ni TGI.
- La model card incluye enlaces con referidos de Vast.ai y RunPod, y enlaces a repositorios del autor; no constituyen avales técnicos independientes.
- Idiomas soportados: no disponibles; no es recomendable asumir cobertura multilingüe sin verificación empírica.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/karwin7664/G4-MeroMero-v2-31B-FITQ-3.25bpw
- Modelo base: https://huggingface.co/zerofata/G4-MeroMero-v2-31B
- Hub CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Simulador y setup GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Cuantizador fitq-Volta: https://github.com/wjsghk7664/fitq-Volta
- Forks por arquitectura: https://github.com/wjsghk7664/AmpereXceed-Dense · https://github.com/wjsghk7664/VoltaXceed-Dense · https://github.com/wjsghk7664/HopperXceed-Dense · https://github.com/wjsghk7664/BlackwellXceed-Dense
- Plantilla cloud: https://github.com/wjsghk7664/cudaxceed-cloud
- X: https://x.com/CudaXceed

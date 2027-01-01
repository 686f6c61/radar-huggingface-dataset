# karwin7664/NemoChonk-Nano-95B-A7B-Preview-FITQ-3.5bpw

## Resumen
NemoChonk-Nano-95B-A7B-Preview-FITQ-3.5bpw es una versión cuantizada en formato FITQ 1.0 (Fewest-Instruction Trellis Quantization) del modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview`, desarrollado originalmente por Mistral AI y convertido por el usuario `karwin7664` mediante el flujo "EPYC2 FITQ Model Factory". Se trata de una variante Mixture-of-Experts (MoE) con 95.000 millones de parámetros totales y 7.000 millones activos por token (según se desprende del sufijo A7B del nombre), cuantizada a 3,50 bits por peso para comprimir el checkpoint original hasta unos 44,5 GB.

El propósito de esta cuantización es reducir el coste de memoria para que un modelo de 95B MoE pueda ejecutarse en una GPU con aproximadamente 48 GiB de VRAM, manteniendo una ventana de contexto de 128.000 tokens. La cuantización trellis de FITQ y su formato de pesos portátil (compatible declaradamente con arquitecturas CUDA sm_70, sm_80 y Metal) buscan desplegar el modelo en A100, RTX 30/40/50, H100, V100 o Apple Silicon sin reconversión específica por arquitectura.

Es relevante ahora porque permite llevar un modelo MoE de gran tamaño pero activación relativamente baja a hardware de una sola GPU de 48 GB, un segmento muy accesible (A6000, L40S, A100 40 GB no cabe, sí RTX 6000 Ada o H100 80 GB con holgura). El repositorio registra 508 descargas y una actualización reciente (diciembre de 2026).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), según nomenclatura A7B del modelo base; detalles internos no disponibles |
| Parametros totales | 95B (implícito en el nombre del modelo base) |
| Parametros activos | 7B (implícito en el sufijo A7B) |
| Longitud de contexto | 128.000 tokens (según la model card del checkpoint cuantizado) |
| Tipos de cuantizacion | FITQ 1.0 (trellis quantization, 3,50 bits por peso) |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | FITQ (`.fitq`), portátil sobre CUDA sm_70+/sm_80+ y Metal; no safetensors ni GGUF |

## Arquitectura y entrenamiento
El modelo base sigue una arquitectura MoE con 95B parámetros totales y 7B activos por token, lo que sitúa el coste de cómputo por inferencia cerca de un modelo denso de 7B, mientras que el almacenamiento corresponde a un 95B. La model card del checkpoint cuantizado no proporciona detalles sobre número de capas, número de expertos, dimensión oculta, función de enrutamiento ni de la composición del dataset de entrenamiento.

El proceso de cuantización aplicado por el autor del repo es FITQ 1.0 (Fewest-Instruction Trellis Quantization), una técnica de cuantización trellis que codifica los pesos en cadenas con dependencia entre valores adyacentes, logrando una tasa efectiva de 3,50 bits por peso. El checkpoint se verificó con `fitq verify PASS` (SHA-256 registrado) y se convirtió con el objetivo declarado de "quality fast" para 128k de contexto y 48 GiB de VRAM con KV en bf16. No se han detallado en la información disponible si el modelo base usó RLHF, DPO u otros métodos de alineación.

## Capacidades
- Generación de texto autorregresiva, con pipeline `text-generation`.
- Razonamiento y comprensión de contexto largo gracias a la ventana declarada de 128.000 tokens.
- Capacidad multilingüe: no documentada en la model card del checkpoint; heredada del modelo base, sin detalle.
- Soporte de tool calling / function calling: no disponible en la información del checkpoint.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente; el modelo base podría disponer de ello pero no se confirma en la ficha.
- Capacidades multimodales (visión, audio): no disponibles.
- Ejecución en GPU con aceleración por Tensor Cores mediante el ecosistema CUDAXceed y sus forks (AmpereXceed, VoltaXceed, TuringXceed, HopperXceed, AdaXceed, BlackwellXceed).

## Casos de uso
- Asistente conversacional con contexto largo en una sola GPU de 48 GB: la ventana de 128k permite cargar documentación extensa, contratos o repositorios completos sin troceado agresivo, manteniendo la latencia de un modelo con 7B parámetros activos.
- Procesamiento de contratos y documentos legales: el modelo puede analizar expedientes multi-documento y mantener coherencia entre cláusulas gracias a su contexto de 128k, con coste de memoria contenido en hardware como RTX 6000 Ada o L40S.
- Resumen de repositorios y generación de documentación técnica: al disponer de contexto de 128k, caben ficheros fuente extensos y READMEs completos en una única pasada, con throughput alto gracias a los 7B activos.
- Despliegue en estaciones de trabajo con RTX 40/50 o Apple Silicon: el formato `.fitq` está declarado como portable sobre Metal y CUDA sm_70+/sm_80+, permitiendo llevar el mismo checkpoint a portátiles o equipos de desarrollo con GPU consumer de gran VRAM (RTX 4090 24 GB no es suficiente; sí RTX PRO 6000 o DGX Spark según la tabla del autor).
- Servicio de inferencia autogestionado en proveedores cloud con GPUs de 48 GB (Vast.ai, RunPod): la model card incluye despliegue en un clic en esas plataformas a través de plantillas del ecosistema Xceed.
- Filtrado, clasificación y extracción de entidades sobre lotes masivos: el bajo coste por token de un MoE con 7B activos hace adecuado el procesamiento en streaming de alta concurrencia para tareas de clasificación y extracción.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada: 48 GiB según la ficha del autor (KV en bf16, contexto objetivo 128k). El repo pesa 44,5 GB, por lo que el tamaño de pesos en GPU ronda esa cifra más KV y overhead de runtime.
- GPUs recomendadas: RTX 6000 Ada, L40S, A100 80 GB, H100 PCIe/SXM/NVL, H200, B200, B300, RTX PRO 6000 y equipos DGX Spark según la tabla de forks CUDAXceed. Volta (V100), Turing (T4, 2080 Ti), Ampere (RTX 30, A100) y Ada (RTX 40, L40S) están declaradas compatibles con sus respectivos forks.
- GPUs consumer: no cabe en RTX 4090 (24 GB), 4080 ni similares; en el segmento consumer/estación solo sería viable con GPUs de 48 GB o superior (RTX PRO 6000 Blackwell con 96 GB).
- Opciones de despliegue: motores CUDAXceed y sus forks por arquitectura (AmpereXceed, AdaXceed, HopperXceed, TuringXceed, VoltaXceed, BlackwellXceed); cuantizador/verificador fitq-Volta. No se mencionan soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; sin embargo, el coste por token es el de un MoE con 7B activos, por lo que se espera throughput sensiblemente superior al de un modelo denso de 95B en el mismo hardware.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| karwin7664/NemoChonk-Nano-95B-A7B-Preview-FITQ-3.5bpw (este) | 95B totales / 7B activos | 128k | mistral-5-ecosystem-open-weight-license | FITQ (.fitq) ~3,5 bpw, 44,5 GB | Portable CUDA/Metal, motor CUDAXceed |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B / 7B activos | 128k (heredado) | mistral-5-ecosystem-open-weight-license | Formato original (bfloat16 u otro), mayor tamaño | Modelo base; benchmarks no disponibles |
| Otras variantes FITQ del mismo modelo (por ejemplo, otros bpw) | 95B / 7B activos | hasta 128k | misma licencia | FITQ | No disponibles en la información |
| Alternativas de otros autores (por ejemplo, cuantizaciones GGUF o EXL2 de modelos MoE de tamaños similares) | variable | variable | variable | GGUF / EXL2 / etc. | No disponibles en la información; no se listan números |

## Limitaciones y advertencias
- Licencia `mistral-5-ecosystem-open-weight-license`: es una licencia de pesos abiertos con cláusulas específicas del ecosistema Mistral 5; cualquier uso comercial debe revisarse contra los términos de `LICENSE.md` del repo, pues no es una licencia permisiva tipo Apache 2.0.
- Al ser una cuantización 3,5 bits por peso, es esperable cierta degradación de calidad frente al checkpoint original en tareas sensibles (razonamiento largo, matemáticas competitivas, código con sintaxis compleja); no se han publicado evaluaciones comparativas en la información disponible.
- Riesgo de alucinación: no se han documentado mitigaciones específicas ni el grado de alineación del modelo base (RLHF/DPO no confirmados).
- Idiomas: no se detalla la cobertura lingüística de este checkpoint; la model card no lista idiomas soportados.
- Requiere motores específicos (CUDAXceed y forks): el formato `.fitq` no es compatible por defecto con los pipelines estándar de Hugging Face (vLLM, TGI, llama.cpp), lo que limita su portabilidad real fuera del ecosistema del autor.
- Hardware mínimo: la ventana de 128k con KV en bf16 exige alrededor de 48 GiB de VRAM, lo que excluye GPUs consumer de 24 GB.
- Modelo en estado "Preview" según el nombre: puede tratarse de una revisión preliminar del modelo base con cambios posteriores previstos.
- Repositorio con 0 likes y 508 descargas: comunidad pequeña, poca validación social y soporte comunitario limitado.
- El repositorio incluye enlaces de afiliado a proveedores cloud y promocionales del ecosistema Xceed; revisar con cautela antes de tomar decisiones de despliegue en producción.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/karwin7664/NemoChonk-Nano-95B-A7B-Preview-FITQ-3.5bpw
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Hub CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Simulador y setup GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Repositorio de plantillas cloud: https://github.com/wjsghk7664/cudaxceed-cloud
- Cuantizador fitq-Volta: https://github.com/wjsghk7664/fitq-Volta
- Fork Ampere: https://github.com/wjsghk7664/AmpereXceed
- Fork Volta: https://github.com/wjsghk7664/VoltaXceed
- Fork Turing: https://github.com/wjsghk7664/TuringXceed
- Fork Hopper: https://github.com/wjsghk7664/HopperXceed
- Fork Ada: https://github.com/wjsghk7664/AdaXceed
- Fork Blackwell: https://github.com/wjsghk7664/BlackwellXceed
- Cuenta en X: https://x.com/CudaXceed
- Patrocinio del autor: https://github.com/sponsors/wjsghk7664
- Integridad (SHA-256): https://huggingface.co/karwin7664/NemoChonk-Nano-95B-A7B-Preview-FITQ-3.5bpw/blob/main/SHA256SUMS.txt
- Licencia: https://huggingface.co/karwin7664/NemoChonk-Nano-95B-A7B-Preview-FITQ-3.5bpw/blob/main/LICENSE.md

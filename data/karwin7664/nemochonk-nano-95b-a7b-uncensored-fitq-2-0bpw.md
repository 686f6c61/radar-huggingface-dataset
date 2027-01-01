# karwin7664/NemoChonk-Nano-95B-A7B-Uncensored-FITQ-2.0bpw

## Resumen

NemoChonk-Nano-95B-A7B-Uncensored-FITQ-2.0bpw es un checkpoint cuantizado en formato FITQ 1.0 (Fewest-Instruction Trellis Quantization, extensión `.fitq`) del modelo OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored, a su vez derivado del modelo de referencia mistralai/NemoChonk-Nano-95B-A7B-Preview. Lo publica el usuario karwin7664 en Hugging Face y corresponde a una variante "uncensored" con capacidad de visión (pipeline image-text-to-text), derivada de la familia Pixtral/Mistral 5.

El modelo conserva la arquitectura MoE del original (95B de parámetros totales con A7B activos según la nomenclatura del identificador) y reduce el tamaño de los pesos a 2,0 bits por peso mediante cuantización trellis determinista y portable entre arquitecturas CUDA (sm_70, sm_80, sm_86, sm_89, sm_90, sm_100, sm_120) y Apple Metal. El payload `model.fitq` ocupa 27.089.029.126 bytes (27,09 GB / 25,23 GiB).

Es relevante como ejemplo de cuantización extrema (2 bpw) sobre un modelo MoE multimodal de gran tamaño, con intención de ejecutarlo en una única GPU consumer o de gama media mediante el motor CUDAXceed y sus forks por arquitectura. No obstante, se trata de un checkpoint minoritario (109 descargas, sin likes) y la información técnica publicada es limitada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE transformer multimodal (familia Pixtral/Mistral 5), cuantización trellis FITQ 1.0; arquitectura interna detallada no disponible |
| Parámetros totales | 95B (según identificador; no verificado en la model card) |
| Parámetros activos | 7B efectivos (A7B, según identificador; no verificado) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Trunk a 2,0 bpw (FITQ 1.0, trellis); encoder de visión en int8 |
| Idiomas soportados | en, ko, zh, ja |
| Licencia | Otra: mistral-5-ecosystem-open-weight-license |
| Formato de pesos | `.fitq` (FITQ 1.0); `model.fitq` de 27.089.029.126 bytes |

## Arquitectura y entrenamiento

El modelo base es un MoE de 95B totales con 7B activos que incorpora un encoder de visión (etiquetas `pixtral`, `vision`, `image-text-to-text`). La model card no detalla número de capas, dimensión del modelo, número de expertos, configuración de atención ni el protocolo de entrenamiento (tokens vistos, composición del dataset, fases de RLHF/DPO). Tampoco se describe el proceso de "uncensoring" aplicado en el checkpoint original.

La contribución específica de este repositorio es la cuantización. Se aplicó `fitq v1.0.2` con el comando `fitq quantize --model OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored --bpw 2.0 --quality fast --effort keep256 --vision int8 --allow-lowbit`, logrando una tasa media de 2,0 bpw en el trunk y manteniendo el encoder de visión en int8. El formato FITQ 1.0 se define como determinista y agnóstico al hardware: el mismo fichero ejecuta en distintas arquitecturas CUDA y en Apple Metal a través de CUDAXceed sin reconversión específica. El autor indica verificación de integridad mediante `python -m fitq.verify --write-sha256`, `vx inspect` y `SHA256SUMS.txt`. No hay datos sobre calibración, ajuste de parámetros tras la cuantización ni evaluación de degradación de calidad.

## Capacidades

- Generación de texto multimodal y razonamiento imagen-texto (pipeline `image-text-to-text`).
- Comprensión de imágenes mediante encoder de visión en int8, presumiblemente de tipo Pixtral (procesado de imágenes nativo de Mistral).
- Razonamiento y generación de texto multilingüe limitado a inglés, coreano, chino y japonés.
- El modelo base "uncensored" sugiere ausencia o reducción de filtros de rechazo de contenidos, si bien no hay documentación de su comportamiento real.
- Soporte de tool calling, function calling y uso agéntico: no disponible en la información proporcionada.
- Modo de razonamiento explícito (etiquetas think): no disponible.
- Capacidades de audio: no disponibles.

## Casos de uso

- Procesamiento de documentos escaneados con OCR multimodal: el encoder de visión en int8 permite extraer texto y estructura de imágenes en entornos con memoria gráfica limitada gracias al formato FITQ de 27 GB.
- Atención al cliente con imágenes adjuntas en los idiomas soportados (inglés, coreano, chino y japonés): el modelo puede atender consultas que incluyan capturas o fotos, siempre que se verifique la degradación introducida por los 2,0 bpw.
- Investigación sobre cuantización extrema: análisis de la degradación de calidad entre este checkpoint FITQ 2,0 bpw y el original de 95B, útil para estudiar el límite práctico de la cuantización trellis en modelos MoE.
- Experimentación con contenido no filtrado: escenarios de investigación lingüística o de seguridad (red teaming) donde interese un modelo sin rechazos de contenido, con la cautela de revisar la licencia antes de cualquier despliegue.
- Inferencia en GPU consumer: el formato portable FITQ y el tamaño de 27 GB permiten probar un MoE multimodal de 95B en tarjetas de gama alta de consumo (p. ej. RTX 4090 de 24 GB no lo aloja completo; se requeriría descarga de offload o tarjetas con >=32 GB), orientado a prototipado local más que a producción.
- Validación de la portabilidad CUDAXceed: el checkpoint sirve como caso de prueba de ejecución determinista en distintas arquitecturas (Turing, Ampere, Ada, Hopper, Blackwell) sin reconversión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente documenta la integridad criptográfica del fichero (SHA-256 `1304abdf50a8ff00adb0b84328865cc0e7e4a8740dd558c89e2a8962008fb8d8`) y el tamaño del payload; no hay métricas de MMLU, HumanEval, GSM8K ni evaluaciones multimodales, ni comparación con el modelo original de 95B sin cuantizar.

## Requisitos de hardware

- VRAM estimada de inferencia: el fichero `model.fitq` ocupa 25,23 GiB; como mínimo se necesitan ~26-27 GB de VRAM para cargarlo completo, más overhead de KV cache y activaciones. No cabría en una RTX 4090 de 24 GB sin offload a memoria del sistema.
- GPU recomendadas: según el ecosistema CUDAXceed declarado, el modelo es ejecutable en sm_70 (V100/Titan V), sm_80/86 (A100, RTX 30), sm_89 (RTX 40, L40S), sm_90 (H100/H200), sm_100/120 (B200, RTX 50) y Apple Metal. Con 27 GB de payload, encajan tarjetas de 32 GB o más (RTX 5090 si dispone de esa VRAM, RTX PRO 6000, A100 40/80 GB, H100).
- Cabe en GPU consumer: solo en modelos con >=32 GB de VRAM o mediante offload; no en RTX 4090/3090 de 24 GB cargando el trunk completo.
- Opciones de despliegue: el formato `.fitq` no es GGUF ni safetensors; requiere el librería `fitq` y los motores de la familia CUDAXceed (CUDAXceed, AmpereXceed, VoltaXceed, TuringXceed, HopperXceed, AdaXceed, BlackwellXceed). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; el autor enlaza a discusiones de benchmarks en GitHub sin datos concretos en la model card.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización / formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Uncensored-FITQ-2.0bpw (este) | 95B totales / 7B activos (según identificador) | No disponible | 2,0 bpw FITQ, vision int8 (`.fitq`, 27,09 GB) | mistral-5-ecosystem-open-weight-license | Hugging Face (109 descargas) |
| OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored (base directo) | 95B / 7B activos | No disponible | Pesos completos sin cuantizar (formato no detallado), presumiblemente ~190 GB en bf16 | No disponible en la información | Hugging Face |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (modelo de referencia) | 95B / 7B activos | No disponible | Pesos completos | No disponible en la información | Hugging Face |

No se dispone de otros modelos comparables con datos verificables (contexto, benchmarks o licencia) en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 2,0 bpw con `--quality fast` y `--allow-lowbit` implica una degradación de calidad no medida; no hay evaluación publicada que cuantifique la pérdida frente al modelo original.
- El checkpoint está etiquetado como "uncensored": puede generar contenido inapropiado o sensible; debería aplicarse filtrado externo en cualquier despliegue orientado al público.
- Licencia `mistral-5-ecosystem-open-weight-license` (con fichero LICENSE.md): no es una licencia open source estándar; es necesario revisar sus condiciones antes de cualquier uso comercial o redistribución.
- Idiomas limitados a inglés, coreano, chino y japonés; el español no está declarado como idioma soportado.
- El repositorio es de 2026-12-25 y tiene 0 likes y 109 descargas; no hay señales de mantenimiento, más allá de la actualización del 2026-12-30.
- La incompatibilidad con herramientas estándar (vLLM, llama.cpp, Ollama, TGI) y la dependencia de CUDAXceed y sus forks limitan su integración en stacks de producción habituales.
- Riesgo de alucinación no evaluado; sin benchmarks no se puede valorar el efecto de la cuantización sobre fidelidad factual.
- El "uncensoring" aplicado por el autor del modelo base no está documentado; su efecto sobre sesgos y comportamiento no es verificable.
- El README incluye enlaces de referencia y plantillas de alquiler de GPU en la nube (Vast.ai, RunPod); conviene tratarlos como material promocional del autor.
- No hay datos de longitud de contexto, así que no es posible verificar si conserva la ventana original del modelo de referencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/karwin7664/NemoChonk-Nano-95B-A7B-Uncensored-FITQ-2.0bpw
- Modelo base directo: https://huggingface.co/OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored
- Modelo de referencia: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Repositorio principal CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Simulador y guía de configuración de GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Perfil en X: https://x.com/CudaXceed
- Patrocinio del autor del ecosistema: https://github.com/sponsors/wjsghk7664
- Fork AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- Fork VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- Fork TuringXceed: https://github.com/wjsghk7664/TuringXceed
- Fork HopperXceed: https://github.com/wjsghk7664/HopperXceed
- Fork AdaXceed: https://github.com/wjsghk7664/AdaXceed
- Fork BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- Herramienta de cuantización fitq-Volta: https://github.com/wjsghk7664/fitq-Volta
- Plantillas de despliegue en la nube: https://github.com/wjsghk7664/cudaxceed-cloud
- Licencia del modelo (referenciada en la model card): LICENSE.md, no disponible como enlace externo

# karwin7664/XQ-Muse-Glimmer-1.5-30B-Uncensored-BXQ-NVFP4

## Resumen

XQ-Muse-Glimmer-1.5-30B-Uncensored-BXQ-NVFP4 es un checkpoint cuantizado en formato GGUF v3 del modelo OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored, publicado por el usuario karwin7664. La cuantización se ha realizado con la herramienta XQ v4.0 y está especializada para la arquitectura NVFP4 (bloques de 16 elementos con escala UE4M3 y valores E2M1, identificador GGUF 40), pensada para ejecutarse en Tensor Cores FP4 de Blackwell y en WGMMA W4A8-FP8 de Hopper.

El modelo subyacente es denso, con 27.854.794.658 parámetros según los metadatos del Hub, y está orientado a generación de texto conversacional sin filtros de contenido ("uncensored"). El repositorio ocupa 15,7 GB y se distribuye bajo licencia Apache-2.0, con soporte declarado para inglés, coreano, chino y japonés.

Su relevancia radica en que permite desplegar un modelo de ~28.000 millones de parámetros en GPUs Blackwell con precisión FP4 nativa, reduciendo el peso del checkpoint a 14,609 GiB, con un runtime específico (CUDAXceed y sus forks por arquitectura) en lugar de los motores de inferencia habituales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (según tag "dense") |
| Parametros totales | 27.854.794.658 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (blk16 UE4M3 + E2M1, GGUF id=40); token_embd.weight en Q8_0 (~1,33 GiB) |
| Idiomas soportados | Inglés (en), coreano (ko), chino (zh), japonés (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF v3 (checkpoint cuantizado; librería cudaxceed) |

## Arquitectura y entrenamiento

La model card identifica el modelo base como un transformer denso (tag "dense") de aproximadamente 27,85 mil millones de parámetros. El checkpoint aquí publicado no es un entrenamiento nuevo, sino una cuantización del modelo OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored realizada con la herramienta XQ v4.0, que aplica un esquema NVFP4 con bloques de 16 elementos (escala UE4M3 + valores E2M1, identificador 40 en el formato GGUF).

El detalle técnico destacable es el diseño del checkpoint para aceleración por hardware: apunta a Tensor Cores FP4 en Blackwell (por ejemplo B200, B300, RTX PRO 6000, RTX 50) y a WGMMA W4A8-FP8 en Hopper (H100, H200, GH200). El peso de embeddings (token_embd.weight) se mantiene en Q8_0 (~1,33 GiB) y se carga en RAM del host mediante un row gather O(1), sin consumir VRAM. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base utilizó RLHF o DPO.

## Capacidades

- Generación de texto conversacional en inglés, coreano, chino y japonés.
- Modelo "uncensored": el upstream está orientado a reducir rechazos en contenido sensible; no se especifican las técnicas empleadas.
- Inferencia en precisión NVFP4 con aceleración nativa en Blackwell y Hopper mediante CUDAXceed y sus forks por arquitectura.
- Compatibilidad declarada con endpoints (tag "endpoints_compatible").
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido en la información disponible.
- No se documenta explícitamente un modo de pensamiento ni etiquetas think.

## Casos de uso

- Despliegue de un modelo de ~28B en GPUs Blackwell con FP4 nativo: el checkpoint de 14,609 GiB permite servir un modelo denso grande en una sola GPU B200/B300 o RTX PRO 6000 usando CUDAXceed, aprovechando los Tensor Cores FP4 para maximizar el throughput.
- Inferencia en Hopper con W4A8-FP8: en H100/H200 se puede ejecutar vía WGMMA W4A8-FP8 con el fork HopperXceed-Dense, útil para entornos de investigación que ya disponen de estas GPUs.
- Generación de texto multilingüe en asiático oriental: el soporte de coreano, chino, japonés e inglés lo hace adecuado para aplicaciones de chat o contenido en esos mercados.
- Experimentación con modelos sin filtros de contenido: investigadores que estudian el comportamiento de modelos "uncensored" pueden usar este checkpoint para comparar respuestas frente a versiones alineadas.
- Evaluación de cuantización NVFP4: como referencia para medir la degradación de calidad de una cuantización FP4 con bloques de 16 frente al modelo base en FP16/BF16.
- Prototipado de pipelines conversacionales con endpoints: el tag "endpoints_compatible" sugiere su uso en servicios de inferencia gestionados que soporten el formato.
- Benchmarking de hardware: el repositorio incluye un botón para desplegar en Vast.ai y RunPod, orientado a pruebas rápidas de rendimiento en GPU de alquiler.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el fichero NVFP4 ocupa 14,609 GiB; los embeddings (Q8_0, ~1,33 GiB) se mantienen en RAM del host sin ocupar VRAM, por lo que el requisito mínimo de VRAM ronda los 15 GiB más overhead de activaciones y contexto.
- GPUs objetivo principales: Blackwell (B200, B300 Ultra, RTX PRO 6000, RTX 50, DGX Spark) con Tensor Cores FP4; Hopper (H100 SXM5/PCIe/NVL, H200, GH200) con W4A8-FP8.
- GPUs compatibles: Ada Lovelace (RTX 40, L40S, RTX 6000 Ada), Ampere (A100, RTX 30), Turing (T4, 2080 Ti, Quadro RTX) y Volta (V100) mediante los forks *Xceed-Dense correspondientes, si bien el formato NVFP4 está optimizado para Blackwell y Hopper.
- En GPU de consumo: el checkpoint podría caber en RTX 4090 (24 GB) o RTX 5090 por tamaño, pero la ejecución nativa NVFP4 no está soportada en Ada; requeriría los forks compatibles con ejecución portable.
- Opciones de despliegue: CUDAXceed (hub unificado) y forks específicos (BlackwellXceed-Dense, HopperXceed-Dense, AdaXceed-Dense, AmpereXceed-Dense, TuringXceed-Dense, VoltaXceed-Dense). También se mencionan plantillas de despliegue en Vast.ai y RunPod. No se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| XQ-Muse-Glimmer-1.5-30B-Uncensored-BXQ-NVFP4 | 27,85B (denso) | no disponible | NVFP4 (GGUF v3) | Apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored (base) | ~28B (denso) | no disponible | Pesos sin cuantizar (formato no detallado) | Apache-2.0 | Hugging Face |
| Alternativas de ~30B denso | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento del modelo ni de alternativas comparables en la información proporcionada.

## Limitaciones y advertencias

- Modelo "uncensored": al eliminar o reducir los filtros de seguridad del modelo base, puede producir contenido inapropiado, sesgado o dañino; requiere evaluación y controles adicionales en producción.
- Riesgo de alucinación: no se han publicado benchmarks que evalúen la calidad del modelo cuantizado frente al base; la cuantización FP4 puede introducir degradación adicional no medida.
- Longitud de contexto no disponible: no se puede planificar el uso en tareas de contexto largo sin verificar el límite real del modelo base.
- Idioma: solo se declaran inglés, coreano, chino y japonés; el rendimiento en castellano no está garantizado ni documentado.
- Dependencia de un runtime específico: requiere CUDAXceed o sus forks, lo que limita la portabilidad frente a motores estándar como llama.cpp, vLLM u Ollama.
- Licencia Apache-2.0: permite uso comercial, pero el modelo upstream "uncensored" puede arrastrar obligaciones o consideraciones legales según la jurisdicción; se conserva el LICENSE del upstream.
- Repositorio con 0 descargas y 0 likes y creado el 2027-01-01: sin validación comunitaria ni evidencia de pruebas independientes.
- La model card contiene enlaces promocionales (sponsors, referidos de Vast.ai y RunPod) que no deben interpretarse como avales técnicos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/karwin7664/XQ-Muse-Glimmer-1.5-30B-Uncensored-BXQ-NVFP4
- Modelo base: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- CUDAXceed (hub unificado): https://github.com/wjsghk7664/CUDAXceed
- Simulador y configuración GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- X/Twitter: https://x.com/CudaXceed
- Herramienta de cuantización XQ: https://github.com/wjsghk7664/XQ
- Forks por arquitectura: https://github.com/wjsghk7664/BlackwellXceed-Dense, https://github.com/wjsghk7664/HopperXceed-Dense, https://github.com/wjsghk7664/AdaXceed-Dense, https://github.com/wjsghk7664/AmpereXceed-Dense, https://github.com/wjsghk7664/TuringXceed-Dense, https://github.com/wjsghk7664/VoltaXceed-Dense
- Repositorio de plantillas cloud: https://github.com/wjsghk7664/cudaxceed-cloud

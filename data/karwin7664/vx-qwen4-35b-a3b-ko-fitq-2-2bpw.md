# karwin7664/VX-Qwen4-35B-A3B-KO-FITQ-2.2bpw

## Resumen
VX-Qwen4-35B-A3B-KO-FITQ-2.2bpw es una cuantización GGUF de precisión muy reducida (2,2 bits por peso efectivos) del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario karwin7664 en Hugging Face. El modelo resultante ocupa 24 GB en el repositorio (metadatos de 56.376.690.560 parámetros en pesos completos) y está diseñado para ejecutarse en GPUs Volta (V100/Titan V) mediante el ecosistema VoltaXceed/CUDAXceed, con decodificación especulativa integrada mediante un drafter MTP oficial de diciembre de 2026.

Se trata de un modelo MoE (mixture of experts) con 40 capas, dimensión oculta H=2048, 256 expertos enrutados con 8 activos más 1 experto compartido, y dimensión de feed-forward de 512. El proceso de cuantización emplea el esquema FITQ-128 desarrollado por el autor, sin calibración (zero-imatrix), y una adaptación de LoRA orientada al coreano (m=0,15) para reducir fugas de tokens extranjeros.

Su relevancia actual radica en la combinación de una cuantización agresiva sin pérdida de calibración con soporte nativo para hardware Volta y un drafter MTP integrado que acelera la inferencia sin requerir GPUs adicionales.

## Especificaciones técnicas
| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer, 40 capas, H=2048, 256 expertos enrutados (8 activos + 1 compartido), d.ff=512 |
| Parametros totales | 56.376.690.560 (metadatos de pesos completos en el Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FITQ-128 (`FITQ_T2` en gate/up/down), `Q8_0` en proyecciones densas, `BF16` en routers, `IQ4_NL` en shard PLE, `Q8_0`/`IQ4_NL` en capa MTP |
| Idiomas soportados | coreano (ko), inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
El modelo reproduce la arquitectura MoE de Qwen/Qwen4-35B-A3B, con 40 capas, una dimensión oculta de 2048, 256 expertos enrutados de los que se activan 8 junto a un experto compartido, y una dimensión de feed-forward de 512. La cuantización se realiza mediante FITQ-128 (FITQ_T2 en las proyecciones gate/up/down), un esquema sin calibración (zero-imatrix) que no requiere matrices de importancia externas. Las proyecciones densas se cuantizan en Q8_0 y los routers permanecen en BF16 (con un SQNR de 10,49/10,48 dB).

La adaptación al coreano se logra mediante KO-LoRA con parámetro m=0,15 aplicado sobre las proyecciones densas Q8_0, lo que según el autor reduce la probabilidad de fuga de tokens extranjeros no vigilados en un factor de 87,7x (de 1,9206 % a 0,0219 %). En combinación con el flag `--lang-guard auto` de VoltaXceed, las fugas CJK alcanzan 0/15 en el conjunto `komix15` sin interferir con solicitudes estructuradas JSON/GBNF. Además, se incluye embebida la capa `blk.40` MTP del drafter oficial de diciembre de 2026 (`Qwen/Qwen4-35B-A3B@e45bb95`) y un vocabulario draft de 64K que preserva hangul. No se especifican datos de entrenamiento como número de tokens, composición del dataset, ni si hubo RLHF o DPO.

## Capacidades
- Generación de texto conversacional en coreano, inglés y chino.
- Decodificación especulativa mediante drafter MTP embebido (oficial de diciembre de 2026).
- Adaptación opcional de un drafter auxiliar 4+1 (`karwin7664/Qwen4-35B-A3B-KO-DMTP-v3`, 770 MiB, taps attn_mix en L20/24/28/32/36).
- Protección lingüística mediante `--lang-guard auto` en VoltaXceed, con enrutamiento selectivo de peticiones CJK y JSON/GBNF.
- Compatibilidad con solicitudes estructuradas JSON y GBNF.
- Ejecución en GPUs Volta (V100/Titan V), Ampere, Turing, Hopper, Ada y Blackwell a través de los forks de Xceed.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo thinking.

## Casos de uso
- Inferencia en GPUs Volta heredadas: el modelo ocupa aproximadamente 12,46 GB de núcleo GPU más 11,52 GB de shard PLE en RAM compartida, lo que permite ejecutar un MoE de ~56B parámetros en V100 de 16/32 GB.
- Asistentes conversacionales en coreano: el fine-tune KO-LoRA m=0,15 y el `--lang-guard auto` reducen fugas de tokens CJK (0/15 en `komix15`), adecuado para producciones de texto en coreano con prompts en inglés o chino.
- Generación estructurada JSON/GBNF: la combinación de guardado selectivo permite alternar peticiones estructuradas y conversacionales sin contaminar el flujo.
- Aceleración con decodificación especulativa: el drafter MTP embebido (capa `blk.40` Q8_0/IQ4_NL) disminuye la latencia de generación sin coste de VRAM adicional.
- Despliegue con drafter auxiliar DMTP-v3: pipelines que requieren mayor throughput en Volta pueden emparejarse con el drafter 4+1 (770 MiB, taps en L20–L36).
- Experimentación académica con cuantización extrema: FITQ-128 sin calibración permite estudiar el impacto de 2,2 bpw en calidad de un MoE grande, con routers en BF16 preservados.
- Servicio multilingüe ko/en/zh en hardware de gama heredada: despliegue sobre V100 o T4 mediante VoltaXceed/TuringXceed o el hub CUDAXceed.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada: ~12,46 GB de núcleo GPU más 11,52 GB de shard PLE en RAM compartida según la model card (perfil objetivo: VoltaXceed en V100).
- GPU recomendadas: NVIDIA V100 / Titan V (`sm_70`, perfil nativo VoltaXceed); también soportado en Ampere (A100, RTX 30), Turing (T4, RTX 20, Quadro RTX 6000/8000), Hopper (H100/H200/GH200), Ada (RTX 40, L40S, RTX 6000 Ada) y Blackwell (B200, RTX 50, DGX Spark) mediante los forks correspondientes de Xceed.
- Cabe en consumer GPU: sí, en modelos Ada y Blackwell a través de AdaXceed/BlackwellXceed; en RTX 30 con AmpereXceed. En consumer Volta no existe (Volta es exclusivamente profesional V100/Titan V).
- Opciones de despliegue: CUDAXceed (hub unificado) y sus forks por arquitectura (VoltaXceed, AmpereXceed, TuringXceed, HopperXceed, AdaXceed, BlackwellXceed). La model card no enumera soporte para vLLM, llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la información proporcionada. Existe una página de discusiones y benchmarks del ecosistema CUDAXceed.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VX-Qwen4-35B-A3B-KO-FITQ-2.2bpw (este) | 56,4B (pesos completos); 2,2 bpw | no disponible | no disponible | Apache 2.0 | Repo HF de 24 GB, 2163 descargas |
| Qwen/Qwen4-35B-A3B (base) | ~35B (A3B) | no disponible | no disponible | no disponible en esta ficha | Hugging Face oficial |
| karwin7664/Qwen4-35B-A3B-KO-DMTP-v3 (drafter auxiliar) | 770 MiB | no disponible | no disponible | no disponible | Repo HF del mismo autor |

Las alternativas comparables de la misma categoría (otras cuantizaciones GGUF de Qwen4-35B-A3B o de MoE similares en tamaños de 30–60B) no aparecen en la información proporcionada.

## Limitaciones y advertencias
- La cuantización a 2,2 bpw implica pérdida de precisión frente al modelo base; no se adjuntan benchmarks que cuantifiquen la degradación en tareas estándar.
- La model card no declara longitud de contexto soportada; los pipelines largos requieren validación propia.
- El conjunto de idiomas certificado por el autor es ko/en/zh; el uso en otros idiomas puede presentar fugas de tokens (mitigadas parcialmente con `--lang-guard auto`).
- La decodificación especulativa con drafter MTP y el enrutamiento lingüístico dependen del motor VoltaXceed/CUDAXceed; fuera de ese ecosistema no se garantizan las ventajas descritas.
- El procesamiento PLE se divide entre GPU y RAM compartida, por lo que el rendimiento depende del ancho de banda y latencia del sistema host.
- Licencia Apache 2.0 en el Hub: permite uso comercial, pero debe verificarse la licencia del modelo base Qwen/Qwen4-35B-A3B, no indicada en esta ficha.
- No se documentan sesgos, tasas de alucinación ni evaluaciones de seguridad; tratarlos como desconocidos en producción.
- La versión MTP embebida procede de la actualización oficial del 7 de diciembre de 2026; versiones anteriores del checkpoint base pueden no ser compatibles.

## Enlaces
- Hugging Face del modelo: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-FITQ-2.2bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter auxiliar: https://huggingface.co/karwin7664/Qwen4-35B-A3B-KO-DMTP-v3
- CUDAXceed (hub unificado): https://github.com/wjsghk7664/CUDAXceed
- Setup interactivo de GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Perfil en X: https://x.com/CudaXceed
- VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- TuringXceed: https://github.com/wjsghk7664/TuringXceed
- HopperXceed: https://github.com/wjsghk7664/HopperXceed
- AdaXceed: https://github.com/wjsghk7664/AdaXceed
- BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- fitq-Volta (herramienta de cuantización): https://github.com/wjsghk7664/fitq-Volta
- Plantilla cloud (Vast.ai): https://cloud.vast.ai/create/?template_id=f6573c917af02626ce43018beaf2dbfd
- Repo de plantillas cloud: https://github.com/wjsghk7664/cudaxceed-cloud
- Patrocinio: https://github.com/sponsors/wjsghk7664

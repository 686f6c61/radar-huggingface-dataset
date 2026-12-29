# karwin7664/VX-Qwen4-35B-A3B-KO-FITQ-3.7bpw

## Resumen
VX-Qwen4-35B-A3B-KO-FITQ-3.7bpw es una cuantizacion GGUF nativa en formato FITQ-128 (3.7 bits por peso) del modelo MoE Qwen/Qwen4-35B-A3B, publicada por el usuario karwin7664 dentro del ecosistema CUDAXceed. El objetivo es ejecutar un modelo MoE de gran tamano en GPU Volta (Tesla V100) y arquitecturas posteriores con velocidad nativa de Tensor Core, reduciendo el peso del modelo a unos 18,5 GB de nucleo en GPU mas 11,52 GB de shard PLE residente en RAM.

La variante incorpora una adaptacion al coreano mediante una LoRA denominada KO-LoRA (m=0,15) integrada en las proyecciones densas Q8_0, que segun la model card reduce la fuga de tokens extranjeros no protegidos en un factor de 87,7x. Tambien incluye un drafter MTP oficial (actualizacion del 7 de diciembre de 2026) para decodificacion especulativa sin GPU adicional, y es compatible con un drafter auxiliar opcional de 770 MiB.

Es relevante porque el modelo base tiene 56.376.690.560 parametros totales segun los metadatos del Hub y la cuantizacion a 3,7 bpw permite desplegar un MoE de esta escala en una unica V100 de 32 GB o en dos V100 de 16 GB, un perfil de hardware habitual en entornos academicos y de I+D con presupuesto limitado. No obstante, requiere un motor de inferencia especifico (VoltaXceed) y no es directamente compatible con llama.cpp estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (qwen4exp): 40 capas, H=2048, 256 expertos enrutados / 8 activos + 1 experto compartido, d.ff=512 |
| Parametros totales | 56.376.690.560 (segun metadatos del Hub) |
| Parametros activos | 3B activos (denominacion A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FITQ-128 (FITQ_T3P5 en gate/up/down, 3,7 bpw), Q8_0 en proyecciones densas, IQ4_NL en shard PLE, BF16 en routers |
| Idiomas soportados | ko, en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (tipos de tensor nativos FITQ_T2..FITQ_T5, codigos 58..63) |

## Arquitectura y entrenamiento
El modelo base es un transformer de mezcla de expertos (MoE) con 40 capas, dimension oculta de 2048, 256 expertos enrutados de los que se activan 8 mas un experto compartido, y dimension de feed-forward de 512. La cuantizacion emplea una receta FITQ-128 sin calibracion (zero-imatrix): FITQ_T3P5 en las matrices gate, up y down, Q8_0 en las proyecciones densas y BF16 en los routers, con un SQNR reportado de 19,19 dB. La adaptacion al coreano se realiza mediante KO-LoRA con multiplicador 0,15 aplicada a las proyecciones densas, que segun la model card baja la probabilidad de fuga de tokens extranjeros del 1,9206 % al 0,0219 %. Se acompaña de un vocabulario de borrador de 64K preservando hangul y de un drafter MTP oficial (capa blk.40, actualizacion del 7 de diciembre de 2026) con Q8_0 denso e IQ4_NL en expertos. No se proporcionan datos de entrenamiento del modelo base (numero de tokens, composicion del dataset) ni detalles de RLHF o DPO; la model card tampoco indica el metodo de cuantizacion mas alla de la receta FITQ y la LoRA.

## Capacidades
- Generacion de texto conversacional en coreano, ingles y chino.
- Razonamiento de multiples pasos mediante el formato conversacional del modelo base.
- Decodificacion especulativa integrada con drafter MTP oficial (sin GPU adicional) y soporte opcional para un drafter auxiliar DMTP de 770 MiB.
- Mitigacion de fuga entre idiomas mediante KO-LoRA y el modo `--lang-guard auto` en VoltaXceed (0/15 de fugas CJK en la prueba komix15 declarada por el autor).
- Compatibilidad con peticiones estructuradas JSON y GBNF, que segun la model card no se ven alteradas por el filtro de idioma.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- MoE con 8 expertos activos de 256, util para inferencia con memoria limitada.
- No se documentan capacidades de vision, audio ni tool calling en la informacion disponible.

## Casos de uso
- Chat conversacional en coreano en entornos con V100: el modelo esta adaptado al coreano con KO-LoRA y reduce las fugas a otros idiomas, por lo que es adecuado para atencion al cliente o asistentes en coreano desplegados en un unico servidor con V100-32GB.
- Generacion de contenido multilingue ko/en/zh: al cubrir los tres idiomas en un solo modelo, sirve para traduccion asistida, resumenes y redaccion en entornos empresariales con personal de habla coreana, inglesa y china.
- Servicio con peticiones JSON estructuradas: la compatibilidad declarada con GBNF y JSON permite usarlo como backend para extraccion de datos y salidas validables por esquema.
- Prototipado e investigacion en universidades con GPU Volta: la cuantizacion de 3,7 bpw y el reparto 18,5 GB en GPU + 11,52 GB en RAM permiten probar un MoE de ~56B en 1x V100-32GB o 2x V100-16GB, hardware habitual en laboratorios sin H100 ni A100.
- Decodificacion especulativa para reducir latencia en produccion: el drafter MTP integrado acelera la generacion sin consumir GPU adicional, util para servicios interactivos con limites de latencia.
- Evaluacion comparativa de cuantizaciones FITQ: el repo sirve de referencia para medir el impacto de FITQ-128 frente a Q8_0 (variante Q8_0 publicada por el mismo autor) en tareas de idioma y structured output.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas internas de cuantizacion: SQNR de 19,19 dB en routers, reduccion de fuga de tokens extranjeros de 1,9206 % a 0,0219 % (factor 87,7x) con KO-LoRA y 0/15 fugas CJK en komix15 con `--lang-guard auto`.

## Requisitos de hardware
- VRAM estimada: ~18,50 GB de nucleo en GPU para la variante FITQ-128, mas 11,52 GB de shard PLE IQ4_NL residente en RAM del host. El repo completo ocupa 30,0 GB.
- GPU recomendadas: 1x V100-32GB, 2x V100-16GB o 4x V100-16GB (0 misses segun el autor); tambien soportado en Ampere (A100, CMP 170HX, RTX 30), Turing (T4, 2080 Ti, Quadro RTX), Ada (RTX 40, L40S) y Blackwell (B200, RTX 50, DGX Spark) mediante los forks de CUDAXceed.
- Cabe en GPU consumer: si, en RTX 30/40/50 mediante los forks AmpereXceed, AdaXceed o BlackwellXceed, siempre que se disponga de al menos ~18,5 GB de VRAM mas la RAM para el shard PLE.
- Opciones de despliegue: VoltaXceed (build principal para sm_70), CUDAXceed (hub unificado) y forks por arquitectura (AmpereXceed, TuringXceed, HopperXceed, AdaXceed, BlackwellXceed). No es compatible con llama.cpp estandar; para ello el autor remite a la variante Q8_0.
- Latencia y throughput: no disponibles. El drafter MTP integrado y el drafter auxiliar DMTP estan pensados para decodificacion especulativa, pero no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Compatibilidad |
|---|---|---|---|---|---|
| VX-Qwen4-35B-A3B-KO-FITQ-3.7bpw | ~56,4B totales (3B activos) | no disponible | FITQ-128 3,7 bpw | apache-2.0 | VoltaXceed / CUDAXceed, GGUF FITQ nativo |
| VX-Qwen4-35B-A3B-KO-Q8_0 (mismo autor) | ~56,4B totales (3B activos) | no disponible | Q8_0 (8 bits) | apache-2.0 | llama.cpp estandar |
| Qwen/Qwen4-35B-A3B (base) | ~56,4B totales (3B activos) | no disponible | BF16 original | apache-2.0 | Motores con soporte Qwen4 |
| Qwen4-35B-A3B-KO-DMTP-v3 (mismo autor) | drafter auxiliar de 770 MiB | no disponible | no disponible | no disponible | VoltaXceed, drafter especulativo |

La comparativa de rendimiento no esta disponible porque el autor no publica benchmarks.

## Limitaciones y advertencias
- Requiere VoltaXceed (PR #7 / PR #8+) o un fork CUDAXceed; no funciona en llama.cpp estandar por el uso de tipos de tensor FITQ_T2..FITQ_T5 (codigos 58..63).
- El shard PLE (11,52 GB) debe residir en RAM del host, por lo que el sistema necesita al menos esa cantidad de memoria RAM libre ademas de la VRAM.
- Cobertura de idiomas limitada a coreano, ingles y chino; no se documenta soporte de castellano ni de otros idiomas.
- La adaptacion KO-LoRA introduce una modificacion sobre el modelo base que puede alterar ligeramente el comportamiento en tareas fuera del coreano; se recomienda validar en produccion.
- Riesgo de alucinacion inherente al modelo base; la model card no proporciona evaluaciones de fidelidad ni de seguridad.
- No se ha publicado informacion sobre longitudes de contexto efectivas ni sobre el rendimiento con prompts largos.
- Licencia apache-2.0, por lo que el uso comercial esta permitido siempre que se cumplan las condiciones de la licencia (notificacion de cambios y atribucion).
- El repositorio tiene 0 likes y 2450 descargas; es un proyecto de autor individual dentro del ecosistema CUDAXceed, sin validacion externa publicada.
- Los resultados de la model card (SQNR, reduccion de fugas, 0/15 en komix15) son metricas declaradas por el autor y no han sido verificadas de forma independiente.

## Enlaces
- Hugging Face: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-FITQ-3.7bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Hub unificado CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Fork VoltaXceed (V100, Titan V): https://github.com/wjsghk7664/VoltaXceed
- Fork AmpereXceed (A100, RTX 30, CMP 170HX): https://github.com/wjsghk7664/AmpereXceed
- Fork TuringXceed (T4, 2080 Ti, Quadro RTX): https://github.com/wjsghk7664/TuringXceed
- Fork HopperXceed (H100, H200, GH200): https://github.com/wjsghk7664/HopperXceed
- Fork AdaXceed (RTX 40, L40S, RTX 6000 Ada): https://github.com/wjsghk7664/AdaXceed
- Fork BlackwellXceed (B200, RTX 50, DGX Spark): https://github.com/wjsghk7664/BlackwellXceed
- Cuantizador FITQ-Volta: https://github.com/wjsghk7664/fitq-Volta
- Simulador de configuracion GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Cuenta X: https://x.com/CudaXceed
- Variante Q8_0 compatible con llama.cpp: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-Q8_0
- Drafter auxiliar DMTP v3: https://huggingface.co/karwin7664/Qwen4-35B-A3B-KO-DMTP-v3

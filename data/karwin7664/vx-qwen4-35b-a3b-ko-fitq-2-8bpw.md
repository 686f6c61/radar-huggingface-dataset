# karwin7664/VX-Qwen4-35B-A3B-KO-FITQ-2.8bpw

## Resumen

VX-Qwen4-35B-A3B-KO-FITQ-2.8bpw es una cuantizacion GGUF de tipo FITQ-128 del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario karwin7664 dentro del ecosistema CUDAXceed (VoltaXceed). Se trata de una variante estereotipada para hardware Volta (Tesla V100), con adaptacion al coreano mediante una LoRA (m=0.15) integrada en las proyecciones densas Q8_0 y con un drafter MTP oficial integrado para decodificacion especulativa.

El modelo parte de una arquitectura MoE de tipo qwen4exp: 40 capas, H=2048, 256 expertos enrutados con 8 activos mas 1 experto compartido y d.ff=512. La cuantizacion emplea tipos tensoriales nativos FITQ_T2..FITQ_T5 (tipos GGUF 58..63), lo que exige el motor VoltaXceed en lugar de llama.cpp estandar. El objetivo principal es habilitar la inferencia de un MoE de 35B totales en un unico V100-32GB o dos V100-16GB con 32 GB de VRAM totales y 0 misses, algo relevante para investigadores que disponen de GPU Volta y no pueden optar a Ampere o superiores.

El repositorio ocupa 26.7 GB y los metadatos del Hub reportan 56.376.690.560 parametros totales. Se ha actualizado el 28 de diciembre de 2026, apenas tres semanas despues de su creacion, e incorpora el MTP oficial de Qwen del 7 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4exp): 40 capas, H=2048, 256 expertos enrutados + 8 activos + 1 compartido, d.ff=512 |
| Parametros totales | 56.376.690.560 (metadatos del Hub); nombre comercial 35B-A3B |
| Parametros activos | 3B (aproximadamente, segun denominacion A3B); 8 expertos activos + 1 compartido |
| Longitud de contexto | no disponible (el modelo base Qwen4-35B-A3B no detalla este dato en la informacion proporcionada) |
| Tipos de cuantizacion | FITQ-128: FITQ_T2P5 (gate/up), FITQ_T3 (down), Q8_0 (proyecciones densas) + BF16 (routers) + IQ4_NL (expertos del drafter MTP); 2.8 bits por peso de media |
| Idiomas soportados | ko, en, zh (con adaptacion especifica al coreano y guardia de idioma en VoltaXceed) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (tipos nativos FITQ_T2..FITQ_T5, ids 58..63) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen4-35B-A3B, un MoE de 40 capas con dimension oculta 2048, 256 expertos enrutados donde se activan 8 por token mas un experto compartido, y dimension de feed-forward de 512. No se ha entrenado desde cero: se trata exclusivamente de una cuantizacion calibracion-libre (zero-imatrix) del modelo base publicado por Qwen, sin informacion sobre el corpus de entrenamiento original (numero de tokens, composicion del dataset, si hubo RLHF o DPO) en la model card de esta ficha.

La innovacion tecnica principal es el esquema FITQ-128 sin imatrix: se aplican tipos tensoriales especificos a cada matriz (FITQ_T2P5 para gate y up, FITQ_T3 para down) con proyecciones densas en Q8_0 y routers en BF16, obteniendo un SQNR de 13.05 dB y 15.88 dB respectivamente. Las proyecciones densas Q8_0 incorporan una LoRA de adaptacion al coreano con m=0.15 que, segun el autor, reduce la probabilidad de fuga de tokens foraneos en un factor de 87.7x (de 1.9206% a 0.0219%). Ademas, se incrusta el drafter MTP oficial de Qwen (`blk.40`, actualizacion del 7 de diciembre de 2026, commit e45bb95) junto con un vocabulario draft de 64K que preserva Hangul, habilitando decodificacion especulativa sin GPU adicional. Existe tambien un drafter auxiliar opcional de 4+1 taps (karwin7664/Qwen4-35B-A3B-KO-DMTP-v3, 770 MiB).

## Capacidades

- Generacion de texto conversacional multilingue en coreano, ingles y chino.
- Razonamiento multi-paso y concatenacion de turnos conversacionales (pipeline_tag: text-generation, tags conversational y endpoints_compatible).
- Decodificacion especulativa nativa mediante MTP integrado (`blk.40` Q8_0 denso + IQ4_NL expertos).
- Adaptacion especifica al coreano con mitigacion de fugas de tokens extranjeros (guardia de idioma opcional `--lang-guard auto` en VoltaXceed).
- Compatibilidad con peticiones JSON y GBNF estructuradas cuando se usa con VoltaXceed.
- Ejecucion en GPUs Volta (sm_70) mediante forks especificos (VoltaXceed, TuringXceed, AmpereXceed, etc. del ecosistema CUDAXceed).
- No se documenta soporte explicito de tool calling, function calling ni capacidades de vision o audio en la informacion disponible.

## Casos de uso

- Inferencia de un MoE de 35B en un unico Tesla V100-32GB: el modelo ocupa 15.15 GB en GPU core mas 11.52 GB en RAM compartida (PLE en IQ4_NL), totalizando 26.7 GB, de modo que cabe con 0 misses en un V100-32GB o en dos V100-16GB.
- Aplicaciones en coreano con requisitos estrictos de idioma: la LoRA KO m=0.15 y el `--lang-guard auto` reducen las fugas de tokens foraneos a 0/15 en el banco `komix15`, lo cual es util para asistentes conversacionales o generacion de contenido en coreano que no deben contaminarse con otros idiomas.
- Despliegue en infraestructura heredada: el ecosistema VoltaXceed/TuringXceed/AmpereXceed permite reutilizar GPUs Volta o Turing en entornos academicos con presupuesto hardware limitado, evitando actualizaciones a Ampere o Hopper.
- Decodificacion especulativa de bajo coste: el drafter MTP oficial integrado acelera la generacion sin necesitar una segunda GPU, y el drafter auxiliar opcional de 770 MiB puede colocarse en una V100 adicional.
- Peticiones estructuradas (JSON/GBNF): la model card indica que las solicitudes JSON y GBNF se procesan sin interferencias del guardia de idioma, lo cual lo hace adecuado para pipelines de salida validada.
- Investigacion comparativa de tecnicas de cuantizacion: el esquema FITQ-128 sin calibracion (zero-imatrix) se presta a estudios sobre trade-offs entre bits por peso (2.8 bpw) y calidad (SQNR documentado).
- Prototipado de agentes conversacionales multilingues: aunque no se documenta tool calling, el soporte de endpoints compatibles y el pipeline text-generation permiten exponerlo en servicios HTTP.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta metricas de calidad de cuantizacion (SQNR de 13.05 dB y 15.88 dB para routers BF16) y datos de fuga de tokens en coreano (`komix15`, 0/15), sin comparativas frente a MMLU, HumanEval, GSM8K u otros bancos estandar.

## Requisitos de hardware

- VRAM estimada: 15.15 GB en GPU core + 11.52 GB en RAM compartida para el shard PLE IQ4_NL (26.7 GB totales de repo). El autor recomienda `1× V100-32GB` o `2× V100-16GB` (32 GB de VRAM totales, 0 misses) y al menos 16 GB de RAM de sistema.
- GPU recomendadas: Tesla V100 (sm_70) mediante VoltaXceed. Tambien con soporte nativo en forks del ecosistema CUDAXceed para Turing (T4, 2080 Ti, Quadro RTX 6000/8000, sm_75), Ampere (A100, RTX 30, sm_80/86) y Hopper (H100, H200, GH200, sm_90a); Ada Lovelace y Blackwell se listan como compatibles.
- Cabe en GPU consumer: si, en RTX 30 con suficiente VRAM o combinandolo con RAM del host; no se especifican cifras concretas para RTX 4090 u otras consumer.
- Opciones de despliegue: requiere VoltaXceed (PR #7 / PR #8+) del ecosistema CUDAXceed por los tipos FITQ_T2..FITQ_T5 nativos. No es compatible directamente con llama.cpp estandar; para una version 8-bit compatible con llama.cpp el autor remite a karwin7664/VX-Qwen4-35B-A3B-KO-Q8_0. Inferencia acelerada mediante MTP embebido y drafter auxiliar opcional (Qwen4-35B-A3B-KO-DMTP-v3).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Estado |
|---|---|---|---|---|---|---|
| VX-Qwen4-35B-A3B-KO-FITQ-2.8bpw | 56.4B totales / ~3B activos (MoE) | no disponible | ko, en, zh | apache-2.0 | GGUF FITQ-128 | Modelo analizado |
| Qwen/Qwen4-35B-A3B | 56.4B totales / ~3B activos (MoE) | no disponible | no disponible | no disponible | safetensors (modelo base) | Disponible en Hugging Face |
| karwin7664/VX-Qwen4-35B-A3B-KO-Q8_0 | misma familia MoE | no disponible | ko, en, zh | apache-2.0 | GGUF Q8_0 (compatible llama.cpp) | Todo en un único repositorio en Hugging Face |
| karwin7664/Qwen4-35B-A3B-KO-DMTP-v3 | drafter auxiliar (~770 MiB) | no aplica | ko, en, zh | apache-2.0 | GGUF | Complemento drafter, no modelo autonomo |

## Limitaciones y advertencias

- Restriccion de motor: la cuantizacion FITQ-128 usa tipos GGUF nativos 58..63 que solo interpreta VoltaXceed (PR #7 / PR #8+). No funciona con llama.cpp estandar; el autor advierte de que para ese caso existe una version Q8_0 separada.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad, tool calling real ni benchmarks estandar; el comportamiento generativo probablemente se herede del modelo base, cuyas metricas no se detallan.
- Sesgos de idioma: la LoRA KO m=0.15 esta sesgada hacia el coreano; el guardia `--lang-guard auto` esta pensado para evitar fugas foraneas, pero la model card no aclara si penaliza prompt en ingles o chino, aunque indica que CJK leaks son 0/15 en komix15 y que las peticiones JSON/GBNF pasan intactas.
- Dependencia de la comunidad: el modelo lo publica un usuario individual (karwin7664) y no Qwen oficialmente; la mantenibilidad depende del repo CUDAXceed y de sus forks.
- Sin datos de contexto: la ficha no publica longitud de contexto, y el nombre del modelo no detalla ventana; los lectores deben asumir el contexto del modelo base Qwen4-35B-A3B.
- Estado de la cuantizacion: 2.8 bits por peso esta en el limite bajo de la compresion; el autor reporta 13.05 / 15.88 dB de SQNR para routers, pero no se documenta el impacto en calidad generativa frente al modelo base.
- Licencia Apache 2.0 heredada del base; permite uso comercial siempre que se mantengan avisos y atribuciones, pero no se detalla si la LoRA KO m=0.15 impone condiciones adicionales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-FITQ-2.8bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Hub unificado CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- VoltaXceed (V100 / Titan V): https://github.com/wjsghk7664/VoltaXceed
- AmpereXceed (A100, RTX 30): https://github.com/wjsghk7664/AmpereXceed
- TuringXceed (T4, 2080 Ti): https://github.com/wjsghk7664/TuringXceed
- HopperXceed (H100, H200): https://github.com/wjsghk7664/HopperXceed
- AdaXceed (RTX 40, L40S): https://github.com/wjsghk7664/AdaXceed
- BlackwellXceed (B200, RTX 50): https://github.com/wjsghk7664/BlackwellXceed
- Quantizer FITQ / Volta: https://github.com/wjsghk7664/fitq-Volta
- Simulador interactivo GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Cuenta X: https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
- Drafter auxiliar opcional: https://huggingface.co/karwin7664/Qwen4-35B-A3B-KO-DMTP-v3
- Variante Q8_0 compatible llama.cpp: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-Q8_0

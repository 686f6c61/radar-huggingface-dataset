# LeonidasTGBU/Temple-Tiny-Qwen3-1.7B-SuperTern

## Resumen

Temple-Tiny-Qwen3-1.7B-SuperTern es un modelo derivado de Qwen/Qwen3-1.7B, publicado por el usuario LeonidasTGBU, que aplica una cuantizacion ternaria de 1.58 bits mediante transformada de Hadamard de 256 puntos y un proceso de entrenamiento con cuantizacion consciente (QAT). El modelo forma parte de la familia "Temple" del autor y se presenta como el "campeon SuperTern" de la variante TERN-06, construido a partir de Temple-Tiny-Qwen3-1.7B-Super, que a su vez parte de una fase de cuantizacion ortogonal de 4 brazos (GS) y una fase de ajuste con Dr.GRPO+DAPO+N3.

El objetivo es reducir drasticamente la huella de memoria del modelo base de 1.7B parametros: el peso empaquetado pasa de 3,44 GiB en BF16 a 1,664 GiB, una reduccion del 51,6%, manteniendo una buena fidelidad respecto al modelo profesor (90,67% de acuerdo top-1). Es relevante para despliegues en CPU y GPU con recursos limitados, ya que incluye un motor Rust INT8 LUT con AVX2/AVX-VNNI que alcanza unos 63,6 tok/s en CPU.

La arquitectura subyacente es la de Qwen3-1.7B (transformer denso), con 2.031.739.904 parametros en los metadatos del Hub, licencia Apache 2.0 y pesos en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3-1.7B), cuantizado ternario 1.58-bit con Hadamard-256 |
| Parametros totales | 2.031.739.904 (metadatos del Hub) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (heredada de Qwen3-1.7B; no se especifica en la model card) |
| Tipos de cuantizacion | Ternario 1.58-bit (TERN-06), empaquetado de 1,664 GiB; motor INT8 LUT en CPU |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 4,1 GB); motor Rust INT8 LUT con AVX2/AVX-VNNI |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-1.7B, un transformer denso de 1.7B parametros. Sobre el se aplica una cuantizacion ternaria de 1.58 bits con transformada de Hadamard de 256 puntos, una tecnica habitual para reducir el error de cuantizacion en pesos de baja precision. El proceso se estructura en dos fases: una fase 1 de cuantizacion ortogonal de 4 brazos (GS) y una fase 2 de ajuste con "Dr.GRPO+DAPO+N3" (RSI), seguida de un proceso de QAT (quantization-aware training) que refina los pesos ternarios.

La model card reporta que el modelo SuperTern alcanza una KLD de cuantizacion de 0,0650 en el paso 1200 frente a 3,9889 del PTQ inicial (reduccion del 98,37%) y un acuerdo top-1 con el profesor del 90,67% frente al 38,33% del PTQ. La perplejidad en held-out se situa en 31,593 para el modelo Super BF16 (frente a 60,900 del base), y la model card indica que el levantamiento de la fase 1+2 se preserva en la version ternaria. Tambien se menciona un borrador especulativo (Temple-LoopDraft / DFly3) con 2,29 tok/turn y 38,3% de aceptacion, con paridad greedy exacta.

## Capacidades

- Generacion de texto y razonamiento heredados de Qwen3-1.7B (no se detallan capacidades especificas en la model card).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles.
- Capacidad especial destacada: cuantizacion ternaria 1.58-bit con empaquetado de 1,664 GiB, motor Rust INT8 LUT con AVX2/AVX-VNNI (~63,6 tok/s en CPU), y soporte de decodificacion especulativa con el borrador Temple-LoopDraft / DFly3.
- Recarga en frio con paridad bit-exacta (export_max_abs_diff = 0.0).

## Casos de uso

- Despliegue en CPU de bajo coste: el motor Rust INT8 LUT con AVX2/AVX-VNNI alcanza ~63,6 tok/s, lo que permite servir el modelo en servidores sin GPU para tareas de generacion de texto de baja latencia.
- Inferencia en equipos de consumo con VRAM limitada: el peso empaquetado de 1,664 GiB cabe en GPUs consumer de 4-8 GB, facilitando prototipado local y pruebas de integracion.
- Decodificacion especulativa en produccion: el borrador Temple-LoopDraft / DFly3 con 2,29 tok/turn y 38,3% de aceptacion permite acelerar la generacion manteniendo paridad greedy exacta.
- Evaluacion de tecnicas de cuantizacion ternaria: el modelo sirve como referencia reproducible para investigar Hadamard-256, QAT y ajuste con GRPO/DAPO en modelos de ~1.7B.
- Aplicaciones de generacion de texto con requisitos de memoria estrictos: al reducir la huella un 51,6% respecto a BF16, es adecuado para entornos embebidos o contenedores con limites de RAM.
- Recarga en frio y despliegue reproducible: la paridad bit-exacta (export_max_abs_diff = 0.0) permite verificar integridad de pesos en pipelines de CI/CD.

## Benchmarks y rendimiento

| Metrica | Antes (Base / PTQ) | Despues (Super BF16) | Despues (SuperTern 1.58-bit) | Delta |
|---|---|---|---|---|
| KLD de cuantizacion ternaria (val_kld) | 3,9889 (PTQ paso 0) | 0,0 (profesor) | 0,0650 (paso 1200) | -98,37% vs PTQ |
| Acuerdo top-1 con profesor (val_top1) | 38,33% (PTQ paso 0) | 100,0% | 90,67% | +52,34% vs PTQ |
| Perplejidad held-out (ppl) | 60,900 (base) | 31,593 (-48,1%) | Levantamiento P1+P2 preservado | - |
| Needle-in-a-Haystack (1.945 tokens, 7391842) | - | PASS | PASS | 0 repeticiones/degeneracion |
| Borrador especulativo (Temple-LoopDraft / DFly3) | 1,00 tok/turn | - | 2,29 tok/turn (38,3% aceptacion) | Paridad greedy exacta |
| Motor Rust CPU INT8 LUT (AVX2/AVX-VNNI) | - | - | ~63,6 tok/s (108,14 Gcoeff/s) | >3x sobre el umbral de 20 tok/s en CPU |
| Huella empaquetada | 3,44 GiB (BF16) | 3,44 GiB (BF16) | 1,664 GiB | -51,6% |
| Paridad bit-exacta en recarga en frio | - | merge_kl = 5,14e-09 | export_max_abs_diff = 0.0 | Exacta (0,0) |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,664 GiB para los pesos empaquetados en 1.58-bit; el overhead de activaciones y KV cache depende de la longitud de contexto (no disponible).
- GPU recomendadas: no se especifican en la model card; por tamano, cabe en GPUs consumer de 4-8 GB (por ejemplo, RTX 3050, RTX 4060, RTX 4090) y en GPUs de datacenter (A100, H100) con margen amplio.
- Cabe en GPU consumer: si, en cualquier GPU con al menos ~2 GB de VRAM libre para pesos.
- Opciones de despliegue: motor Rust INT8 LUT con AVX2/AVX-VNNI para CPU; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: ~63,6 tok/s en CPU con el motor Rust INT8 LUT; 2,29 tok/turn con el borrador especulativo Temple-LoopDraft / DFly3.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Temple-Tiny-Qwen3-1.7B-SuperTern | 2,03B (1.58-bit, 1,664 GiB) | No disponible | 90,67% top-1 vs profesor; KLD 0,0650; ~63,6 tok/s CPU | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| Qwen/Qwen3-1.7B (base) | 1,7B (BF16) | No disponible en la informacion | Perplejidad 60,900 (base) | Apache 2.0 | Hugging Face |
| Temple-Tiny-Qwen3-1.7B-Super | 1,7B (BF16, 3,44 GiB) | No disponible | Perplejidad 31,593 (-48,1% vs base); 100% top-1 vs profesor | Apache 2.0 | Hugging Face |

No se dispone de datos de otros modelos ternarios comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al derivar de Qwen3-1.7B, hereda los sesgos del modelo base.
- Riesgo de alucinacion: no se reportan evaluaciones especificas; el acuerdo top-1 del 90,67% con el profesor implica un 9,33% de divergencia en la prediccion del siguiente token.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no se especifican en la model card; se asume la herencia de Qwen3-1.7B pero no esta confirmado.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion; no se indican restricciones adicionales.
- Caveats para produccion: el modelo tiene 0 descargas y 0 likes en el Hub, lo que indica ausencia de validacion comunitaria; el motor Rust INT8 LUT es especifico del autor y requiere verificacion independiente; la cuantizacion ternaria introduce degradacion frente al modelo BF16 (KLD 0,0650, top-1 90,67%).
- La model card no documenta el pipeline de inferencia ni los formatos de despliegue estandar (vLLM, llama.cpp, Ollama, TGI).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LeonidasTGBU/Temple-Tiny-Qwen3-1.7B-SuperTern
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Modelo predecesor Super: https://huggingface.co/LeonidasTGBU/Temple-Tiny-Qwen3-1.7B-Super

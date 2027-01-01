# karwin7664/AX-Qwen3-32B-FITQ

## Resumen
AX-Qwen3-32B-FITQ es una distribución de pesos cuantizados en formato GGUF del modelo denso Qwen/Qwen3-32B, publicada por el usuario karwin7664 el 21 de diciembre de 2026 y actualizada diez días después. No es un modelo entrenado desde cero: es una conversión y cuantización del Qwen3-32B oficial de Qwen (Alibaba) mediante la herramienta propietaria FITQ de la suite AmpereXceed/CUDACXceed, con cuantizaciones trellis de 3, 3.5 y 4 bits según el bloque (FFN, atención y cabeza de salida).

Su relevancia es práctica: empaqueta el modelo base en variantes de 12,46 GiB y 14,28 GiB que caben íntegras en GPUs de consumo de 16 GB y 24 GB respectivamente, y añade dos borradores para decodificación especulativa: un drafter DFlash de 5 capas y bloque 16 (1,23 GiB) y un acompañante Qwen3-0.6B (299 MiB). El repositorio completo ocupa 30,3 GB e incluye sumas de comprobación SHA256.

Las especificaciones del modelo base (contexto, idiomas, arquitectura) no se detallan en la información disponible; deberían consultarse en la model card de Qwen/Qwen3-32B. La licencia declarada tanto por el base como por esta conversión es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen/Qwen3-32B); formato de cuantización FITQ trellis |
| Parametros totales | No disponible en la información proporcionada (el base se denomina Qwen3-32B, cifra no verificada en el recuento de parámetros) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada (consultar model card de Qwen/Qwen3-32B) |
| Tipos de cuantizacion | FITQ_T3 (FFN) + FITQ_T3P5 (atención) + FITQ_T4 (cabeza); FITQ_T3P5 (FFN) + FITQ_T4 (atención/cabeza); FITQ_T4 para drafter y acompañante |
| Idiomas soportados | No disponible oficialmente; el autor cita verificación de generación coherente en inglés y coreano |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (librería amperexceed-dense; requiere motor CUDAXceed o los forks de arquitectura compatibles) |

Artefactos incluidos:

| Fichero | Formato / precisión | Tamaño | GPU recomendada |
|---|---|---:|---|
| `qwen3_32b_fitq_t3.gguf` | FITQ_T3 FFN + FITQ_T3P5 atención + FITQ_T4 cabeza | 12,46 GiB | RTX 3060 12 GB (híbrido) / 16 GB en VRAM completa |
| `qwen3_32b_fitq_t3p5_t4.gguf` | FITQ_T3P5 FFN + FITQ_T4 atención/cabeza | 14,28 GiB | RTX 3090 24 GB / A100 en VRAM completa + DFlash |
| `qwen3_32b_dflash_fitq_t4.gguf` | DFlash 5 capas, bloque 16, FITQ_T4 | 1,23 GiB | Drafter especulativo incluido |
| `qwen3_0.6b_fitq_t4.gguf` | Qwen3-0.6B acompañante autorregresivo, FITQ_T4 | 299 MiB | Drafter acompañante compacto |

## Arquitectura y entrenamiento
Este repositorio no contiene entrenamiento propio: es una conversión de Qwen/Qwen3-32B a pesos GGUF nativos de AmpereXceed-Dense (`axd`), según el autor realizada directamente desde el modelo oficial. La cuantización empleada es FITQ (FITQ 1.0 / FITQ-128, un cuantizador trellis con verificación) repartida en tres niveles según la sensibilidad del bloque: FFN en T3 o T3P5, mecanismo de atención en T3P5 o T4 y cabeza de salida en T4. El autor indica que todos los artefactos se han verificado de extremo a extremo sobre GPU física, con generación coherente en inglés y coreano y verificación especulativa sin pérdida, y con sumas SHA256 en `SHA256SUMS.txt`.

Sobre el modelo base, la información proporcionada no detalla composición del dataset, número de tokens, método de alineación (RLHF/DPO) ni innovaciones de atención; habría que remitirse a la documentación de Qwen3. La decodificación especulativa se implementa a nivel de motor con un drafter DFlash de 5 capas y bloque 16 entrenado para Qwen3-32B en inglés y chino, más un acompañante Qwen3-0.6B alternativo.

## Capacidades
- Generación de texto autoregresiva en un modelo denso de la familia Qwen3-32B; las capacidades concretas (razonamiento, matemáticas, código, modo de pensamiento con etiquetas think) no están verificadas en la información disponible y dependen del modelo base.
- Decodificación especulativa: dos borradores empaquetados (DFlash 5L B=16 y Qwen3-0.6B) para acelerar la generación con verificación sin pérdida declarada por el autor.
- Ejecución pensada para GPU NVIDIA: el ecosistema CUDAXceed cubre `sm_61` a `sm_121a` y las variantes densas para Volta, Turing, Ampere, Ada, Hopper y Blackwell.
- Compatibilidad de endpoints: el repositorio lleva la etiqueta `endpoints_compatible`, orientada a despliegue gestionado.
- Generación multilingüe: el autor cita coherencia en inglés y coreano como prueba de integridad; no hay lista oficial de idiomas soportados.
- Tool calling, function calling, agentes y visión: no disponibles en la información proporcionada (dependerían del modelo base y del motor, no del empaquetado).

## Casos de uso
- Despliegue en GPU de consumo de 24 GB: con la variante `t3p5_t4` (14,28 GiB) y el drafter DFlash (1,23 GiB) se puede servir un modelo de 32B en una RTX 3090 con VRAM suficiente para el modelo, el drafter y el contexto. Es el caso de uso principal declarado por el autor.
- Despliegue en 16 GB de VRAM: la variante `t3` (12,46 GiB) se recomienda para GPUs de 16 GB en VRAM completa o para ejecución híbrida GPU/CPU en una RTX 3060 de 12 GB, útil en estaciones de trabajo modestas.
- Servidores Ampere y Hopper: el fork AmpereXceed-Dense está marcado como objetivo nativo para `sm_80/86` (A100, CMP 170HX, RTX 30) y HopperXceed-Dense para `sm_90a` (H100, H200, GH200), por lo que encaja en infraestructura ya amortizada de A100/H100 sin migrar a kernels optimizados solo para Blackwell.
- Aceleración de inferencia en entornos sensibles a latencia: los dos borradores empaquetados permiten activar decodificación especulativa sin descargar artefactos externos, siempre que el motor CUDAXceed esté compilado para la arquitectura de destino.
- Evaluación y benchmarking de cuantizaciones trellis: los tres niveles FITQ (T3, T3P5, T4) sobre un mismo modelo base permiten comparar tamaño, calidad de generación y rendimiento con `SHA256SUMS.txt` como control de integridad.
- Servicio gestionado vía endpoints: con la etiqueta `endpoints_compatible` y el modelo base de 32B, puede desplegarse como endpoint de chat o completado en infraestructura de terceros que soporte el formato GGUF o el motor CUDAXceed.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. El autor menciona verificación de coherencia en inglés y coreano y verificación especulativa sin pérdida, pero no publica cifras de MMLU, HumanEval, GSM8K ni de throughput en la información suministrada.

## Requisitos de hardware
- VRAM para la variante `t3` (12,46 GiB): encaja en GPUs de 16 GB en VRAM completa; en una RTX 3060 de 12 GB requiere ejecución híbrida GPU/CPU según el autor.
- VRAM para la variante `t3p5_t4` (14,28 GiB): recomendada para RTX 3090 de 24 GB y A100 en VRAM completa junto con el drafter DFlash.
- Borradores adicionales: 1,23 GiB (DFlash 5L B=16) y 299 MiB (Qwen3-0.6B), ambos también en cuantización FITQ_T4.
- GPUs soportadas por los forks densos: Volta (`sm_70`: V100, Titan V), Turing (`sm_75`: T4, Quadro RTX 6000/8000, 2080 Ti), Ampere (`sm_80/86`: A100, RTX 30), Ada (`sm_89`: RTX 40, L40S, RTX 6000 Ada), Hopper (`sm_90a`: H100 PCIe/SXM5/NVL, H200, GH200) y Blackwell (`sm_100a/103a/120a/121a`: B200, B300 Ultra, RTX PRO 6000, RTX 50, DGX Spark).
- Opciones de despliegue: motor CUDAXceed (hub unificado) o el fork por arquitectura (AmpereXceed-Dense como primario para `sm_80/86`); no se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput estimados: no disponibles; solo se afirma el uso de decodificación especulativa como mecanismo de aceleración.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| AX-Qwen3-32B-FITQ | 32B (nombre del base, no verificado), denso | No disponible | Apache 2.0 | GGUF (FITQ) para CUDAXceed | Hugging Face, 2.853 descargas |
| Qwen/Qwen3-32B | 32B (nombre del base), denso | No disponible en la información suministrada | Apache 2.0 | safetensors (oficial) | Hugging Face, modelo oficial |
| AICP-Labs/qwen3-32b-dflash-en-zh | Drafter de 5 capas, bloque 16 (no es un modelo completo) | No disponible | No disponible | No disponible | Hugging Face, usado aquí como drafter |
| Qwen/Qwen3-0.6B | 0,6B | No disponible | No disponible | GGUF en este repo (FITQ_T4, 299 MiB) | Hugging Face, modelo oficial |

No hay datos de benchmark que permitan comparar rendimiento entre cuantizaciones ni frente a alternativas de terceros.

## Limitaciones y advertencias
- El recuento de parámetros no está verificado; no deben inferirse tamaño de pesos ni necesidades de VRAM a partir de él.
- El modelo no se ejecuta con motores estándar como llama.cpp, Ollama o vLLM según la información disponible: depende del motor CUDAXceed o de los forks específicos por arquitectura, lo que añade una dependencia de terceros fuera de Hugging Face (repositorios de GitHub del autor).
- La cuantización FITQ trellis de 3 y 3,5 bits puede degradar calidad frente a los pesos originales; no se publican evaluaciones comparativas de calidad en la información disponible.
- La model card contiene numerosos enlaces promocionales, de referidos y de patrocinio (Vast.ai, RunPod, X, GitHub Sponsors) que no forman parte del artefacto técnico.
- No hay lista de idiomas soportados ni se describen sesgos, riesgos de alucinación o límites de contexto del modelo base en la información suministrada; deben comprobarse en la model card de Qwen/Qwen3-32B antes de usarlo en producción.
- La licencia Apache 2.0 es la declarada, pero el autor no detalla si la cuantización añade restricciones propias; conviene verificar los términos en los repositorios de la suite CUDAXceed.
- El repositorio tiene 0 likes y 2.853 descargas, lo que indica una adopción reducida y poca validación independiente de la comunidad.

## Enlaces
- Hugging Face: https://huggingface.co/karwin7664/AX-Qwen3-32B-FITQ
- Modelo base: https://huggingface.co/Qwen/Qwen3-32B
- Drafter DFlash: https://huggingface.co/AICP-Labs/qwen3-32b-dflash-en-zh
- Acompañante: https://huggingface.co/Qwen/Qwen3-0.6B
- Hub CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- AmpereXceed-Dense: https://github.com/wjsghk7664/AmpereXceed-Dense
- VoltaXceed-Dense: https://github.com/wjsghk7664/VoltaXceed-Dense
- TuringXceed-Dense: https://github.com/wjsghk7664/TuringXceed-Dense
- AdaXceed-Dense: https://github.com/wjsghk7664/AdaXceed-Dense
- HopperXceed-Dense: https://github.com/wjsghk7664/HopperXceed-Dense
- BlackwellXceed-Dense: https://github.com/wjsghk7664/BlackwellXceed-Dense
- Cuantizador fitq-Volta: https://github.com/wjsghk7664/fitq-Volta
- Plantilla de despliegue en nube: https://github.com/wjsghk7664/cudaxceed-cloud
- Simulador y configuración de GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- X: https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664

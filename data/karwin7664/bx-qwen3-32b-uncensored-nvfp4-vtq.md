# karwin7664/BX-Qwen3-32B-Uncensored-NVFP4-VTQ

## Resumen

BX-Qwen3-32B-Uncensored-NVFP4-VTQ es una conversión cuantizada del modelo denso Qwen3-32B en su variante abliterada (sin alineación de rechazo), publicada por el usuario karwin7664 bajo el formato nativo de la librería BlackwellXceed-Dense (`bxd`). Parte de `roslein/Qwen3-32B-abliterated` y redistribuye los pesos en GGUF con precisión NVFP4 (FP4 E2M1) y una variante híbrida NVFP4 + VTQ_T3 pensada para caber en GPUs consumer de 16 GB.

El paquete incluye, además del modelo principal, dos borradores para decodificación especulativa: un drafter DFlash de 5 capas en NVFP4 (`AICP-Labs/qwen3-32b-dflash-en-zh`) y un compañero Qwen3-0.6B en NVFP4. La propuesta es ejecutar un modelo de 32B en VRAM de 16-32 GB con decodificación especulativa verificada sin pérdida, orientado a GPUs Blackwell (RTX 50, RTX PRO 6000, DGX Spark) y con puentes de compatibilidad para Ada Lovelace.

Es relevante ahora porque combina tres piezas poco habituales en un mismo repositorio: cuantización FP4 nativa para tensor cores Blackwell, un esquema de cuantización vectorial sin calibración (VTQ 1.0) para comprimir el FFN, y borradores especulativos empaquetados con checksums SHA-256 verificados en hardware físico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-32B) cuantizado; formato nativo BlackwellXceed-Dense (`bxd`) |
| Parametros totales | 32B (según el nombre del modelo base; recuento no verificado) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (valor usado en el ejemplo de arranque `--ctx 32768`) |
| Tipos de cuantizacion | NVFP4 (FP4 E2M1) nativo; híbrido Win16G NVFP4 en atención/cabeza + VTQ_T3 en FFN; borradores también en NVFP4 |
| Idiomas soportados | No disponible (la model card cita generación coherente en inglés y coreano) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (v3, cuantización vectorial/lattice VTQ 1.0) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-32B en configuración densa, es decir, un transformer decoder-only con atención completa, sin mezcla de expertos. Sobre ese checkpoint se aplicó una ablación de direcciones de rechazo (proceso "abliterated") para eliminar el comportamiento de negativa a responder, dando lugar a `roslein/Qwen3-32B-abliterated`. No se dispone de información sobre el dataset de entrenamiento original de Qwen3-32B, el número de tokens, la composición del corpus ni si hubo fases de RLHF o DPO; tampoco sobre el procedimiento exacto de ablación aplicado por el autor del modelo base.

La innovación técnica del repositorio está en la capa de cuantización y despliegue. La variante principal usa NVFP4 nativo (FP4 E2M1), el formato de coma flotante de 4 bits que los tensor cores Blackwell ejecutan de forma nativa. La variante Win16G mantiene NVFP4 en los bloques de atención y en la cabeza de salida, pero comprime las capas FFN con VTQ_T3, un esquema de cuantización vectorial/lattice sin calibración (VTQ 1.0, GGUF v3), lo que reduce el tamaño de 17,17 GiB a 13,14 GiB. El repositorio se acompaña de un drafter DFlash de 5 capas con batch 16 en NVFP4 y un Qwen3-0.6B companion, ambos usados para decodificación especulativa; la model card reporta una tasa de aceptación media E[tau] de 9,44 en código y 8,79 en salida estructurada, verificada en una V100, y verificación especulativa sin pérdida en GPU física.

## Capacidades

- Generación de texto en inglés y coreano con coherencia verificada end-to-end en hardware físico; el resto de idiomas no está documentado.
- Modelo base Qwen3-32B: razonamiento, generación de código, matemáticas y comprensión de instrucciones complejas (capacidades heredadas del base, no verificadas de forma independiente en esta conversión).
- Modo "uncensored": el proceso de ablación reduce los rechazos del modelo base, permitiendo respuestas a peticiones que el Qwen3 original declinaría.
- Decodificación especulativa con drafter incluido (DFlash NVFP4 de 5 capas y Qwen3-0.6B companion), con verificación sin pérdida según el autor.
- Ejecución nativa en tensor cores Blackwell (NVFP4) y ejecución portable en Ada Lovelace mediante puente NVFP4 a FP8 (QMMA).
- Compatibilidad con endpoints (`endpoints_compatible` en las etiquetas del repositorio).
- No se documenta soporte de tool calling, function calling, modo agente, visión ni audio en la información disponible.

## Casos de uso

- Servidor de inferencia local en RTX 5070 Ti o RTX 5080 de 16 GB: la variante Win16G (13,14 GiB) más el drafter DFlash (1,35 GiB) cabe en VRAM completa y permite servir un modelo de 32B con decodificación especulativa sin descargar capas a RAM.
- Estación de trabajo con RTX 5090 de 32 GB: la variante NVFP4 completa (17,17 GiB) deja margen para contexto de 32.768 tokens y el drafter, manteniendo toda la inferencia en tensor cores FP4 nativos.
- Generación de código asistida con baja latencia: el drafter está orientado a dominios de código y salida estructurada (E[tau] 9,44 y 8,79 respectivamente), lo que reduce el número de pasos autoregresivos por token en tareas de autocompletado y generación de JSON.
- Investigación sobre cuantización de 4 bits: el repositorio ofrece dos esquemas comparables (NVFP4 puro frente a NVFP4 + VTQ_T3) con checksums SHA-256, útil para medir el impacto de comprimir el FFN en calidad y velocidad.
- Evaluación de modelos sin alineación de rechazo: la variante abliterada sirve para estudiar sesgos, tasas de cumplimiento de peticiones sensibles y comportamiento de seguridad en entornos controlados de investigación.
- Despliegue en DGX Spark o RTX PRO 6000: la librería BlackwellXceed-Dense cubre `sm_120a/121a`, por lo que el mismo artefacto se puede ejecutar en estaciones Blackwell de escritorio y en dispositivos compactos con el comando `bxd serve`.
- Pipelines de datos sintéticos a escala: la cuantización a 13-17 GiB reduce el coste por instancia GPU frente a un despliegue en BF16 de 32B (aproximadamente 64 GiB de pesos), haciendo viable la generación masiva en hardware consumer.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros). Los únicos datos numéricos disponibles son de decodificación especulativa y tamaño de artefactos.

| Metrica | Valor | Notas |
|---|---|---|
| E[tau] (código) | 9,44 | Tasa de aceptación media del drafter, verificada en V100 |
| E[tau] (salida estructurada) | 8,79 | Tasa de aceptación media del drafter, verificada en V100 |
| Throughput (tok/s) | No disponible | La tabla de la model card no reporta cifras numéricas |
| Tamano NVFP4 completo | 17,17 GiB | Recomendado para RTX 5090 32 GB |
| Tamano Win16G NVFP4-VTQ | 13,14 GiB | Recomendado para RTX 5070 Ti / 5080 16 GB |
| Drafter DFlash NVFP4 | 1,35 GiB | 5 capas, batch 16 |
| Companion Qwen3-0.6B NVFP4 | 326 MiB | Borrador autorregresivo |

## Requisitos de hardware

- VRAM estimada: 17,17 GiB para los pesos NVFP4 completos y 13,14 GiB para la variante Win16G; hay que sumar 1,35 GiB del drafter DFlash y la caché KV para 32.768 tokens.
- GPU recomendadas: RTX 5090 (32 GB) para la variante completa; RTX 5070 Ti y RTX 5080 (16 GB) para la variante Win16G; RTX PRO 6000 y DGX Spark como objetivos nativos Blackwell (`sm_120a/121a`).
- GPUs Ada Lovelace (RTX 40, L40S, RTX 6000 Ada) mediante los forks AdaXceed-Dense o AdaXceed, con puente NVFP4 a FP8 (QMMA); el rendimiento en ese caso no está cuantificado.
- GPUs Ampere y anteriores: el hub CUDAXceed declara soporte `sm_61..sm_121a`, pero no hay datos de rendimiento para este artefacto concreto.
- Opciones de despliegue: servidor `bxd` de BlackwellXceed-Dense (`bxd serve --model ... --drafter ... --ctx 32768 --port 8080`), hub unificado CUDAXceed y forks compatibles. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles; la model card solo indica que la decodificación especulativa está verificada sin pérdida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| BX-Qwen3-32B-Uncensored-NVFP4-VTQ | 32B denso | 32.768 | GGUF NVFP4 y NVFP4+VTQ_T3 | Apache-2.0 | Incluye drafter DFlash y companion 0.6B; verificado en hardware |
| roslein/Qwen3-32B-abliterated | 32B denso | No disponible | Pesos originales del modelo base | No disponible | Modelo base del que se deriva esta conversión |
| Qwen/Qwen3-32B | 32B denso | No disponible | Safetensors en BF16/FP16 | No disponible en la información | Modelo original con alineación de seguridad intacta; requiere aproximadamente 64 GiB de VRAM en 16 bits |
| AICP-Labs/qwen3-32b-dflash-en-zh | No disponible | No disponible | Drafter DFlash | No disponible | Borrador especulativo empaquetado en este repositorio, no es un modelo alternativo completo |

No se dispone de datos de rendimiento comparativo entre estas opciones en la información proporcionada.

## Limitaciones y advertencias

- El proceso de ablación elimina en gran medida los rechazos del modelo base, lo que supone un riesgo de seguridad relevante: el modelo puede generar contenido dañino que Qwen3-32B rechazaría. No debe exponerse a usuarios finales sin filtros externos.
- La cuantización a 4 bits introduce degradación de calidad respecto al checkpoint original en BF16; no se publican evaluaciones que cuantifiquen esa pérdida.
- La cuantización VTQ está descrita como "sin calibración", lo que puede afectar de forma desigual a capas sensibles; no hay mediciones por capa ni comparativas de perplejidad.
- La licencia Apache-2.0 del repositorio no garantiza que los términos del modelo base (Qwen3-32B) no impongan condiciones adicionales; conviene revisar la licencia de `roslein/Qwen3-32B-abliterated` y de Qwen3 antes de uso comercial.
- Idiomas: solo se documenta coherencia en inglés y coreano; el rendimiento en castellano no está verificado.
- La ejecución nativa NVFP4 requiere GPU Blackwell; en Ada Lovelace se depende de un puente a FP8 cuyas cifras de rendimiento no se publican.
- Los requisitos de software son específicos: librería `blackwellxceed-dense`, servidor `bxd` y forks de CUDAXceed; no se documenta soporte en runtimes estándar como llama.cpp, vLLM u Ollama.
- El repositorio tiene 0 likes y 1.411 descargas en el momento de la consulta, sin revisión independiente conocida; los datos de integridad y rendimiento proceden del propio autor.
- El nombre del modelo indica 32B parámetros, pero el recuento no está verificado por la plataforma, por lo que los cálculos de VRAM deben tomarse como estimaciones.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/karwin7664/BX-Qwen3-32B-Uncensored-NVFP4-VTQ
- Modelo base: https://huggingface.co/roslein/Qwen3-32B-abliterated
- Drafter DFlash: https://huggingface.co/AICP-Labs/qwen3-32b-dflash-en-zh
- Companion: https://huggingface.co/Qwen/Qwen3-0.6B
- Hub CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- BlackwellXceed-Dense: https://github.com/wjsghk7664/BlackwellXceed-Dense
- AdaXceed-Dense: https://github.com/wjsghk7664/AdaXceed-Dense
- BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- AdaXceed: https://github.com/wjsghk7664/AdaXceed
- Herramienta de cuantización VTQ: https://github.com/wjsghk7664/VTQ
- Simulador de configuración GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- X (Twitter): https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664

# karwin7664/BX-Qwen3-32B-Uncensored-NVFP4-VTQ

## Resumen

BX-Qwen3-32B-Uncensored-NVFP4-VTQ es una conversión a pesos GGUF cuantizados del modelo Qwen3-32B en su variante "abliterated" (sin censura) publicada por el usuario roslein, redistribuida por karwin7664 bajo el formato propietario BlackwellXceed-Dense (`bxd`). El modelo base es un transformer denso de aproximadamente 32.000 millones de parámetros de la familia Qwen3 de Alibaba, al que se ha aplicado una técnica de abliteración que elimina los mecanismos de rechazo aprendidos durante el ajuste por alineamiento.

La publicación incluye el modelo principal en dos variantes de cuantización NVFP4 (formato de coma flotante de 4 bits E2M1 nativo de la arquitectura Blackwell), un drafter DFlash de 1,35 GiB para decodificación especulativa y un modelo compañero Qwen3-0.6B en NVFP4 de 326 MiB. Su relevancia radica en que el formato NVFP4 nativo permite ejecutar un modelo de 32B en GPU de consumo Blackwell (RTX 5070 Ti y RTX 5080 de 16 GB, RTX 5090 de 32 GB) manteniendo los Tensor Cores a velocidad nativa, algo que las cuantizaciones GGUF convencionales UBIF/BPW no aprovechan.

El repositorio ocupa 34,3 GB y acumula 2.059 descargas desde su creación el 21 de diciembre de 2026, sin likes registrados. No hay información publicada sobre idiomas de entrenamiento ni datos de evaluación de calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3), formato BlackwellXceed-Dense (`bxd`) |
| Parametros totales | ~32.000 millones (heredados del modelo base Qwen3-32B; sin verificar en el repo) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens en el ejemplo de arranque (`--ctx 32768`); máximo no disponible |
| Tipos de cuantizacion | NVFP4 (FP4 E2M1 nativo), Win16G Hybrid (NVFP4 en atención/cabeza + VTQ_T3 en FFN), GGUF v3 con cuantizador VTQ 1.0 |
| Idiomas soportados | no disponibles en la model card (los benchmarks mencionados cubren inglés y coreano; el ajuste del drafter DFlash es en-zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (contenido en repositorio de 34,3 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura densa de Qwen3-32B: transformer decoder-only con atención por cabezas agrupadas. Sobre esa base, el autor de la variante "abliterated" aplicó técnicas de abliteración que modifican las direcciones residuales asociadas al rechazo para desactivar las negativas del modelo a peticiones potencialmente sensibles. Esta adaptación posterior no documenta datos de entrenamiento ni número de tokens en la información disponible.

El proceso de cuantización de karwin7664 utiliza VTQ 1.0, un cuantizador vectorial/de retícula GGUF v3 "calibration-free", junto con NVFP4 nativo para la ruta Blackwell. El autor afirma haber verificado de extremo a extremo todos los artefactos en hardware físico (generación coherente en inglés y coreano, verificación especulativa sin pérdidas) con sumas de comprobación en `SHA256SUMS.txt`. Para la decodificación especulativa se incluye un drafter DFlash de 5 capas con B=16 (`qwen3-32b-dflash-en-zh`) y un compañero Qwen3-0.6B para uso autoregresivo. La model card no publica hiperparámetros de cuantización, composición del dataset ni detalles de RLHF/DPO del modelo base.

## Capacidades

- Generación de texto, razonamiento y código en línea con la familia Qwen3, heredadas del modelo base.
- Decodificación especulativa integrada mediante el drafter DFlash incluido y el compañero Qwen3-0.6B.
- Comportamiento "uncensored": la abliteración reduce los rechazos ante contenidos sensibles, aunque no documenta si los elimina por completo.
- Ejecución nativa en Tensor Cores Blackwell mediante NVFP4 (FP4 E2M1) y soporte en GPUs Hopper, Ada y Ampere mediante los forks de CUDAXceed (`W4A8-FP8` WGMMA en Hopper, puente `NVFP4 -> FP8` QMMA en Ada, ejecución CUDA portátil en Ampere).
- Compatibilidad con API compatible con OpenAI (`endpoints_compatible` en los tags) y servidor `bxd serve`.
- Soporte de tool calling, agentes y modo thinking: no disponible como confirmación explícita en esta publicación, aunque el modelo base Qwen3 los soporta.

## Casos de uso

- **Generación de contenido sin restricciones editoriales:** la variante abliterada reduce los rechazos a peticiones legítimas sobre temas sensibles (ficción con violencia, salud sexual, seguridad ofensiva educativa), útil para editoriales o guionistas que necesitan texto sin bloqueos.
- **Investigación en alineamiento y seguridad:** permite estudiar la diferencia de comportamiento entre un Qwen3-32B alineado y esta variante abliterada, midiendo tasas de rechazo, sesgos y deriva en evaluaciones de red teaming.
- **Inferencia local en GPU de consumo Blackwell:** con la variante Win16G (13,14 GiB) el modelo cabe entero en una RTX 5070 Ti o 5080 de 16 GB y, con la NVFP4 estándar (17,17 GiB), en una RTX 5090 de 32 GB, lo que habilita despliegues en estaciones de trabajo sin servidores dedicados.
- **Evaluación de cuantización NVFP4 frente a GGUF tradicional:** el repositorio incluye dos variantes de la misma cuantización (NVFP4 puro y Win16G híbrido), lo que sirve para comparar precisión y tamaño en la misma carga de trabajo.
- **Servicio de API local compatible con OpenAI:** el tag `endpoints_compatible` y el comando `bxd serve --model ... --drafter ... --ctx 32768 --port 8080` permiten integrarlo como backend HTTP en workflows existentes sin reescribir clientes.
- **Generación acelerada por decodificación especulativa en aplicaciones interactivas:** con el drafter DFlash se busca mejorar el throughput de un modelo de 32B en tareas como asistentes de código o chat en tiempo real en inglés y coreano.
- **Ajuste fino experimental:** la licencia Apache 2.0 facilita el reentrenamiento posterior del modelo cuantizado en entornos de investigación, aunque no se documenta la compatibilidad con pipelines de fine-tuning sobre NVFP4.

## Benchmarks y rendimiento

| Configuracion | Conjunto de prompts | Temperatura | Throughput (tok/s) | Notas |
|---|---|---|---|---|
| Blackwell sm_120a (NVFP4 + Win16G NVFP4-VTQ + DFlash) | sparkDash EN y sparkDash-KO | 0.0 / 0.7 | Full-VRAM Native FP4 + VTQ | E[τ]=9.44 (Code) / 8.79 (Struct), verificado en V100 según el autor |

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K) en la información disponible. Los únicos datos son las cifras de acceptance length E[τ] del drafter especulativo y las dimensiones de los archivos.

## Requisitos de hardware

- **VRAM estimada:** el modelo principal NVFP4 ocupa 17,17 GiB en disco; la variante Win16G Hybrid, 13,14 GiB; el drafter DFlash, 1,35 GiB; el compañero Qwen3-0.6B, 326 MiB. Sumando pesos y margen de contexto a 32.768 tokens, puede esperarse un consumo de 16-20 GB para la variante NVFP4 y 13-16 GB para la Win16G.
- **GPU recomendadas:** RTX 5070 Ti (16 GB) y RTX 5080 (16 GB) para Win16G; RTX 5090 (32 GB) para NVFP4 completo; Blackwell profesional B200, B300 Ultra, RTX PRO 6000 y DGX Spark mediante BlackwellXceed-Dense.
- **Compatibilidad con GPUs no Blackwell:** Hopper (H100 SXM5, H100 PCIe, H100 NVL, H200, GH200) con HopperXceed-Dense mediante W4A8-FP8 WGMMA; Ada Lovelace (RTX 40, L40S, RTX 6000 Ada) con AdaXceed-Dense mediante el puente NVFP4 -> FP8 QMMA; Ampere y anteriores (sm_61..sm_121a) vía CUDAXceed, aunque el rendimiento NVFP4 no será nativo.
- **Opciones de despliegue:** servidor propietario `bxd serve` del ecosistema CUDAXceed; no se documenta soporte de vLLM, llama.cpp, Ollama o TGI.
- **Latencia y throughput:** no se publican cifras absolutas de tok/s en la información disponible, solo la objetivos de acceptance length del drafter especulativo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion nativa | Licencia | Despliegue |
|---|---|---|---|---|---|
| BX-Qwen3-32B-Uncensored-NVFP4-VTQ | ~32B (dense) | 32.768 (en ejemplo) | NVFP4 + VTQ, GGUF | Apache 2.0 | CUDAXceed / bxd |
| Qwen3-32B (oficial) | 32B | hasta 128K según documentación de Qwen (no disponible en esta ficha) | BF16/FP16 | Apache 2.0 (según Qwen3) | vLLM, SGLang, TGI |
| roslein/Qwen3-32B-abliterated | 32B | heredado del base | BF16/FP16 | no disponible | vLLM, llama.cpp |
| AICP-Labs/qwen3-32b-dflash-en-zh (drafter) | no disponible | no disponible | NVFP4 | no disponible | BlackwellXceed |

Las cifras y disponibilidad de Qwen3-32B oficial y de la variante abliterada de roslein no están en la información proporcionada y sirven solo de referencia estructural; cualquier comparación cuantitativa de calidad o velocidad no puede hacerse con los datos disponibles.

## Limitaciones y advertencias

- **Contenido sin filtro de seguridad:** la abliteración reduce los rechazos y, por tanto, el modelo es más probable que genere contenido ofensivo, sensible o desinformación si se le indica. El uso en producción con usuarios finales exige moderación adicional.
- **Riesgo de alucinación:** el modelo hereda el comportamiento de Qwen3-32B; no hay evaluaciones publicadas que cuantifiquen la degradación de calidad tras la abliteración.
- **Cuantización de 4 bits:** la precisión puede degradar tareas de matemáticas y razonamiento largo; el autor no publica evaluación comparativa entre NVFP4 puro y Win16G híbrido.
- **Idiomas no documentados:** la model card no especifica idiomas de entrenamiento; solo se menciona verificación de generación en inglés y coreano. No se garantiza calidad en castellano.
- **Dependencia de un ecosistema propietario:** la ejecución nativa requiere el servidor `bxd` o los forks de CUDAXceed, no distribuidos en PyPI ni integrados en frameworks estándar como vLLM o llama.cpp; sin esa infraestructura, los pesos GGUF no son directamente utilizables.
- **Licencia Apache 2.0 con base abliterada:** aunque la licencia permite uso comercial, la publicación no incluye avisos legales sobre el modelo base de Alibaba ni sobre roslein; conviene revisar los términos del origen antes de producción.
- **Parámetros no verificados:** según la advertencia de la propia plataforma, el recuento de parámetros no está verificado y no debe usarse para inferir tamaño en memoria.
- **Madurez del repositorio:** creado el 21 de diciembre de 2026, con 0 likes y actualización del 28 de diciembre; no hay evidencia de adopción comunitaria ni informes independientes de rendimiento.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/BX-Qwen3-32B-Uncensored-NVFP4-VTQ
- Modelo base abliterado: https://huggingface.co/roslein/Qwen3-32B-abliterated
- Drafter DFlash: https://huggingface.co/AICP-Labs/qwen3-32b-dflash-en-zh
- Compañero Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
- Repositorio CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Repositorio BlackwellXceed-Dense: https://github.com/wjsghk7664/BlackwellXceed-Dense
- Repositorio AdaXceed-Dense: https://github.com/wjsghk7664/AdaXceed-Dense
- Repositorio HopperXceed-Dense: https://github.com/wjsghk7664/HopperXceed-Dense
- Repositorio BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- Repositorio AdaXceed: https://github.com/wjsghk7664/AdaXceed
- Repositorio HopperXceed: https://github.com/wjsghk7664/HopperXceed
- Cuantizador VTQ: https://github.com/wjsghk7664/VTQ
- Simulador de configuración GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- X (@CudaXceed): https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664

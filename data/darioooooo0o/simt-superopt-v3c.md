# darioooooo0o/simt-superopt-v3c

## Resumen

SIMT SuperOpt v3c es un modelo de lenguaje compacto de 7,6 millones de parámetros desarrollado por el usuario darioooooo0o, publicado bajo licencia Apache-2.0. No es un LLM de propósito general: es una distribución de propuesta (proposal distribution) diseñada para generar micro-kernels en una representación intermedia propia de 72 operaciones ("SIMT IR") destinadas a GPUs Intel Xe2 con el modelo de programación SYCL. El modelo se integra dentro de un bucle de búsqueda verificado (verificador en C++, búsqueda local memética y CEGIS) donde se necesitan millones de rollouts baratos.

La arquitectura es un transformer con bloques repetidos ("looped-block") de 10 bloques únicos aplicados por pares hasta 20 capas efectivas, con `d_model = 256`, GQA con 8 cabezas de consulta y 2 de clave-valor, SwiGLU y embeddings atados. El vocabulario es de solo 256 tokens, correspondiente a una gramática cerrada de 72 operaciones, y la longitud máxima de secuencia es de 320 tokens. Se entrenó con QAT (quantization-aware training) y SFT/ExIt con máscara gramatical.

Su relevancia es acotada pero concreta: demuestra que un modelo de menos de 8 MB en INT8 puede residir en la SRAM L2 de una GPU Intel Arc y actuar como generador de candidatos dentro de un compilador superoptimizador, reduciendo el coste de las IRs propuestas frente a un incumbent fijo. No sirve como modelo de texto-a-SYCL autónomo y requiere el repositorio companion y el emisor de gramática para funcionar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer looped-block (10 bloques únicos repetidos por pares a 20 capas efectivas), GQA, SwiGLU, RoPE, pre-RMSNorm, QK-RMSNorm por cabeza, value-residual gates, 4 register tokens, embeddings atados |
| Parametros totales | 7.610.432 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 320 tokens (`max_seq_len`) |
| Tipos de cuantizacion | INT8 por canal (slab de 64 bytes alineado para el motor ESIMD residente en L2); pesos FP32 en safetensors |
| Idiomas soportados | no disponible (no es un modelo de lenguaje natural; vocabulario cerrado de 256 tokens de gramática SIMT) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (FP32, ~30,5 MB), INT8 binario (`sft_v3c_int8.bin`, 7,67 MB) con manifiesto JSON |

## Arquitectura y entrenamiento

El modelo es un transformer con `d_model = 256`, 8 cabezas de atención con `d_head = 32` y GQA con 2 cabezas KV, capa SwiGLU con `d_ff = 768` y sin sesgos. La innovación estructural es el "looping": solo hay 10 bloques únicos, mapeados por pares mediante `layer_map = [0,0,1,1,...,9,9]` hasta 20 capas efectivas, lo que reduce el número de parámetros manteniendo profundidad efectiva. Usa RoPE con `theta = 10000`, pre-RMSNorm con `eps = 1e-6`, QK-RMSNorm por cabeza, puertas de valor residual aprendidas (`vr_lambda`), 4 tokens de registro aprendidos y embeddings atados. El vocabulario de 256 tokens corresponde a la gramática cerrada de 72 operaciones definida en `simt_isa.hpp`.

El entrenamiento combina QAT (cuantización consciente del entrenamiento) con SFT y ExIt (expert iteration) bajo una máscara gramatical que restringe la generación a secuencias válidas de la ISA. Según la model card, la auditoría de fuga de datos reporta 16.656 pares sintéticos, 130 buckets distintos y 0 huellas del holdout filtradas. No se detallan el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO; esos datos no están disponibles.

## Capacidades

- Generación de micro-kernels en la SIMT IR de 72 operaciones para GPUs Intel Xe2 / SYCL, siempre restringida por la máscara gramatical.
- Propuesta de candidatos dentro de un bucle de búsqueda verificado (verificador C++, búsqueda local memética, CEGIS).
- Generación de secuencias válidas según gramática cerrada (256 tokens de vocabulario, 320 de longitud máxima).
- No soporta tool calling ni function calling en el sentido de un LLM de propósito general.
- No soporta agentes multi-paso de lenguaje natural; su "razonamiento" es la búsqueda iterativa con contramuestras CEGIS.
- Capacidades multilingües: no disponibles; no procesa lenguaje natural.
- Capacidad especial: pesos INT8 alineados a 64 bytes para residir en SRAM L2 de la GPU y ejecutarse con el motor ESIMD; incluye un modelo de coste post-DCE para 4 targets (`pvc`, `bmg-g21`, `bmg-g31`, `cri`).

## Casos de uso

- Superoptimización de kernels FP4: el modelo propone secuencias de la SIMT IR que el verificador valida exhaustivamente; en `H1_mag` y `H2_mag` la búsqueda redujo el coste de 37 a 30 con 0 discrepancias sobre las 2^32 entradas FP32, lo que lo hace adecuado para generar variantes de kernels de conversión numérica.
- Búsqueda memética asistida: se usa como generador de candidatos baratos dentro de la búsqueda local memética, aportando diversidad de propuestas que el verificador filtra; la ablación muestra que el pipeline completo alcanza 14/8 frente al incumbent 18/12.
- Compilación JIT en el borde: al ocupar 7,67 MB en INT8 y caber en L2 de una Arc Pro B70, puede desplegarse junto al compilador en la propia GPU para proponer kernels sin salir del dispositivo.
- Exploración de espacio de diseño de ISA: el modelo de coste para `pvc`, `bmg-g21`, `bmg-g31` y `cri` permite evaluar propuestas contra varios targets antes de emitir ISA final con `icpx`.
- Generación de contramuestras para CEGIS: integrado en el bucle CEGIS, produce candidatos que el verificador refuta y que alimentan el refinamiento iterativo (5-23 contramuestras añadidas en la ablación completa).
- Investigación en modelos pequeños con QAT: sirve como banco de pruebas reproducible para estudiar transformers looped-block de menos de 8M parámetros con cuantización INT8 y gramática cerrada.

## Benchmarks y rendimiento

Los datos de la model card son de ablación sobre tareas concretas, no benchmarks estándar de LLM. Se presentan tal cual:

| Configuracion | Tarea H5 (sg_top2_sum_sg32) | Contramuestras CEGIS |
|---|---|---|
| Incumbent | 18 coste / 12 ops vivas | — |
| Solo politica | 18/12 (3 semillas) | 0 |
| Solo memetica | 15/9 (3 semillas) | 0-1 |
| Completa (politica + memetica + ExIt + CEGIS) | 15/9, 16/10, 14/8 | 5-23 |

En `H1_mag` (`mxfp4_e2m1_bf16_mag`) y `H2_mag` (`deepseek_encode_fp4_mag`), la búsqueda redujo el coste de IR de 37 a 30 con 0 discrepancias sobre las 2^32 entradas FP32 en verificaciones exhaustivas en CPU estricta y GPU B70; los recuentos de instrucciones ISA finales con `icpx` se mantuvieron en 32/27/24 para `pvc`/`bmg-g31`/`cri`. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB para inferencia; los pesos INT8 ocupan 7,67 MB y los FP32 unos 30,5 MB, por lo que el cuello de botella es la SRAM L2, no la VRAM.
- GPU recomendadas: Intel Arc Pro B70 (plataforma de desarrollo declarada) y otras GPU Intel Xe2 con soporte SYCL/ESIMD; el motor INT8 está pensado para residir en L2.
- Cabe en GPU de consumo: sí, cualquier GPU con suficiente memoria para el runtime; el requisito real es soporte SYCL/ESIMD para el slab INT8.
- Opciones de despliegue: backend PyTorch (`--backend torch`) mediante el repositorio `riceharvest/simt-superopt`; motor ESIMD propio para el slab INT8.
- Latencia y throughput: no disponibles; la model card no publica cifras de latencia ni de rollouts por segundo.

## Comparativa con modelos similares

No disponible. No se conocen en la información proporcionada modelos comparables de superoptimización con arquitectura looped-block y vocabulario de gramática cerrada de 72 operaciones para Intel Xe2.

## Limitaciones y advertencias

- No es un LLM de texto-a-SYCL: solo opera sobre la gramática cerrada de 256 tokens y requiere la máscara gramatical y el emisor del repositorio companion.
- Sin el verificador y el bucle de búsqueda, las propuestas del modelo no son kernels válidos ni verificados.
- Sesgos conocidos: no documentados; al entrenarse con datos sintéticos (16.656 pares, 130 buckets) puede sobrerrepresentar patrones presentes en ese corpus.
- Riesgo de alucinación: el modelo puede proponer secuencias sintácticamente válidas pero semánticamente incorrectas; el verificador es obligatorio.
- Limitaciones de contexto: 320 tokens máximo, suficiente para la IR de 72 operaciones pero no para otras tareas.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero la licencia no cubre el repositorio companion ni las herramientas externas; verificar sus términos por separado.
- Caveat de producción: el modelo está validado en tareas de ablación concretas (`H1_mag`, `H2_mag`, `H5`); su generalización a otras operaciones o targets no está demostrada en la información disponible.
- El tag `quantized` y el slab INT8 requieren el motor ESIMD; el uso con PyTorch emplea los pesos FP32.

## Enlaces

- Hugging Face: https://huggingface.co/darioooooo0o/simt-superopt-v3c
- Repositorio companion: https://github.com/riceharvest/simt-superopt

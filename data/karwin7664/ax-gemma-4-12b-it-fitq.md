# karwin7664/AX-Gemma-4-12B-it-FITQ

## Resumen

AX-Gemma-4-12B-it-FITQ es una conversión cuantizada en formato GGUF del modelo google/gemma-4-12B-it, publicada por el usuario karwin7664 (ecosistema AmpereXceed/CUDAXceed). El modelo mantiene la arquitectura original de Gemma 4 en su variante instruct de 12B (11.907.350.320 parámetros según metadatos del Hub) y ofrece pesos cuantizados con el esquema propietario FITQ (FITQ_T4 a ~4,13 bpw y FITQ_T5 a ~5,13 bpw).

Resulta relevante porque reduce el peso en VRAM hasta 5,73 GiB (FITQ_T4), permitiendo ejecutar un modelo de ~12B en tarjetas consumer de 12 GB como la RTX 3060, junto con un drafter de decodificación especulativa (DFlash, bloque de 16, 5 capas) de 358 MiB. El autor reporta verificaciones de integridad y benchmarks en silicio real sobre V100 16 GB con decodificación especulativa sin pérdida.

La versión es del 21 de diciembre de 2026 (actualizada el 28 del mismo mes) y acumula 3.581 descargas en el Hub. La librería de inferencia es amperexceed-dense (`axd`), un motor propio, no los runners estándar como llama.cpp o vLLM.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivada de Gemma 4); cuantización FITQ con decodificación especulativa DFlash |
| Parámetros totales | 11.907.350.320 (metadatos del Hub) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | FITQ_T4 (~4,13 bpw, SQNR 21,59 dB) y FITQ_T5 (~5,13 bpw, SQNR 26,92 dB); drafter DFlash en FITQ_T4 |
| Idiomas soportados | No disponibles (el autor verifica generación coherente en inglés y coreano) |
| Licencia | Gemma (licencia propietaria de Google para la familia Gemma) |
| Formato de pesos | GGUF (pesos nativos para el motor `axd`) |

## Arquitectura y entrenamiento

El modelo subyacente google/gemma-4-12B-it es un transformer denso de aproximadamente 11,9 mil millones de parámetros, ajustado para instrucciones. Esta publicación no entrena desde cero: convierte pesos del modelo base mediante el cuantizador FITQ 1.0 / FITQ-128 (repositorio fitq-Volta), un esquema de cuantización trellis que produce los formatos FITQ_T4 y FITQ_T5 con los SQNR indicados (21,59 dB y 26,92 dB respectivamente).

La innovación técnica destacada es el empaquetado de un drafter de decodificación especulativa z-lab/gemma4-12B-it-DFlash: un modelo de 5 capas con bloque de 16 tokens (B=16) cuantizado también en FITQ_T4. Este drafter se usa en inferencia especulativa con verificación sin pérdida (lossless), reportando una aceptación media E[τ] de 7,08 en el conjunto sparkDash EN Code con temperatura 0,0. No se detalla la composición del dataset de entrenamiento del modelo base ni si hubo RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de texto e instrucciones en inglés y coreano (verificado por el autor en hardware físico).
- Decodificación especulativa integrada mediante el drafter DFlash incluido en el repositorio.
- Ejecución exclusivamente mediante el motor AmpereXceed-Dense (`axd`) o sus bifurcaciones arquitectónicas (VoltaXceed-Dense, TuringXceed-Dense, AdaXceed-Dense, HopperXceed-Dense, BlackwellXceed-Dense y CUDAXceed).
- Soporte declarado de regiones de ejecución CUDA para GPUs desde `sm_61` hasta `sm_121a` en el ecosistema CUDAXceed.
- Capacidad de inferencia con comprobación de integridad mediante `SHA256SUMS.txt`.
- Tool calling, razonamiento multi-paso, visión o modo de pensamiento: no confirmados en la información disponible para esta conversión concreta.

## Casos de uso

- Despliegue en estaciones de trabajo con GPU consumer de 12 GB: FITQ_T4 ocupa 5,73 GiB + 358 MiB del drafter (~597 MiB de VRAM total del drafter según la tabla), por lo que cabe en una RTX 3060 12 GB o una RTX 3090 24 GB con margen para el contexto.
- Generación de código en producción en inglés: el benchmark del autor sobre sparkDash EN Code reporta 277,06 tok/s en una V100 16 GB con FITQ_T4 + DFlash a temperatura 0,0, cifra adecuada para tareas de autocompletado y agentes de código.
- Procesamiento de texto en coreano: el conjunto sparkDash-KO Prose alcanza 74,32 tok/s en V100 16 GB con E[τ]=1,90; viable para generación de documentos y resúmenes en coreano.
- Auditoría y reproducción reproducible: los checksums SHA256SUMS y la verificación end-to-end en GPU permiten desplegar en entornos regulados con trazabilidad de artefactos.
- Servidores de inferencia en GPUs Ampere (A100, CMP 170HX, RTX 30): la bifurcación AmpereXceed-Dense (`sm_80/86`) está marcada como soporte nativo primario.
- Migración de servidores Volta heredados (V100 16 GB): VoltaXceed-Dense (`sm_70`) está clasificado como bifurcación primaria nativa, facilitando reutilizar hardware antiguo con la combinación FITQ + DFlash.
- Evaluación comparativa de códigos cuantizados en investigación: los dos niveles (T4 a 4,13 bpw y T5 a 5,13 bpw) con SQNR medidos permiten estudiar la relación entre bits por peso y calidad de salida.

## Benchmarks y rendimiento

| Configuración | Suite | Temp. | Throughput (tok/s) | Notas |
|---|---|---:|---:|---|
| V100 16 GB · FITQ_T4 + DFlash | sparkDash EN Code | 0,0 | 277,06 | E[τ]=7,08, sin pérdida |
| V100 16 GB · FITQ_T4 + DFlash | sparkDash-KO Prose | 0,0 | 74,32 | E[τ]=1,90, sin pérdida |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Las cifras anteriores son medidas de throughput del autor en su propio conjunto, no comparables directamente con evaluaciones académicas.

## Requisitos de hardware

- VRAM estimada para inferencia: FITQ_T4 requiere 5,73 GiB de pesos + ~597 MiB del drafter DFlash (358 MiB de fichero); FITQ_T5 requiere 7,12 GiB de pesos, sin drafter indicado en la tabla.
- GPUs recomendadas por el autor: RTX 3060 12 GB y RTX 3090 24 GB como objetivo para FITQ_T4/T5; V100 16 GB validado con benchmarks reales.
- Soporte en GPUs Ampere: A100, CMP 170HX, RTX 30 mediante AmpereXceed-Dense; H100/H200/GH200 mediante HopperXceed-Dense; B200/RTX 50 mediante BlackwellXceed-Dense.
- GPUs consumer: cabe completo en VRAM en RTX 3060 12 GB y superiores; no se indica opción de descarga parcial en RAM.
- Opciones de despliegue: motor propio `axd` (AmpereXceed-Dense) con comando `axd serve --model ... --drafter ...`; no se ha confirmado compatibilidad con llama.cpp, vLLM, Ollama ni TGI.
- Latencia y throughput: 277,06 tok/s en código EN y 74,32 tok/s en prosa KO sobre V100 16 GB, temperatura 0,0, mejor de 3 ejecuciones.

## Comparativa con modelos similares

| Aspecto | AX-Gemma-4-12B-it-FITQ (T4) | Gemma 4 12B IT original | Versiones GGUF estándar (Q4_K_M) |
|---|---|---|---|
| Parámetros | 11.907.350.320 | 11.907.350.320 | ~11,9B |
| Peso en disco | 5,73 GiB | ~24 GB (bf16 estimado) | ~7 GB (estimado típico) |
| Cuantización | FITQ_T4 (4,13 bpw) | bf16/fp16 | Q4_K_M (~4,5 bpw) |
| Decodificación especulativa | Sí, drafter DFlash incluido (358 MiB) | No incluida | No incluida |
| Motor de inferencia | `axd` / CUDAXceed | Transformers / otros | llama.cpp, Ollama |
| Licencia | Gemma | Gemma | Gemma |
| Datos de calidad | SQNR 21,59 dB | N/A | No disponible en la información |

No se dispone de datos de otros modelos de la misma categoría en la información proporcionada para ampliar la comparativa.

## Limitaciones y advertencias

- Cuantización agresiva: FITQ_T4 a 4,13 bpw con SQNR 21,59 dB implica degradación medible frente al bf16; el autor recomienda FITQ_T5 para escenarios «near-lossless» (SQNR 26,92 dB).
- Motor propietario: la librería amperexceed-dense no es estándar; el uso requiere compilar CUDAXceed o una bifurcación arquitectónica, lo que limita la portabilidad a ecosistemas habituales (vLLM, llama.cpp, Ollama, TGI).
- Idiomas: la model card solo verifica inglés y coreano; el soporte multilingüe del modelo base no está documentado en esta publicación.
- Contexto: no se indica la longitud de contexto soportada; los casos de uso con ventanas largas no se pueden dimensionar con los datos disponibles.
- Riesgo de alucinación: como cualquier modelo de 12B, no se reportan tasas de alucinación ni filtración de seguridad.
- Licencia Gemma: impone restricciones propias de uso aceptable y redistribución; no es una licencia open source permisiva, y conviene revisar los términos de Google antes de uso comercial.
- Verificación del autor: los benchmarks y la integridad proceden del propio autor (karwin7664), no de terceros independientes; 0 likes y 3.581 descargas en el momento de la consulta.
- Efecto del drafter DFlash: la aceptación E[τ] cae de 7,08 en código a 1,90 en prosa KO, lo que reduce drásticamente la aceleración en textos no estructurados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/karwin7664/AX-Gemma-4-12B-it-FITQ
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Drafter DFlash: https://huggingface.co/z-lab/gemma4-12B-it-DFlash
- Motor unificado CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Bifurcación AmpereXceed-Dense: https://github.com/wjsghk7664/AmpereXceed-Dense
- Simulador y configuración GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks del motor: https://github.com/wjsghk7664/CUDAXceed/discussions
- Cuantizador FITQ: https://github.com/wjsghk7664/fitq-Volta
- Perfil en X (antes Twitter): https://x.com/CudaXceed

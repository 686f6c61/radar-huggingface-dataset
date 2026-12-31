# enver/rootformer-native-r1h-and-mustasfa-wsp

## Resumen

Rootformer es una familia de transformers nativos de morfología árabe desarrollada por Enver (WyreSup Research) y publicada el 28 de diciembre de 2026. Propone dos contribuciones técnicas: una variante de atención denominada R1H/R1H_v2 (root-attention residual no restrictiva) que inyecta dos flujos residuales causales de baja dimensión (raíz jaliliana de 128 dimensiones y sintaxis basra de 64 dimensiones) sin sacrificar la atención global completa, y una técnica de compilación analítica en espacio de pesos (LoopedWSP) que genera redes transformer con muy pocos pesos no nulos.

El modelo resuelve un problema concreto en procesamiento del árabe clásico: verificar citas textuales del Corán y de fuentes clásicas indexadas (al-Mustaṣfā) con fidelidad literal, en lugar de medir alucinación factual abierta. Se publican checkpoints promovidos de 117,4M y 321,9M parámetros, junto con la arquitectura de 46,4M del barrido de escalado.

Es relevante ahora porque aborda la atención morfológica árabe sin coste cuadrático ni máscaras 4D, manteniendo un único kernel de FlashAttention-2, y libera con licencia Apache 2.0 todos los artefactos de evaluación, scripts de verificación y digests SHA-256 para auditoría externa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer nativo sin BPE (RootformerNative), atención R1H/R1H_v2 con dos flujos residuales causales de baja dimensión; incluye variantes LoopedWSP compiladas en espacio de pesos |
| Parametros totales | 46,4M / 117,4M / 321,9M segun escala publicada |
| Parametros activos | No es MoE; no disponible |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | arabigo (ar), inglés (en) |
| Licencia | apache-2.0 |
| Formato de pesos | No disponible (el repo publica checkpoints; tamano total del repo 3,5 GB) |

## Arquitectura y entrenamiento

RootformerNative es un transformer que evita la tokenización BPE y opera sobre una representación morfológica del árabe. La atención R1H preserva la atención léxica global completa en todas las cabezas dentro de una única llamada a FlashAttention-2, sin máscaras 4D ni VRAM extra, e inyecta de forma estrictamente causal dos flujos residuales de rango bajo en las dos mitades de cabezas: una corriente compositiva de raíz jaliliana (`d_sem=128`, sin tabla `waḍʿ` por raíz) y una corriente sintáctica de *ʿĀmil* basra (`d_syn=64`). R1H_v2 añade una lectura de la última capa con menos de 25K parámetros que propaga el flujo de raíz hacia las cabezas de cadena radical y de puntero. La abolición Pure-Root (R1G) confirmó que conservar proyecciones léxicas globales dentro de las cabezas de raíz (R1H) mejora en -0,00610 bpb en `test_q120` frente a particionar cabezas.

El entrenamiento se realizó estrictamente con 1,00 época sobre datos descontaminados e idénticos entre brazos, con controles de paridad de parámetros del +0,0057% al +0,0114%. Los conjuntos de entrenamiento crecen con la escala: 80.000 documentos únicos en 46,4M, 128.000 (27.558.818 eventos) en 117,4M y 192.000 (38.878.653 eventos) en 321,9M. No se indica el número total de tokens de entrenamiento ni si hubo RLHF o DPO. La segunda línea de trabajo, LoopedWSP, compila procedimientos simbólicos de decisión en redes transformer en bucle con 73 y 1.195 pesos núcleo no nulos. El informe técnico incluye 6 figuras y script de replicación.

## Capacidades

- Modelado de lenguaje autoregresivo en árabe clásico y moderno, con representación morfológica radical explícita.
- Verificación de citas textuales del Corán y de fuentes clásicas indexadas (al-Mustaṣfā) mediante decodificación y predicción de cadena radical y puntero.
- Razonamiento simbólico formal en las variantes LoopedWSP compiladas en espacio de pesos.
- Capacidad bilingüe árabe-inglés según los idiomas declarados.
- No se declara soporte de tool calling, function calling, visión, audio ni modo thinking en la información disponible.
- No se declara soporte multilingüe más allá de árabe e inglés.

## Casos de uso

- Verificación de citas coránicas en producción editorial: el modelo predice cadena radical y puntero sobre el texto citado y permite descartar citas mal transcritas o atribuidas antes de publicación, gracias al flujo de raíz jaliliana de 128 dimensiones.
- Búsqueda morfológica en corpus clásicos: la representación radical explícita permite recuperar variantes flexionadas de una misma raíz sin depender de un tokenizador BPE.
- Detección de citas fuera de vocabulario en manuscritos digitalizados: la evaluación `q120_rad_nll` mide la verosimilitud radical de cada cita, útil como señal de alarma en procesos OCR.
- Analítica sintáctica *ʿĀmil*-basra en aplicaciones de análisis gramatical, con la corriente sintáctica de 64 dimensiones integrada en las cabezas de atención.
- Pruebas de replicación académica: el repositorio incluye `verify_and_replicate.py` y `audit_paper_zero_hallucination.py` para reproducir cada cifra reportada con los bundles de evaluación.
- Investigación sobre atención morfológica sin máscaras 4D: reutilizable como base para tareas árabes con restricciones de VRAM donde la atención global completa debe mantenerse.
- Asistencia a reediciones de textos clásicos: comparación frugal de `test_big_bpb` y `test_q120_bpb` contra el control B0 para medir ganancia de enrutado atencional.

## Benchmarks y rendimiento

Los datos reportados por el autor en la model card, comparando R1H/R1H_v2 contra el control B0_SelfAttn con paridad de parámetros y 1,00 época, son los siguientes:

| Escala / Variante | `val_bpb` Δ (IC 95%) | `test_big_bpb` Δ (IC 95%) | `test_q120_bpb` Δ (IC 95%) | `q120_rad_nll` Δ (nats) | `B4c` | Gates |
|---|---|---|---|---|---|---|
| 46,4M R1H | -0,00483 [-0,00712; -0,00259] | -0,00532 [-0,00763; -0,00317] | -0,00534 [-0,00683; -0,00384] | +0,1437 (regresión) | +0,0135 | 8/10 |
| 117,4M R1H | -0,00416 [-0,00623; -0,00212] | -0,00768 [-0,01061; -0,00485] | -0,00320 [-0,00453; -0,00189] | +0,0961 (regresión) | +0,0215 | 10/10 |
| 321,9M R1H_v2 | -0,00330 [-0,00591; -0,00089] | -0,00552 [-0,00901; -0,00222] | +0,00064 [-0,00067; +0,00192] (empate) | -0,0388 (recuperada) | +0,0234 | 9/10 |

Otros datos publicados: la ganancia de convergencia en tiempo reloj a 117,4M es de hasta un 17% hasta alcanzar la pérdida final `test_big` del control B0 (1.576,9 s frente a 1.898,6 s), con AUC favorable en 6/6 celdas split×seed. En 321,9M, la predicción de cadena `q120_chain` mejora -0,1087 nats y la condición `G78_R1HV2_BEATS_B0_TEST_Q120` se reporta como fallida por empate estadístico en `test_q120_bpb`. La ratio de pasos por VRAM es de 1,093× (eager, 4,79 GB) en 46,4M, 1,0361× (6,62 GB) en 117,4M y 1,0668× (13,46 GB) en 321,9M. La suite de 240 sondas de evaluación de citas árabes clásicas y su juez basado en reglas son de autoría del autor y miden fidelidad literal, no alucinación factual abierta.

## Requisitos de hardware

- VRAM de inferencia no medida de forma directa; los datos de entrenamiento indican 4,79 GB (46,4M, modo eager), 6,62 GB (117,4M) y 13,46 GB (321,9M).
- Por escala, el checkpoint de 321,9M cabe en una RTX 4090 (24 GB) en precisión de entrenamiento registrada; el de 117,4M cabe en GPU de 8-12 GB según cuantización no especificada.
- Se menciona uso de FlashAttention-2, lo que requiere GPU Ampere o posterior; no se listan GPUs recomendadas de referencia (A100, H100) en la información disponible.
- No se indican opciones de despliegue (vLLM, llama.cpp, Ollama, TGI) ni formatos GGUF; solo se publican checkpoints y scripts de verificación Python.
- Latencia y throughput de inferencia: no disponibles. El dato de pared de entrenamiento a 117,4M es de 1.576,9 s frente a 1.898,6 s del control B0.

## Comparativa con modelos similares

No se han publicado comparativas externas en la información disponible. El único baseline directo es el control del propio autor (`B0_SelfAttn`), un transformer RootformerNative sin BPE con paridad de parámetros (diferencia entre +0,0057% y +0,0114%) y el mismo presupuesto de una época. El texto cita arquitecturas relacionadas con la atención morfológica árabe y con la compilación analítica de transformers (Tracr, Looped Transformers as Programmable Computers), pero sin cifras comparativas publicadas en esta model card.

| Modelo | Parámetros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| Rootformer 117,4M R1H | 117.448.266 | no disponible | apache-2.0 | publicado |
| Rootformer 321,9M R1H_v2 | 321.881.418 | no disponible | apache-2.0 | publicado |
| B0_SelfAttn (control del autor) | 117.434.862 (paridad) | no disponible | interna | resultado de referencia |

## Limitaciones y advertencias

- La métrica central, la suite de 240 sondas de evaluación de citas árabes clásicas y su juez basado en reglas son de autoría del propio autor y no han sido validadas por terceros.
- Los ganadores publicados respecto a B0 son diferencias de `bpb` pequeñas (-0,003 a -0,008) con controles de significación propios; no implican ventajas en tareas abiertas de razonamiento o generación.
- En 46,4M y 117,4M la predicción radical `q120_rad_nll` regresa (+0,1437 y +0,0961 nats) y solo se recupera a 321,9M con R1H_v2.
- En 321,9M la condición de gate `G78_R1HV2_BEATS_B0_TEST_Q120` falla por empate estadístico en `test_q120_bpb`; la condición `test_big` solo se cumple en 2/2 semillas y la validación favorece a B0.
- El modelo declara únicamente árabe e inglés; el rendimiento en árabe no clásico no se evalúa en la información disponible.
- No se reportan sesgos sociales, datos de preentrenamiento detallados ni proceso de alineación (RLHF/DPO) que mitigue alucinación.
- Los datos de parable `bpb`, VRAM y tiempo de entrenamiento pertainecen al modo y configuración reportados por el autor; no hay estimaciones de inferencia ni de cuantización publicadas.
- La licencia apache-2.0 permite uso comercial y redistribución con atribución; se debe consultar el aviso de licencia y los digests SHA-256 incluidos para verificar integridad.
- El repositorio no declara pipeline compatible ni stándar de inferencia; su uso como modelo conversacional o de agentes está por demostrar.

## Enlaces

- Hugging Face: https://huggingface.co/enver/rootformer-native-r1h-and-mustasfa-wsp
- Informe técnico (PDF): ./Rootformer_Technical_Report_2026.pdf
- Fuente LaTeX + BibTeX: ./paper.tex, ./references.bib
- Script de replicación: ./verify_and_replicate.py
- Script de auditoría: ./audit_paper_zero_hallucination.py
- Figuras: ./figures/fig1_architecture_overview.png, ./figures/fig2_3point_scaling_law.png, ./figures/fig3_wall_clock_trajectories.png, ./figures/fig4_per_doc_bootstrap_distributions.png

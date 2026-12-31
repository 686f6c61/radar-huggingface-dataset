# CodeIsAbstract/PaniniGraph-70M

## Resumen

PaniniGraph-70M es un modelo neuro-simbolico de CodeIsAbstract orientado al análisis morfosintáctico y de dependencias del sánscrito (código de idioma `sa`) bajo el marco de la gramática paniniana (Ashtadhyayi). El repositorio mantiene dos líneas de modelo aisladas por versión: `v7.5.1`, un scorer de "yogyata" y coherencia de subcláusulas de 27.150.755 parámetros con invarianza de orden demostrada a nivel de bit, y `v6.0`, un parser monolítico dual de 87,67 millones de parámetros conservado sin cambios.

La línea `v7.5.1` exporta pesos en ONNX con cuantización INT8 (`34,54 MB`) y Web-INT8 (`43,68 MB`, 37 operaciones, sin `DequantizeLinear`), diseñada para ejecución en navegador vía WebGPU, con latencia declarada de 0,710 ms para una Kriya y 1,651 ms para tres Kriya en CPU. El modelo resuelve la asignación de roles semánticos (karaka), la formación de compuestos (samasa) y el reordenamiento de dependencias entre cláusulas, con contrato fijo de 28 entradas y 6 salidas.

Es relevante ahora porque propone una alternativa determinista y de muy baja huella a los modelos de lenguaje generales para tareas de análisis lingüístico simbólico: mantiene paridad exacta entre FP32, INT8 y Web-INT8 (divergencia de 0,0 pp en RAW) y tolerancia verificada a la pérdida de vocabulario (`<UNK>`) del 30 %, con una caída máxima del 0,579 %.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal neuro-simbolica de orden invariante (sin codificaciones posicionales); tabla de contrato de 28 entradas / 6 salidas con embedding léxico compartido `E_lex` y 3 cabezas: `yogyata_kriya_arg`, `samarthya_mod_pair` y `subclause_reranker` |
| Parametros totales | 27.150.755 (v7.5.1); 87,67 millones (linea v6.0) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (mecanismo de grafo de dependencias, no ventana de contexto textual) |
| Tipos de cuantizacion | FP32 (referencia), INT8 (Gather FP16 + Group-32 W8A32), Web-INT8 |
| Idiomas soportados | sánscrito (`sa`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`paninigraph_v7_yogyata_*.onnx`, `paninigraph_70m_*.onnx`); librería declarada: PyTorch |

## Arquitectura y entrenamiento

La línea `v7.5.1` se describe explícitamente como matemáticamente invariante al orden: la permutación de entradas produce una diferencia máxima de `0.00e+00` a nivel de bits (`onnx_max_perm_diff`). No emplea codificaciones posicionales en ninguna parte de la red. El contrato de diseño está congelado desde `v7.0` hasta `v7.5.1`: 28 entradas y 6 salidas repartidas en un embedding léxico compartido `E_lex` y tres cabezas —`yogyata_kriya_arg` (H1), `samarthya_mod_pair` (H2) y `subclause_reranker` (H3)—, con un espacio de etiquetas de relación modal de 12 clases (`MOD_REL_LABELS`).

La versión `v7.5.1` incorpora el seguimiento de incidencias `ISSUE-0001` a `ISSUE-0005`, incluyendo un `Bahuvrihi` estructural bajo `2.2.24`, dropout de palabras con `<UNK>` y una puerta denominada `Gate V7.5-OOV`, además de una retícula de sombras entre categorías gramaticales, un Mahavakya de un solo vakya (Ramayana 1.1.3) y emparejamiento de adjetivos 2x2 con valencia Ashtadhyayi. La línea `v6.0` es un parser dual ONNX monolítico con un módulo CKY para samasa (`91,71 MB` principal INT8 + `22,81 MB` samasa INT8). El dataset citado es `CodeIsAbstract/PaniniGraph-Vakya`. No se informa del número de tokens de entrenamiento, de la composición del dataset ni de si se aplicó RLHF o DPO; el vocabulario ontológico auditado comprende 28.305 raíces con 403/403 entradas puras.

## Capacidades

- Análisis morfológico del sánscrito: morfología de superficies y raíces dentro del vocabulario ontológico auditado (28.305 raíces).
- Análisis de dependencias y karaka: asignación de roles paninianos mediante la cabeza `yogyata_kriya_arg`.
- Formación de compuestos (samasa): módulo CKY dedicado en la línea `v6.0` y emparejamiento estructural de Bahuvrihi en `v7.5.1`.
- Reconstrucción de la cadena de anhelo compartida (Akanksha DAG) y detección de ciclos en el grafo de dependencias (0 ciclos en 300 pruebas adversarias).
- Reordenamiento de subcláusulas con un reranker específico (`subclause_reranker`, H3).
- Invariante al orden de presentación de la entrada, lo que permite reordenar tokens sin degradación.
- Robustez a vocabulario fuera de dominio: caída máxima de 0,579 % con un 30 % de raíces enmascaradas como `<UNK>`.
- Emparejamiento de adjetivos y valencia Ashtadhyayi.
- Despliegue en navegador mediante WebGPU con pesos Web-INT8.
- Capacidades generativas, tool calling, agentes y multimodalidad: no se declaran; el modelo es un scorer/parser, no un generador de texto.

## Casos de uso

- Lematización y etiquetado morfosintáctico de corpus védicos y clásicos: el modelo procesa raíces sánscritas y su morfología con paridad exacta entre FP32 e INT8, lo que permite procesar grandes corpus en una única pasada de CPU sin deriva numérica por cuantización.
- Análisis de dependencias para edición crítica de textos: la cabeza `yogyata_kriya_arg` asigna roles karaka, y el reranker de subcláusulas reconstruye la estructura de oraciones compuestas, como se demuestra en el Ramayana 1.1.3 reducido a un único vakya con 20 nodos y 20 aristas.
- Segmentación de compuestos (samasa) en glosarios y diccionarios: el módulo CKY y el emparejamiento de Bahuvrihi estructural permiten descomponer compuestos largos en componentes significativos, útil para construir lemas compuestos en fuentes lexicográficas.
- Integración de analizador de sánscrito en aplicaciones web educativas: los pesos Web-INT8 de `43,68 MB` y 37 operaciones son aptos para WebGPU en el navegador, con latencias de 0,748 ms (1 Kriya) y 1,639 ms (3 Kriya), adecuadas para análisis interactivo mientras el usuario lee.
- Evaluación automática de traducciones y ejercicios de sánscrito: dado que el modelo puntúa coherencia entre subcláusulas e invarianza al orden, puede comparar un texto candidato con una referencia estructural y emitir una medida de ajuste.
- Procesamiento por lotes en flujos de redacción doctrinal y filológica: el modelo no necesita GPU de gama alta (INT8 de 34,54 MB) y mantiene exactitud idéntica en CPU y Web-INT8, lo que permite empaquetarlo en pipelines de corrección de manuscritos digitalizados.
- Análisis de texto con vocabulario incompleto: en documentos con abreviaturas o formas corruptas, el modelo resiste un 30 % de raíces marcadas como desconocidas con una caída inferior al 0,6 %, lo que lo hace viable sobre corpus epigráficos parcialmente legibles.

## Benchmarks y rendimiento

Resultados declarados por el autor para `v7.5.1` en ONNX INT8 y Web-INT8 (tabla de la model card). No se proporcionan comparativas con modelos de terceros.

| Prueba | Objetivo | v7.5.1 INT8 (34,54 MB) | v7.5.1 Web-INT8 (43,68 MB) | Estado |
|---|---|---|---|---|
| Pureza ontológica | 100 % | 403/403 (100,0 %), 28.305 raíces | 403/403 (100,0 %) | PASS |
| `Gate V7.5-OOV` (enmascarado 30 % de raíces) | < 1,50 % de caída | 0,579 % máx. (H1:-0,44 %, H2:0,52 %, H3:0,58 %) | 0,560 % máx. (H1:-0,43 %, H2:0,56 %, H3:0,51 %) | PASS |
| Regresión gold `.ssl` (`ISSUE-0001..0004`) | 4/4 exacto | 4/4 PASS (LAS=1,0000, `vidyut_exact`) | 4/4 PASS | PASS |
| `ISSUE-0005` gold `.ssl` corregido | 6/6 exacto | 6/6 PASS (LAS=1,0000) | 6/6 PASS | PASS |
| Ramayana 1.1.3 singles-vakya | 1 vakya, 4 `ext:samuccaya` | 1 vakya (20 nodos, 20 aristas) | 1 vakya (20 nodos, 20 aristas) | PASS |
| Diferencia de permutación a nivel de bit | 0,0 | 0,00e+00 | 0,00e+00 | PASS |
| `disjoint_vocab_eval` canónico vs. barajado | >=90 %, 0,0 % caída | 90,18 % vs 90,18 % (0,0000 %) | 90,18 % vs 90,18 % | PASS |
| Auditoría 13 familias sin máscara (130 pruebas) | >=97 % RAW / 100 % FULL | 97,9 %/97,6 % RAW, 130/130 FULL | iguales, 0,0 pp de diferencia | PASS |
| Regresión en vivo de 204 permutaciones | 204/204 FULL | 204/204 FULL, 192/204 (94,1 %) RAW | iguales | PASS |
| Ashtadhyayi no visto + escalado 5-Kriya (52 pruebas) | 52/52 (100 %) | 52/52 FULL (49/52 RAW) | iguales | PASS |
| Suite OOV ciega y adversaria (42 pruebas) | 42/42 | 42/42 (0/300 ciclos DAG) | iguales | PASS |
| Paridad de cuantización (35/35 métricas) | <=0,30 % | 0,293 % de deriva máx. abs. | 0,066 % | PASS |

Puntuaciones adicionales: Val Composite 80,543 (H1 81,31 %, H2_att 87,18 %, H3 69,30 %). Latencia declarada: 0,710 ms (1 Kriya) y 1,651 ms (3 Kriya) en CPU para INT8; 0,748 ms y 1,639 ms para Web-INT8.

## Requisitos de hardware

- Inferencia en CPU: viable sin GPU; el paquete INT8 ocupa 34,54 MB y latencias sub-2 ms para 3 Kriya.
- GPU: innecesaria. No se especifican modelos mínimos como A100, H100 o RTX 4090.
- Navegador: Web-INT8 de 43,68 MB, ejecutable mediante WebGPU con 37 operaciones exactas y sin `DequantizeLinear`.
- Cabe en memoria de GPU de consumo por tamaño de peso (34–44 MB), aunque el despliegue previsto es CPU o WebGPU.
- Opciones de despliegue: ONNX Runtime y WebGPU en navegador. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: latencia contra reloj declarada arriba; no se informa throughput en tokens por segundo ni lotes.

## Comparativa con modelos similares

No se han publicado en la información disponible modelos comparables en la misma categoría (análisis de dependencias y karaka sánscrito paniniano). Los únicos modelos de referencia son las versiones anteriores del mismo proyecto, que el autor documenta como líneas aisladas:

| Modelo | Parametros | Licencia | Disponibilidad | Observaciones |
|---|---|---|---|---|
| PaniniGraph v7.5.1 | 27.150.755 | Apache 2.0 | Repositorio actual | Línea Yogyata, order-invariant, INT8/Web-INT8 |
| PaniniGraph-70M v6.0 | 87,67 millones | Apache 2.0 | Etiqueta inmutable `v6.0` | Parser dual monolítico con módulo CKY de samasa |
| Modelos externos | no disponible | no disponible | no disponible | Sin comparativas publicadas en la información proporcionada |

## Limitaciones y advertencias

- Cobertura lingüística restringida al sánscrito (`sa`); no declara soporte de otros idiomas, incluido el castellano.
- No es un modelo generativo: carece de decoded de texto libre y de tool calling, por lo que no debería usarse como asistente conversacional.
- Las métricas son autoinformadas por el autor mediante scripts propios; no hay evaluación independiente ni comparativa de terceros.
- La etiqueta del repositorio dice `70M`, pero la línea activa declara 27.150.755 parámetros y la línea `v6.0` 87,67 millones: hay que atender a la versión concreta (`v7.5.1` frente a `v6.0`) y no al nombre del repositorio.
- Un 2,1 % de las pruebas RAW de la auditoría de 13 familias no alcanza acierto en formato RAW (97,9 %/97,6 %), por lo que la tolerancia de salida es necesaria en entornos de producción.
- El corpus de entrenamiento (`PaniniGraph-Vakya`) es pequeño y especializado; se desconoce su composición y sesgos.
- Riesgo de alucinación estructural en hechos fuera de la ontología: con vocabulario desconocido al 30 % la caída es baja, pero no nula (0,579 %).
- Licencia Apache 2.0: sin restricciones de uso comercial, pero sin garantías; conviene conservar avisos de atribución.
- El tamaño del repositorio (14,6 GB) supera con mucha diferencia el de artefactos ONNX individuales, por lo que el coste de almacenamiento y clonado es alto.
- No se informa de longitud de contexto porque el mecanismo no usa ventanas textuales; aplicarlo fuera de su contrato de grafo requeriría adaptación propia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/CodeIsAbstract/PaniniGraph-70M
- Contrato de diseño v7: `V7_DESIGN_CONFIRMATION.md` (en el repositorio)
- Informe técnico v7.5.1: `reports/v7.5.1/PANINIGRAPH_V7_5_1_TECHNICAL_REPORT.md` (en el repositorio)
- Archivos históricos de informes: `reports/v7.5/` a `reports/v7.0/` (en el repositorio)
- Dataset: CodeIsAbstract/PaniniGraph-Vakya
- Enlaces adicionales (papers, blogs, demos): no disponible en la información proporcionada.

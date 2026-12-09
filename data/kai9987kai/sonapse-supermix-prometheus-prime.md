# Kai9987kai/SONAPSE-SUPERMIX-PROMETHEUS-PRIME

## Resumen

SONAPSE-SUPERMIX-PROMETHEUS-PRIME es un artefacto de investigación publicado por Kai Piper (kai9987kai) que agrupa varios programas experimentales bajo una misma etiqueta: SONAPSE, SUPERMIX, PROMETHEUS-PRIME y PICO. No es un modelo de lenguaje de gran escala en el sentido convencional, sino una colección de cápsulas de inferencia de tamaño extremadamente reducido (desde 4 KB hasta 14,8 MB) orientadas a edge computing, junto con un manifiesto de sistema y checkpoints de referencia en PyTorch. La propuesta central es la compresión extrema de redes recurrentes (GRU) con cuantización selectiva INT4/INT8 y ejecución portable vía NumPy, C99 y WebAssembly.

El repositorio de Hugging Face tiene 0 descargas y 0 likes, un tamaño de 0.0 GB y fue creado en diciembre de 2026. La model card reporta resultados de benchmarks internos sobre tareas de control y percepción (dígitos, audio, cadenas de unidades, key-door, movimiento) obtenidos con un protocolo de aceptación preregistrado de 3 semillas, pero el propio autor advierte que las cifras no han sido replicadas de forma independiente. El runtime nativo de Windows distribuido en GitHub falló con un error de instrucción ilegal en dos pruebas sobre un Surface, por lo que no se incluye en el Hub.

La relevancia actual es acotada: se trata de un experimento de investigación sobre compresión neural y aprendizaje continuo, no de un modelo listo para producción ni de un LLM con contexto largo. No hay información sobre arquitectura transformer, número de parámetros en el sentido habitual ni ventana de contexto lingüístico.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Redes recurrentes (GRU) con grafting neural, alineamiento Procrustes y paging de especialistas; no es un transformer |
| Parámetros totales | No disponible (se reportan tamaños en bytes, no recuentos de parámetros) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de contexto lingüístico) |
| Tipos de cuantización | INT4, INT8 (sensibilidad por fila), INT2 documentado como resultado negativo |
| Idiomas soportados | Inglés (etiqueta `en` en la model card) |
| Licencia | Apache-2.0 (con atribución MIT para el runtime C99 de terceros) |
| Formato de pesos | `.pico`, `.pic2`, `.prompk`, `.npz`, `.json` (manifiesto) y checkpoints PyTorch |

## Arquitectura y entrenamiento

La arquitectura combina mecanismos de varios subproyectos: SONAPSE-PICO (redes recurrentes comprimidas), SONAPSE-PICO-ASCENT (grafting neural recurrente), SONAPSE-PLATONIC (alineamiento ortogonal mediante Procrustes), EgoConsensusWrapper (consenso tipo toro), controles ortográficos basados en WordNet y compresión por sensibilidad con escalado de filas en INT4/INT8. El sistema se organiza en "tiers" o cápsulas: PROMETHEUS-NANO-SUB5K (4.172 B en disco), NANO (5.704 B), MICRO-H40 (7.476 B), MICRO-ADAPTIVE (38.808 B), EDGE (514.624 B), CORE (2.828.032 B), EXTENDED (14.809.408 B) y ATLAS (manifiesto de sistema de 19.382.298 B). La variante EXTENDED usa un mecanismo de paging LRU con mmap sobre 12 expertos, con una tasa de acierto reportada del 80,95 % y una RAM residente activa de 8.343.700 B.

El entrenamiento se realizó sobre el dataset `Kai9987kai/supermix-dataproject`, con 38 configuraciones y 268.202 registros verificados (commit `6372cd07d98a`). Cada mecanismo candidato se evaluó bajo un protocolo de aceptación preregistrado de 3 semillas con presupuesto emparejado, gobernado por `EvidenceGuidedArchitectureController`. Se aceptaron tres mecanismos (M01 EGO_TORUS_CONSENSUS con +61,13 pp, M06 PROCRUSTES_NEURAL_GRAFT con +27,60 pp y M09 IMPORTANCE_REPLAY_CONTINUAL con +10,98 pp), dos quedaron como experimentales (M08 y M03) y cuatro fueron rechazados (M07, M04, M10 y M05). No se documenta el número de tokens de entrenamiento ni el uso de RLHF o DPO.

## Capacidades

- Inferencia de políticas de control y clasificación sobre observaciones numéricas de baja dimensión, con ejecución standalone sin PyTorch usando solo NumPy.
- Ejecución portable vía C99 (runtime empaquetado) y WebAssembly.
- Cuantización selectiva por sensibilidad: INT8 en `w_hh` e INT4 en `w_ih` en la variante MICRO-ADAPTIVE, con caída reportada de 0,0 pp entre condiciones limpias y ruidosas.
- Paging de especialistas con mmap y política LRU para la variante EXTENDED (12 expertos).
- Aprendizaje continuo con replay por importancia (M09) y grafting neural (M06).
- Tareas de percepción y control evaluadas: dígitos, audio, cadenas de unidades, key-door y movimiento.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (solo inglés declarado).
- Modo thinking, visión o audio como modalidades de entrada de alto nivel: no disponible; las tareas de "audio" y "dígitos" son benchmarks internos, no capacidades multimodales generales.

## Casos de uso

- Control en dispositivos de borde con memoria ultralimitada: las cápsulas NANO y MICRO (entre 4 KB y 43 KB residentes) permiten ejecutar políticas de control en microcontroladores o entornos embebidos donde no cabe un runtime de PyTorch, usando el runner NumPy o el runtime C99.
- Investigación en compresión neural: la jerarquía de tiers con métricas de capacidad por kilobyte (por ejemplo, 0,0982 cap/KB en NANO) sirve como banco de pruebas para estudiar la frontera entre tamaño y precisión en redes recurrentes cuantizadas.
- Estudio de cuantización extrema: el resultado negativo documentado en INT2 (colapso del 1,56 % en limpio bajo feedback recurrente de 2 bits) es un punto de referencia útil para investigadores que exploran límites de cuantización.
- Despliegue en navegador vía WebAssembly: el archivo WASM incluido permite ejecutar la inferencia en un entorno web sin backend, adecuado para demos interactivas o prototipos de edge computing.
- Benchmarking de mecanismos de aprendizaje continuo: el ledger de aceptación con 3 semillas y presupuesto emparejado puede reutilizarse como plantilla metodológica para evaluar otros mecanismos de plasticidad o grafting.
- Experimentos de paging de especialistas: la variante EXTENDED con 12 expertos y LRU mmap (80,95 % de acierto) sirve para estudiar estrategias de memoria fuera de núcleo en modelos pequeños.
- Prototipado de percepción de bajo coste: las tareas de dígitos, audio y key-door reportadas (hasta 90,2 % en dígitos en CORE) pueden reproducirse como línea base en entornos de investigación con recursos mínimos.

## Benchmarks y rendimiento

Los datos disponibles son mediciones internas del autor, no replicadas de forma independiente. Se presentan por tier y por mecanismo.

| Tier | Tamaño en disco | RAM residente | Métrica reportada |
|---|---|---|---|
| NANO-SUB5K | 4.172 B | 4.764 B | 36,7 % limpio / 32,0 % ruidoso |
| NANO | 5.704 B | 6.720 B | 54,7 % limpio / 45,3 % ruidoso (0,0982 cap/KB) |
| MICRO-H40 | 7.476 B | 8.868 B | 64,8 % limpio / 52,3 % ruidoso |
| MICRO-ADAPTIVE | 38.808 B | 43.104 B | 57,8 % limpio y 57,8 % ruidoso (0,0 pp de caída) |
| EDGE | 514.624 B | Residente | 88,4 % dígitos, 81,1 % audio, 66,8 % cadenas, 54,0 % key-door |
| CORE | 2.828.032 B | Residente | 90,2 % dígitos, 80,0 % audio, 67,0 % cadenas, 56,8 % key-door |
| EXTENDED | 14.809.408 B | 8.343.700 B | 86,0 % dígitos, 82,4 % audio, 53,8 % movimiento (LRU 80,95 %) |

| Mecanismo | Baseline | Candidato | Delta | Semillas ganadas | Veredicto |
|---|---|---|---|---|---|
| M01 EGO_TORUS_CONSENSUS | 10,07 % | 71,20 % | +61,13 pp | 3/3 | Aceptado |
| M06 PROCRUSTES_NEURAL_GRAFT | 29,17 % | 56,77 % | +27,60 pp | 3/3 | Aceptado |
| M09 IMPORTANCE_REPLAY_CONTINUAL | 46,16 % | 57,14 % | +10,98 pp | 3/3 | Aceptado |
| M08 COUNTERFACTUAL_CREDIT | 19,33 % | 21,11 % | +1,78 pp | 2/3 | Experimental |
| M03 CONNECTOME_PRIOR | 49,24 % | 49,52 % | +0,29 pp | 2/3 | Experimental |
| M07 QLABS_DUST_LOCAL_PLASTICITY | 91,48 % | 90,74 % | -0,74 pp | 2/3 | Rechazado |
| M04 SPARSE_SPECIALIST_TETHER | 59,08 % | 57,62 % | -1,46 pp | 0/3 | Rechazado |
| M10 STRUCTURAL_REGENERATION | 50,48 % | 48,86 % | -1,62 pp | 0/3 | Rechazado |
| M05 FAST_WEIGHT_WORKING_MEMORY | 64,00 % | 50,38 % | -13,62 pp | 0/3 | Rechazado (2,18x latencia) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 50 MB para todas las cápsulas excepto ATLAS; la variante EXTENDED requiere unos 8,34 MB de RAM residente activa y 14,81 MB en disco.
- GPU recomendadas: no aplica; el diseño está orientado a CPU y entornos embebidos. Cualquier GPU moderna es sobredimensionada para estas cápsulas.
- Cabe en cualquier GPU de consumo y en microcontroladores con más de 50 KB de RAM para los tiers pequeños.
- Opciones de despliegue: runner NumPy standalone (`StandaloneGruRunner`), runtime C99 incluido en el repositorio de GitHub, archivo WebAssembly, y checkpoints PyTorch para la variante flagship.
- Latencia y throughput: no disponibles de forma agregada; se menciona un factor de 2,18x de latencia para el mecanismo M05 rechazado, pero no cifras absolutas.
- Advertencia: el runtime nativo de Windows del repositorio de GitHub produjo un error de instrucción ilegal en dos pruebas sobre un Surface y no se distribuye en el Hub.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (cápsulas recurrentes ultracuantizadas para edge computing) con parámetros, contexto y licencia documentados de forma equiparable. Las alternativas habituales en edge AI (TFLite Micro, ONNX Runtime, modelos TinyML) son runtimes o formatos, no modelos con los que establecer una comparación directa de rendimiento.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto libre ni mantiene conversaciones; las tareas evaluadas son de control y clasificación sobre observaciones numéricas.
- Las cifras de rendimiento son internas del autor y no han sido replicadas de forma independiente; el propio README lo indica explícitamente.
- El runtime nativo de Windows falló con error de instrucción ilegal en dos pruebas; solo se garantiza la ruta NumPy y el build C99 para el target del usuario.
- Repositorio con 0 descargas y 0 likes, creado y actualizado el mismo día: madurez y mantenimiento inciertos.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero las métricas reportadas deben tratarse con cautela por ausencia de replicación.
- Limitación de idioma: solo inglés declarado; sin capacidades multilingües documentadas.
- Resultado negativo documentado en INT2: colapso del 1,56 % en limpio bajo feedback recurrente de 2 bits, lo que acota el rango útil de cuantización.
- Licencia Apache-2.0 permite uso comercial, pero el runtime C99 de terceros requiere atribución MIT según `runtime_c99/LICENSE`; conviene revisar la cadena de atribuciones antes de redistribuir.
- El dataset de entrenamiento (`supermix-dataproject`) es propio del autor y no se detalla su composición ni procedencia más allá del recuento de registros.
- Ausencia de información sobre sesgos, composición lingüística y evaluación externa: no apto para producción sin validación propia.

## Enlaces

- Hugging Face: https://huggingface.co/Kai9987kai/SONAPSE-SUPERMIX-PROMETHEUS-PRIME
- Repositorio GitHub: https://github.com/kai9987kai/-SONAPSE-SUPERMIX-PROMETHEUS-PRIME
- Commit de referencia v0.1.0: https://github.com/kai9987kai/-SONAPSE-SUPERMIX-PROMETHEUS-PRIME/tree/34bf3788f42e1f1e776a4235c6fe925782c9e2b1
- Dataset: https://huggingface.co/datasets/Kai9987kai/supermix-dataproject
- Paper, blog o demo adicionales: no disponible

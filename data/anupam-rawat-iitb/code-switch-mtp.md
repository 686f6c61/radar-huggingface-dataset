# Anupam-Rawat-IITB/code-switch-mtp

## Resumen
`code-switch-mtp` es un proyecto de investigación de Anupam-Rawat-IITB que estudia cómo la predicción multi-token (MTP) se ve afectada por la fertilidad del tokenizador y por la complejidad morfológica. Para separar ambas variables, el trabajo romaniza el hindi (ITRANS, IAST, ISO) manteniendo las mismas palabras y gramática, de modo que cambia la fertilidad bajo el mismo tokenizador sin cambiar la morfología. Se construye sobre `meta-llama/Llama-3.2-1B` congelado, al que se añaden cabezas de borrador tipo Medusa/Hydra.

El repositorio no distribuye un modelo listo para uso directo, sino el código, configuraciones y mediciones de un estudio en dos fases: una primera de análisis de MTP y una segunda de decodificación especulativa lossless (draft-and-verify) sobre el backbone congelado. Los resultados publicados incluyen tokens por pasada del backbone (hasta 4), tasas de acierto del primer borrador por tipo de posición y aceleraciones end-to-end medidas en una GTX 1080 Ti.

Su relevancia actual reside en que cuantifica, con métricas nuevas como la tasa de completado de fronteras de palabra, dónde falla el borrado especulativo en hindi y en code-switching hindi-inglés, y en que demuestra que las cabezas dependientes y los objetivos del backbone superan a las cabezas MTP independientes. Los corpus y los checkpoints de las cabezas entrenadas no forman parte del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2 1B congelado) con cabezas de predicción multi-token (MTP) tipo Medusa-1 al estilo Medusa/Hydra |
| Parametros totales | No disponible (el backbone es Llama 3.2 1B; el tamaño de las cabezas de borrador no se indica) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Hindi (devanagari, ITRANS, IAST, ISO) e inglés |
| Licencia | No disponible en la ficha de Hugging Face; el backbone Llama 3.2 está bajo Llama 3.2 Community License (ver `NOTICE`) |
| Formato de pesos | No disponible (los checkpoints de las cabezas entrenadas no se incluyen en el repositorio) |

## Arquitectura y entrenamiento
El modelo parte de `meta-llama/Llama-3.2-1B` congelado y añade cabezas de predicción multi-token con dos variantes: cabezas independientes (MTP vanilla, estilo Medusa-1) y cabezas dependientes (estilo Hydra). En la fase 2 se usan además objetivos de entrenamiento procedentes del propio backbone (self-distillation al estilo Medusa-2 y Hydra++) y una lista corta de candidatos por frecuencia (4.352 tokens) inspirada en FR-Spec. Toda la decodificación especulativa es lossless: cada token borrador se verifica contra el modelo congelado, por lo que la salida coincide con la decodificación greedy.

Los datos de entrenamiento de las cabezas ascienden a 10 millones de tokens en los experimentos de la fase 2 (y 2,3 millones en el piloto de reponderación por grupos de palabras). El hindi proviene del split verificado de `ai4bharat/sangraha`, el inglés de `wikimedia/wikipedia` y el hindi romanizado mecanografiado por humanos de Dakshina. La romanización se realiza con ITRANS (y variantes IAST e ISO). La agrupación de palabras se aproxima con una lista de palabras de clase cerrada y se contrasta con el etiquetador Stanza para hindi (ambos coinciden en el 85 % de los inicios de palabra).

Un hallazgo técnico destacado es que la arquitectura de la fase 3 especificada originalmente (backbone congelado más bloques independientes por cabeza) produce una diferencia de BPB entre MTP y NTP de exactamente 0,000000 por construcción, verificado analíticamente y por ablación: el coste de MTP solo existe si hay capacidad entrenable compartida. Otro resultado es que los spans a nivel de byte son mucho más independientes que los subword (`D_indep` en k=3: 2,94 y 1,01 para byte frente a 8,7-10,8 en todas las condiciones subword), de forma consistente en hindi e inglés.

## Capacidades
- Generación de texto con el backbone Llama 3.2 1B en inglés y hindi (devanagari y tres romanizaciones).
- Decodificación especulativa lossless mediante cabezas de borrador MTP (hasta 4 tokens por pasada del backbone).
- Predicción multi-token con cabezas independientes o dependientes y verificación contra el backbone congelado.
- Medición de métricas de investigación: fertilidad del tokenizador, alineación de fronteras de palabra, entropía, `D_indep` y tasa de completado de fronteras.
- Análisis de puntos de cambio de código hindi-inglés en texto real.
- Segmentación en grupos de palabras mediante lista de clase cerrada o etiquetador Stanza.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso
- Investigación sobre tokenización y MTP: usar el repositorio para reproducir el análisis de cómo la fertilidad afecta a la predicción multi-token manteniendo fija la morfología, gracias a la romanización del hindi con ITRANS, IAST e ISO.
- Aceleración de inferencia en hindi: emplear las cabezas dependientes con objetivos del backbone sobre Llama 3.2 1B para obtener hasta 1,86x de velocidad end-to-end en devanagari con salida idéntica a greedy (48 de 48 documentos).
- Aceleración de inferencia en inglés: aplicar la misma pila de borradores para lograr 1,43x de velocidad con una lista corta de 4.352 tokens en una GTX 1080 Ti.
- Evaluación de estrategias de borrado especulativo: comparar cabezas independientes frente a dependientes, árboles de borrador y reponderaciones de pérdida usando los scripts de la fase 5 y las tablas de tokens por pasada.
- Estudio de code-switching hindi-inglés: analizar por qué el primer borrador acierta solo el 8 % al entrar en inglés y el 6 % al volver al hindi con una palabra de contenido, para diseñar mejores políticas de borrado en textos mixtos.
- Análisis lingüístico de grupos de palabras en lenguas índicas: usar la segmentación por grupos (postposiciones, auxiliares, partículas, verbos ligeros) para estudiar dónde se concentran los fallos del borrador y ajustar el entrenamiento en los inicios de grupo.
- Docencia y reproducción experimental: el repositorio incluye 91 pruebas unitarias, configuraciones YAML por fase y un informe detallado (`docs/REPORT.md`) útil para cursos o trabajos de fin de máster sobre decodificación especulativa.

## Benchmarks y rendimiento
Tokens por pasada del backbone (máximo 4), media de 3 semillas, 10 millones de tokens de entrenamiento:

| Borrador | Inglés | Devanagari | ITRANS | IAST | ISO |
|---|---|---|---|---|---|
| Cabezas independientes (MTP vanilla) | 1,33 | 1,69 | 1,43 | 1,59 | 1,65 |
| Cabezas dependientes | 1,66 | 2,09 | 1,68 | 1,85 | 1,90 |
| Cabezas dependientes, objetivos del backbone | 1,75 | 2,20 | 1,68 | 1,87 | 1,89 |

Velocidad end-to-end frente a decodificación greedy en una GTX 1080 Ti:
- Cabezas MTP vanilla: 0,83x en inglés y 1,08x en devanagari.
- Cabezas dependientes con objetivos del backbone y lista corta de 4.352 tokens: 1,43x en inglés y 1,86x en devanagari, con salida idéntica en 48 de 48 documentos.

Tasa de acierto del primer borrador en devanagari con cabezas dependientes y objetivos del backbone:
- 73 % dentro de una palabra, 76 % en una palabra funcional que continúa un grupo (postposición, auxiliar, partícula) y 36 % al inicio de un grupo nuevo.
- Con grupos de palabras de Stanza: 83 % en auxiliares, 77 % en postposiciones, 55 % en verbos ligeros, 33 % en el segundo nombre de un compuesto y 36 % en inicios de grupo.

En puntos de cambio hindi-inglés sobre texto real: 8 % de acierto al entrar en inglés, 43 % al volver al hindi con una palabra funcional y 6 % al volver con una palabra de contenido.

Otros resultados: `D_indep` en k=3 de 2,94 y 1,01 para spans de byte frente a 8,7-10,8 para todas las condiciones subword; la fertilidad no mueve `D_indep` dentro de un modelo (la identidad del modelo importó unas 20 veces más que el sistema de escritura); la reponderación de objetivos en inicios de grupo (pesos 0, 0,25 y 3 frente a 1; 2,3 millones de tokens; 2 semillas) reduce los tokens por pasada entre un 0,4 % y un 4,3 % en devanagari e ITRANS. No se publican resultados de benchmarks estándar como MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explícita; el backbone es Llama 3.2 1B, por lo que en fp16 ocuparía del orden de 2-3 GB más las cabezas de borrador, pero el tamaño de estas no se indica.
- GPU empleada en los experimentos: una GTX 1080 Ti, que confirma que el conjunto cabe en una GPU de consumo.
- GPU recomendadas: cualquier GPU con al menos ~4-6 GB de VRAM para el backbone en fp16; no se documentan pruebas en A100, H100 ni RTX 4090.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; el flujo es mediante los scripts del repositorio (`scripts/phase5_queue.sh`, `phase5_timing_all.sh`, etc.).
- Latencia y throughput: no se reportan valores absolutos de latencia o tokens por segundo; solo factores de aceleración relativos a greedy (0,83x a 1,86x) y tokens por pasada del backbone.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| code-switch-mtp | Backbone 1B + cabezas MTP (tamaño no disponible) | No disponible | Investigación de MTP y decodificación especulativa en hindi/inglés | No disponible (backbone bajo Llama 3.2 Community License) | Código y mediciones en Hugging Face; checkpoints no incluidos |
| Llama 3.2 1B (base) | 1B | No disponible en esta ficha | LLM decoder-only multilingüe | Llama 3.2 Community License | Pesos públicos en Hugging Face |
| Medusa-1 / Hydra (métodos de referencia) | Cabezas adicionales sobre backbone congelado | Depende del backbone | Decodificación especulativa con cabezas de borrador | Según implementación | Repositorios de código abierto |
| EAGLE-2 / Sequoia (métodos de referencia) | Depende del backbone | Depende del backbone | Borrado especulativo con árboles | Según implementación | Repositorios de código abierto |

## Limitaciones y advertencias
- El repositorio no publica pesos entrenados ni corpus; para reproducir los resultados hay que entrenar las cabezas desde cero con los scripts y datos indicados.
- Las hipótesis H2 (discontinuidad por cambio de sistema de escritura) y H3 (ambigüedad ortográfica) no quedaron resueltas según el propio informe.
- El acierto del primer borrador cae drásticamente en los cambios de código: 8 % al entrar en inglés y 6 % al volver al hindi con palabra de contenido, lo que limita la aceleración en texto mixto real.
- La aceleración end-to-end se midió solo en una GTX 1080 Ti; no hay datos en GPUs modernas con mayor ancho de banda de memoria.
- Las cabezas MTP vanilla pueden ralentizar la inferencia (0,83x en inglés) si no se usan cabezas dependientes con objetivos del backbone.
- La licencia del modelo no está declarada en la ficha de Hugging Face; el backbone Llama 3.2 impone la Llama 3.2 Community License, con restricciones de uso comercial que deben revisarse en `NOTICE`.
- El modelo está orientado a investigación y no se documentan salvaguardas, evaluación de sesgos ni riesgos de alucinación del backbone.
- La agrupación de palabras se aproxima con una lista de clase cerrada que coincide con Stanza en el 85 % de los inicios de palabra, por lo que los análisis basados en ella tienen ese margen de error.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Anupam-Rawat-IITB/code-switch-mtp
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B
- Informe del proyecto (referenciado en el repositorio): `docs/REPORT.md`
- Dataset hindi: `ai4bharat/sangraha` (split verificado)
- Dataset inglés: `wikimedia/wikipedia`
- Dataset de hindi romanizado: Dakshina
- Referencia sobre grupos de palabras: Karthika et al., "Semantically Cohesive Word Grouping in Indian Languages", arXiv 2501.03988
- No se han encontrado en la información disponible enlaces a papers, blogs, demos ni repositorios externos adicionales.

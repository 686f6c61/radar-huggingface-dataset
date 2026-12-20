# dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2-2b-vs8-12-16-probe

## Resumen

El modelo `semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2-2b-vs8-12-16-probe` es una rama experimental de investigación del tronco SR2-NP-L8-2B, desarrollado por dimitarpg13 dentro del proyecto SemSimula. Se trata de un modelo de lenguaje conservativo (*conservative language model*) basado en mecánica lagrangiana y potencial escalar, sin mecanismo de atención (*attention-free*) y con arquitectura no transformer de ocho capas y dimensión oculta 384. El modelo se entrena sobre OpenWebText (2,13 mil millones de tokens) y su propósito es estudiar si entrenar con un número variable de pasos de integración por secuencia (8, 12 y 16) corrige la deriva del tronco en la refinación por capas.

La rama parte del checkpoint del paso 75.000 del tronco y entrena 9.500 pasos adicionales hasta el paso 84.500, muestreando en cada paso del optimizador un número N de pasos de integración de {8, 12, 16} sobre el mismo tiempo total T = 8. El resultado principal es que la refinación por capas se repara: en el checkpoint final, 12, 16 y 24 pasos cuestan −0,027, −0,014 y +0,085 nats frente a 8 pasos, mientras el tronco a ese mismo paso paga 0,284, 0,717 y 2,288 nats. El coste al número de pasos entrenado (N = 8) es de +0,0247 nats sobre el tronco (aproximadamente un 2,5 % en perplejidad).

Es relevante ahora porque documenta un experimento pre-registrado de ablación de mecanismos con gradientes vivos, integrador exacto y presupuesto de tokens emparejado, dentro de una línea de investigación que explora alternativas a la atención y a los transformers mediante modelos de energía con geometría riemanniana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje conservativo no transformer, sin atención, con 8 capas y dimensión oculta 384; potencial gaussiano anisotrópico, espacio de Fock, integrador BAOAB y geometría riemanniana (métrica de Jacobi) |
| Parametros totales | no disponible (el nombre indica 2b, probablemente 2 mil millones de parámetros, pero no se especifica en la información) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (librería pytorch); tamaño del repositorio 0,9 GB |

## Arquitectura y entrenamiento

La arquitectura es un modelo de lenguaje conservativo (*conservative language model*) que sustituye la atención por un potencial escalar con dinámica lagrangiana. El núcleo tiene 8 capas y dimensión oculta 384, con potencial gaussiano anisotrópico, formulación en espacio de Fock, integrador exacto BAOAB (Baoab) y métrica de Jacobi sobre variedad riemanniana. El modelo es completamente conservativo (*fully-conservative*) y sin fuerzas de par (*no-pair-force*). En cada paso de optimizador, el número de pasos de integración N se muestrea de {8, 12, 16} y la pasada recorre N pasos de longitud 8/N sobre el mismo tiempo T = 8; el paso j usa la capa entrenada min(⌊8j/N⌋, 7), de modo que cada capa se mantiene N/8 pasos.

El entrenamiento se realiza sobre Skylion007/openwebtext, con un presupuesto de 2,13 mil millones de tokens. La rama parte del checkpoint del paso 75.000 del tronco SR2-NP-L8-2B (entrenado a 8 pasos fijos por pasada) y entrena 9.500 pasos más hasta el paso 84.500, el final de la fase estable a la tasa de aprendizaje máxima. Todo lo demás (lotes, datos) es idéntico al tronco, de modo que cada evaluación se empareja con la del tronco al mismo paso. El estudio es pre-registrado y forma parte de una escalera de estudios (*ladder study*) de generación 3 con ablación de mecanismos y gradientes vivos.

## Capacidades

- Generación de texto en inglés (pipeline `text-generation`).
- Modelo de investigación orientado a experimentos de mecánica lagrangiana y modelos de energía; no está diseñado como asistente general.
- Capacidad de refinación variable en profundidad: puede ejecutarse con distintos números de pasos de integración (8, 12, 16, 24, 32) sobre el mismo tiempo T = 8, con coste en perplejidad medido para cada uno.
- Sin mecanismo de atención: no hay ventana de contexto basada en atención; la longitud de contexto no está documentada.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, matemáticas, código, visión ni audio.
- Multilingüe: no; solo inglés.

## Casos de uso

- Investigación en alternativas a transformers: el modelo sirve como banco de pruebas para estudiar si los modelos conservativos sin atención pueden igualar la refinación por capas de los transformers, comparando directamente con el tronco SR2-NP-L8-2B en los mismos lotes.
- Ablación de mecanismos en modelos de energía: permite medir el efecto de entrenar con número variable de pasos de integración (8, 12, 16) frente a paso fijo, con métricas de perplejidad por paso de integración.
- Estudio de integradores y geometría: al usar BAOAB, potencial gaussiano anisotrópico y métrica de Jacobi, es adecuado para validar integradores exactos y dinámicas conservativas en modelos de lenguaje.
- Reproducción de experimentos pre-registrados: los resultados están documentados paso a paso (perplejidad cada 500 pasos, penalización por número de pasos cada 2.000 pasos), lo que facilita la replicación en entornos de investigación.
- Análisis de deriva y reparación de refinación: útil para investigar por qué un tronco entrenado a 8 pasos pierde capacidad de refinación con más pasos y cómo el entrenamiento multi-paso lo corrige.
- Evaluación comparativa de presupuesto de tokens emparejado: al compartir lotes con el tronco, sirve para comparaciones controladas de coste en nats entre configuraciones de profundidad variable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los datos de rendimiento disponibles son de perplejidad de validación en OpenWebText:

| Metrica | Valor |
|---|---|
| Perplejidad a N = 8 (paso 84.500) | 48,52 (tronco: 47,27) |
| Diferencia media en ventana puntuada (pasos 80.000-84.500) | +0,0247 nats (desv. típ. 0,0036; error típ. 0,0011 sobre 10 evaluaciones) |
| Diferencia media en adaptación (pasos 75.500-79.500) | +0,0286 nats |
| Mejor evaluación | 47,34 en el paso 79.000 (tronco: 45,96) |
| Penalización a 12 pasos (paso 84.000) | −0,022 nats |
| Penalización a 16 pasos (paso 84.000) | −0,002 nats |
| Penalización a 24 pasos (paso 84.000) | +0,124 nats |
| Tronco a 12, 16 y 24 pasos (paso 84.500) | 0,284, 0,717 y 2,288 nats |
| Distancia al flujo por capa (checkpoint final) | 0,461 nats frente a 1,406 del tronco (3,0 veces más cerca) |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio es de 0,9 GB, lo que sugiere que los pesos en precisión completa o media podrían caber en GPU de consumo, pero no se especifica la precisión ni el número exacto de parámetros.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no confirmado; el tamaño del repositorio (0,9 GB) es compatible con GPU de consumo de gama media-alta, pero no hay datos oficiales.
- Opciones de despliegue: el modelo usa la librería PyTorch y una arquitectura no transformer, por lo que no es compatible con vLLM, llama.cpp, Ollama ni TGI de forma estándar; el despliegue requeriría código específico del proyecto SemSimula.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2-2b-vs8-12-16-probe | no disponible (nombre indica 2b) | no disponible | PPL 48,52 a N = 8 en OpenWebText | CC-BY-4.0 | Hugging Face (234 descargas, 1 like) |
| SR2-NP-L8-2B (tronco) | no disponible (nombre indica 2b) | no disponible | PPL 47,27 a N = 8 en el mismo paso | CC-BY-4.0 (según colección del autor) | Hugging Face |
| SR2-NP-L8 | no disponible | no disponible | 0,28, 0,65 y 1,47 nats de penalización a 12, 16 y 24 pasos con 0,53B tokens | no disponible | Hugging Face |

No hay modelos comparables de la misma categoría (modelos conservativos sin atención) identificados en la información disponible. La comparación natural es con el tronco SR2-NP-L8-2B, del que esta rama es una bifurcación.

## Limitaciones y advertencias

- Modelo de investigación: no está pensado para uso en producción ni como asistente general; su propósito es el estudio de mecanismos de refinación en profundidad.
- Solo inglés: no soporta otros idiomas.
- Riesgo de alucinación: no evaluado; al ser un modelo de lenguaje entrenado en OpenWebText, es esperable que genere texto plausible sin garantía de veracidad.
- Coste de perplejidad: +0,0247 nats (aproximadamente 2,5 % en perplejidad) frente al tronco al número de pasos entrenado (N = 8).
- Criterio por capa no cumplido: el criterio FL1 (VB5) sigue sin cumplirse, en el orden de la capa 2 y en la mediana de la brecha.
- Longitud de contexto no documentada: al no usar atención, el comportamiento con secuencias largas no está especificado.
- Restricciones de licencia: CC-BY-4.0 permite uso comercial con atribución; verificar los términos exactos de la licencia antes de su uso.
- Compatibilidad de despliegue limitada: al ser una arquitectura no transformer, no funciona con los motores de inferencia habituales (vLLM, llama.cpp, Ollama, TGI).
- Sesgos conocidos: no documentados; el entrenamiento en OpenWebText puede heredar sesgos del corpus.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2-2b-vs8-12-16-probe
- Tronco SR2-NP-L8-2B: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2-2b
- SR2-NP-L8: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2
- Colección de profundidad variable (Gen 3): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-variable-depth-6b19a6d3d629280183be7439
- Colección de entrenamiento con 2B tokens (Gen 3): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-2b-training-tokens-6ad56f3d2a560dd121e59b60
- Plan de paridad conservativa a 2B: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/Conservative_Parity_at_2B_Plan.md
- Test de flujo por capa: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/The_Per_Layer_Flow_Test.md
- Experimentos de refinación y entrenamiento con paso variable: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/Refinement_Experiments_and_Variable_Step_Training.md
- Celdas de diagnóstico del cuaderno de la escalera: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/Ladder_Notebook_Diagnostic_Cells.md
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext

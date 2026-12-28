# Lemonbuds/LemonGlimmer-Hebrew-30B-GGUF

## Resumen
LemonGlimmer-Hebrew-30B-GGUF es una cuantización GGUF de precisión mixta orientada a hebreo del modelo base meta-models/Muse-Glimmer-1.5-30B, publicada por Lemonbuds dos días después de su creación (25 de diciembre de 2026). El objetivo es habilitar inferencia de un modelo de aproximadamente 27.855 millones de parámetros en CPU mediante llama.cpp, sin reentrenamiento: se cuantificaron directamente los pesos de texto originales en BF16.

El modelo conserva solo la parte textual del base (pesos completos y tokenizador) y excluye la torre de visión y el asistente especulativo. Se publican dos ficheros GGUF, Standard (recomendado, 10,740 GB decimales) y Split (experimental, 10,457 GB, requiere un parche de CPU), que comparten el cuerpo cuantizado y difieren en la proyección de salida.

Es relevante porque ofrece una alternativa ligera para ejecutar modelos de 30B en hardware sin GPU, con un enfoque de calibración que incluye texto en hebreo y ajustes específicos de precisión de filas del vocabulario, además de documentar explícitamente sus resultados medidos y sus limitaciones.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer etiquetado como modelo, inferido del base; el base es un modelo de texto con vision separada y asistente especulativo (arquitectura exacta no disponible) |
| Parametros totales | 27.855.049.536 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (la configuración de ejemplo usa `-c 2048`) |
| Tipos de cuantizacion | Q2_K, Q3_K, Q4_0 y Q6_K en distintas partes del modelo (embeddings Q3_K, proyecciones key/value Q6_K, cuerpo mixto Q2_K/Q3_K) |
| Idiomas soportados | he, en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (LemonGlimmer-Hebrew-30B-Standard.gguf y LemonGlimmer-Hebrew-30B-Split.gguf) |

Detalles adicionales de los ficheros:

| Fichero | Tamano (GB decimales) | Notas de ejecucion |
|---|---:|---|
| LemonGlimmer-Hebrew-30B-Standard.gguf | 10.740 | Recomendado; llama.cpp estándar en el commit 5090ef2882aa8c665218b633b840ef48afd186c0 |
| LemonGlimmer-Hebrew-30B-Split.gguf | 10.457 | Experimental; requiere parche de CPU `llama.patch`; 282.857.024 bytes menos |

Standard usa una proyección de salida Q4_0. Split almacena 20.195 filas del vocabulario en Q4_0 y 181.853 en Q2_K, restaurando después el orden original de tokens antes del muestreo.

## Arquitectura y entrenamiento
No hay reentrenamiento: se trata de una cuantización post-entrenamiento de los pesos de texto del modelo meta-models/Muse-Glimmer-1.5-30B (commit referenciado 4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa). El cuerpo cuantizado combina Q2_K y Q3_K, con embeddings en Q3_K y proyecciones key/value en Q6_K.

La calibración usó diez extractos cortos, tres de ellos en hebreo, junto con inglés, código, aritmética y datos estructurados. Se emplearon estadísticas de activación del modelo original para ponderar el error de redondeo de los bloques Q2_K. Para la variante Split, la selección de filas de salida de mayor precisión se hizo por probabilidad de token sobre un conjunto multilingüe; un experimento separado que forzó 776 filas del vocabulario hebreo al grupo de mayor precisión redujo el error de distribución en hebreo un 88 % frente a un selector solo en inglés, aunque ambos selectores predijeron correctamente 30 de 57 tokens hebreos siguientes. El fichero Split publicado usa la selección multilingüe sin esa lista forzada.

También se documenta un experimento independiente (25 de diciembre de 2026) sobre un filtro de vocabulario de borrador para decodificación especulativa en otra versión GGUF de Glimmer: tras proteger 750 grupos con 776 identificadores de tokens asociados al hebreo, en 24 posiciones hebreas adicionales se retuvieron 384/384 candidatos top-16 frente a 249/384 antes, omitiendo de media el 69,08 % de filas de salida. Este filtro no está incluido en ninguno de los dos GGUF publicados y antepone un requisito de parcheo de llama.cpp para la variante Split.

## Capacidades
- Generación de texto conversacional en hebreo e inglés, con soporte de modo de razonamiento (`--reasoning on`, formato deepseek) y etiquetas think.
- Razonamiento aritmético y lógico: las mediciones iniciales indicaron que ambos ficheros pasaron pruebas de lógica, matemáticas y JSON.
- Escritura y comprensión lectora en hebreo evaluadas de forma exploratoria por el autor.
- Dedicado a inferencia en CPU con llama.cpp, incluyendo servidor compatible con la API de endpoints de chat.
- No incluye visión ni asistente especulativo (excluidos del GGUF).
- No soporta drafting con cabezal compartido ni adaptadores (según la model card).

## Casos de uso
- Asistente conversacional en hebreo para entornos sin GPU: ejecutando llama-server en CPU con cuantización Q2_K/Q3_K y el prompt en hebreo, se obtiene un chatbot que responde en `he` sin necesidad de acelerador dedicado.
- Procesamiento de documentos en hebreo en servidores modestos: tareas de resumen o reescritura en lotes con un límite de memoria de 16 GiB y ventana de 2048 tokens configurada en la receta de ejemplo.
- Evaluación de modelos en investigación sin GPU: al ser una cuantización con parche documentado, permite reproducir mediciones de precisión y comparar variantes Standard/Split en hardware de CPU.
- Aplicaciones de razonamiento con JSON estructurado: la model card indica que el modelo pasa pruebas JSON y lógica, lo que permite usarlo como generador de salidas estructuradas en pipelines ligeros.
- Experimentación con cuantización específica de idioma: el repositorio actúa como caso de estudio de selección de filas de vocabulario y error de redondeo para desarrolladores que aplican técnicas similares a otros modelos.
- Servicio de chat local con API compatible: el ejemplo con `llama-server` expone un endpoint `/v1/chat/completions` consumible por herramientas estándar.
- No se recomienda como generador de respuestas hebreas de larga extensión: sus pruebas iniciales alcanzaron el límite de tokens antes de dar una respuesta hebrea visible, por lo que su uso en producción dependería de presupuestos de contexto mayores.

## Benchmarks y rendimiento
Mediciones iniciales del autor en un host Linux AMD EPYC 9V74 con cuatro núcleos de cuota y 16 GiB de memoria, una petición a la vez, razonamiento bajo, muestreo greedy, sin draft, 190-242 tokens de entrada y límite de salida de 256 tokens:

| Fichero | Correctas | Decodificacion (tokens/s) | RSS máximo del chat | Concordancia siguiente token con BF16 |
|---|---:|---:|---:|---:|
| Standard | 3/4 | 2.53 | 12.68 GiB | 183/224 |
| Split | 3/4 | 2.59 | 13.96 GiB | 183/224 |

Ambos ficheros alcanzaron el límite de tokens antes de una respuesta hebrea visible. Standard resolvió correctamente el mismo problema aritmético hebreo en 261 tokens con un presupuesto mayor; en una tarea de escritura en hebreo calculó correctamente los márgenes pero la asignación quedó incompleta.

Experimento el 25 de diciembre de 2026 sobre un filtro de vocabulario de borrador (no incluido en los GGUF publicados):

| Métrica | Resultado |
|---|---|
| Posiciones con candidato top-1 retenido (inglés) | 24/24 |
| Posiciones con candidato top-1 retenido (Python) | 24/24 |
| Posiciones con candidato top-1 retenido (hebreo) | 12/24 |
| Candidatos top-16 retenidos en 24 posiciones hebreas adicionales | 384/384 (antes 249/384) |
| Filas de salida omitidas de media | 69,08 % |

Estos resultados son de estados del objetivo congelados; la aceptación en decodificación especulativa real y la calidad de respuesta en hebreo no se han medido.

## Requisitos de hardware
- VRAM estimada: no aplica estrictamente (diseñado para CPU, `-ngl 0`); el pico de memoria del chat fue de 12,68 GiB (Standard) y 13,96 GiB (Split) con la configuración indicada.
- GPU recomendadas: no disponible; la model card está orientada a inferencia en CPU.
- Cabe en GPU de consumo: no disponible; no se documenta tamaño de residencia en VRAM por cuantización para GPU.
- Despliegue: llama.cpp en commit 5090ef2882aa8c665218b633b840ef48afd186c0, con `llama-server` (build CPU, `-t 4 -tb 4 -c 2048 -b 512 -ub 256 --cache-ram 0 --no-context-shift --jinja --reasoning on --reasoning-format deepseek`). Split exige aplicar `llama.patch` en una build dedicada.
- Verificación de integridad con `shasum -a 256` o `sha256sum` contra `SHA256SUMS`.
- Velocidad medida: 2,53 tokens/s (Standard) y 2,59 tokens/s (Split) con cuatro núcleos.
- Tamaño total del repositorio: 21,2 GB.

## Comparativa con modelos similares
Comparación con el modelo base del que deriva (misma arquitectura de referencia):

| Modelo | Parametros | Contexto | Cuantizacion/inferencia | Licencia | Disponibilidad |
|---|---|---|---|---:|---|
| LemonGlimmer-Hebrew-30B-GGUF (Standard/Split) | 27.855.049.536 | no disponible | GGUF Q2_K/Q3_K/Q4_0/Q6_K; CPU via llama.cpp | apache-2.0 | Hugging Face, 2313 descargas |
| meta-models/Muse-Glimmer-1.5-30B (base) | no disponible en la model card; presumiblemente superior al cuantizado | no disponible | Pesos BF16; incluye vision y asistente especulativo | no disponible | Hugging Face, commit referenciado |

No se identifican otros modelos comparables en la información disponible.

## Limitaciones y advertencias
- El autor indica que las pruebas son limitadas y que no hay evidencia de una mejora general en hebreo.
- Los datos de rendimiento se basan en cuatro solicitudes cortas en un único host; no hay evaluación de calidad a gran escala.
- En los dos ficheros, las solicitudes iniciales consumieron el límite de tokens antes de mostrar una respuesta hebrea, lo que apunta a una tendencia a agotar presupuesto en razonamiento.
- La variante Split es experimental, requiere parchear llama.cpp y presentó mayor memoria pico.
- No incluye visión ni asistente especulativo; el filtro de borrador no está integrado.
- No se soportan drafting con cabezal compartido ni adaptadores.
- Solo se declaran los idiomas he y en; no hay datos de rendimiento en otros idiomas.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado; inherente a modelos de 30B cuantizados de forma agresiva (Q2_K en parte del cuerpo).
- Licencia Apache 2.0: sin restricciones explícitas adicionales documentadas en la ficha.

## Enlaces
- Hugging Face: https://huggingface.co/Lemonbuds/LemonGlimmer-Hebrew-30B-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/tree/4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa
- Métodos y mediciones: https://github.com/Lemonbuds/CPU-llms/tree/main/results/glimmer-m3
- Tablas de benchmarks: https://huggingface.co/datasets/Lemonbuds/CPU-LLMs-Benchmarks
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp

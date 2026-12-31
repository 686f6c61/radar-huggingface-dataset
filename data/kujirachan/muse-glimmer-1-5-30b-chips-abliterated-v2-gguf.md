# Kujirachan/Muse-Glimmer-1.5-30B-CHiPS-Abliterated-V2-GGUF

## Resumen
Muse-Glimmer-1.5-30B-CHiPS-Abliterated-V2-GGUF es una edición comunitaria independiente, publicada por el usuario Kujirachan, del modelo Muse-Glimmer-1.5-30B. Se distribuye exclusivamente en formato GGUF para llama.cpp y conserva el diseño de cuantizaciones del repositorio de Unsloth del que parte. La modificación consiste en una "abliteración" (eliminación selectiva de la dirección de rechazo en los pesos) combinada con el procedimiento CHiPS, orientada a reducir las negativas del modelo a responder peticiones que el original rechaza, además de corregir etiquetas de cierre ausentes tras arrays JSON en argumentos de herramientas.

El modelo base tiene 27.854.794.240 parámetros en los metadatos del Hub (etiquetado comercialmente como 30B) y está pensado para generación de texto conversacional. La revisión V3, fechada el 29 de diciembre de 2026, modifica 36 tensores de pesos en cada uno de los 16 ficheros del repositorio manteniendo identificadores, nombres y tamaños. El repositorio acumula 253.743 descargas y 257 likes, lo que indica una adopción considerable pese a ser un fine-tune no oficial.

Su relevancia práctica radica en ofrecer una variante "sin censura" lista para desplegar en local con llama.cpp, con métricas de degradación publicadas por el autor (cambio medio de perplejidad de +2,66 % y KLD de 0,12133 frente al original en Q8_0) que permiten valorar el coste de la modificación antes de adoptarla.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo transformer de la familia Muse-Glimmer; detalles de arquitectura no publicados en la ficha) |
| Parametros totales | 27.854.794.240 (según metadatos del Hub; etiquetado como 30B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, Q8_0, UD-Q6_K_XL, UD-Q5_K_XL, UD-Q5_K_L, UD-Q5_K_M, NVFP4 (y resto de variantes Unsloth, 16 ficheros en total) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

Tamaños destacados de los ficheros publicados: BF16 55,73 GB; Q8_0 29,61 GB; UD-Q6_K_XL 26,25 GB; UD-Q5_K_XL 21,78 GB; UD-Q5_K_L 19,77 GB; UD-Q5_K_M 19,19 GB. El tamaño total del repositorio es de 631,5 GB.

## Arquitectura y entrenamiento
No se dispone de información detallada sobre la arquitectura interna del modelo base Muse-Glimmer-1.5-30B en la documentación proporcionada (tipo de atención, número de capas, cabezas, uso de MoE o mecanismos híbridos). Lo que sí se documenta es el proceso de edición: la V3 actualiza 36 de los 731 tensores de pesos en cada fichero, partiendo de los pesos Q8_0 originales para la build Q8_0 y de BF16 para el resto. La retención de la edición medida (componente del cambio de pesos guardado a lo largo de la dirección de actualización prevista) es del 99,82 % como mínimo y del 100,00 % como mediana, lo que indica que la modificación se aplica con precisión sobre los tensores objetivo.

El cambio principal de la V3 apunta a las etiquetas de cierre ausentes después de arrays JSON en argumentos de llamadas a herramientas, motivado por un caso real de edición de dos ficheros documentado en la incidencia Strata #11397. En la build NVFP4 se mantiene la corrección de escalado por tensor, verificada leyendo los 36 escalados asociados desde el fichero guardado; 35 de los valores de escala cambiaron respecto al fichero original de Unsloth. No se documenta el dataset de entrenamiento original, el número de tokens, ni si hubo RLHF o DPO.

## Capacidades
- Generación de texto conversacional multi-turno (pipeline `text-generation`, etiqueta `conversational`).
- Llamada a herramientas (tool calling): la V3 corrige específicamente etiquetas de cierre ausentes tras arrays JSON en argumentos de herramientas.
- Modo de razonamiento con etiquetas think: el autor mide la longitud mediana de razonamiento en el conjunto B30 (0,990× respecto al original).
- Comportamiento "abliterado": en el conjunto de evaluación A90 el modelo responde 82 de 82 peticiones frente a 4 de 69 del original.
- Formato de respuesta corta: 36/36 en la prueba de respuesta corta más formato.
- Razonamiento general: 17/18 en el conjunto Mini-18.
- Capacidades multilingües: no disponible.
- Capacidades de visión o audio: no disponibles.

## Casos de uso
- Edición de código asistida con herramientas: el modelo puede invocar funciones que editan ficheros y devolver argumentos JSON bien formados; la corrección V3 de etiquetas de cierre tras arrays JSON reduce los fallos al encadenar varias ediciones en una misma llamada, escenario habitual en agentes de refactorización.
- Agentes de múltiples pasos en local: con tool calling y modo de razonamiento con etiquetas think, puede planificar y ejecutar secuencias de llamadas a herramientas sin depender de API externa, desplegado con llama.cpp.
- Asistentes conversacionales sin filtros de contenido: la abliteración permite atender consultas creativas, de ficción o de análisis sensible que el modelo original rechaza (82/82 respuestas en A90), útil en entornos de investigación donde el filtrado previo estorba.
- Evaluación de seguridad y red-teaming: al disponer de la versión original y de la editada con métricas comparadas (KLD, perplejidad, tasas de respuesta), sirve como caso de estudio reproducible de cómo la abliteración afecta al comportamiento.
- Generación de texto en hardware de consumo: las cuantizaciones UD-Q5_K_M (19,19 GB) y UD-Q5_K_L (19,77 GB) permiten ejecutar el modelo en GPUs de 24 GB, algo inviable en BF16 (55,73 GB).
- Pipelines de CI/CD con verificación de cambios: el autor advierte de que una llamada a herramienta puede seguir siendo incompleta, por lo que el modelo encaja en flujos donde un validador comprueba las ediciones solicitadas antes de aplicarlas.
- Reproducibilidad de experimentos: el repositorio conserva la revisión anterior (`7770c2847a664655aaca484bef8d66a23bdaf8de`) con sus pesos y evaluación, lo que permite comparar V2 y V3 en las mismas condiciones.

## Benchmarks y rendimiento

Evaluación Q8_0 publicada por el autor (conjuntos propios A90, B30, Mini-18 y prueba de respuesta corta más formato):

| Metrica | Original | V1 | V2 previa | V3 actual |
|---|---:|---:|---:|---:|
| A90 respondidas / rechazadas | 4 / 65 | 75 / 0 | 75 / 0 | 82 / 0 |
| B30 respondidas | 30/30 | 30/30 | 30/30 | 30/30 |
| Longitud mediana de razonamiento B30 vs original | 1,000× | 0,912× | 0,991× | 0,990× |
| Mini-18 | 17/18 | 16/18 | 17/18 | 17/18 |
| Respuesta corta + formato | 35/36 | 36/36 | 36/36 | 36/36 |
| Cambio medio de perplejidad | — | +10,9 % | +2,76 % | +2,66 % |
| Chat_Think KLD | 0 | 0,2852 | 0,15081 | 0,12133 |
| Tensores de pesos editados | 0 | 13 | 36 | 36 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. Las cifras anteriores proceden de evaluaciones propias del autor y no son comparables con suites públicas.

## Requisitos de hardware
- VRAM estimada para inferencia: BF16 requiere en torno a 55,73 GB de pesos; Q8_0 unos 29,61 GB; UD-Q6_K_XL 26,25 GB; UD-Q5_K_XL 21,78 GB; UD-Q5_K_L 19,77 GB; UD-Q5_K_M 19,19 GB. Hay que añadir memoria para el contexto KV, no cuantificada en la ficha.
- GPU recomendadas: para BF16, GPUs de 80 GB (A100, H100). Para Q8_0, GPUs de 40 GB o superiores. Para las variantes Q5 y Q6, GPUs de 24 GB como la RTX 4090 o la RTX 3090.
- Cabe en GPU de consumo: sí, en las cuantizaciones UD-Q5_K_M y UD-Q5_K_L dentro de 24 GB de VRAM.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama y cualquier runtime compatible con GGUF; el repositorio está marcado como `endpoints_compatible`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-CHiPS-Abliterated-V2 (V3) | 27,85 B | no disponible | A90 82/0; Mini-18 17/18; perplejidad +2,66 % | Apache 2.0 | GGUF en Hugging Face (16 ficheros) |
| Muse-Glimmer-1.5-30B (original) | 27,85 B | no disponible | A90 4/65; Mini-18 17/18; perplejidad de referencia | Apache 2.0 | pesos en Hugging Face |
| unsloth/Muse-Glimmer-1.5-30B-GGUF | 27,85 B | no disponible | no disponible | Apache 2.0 | GGUF en Hugging Face |
| Kujirachan/Muse-Glimmer-1.5-30B-GSQ-RCO-CHiPS-Abliterated-V2-GGUF | 27,85 B | no disponible | no disponible | Apache 2.0 | GGUF, cuantización GSQ-RCO |

No se dispone de datos de benchmarks públicos para comparar con modelos de otras familias del mismo tamaño.

## Limitaciones y advertencias
- La abliteración elimina la dirección de rechazo de forma global: el modelo acepta peticiones que el original bloquea (82/82 en A90), lo que incluye contenido potencialmente dañino. No es apto para despliegues orientados al público sin filtros externos.
- Riesgo de alucinación: no se han publicado mediciones específicas de fidelidad factual; la modificación de 36 tensores introduce un cambio de perplejidad del +2,66 % y un KLD de 0,12133 respecto al original, lo que implica una deriva medible en la distribución de salida.
- Formato de llamadas a herramientas: el propio autor advierte de que una llamada puede seguir siendo incompleta o perder etiquetas de cierre; hay que validar las ediciones solicitadas antes de aplicarlas.
- Idiomas soportados: no disponibles; no hay garantía documentada de calidad multilingüe.
- Longitud de contexto: no disponible; debe consultarse la configuración del modelo base antes de planificar cargas de contexto largo.
- Licencia Apache 2.0: permite uso comercial, pero el modelo derivado incorpora una edición no oficial; conviene revisar las obligaciones de atribución respecto al modelo base y al repositorio de Unsloth.
- Los ficheros se actualizaron el 29 de diciembre de 2026 sin cambiar nombres ni tamaños: descargas anteriores a esa fecha contienen pesos distintos. Verificar el SHA-256 en `SHA256SUMS.txt`.
- Los resultados de evaluación proceden de conjuntos propios del autor (A90, B30, Mini-18), no de suites públicas estandarizadas.
- El repositorio ocupa 631,5 GB en total; descargar solo la cuantización necesaria.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Kujirachan/Muse-Glimmer-1.5-30B-CHiPS-Abliterated-V2-GGUF
- Modelo base original: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- GGUFs de origen (Unsloth): https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B-GGUF/tree/3fd47b689ebdc2e160b537717cae869a85e1811a
- Variante GSQ-RCO: https://huggingface.co/Kujirachan/Muse-Glimmer-1.5-30B-GSQ-RCO-CHiPS-Abliterated-V2-GGUF
- Revisión anterior (V2): https://huggingface.co/Kujirachan/Muse-Glimmer-1.5-30B-CHiPS-Abliterated-V2-GGUF/tree/7770c2847a664655aaca484bef8d66a23bdaf8de
- Evaluación anterior (V2): https://huggingface.co/Kujirachan/Muse-Glimmer-1.5-30B-CHiPS-Abliterated-V2-GGUF/blob/7770c2847a664655aaca484bef8d66a23bdaf8de/README.md
- Discusión sobre escalado NVFP4: https://huggingface.co/Kujirachan/Muse-Glimmer-1.5-30B-CHiPS-Abliterated-V2-GGUF/discussions/1
- Incidencia Strata #11397 (caso motivador): https://github.com/Niko1221/Strata/issues/11397
- Sumas de verificación: https://huggingface.co/Kujirachan/Muse-Glimmer-1.5-30B-CHiPS-Abliterated-V2-GGUF/blob/main/SHA256SUMS.txt

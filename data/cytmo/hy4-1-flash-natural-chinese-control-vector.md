# cytmo/Hy4.1-Flash-Natural-Chinese-Control-Vector

## Resumen

El repositorio `cytmo/Hy4.1-Flash-Natural-Chinese-Control-Vector` no contiene un modelo lingüístico completo, sino un vector de control (control vector) en formato GGUF destinado a la manipulación de activaciones (activation steering) sobre el modelo Hy4.1-Flash ejecutado con el motor Maya 1.2.40. El artefacto, denominado `pca_anchors.gguf`, se inyecta en el flujo residual de las capas 16 a 33 del modelo base para modificar el estilo de redacción en chino moderno, corrigiendo tres patrones considerados poco naturales: omisión de partículas gramaticales, compresión de sintagmas verbales en caracteres aislados y fragmentación de una misma acción en varias oraciones cortas.

El vector se extrajo mediante PCA sobre 22 pares sintéticos de revisiones en chino, tomando en cada capa el vector propio principal de la matriz de diferencias entre anclas, alineando su signo con la dirección media y aplicando normalización L2 independiente. El repositorio incluye además un parche para el código fuente del motor Maya (`hy4_model.cu.patch`) y el fichero de cabecera `zh22.cuh` que implementa la carga del vector y su inyección aditiva por GPU.

Su relevancia radica en que documenta de forma reproducible una técnica de control estilístico fino sobre un modelo propietario de gran tamaño (125.952 parámetros según metadatos del Hub, presumiblemente miles de millones) sin necesidad de reentrenamiento, con ejemplos comparativos de antes y después bajo semillas y parámetros de muestreo fijos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vector de control para inyección en flujo residual (PCA + anchors) sobre transformer; no aplica al artefacto en sí |
| Parámetros totales | 125.952 (metadatos del Hub para el modelo base asociado; el vector ocupa 505.792 bytes) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 131.072 tokens (entorno verificado: Hy4.1-Flash Maya-S Lucid) |
| Tipos de cuantización | No disponible (el vector se almacena en FP32; cuantización del modelo base no especificada más allá de "Hy4.1-Flash Maya-S Lucid") |
| Idiomas soportados | zh (chino) |
| Licencia | No disponible |
| Formato de pesos | GGUF (`pca_anchors.gguf`); parche C++/CUDA `hy4_model.cu.patch` y cabecera `zh22.cuh` |

Estructura interna del vector: 41 capas × 3072 dimensiones en FP32, con inyección aditiva en 4 flujos residuales sobre las capas 16–33 y una intensidad recomendada de 0.7.

## Arquitectura y entrenamiento

El vector se construye a partir de 22 pares de muestras sintéticas de revisión en chino, extraídos de tarjetas de rol usadas en roleplay de "taberna" y escenarios cotidianos. Para cada capa se calcula la matriz de diferencias entre anclas, se extrae su vector propio principal, se alinea el signo con la dirección media y se normaliza por L2. La estructura resultante tiene 41 capas de 3072 dimensiones, coherente con un modelo de dimensión oculta 3072.

El parche `maya-1.2.40/hy4_model.cu.patch` añade a `src/hy4/hy4_model.cu` la función `zh22::load()`, un búfer de vector por GPU y la inyección aditiva sobre la salida post-norm del bloque feed-forward en las capas 16–33. Cuando el vector está activo, el motor registra en el log una línea del tipo `INFO HY4F_ZH_VECTOR additive 16-33 x 4 streams, scale=0.700000 devices=2`.

No se ha publicado información sobre el entrenamiento del modelo base Hy4.1-Flash (número de tokens, composición del dataset, si hubo RLHF o DPO) ni sobre el procedimiento de cuantización de sus pesos.

## Capacidades

- Generación de texto en chino moderno con control fino de estilo a través de la intensidad escalar del vector (por defecto 0.7).
- Corrección de tres patrones estilísticos concretos: omisión de partículas gramaticales, compresión de verbos y fragmentación de acciones.
- Aplicable a múltiples registros lingüísticos: conversación informal, diálogo en escena, escritura epistolar y texto con marcadores de acción.
- Compatible con la longitud de contexto de 131.072 tokens del modelo base en el entorno verificado.
- Inyección aditiva sobre 4 flujos residuales simultáneos en las capas 16–33.
- Soporte multilingüe limitado al chino (etiqueta `zh`); no se documentan capacidades de visión, audio ni tool calling en la información disponible.

## Casos de uso

- Roleplay conversacional en chino: el vector suaviza la tendencia del modelo base a fragmentar acciones en oraciones cortas y a omitir partículas, produciendo respuestas más naturales para personajes que deben sonar como hablantes reales.
- Redacción de diálogos en escena: ejemplos proporcionados muestran cómo preserva el ritmo coloquial y el subtexto emocional en intercambios de seis a ocho intervenciones sin añadir narración.
- Generación de mensajes cotidianos personalizados: aplicable a mensajes de agradecimiento, despedida o contacto vecinal, donde el vector corrige la tendencia a la excesiva concisión del modelo base.
- Escritura narrativa en segunda persona con marcadores de acción: los ejemplos de la model card muestran el vector integrando acotaciones parentéticas y partículas modales de forma coherente en respuestas de 180 a 320 tokens.
- Evaluación y ajuste de estilo en pipelines de generación: el procedimiento reproducible (semillas fijas, temperatura 0.85, top_p 1) permite comparar variantes de vector o intensidades como parte de un test de regresión estilística.
- Investigación en activation steering: la implementación en CUDA documentada en el parche sirve como referencia para aplicar vectores de PCA + anclas a otros modelos con arquitecturas comparables.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card proporciona exclusivamente comparativas cualitativas antes/después sobre cuatro prompts sintéticos con semilla y parámetros de muestreo fijos (`temperature=0.85`, `top_p=1`, `max_tokens` entre 190 y 320), sin métricas automáticas como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada: no disponible; el vector consume 505.792 bytes y reside en búfer por GPU, pero el modelo base Hy4.1-Flash requiere configuración multi-GPU según el entorno de validación.
- Configuración verificada: dos GPU NVIDIA en el entorno del autor (`devices=2`).
- No se especifica si el modelo base cabe en GPU de consumo; con una dimensión oculta de 3072 y 41 capas el modelo podría ser de rango consumer, pero no se ha confirmado.
- Despliegue: exclusivamente a través del motor Maya (versión 1.2.40, objetivo de build `maya-hy4`). No hay soporte verificado para vLLM, llama.cpp, Ollama, TGI ni pesos PyTorch/safetensors.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo/vector | Tipo | Contexto | Licencia | Disponibilidad | Uso verificado |
|---|---|---|---|---|---|
| `cytmo/Hy4.1-Flash-Natural-Chinese-Control-Vector` | Vector de control PCA + anchors en GGUF | No aplica al vector; modelo base 131.072 | No disponible | Hugging Face, 124 descargas, 0 likes | Maya 1.2.40 + Hy4.1-Flash Maya-S Lucid |
| Hy4.1-Flash Maya-S Lucid | Modelo base propietario | 131.072 | No disponible | Distribuido con Maya | Verificado con este vector |
| Otros vectores de activation steering públicos | Vectores de dirección por capa | Depende del modelo destino | Variable | Variable | No disponibles para comparación directa |

No se disponen datos cuantitativos de otros vectores de control en chino para la misma familia de modelos.

## Limitaciones y advertencias

- Los pares de entrenamiento del vector provienen de tarjetas de rol de roleplay de "taberna" y escenarios cotidianos; el efecto estilístico fuera de esos géneros está sin evaluar.
- El parche y los ejemplos solo se validaron sobre `Hy4.1-Flash Maya-S Lucid` con Maya 1.2.40, contexto 131.072 y dos GPU. No está verificado sobre Hy4-Flash antiguo, otras cuantizaciones de Hy4.1, Maya oficial sin el parche, llama.cpp ni pesos PyTorch/safetensors.
- La licencia no está declarada, por lo que el uso comercial es incierto y requiere consulta previa al autor.
- El vector solo opera sobre chino; su comportamiento en otros idiomas o en chino mezclado con inglés no está documentado.
- La intensidad 0.7 es la única evaluada en los ejemplos; intensidades mayores podrían degradar la fluidez o inducir sesgos estilísticos artificiales, aunque no se documenta el rango seguro.
- La extracción mediante PCA sobre 22 pares es sensible al conjunto de anclas: cambios en el corpus sintético pueden alterar la dirección del vector y, por tanto, el efecto estilístico.
- No existen benchmarks objetivos que cuantifiquen la mejora en naturalidad; los ejemplos de la model card son ilustrativos y sintéticos.
- El proyecto depende de un motor propietario (Maya) y de una GPU multi-dispositivo configurada manualmente; la reproducibilidad fuera del entorno del autor no está garantizada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cytmo/Hy4.1-Flash-Natural-Chinese-Control-Vector
- SHA-256 del vector: `ad369993ddabae611a5645a96bed6f50ffda006c0d8a8070880d740721269c7d`
- Ficheros incluidos en el repositorio: `pca_anchors.gguf`, `maya-1.2.40/hy4_model.cu.patch`, `maya-1.2.40/zh22.cuh`, `SHA256SUMS`

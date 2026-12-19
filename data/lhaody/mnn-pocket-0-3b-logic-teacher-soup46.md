# lhaody/MNN-Pocket-0.3B-Logic-Teacher-soup46

## Resumen

MNN-Pocket-0.3B-Logic-Teacher-soup46 es un modelo de lenguaje de aproximadamente 0,3B parámetros (302.830.976 pesos según metadatos del Hub) desarrollado por el usuario lhaody como derivado no oficial de `taobao-mnn/MNN-Pocket-0.3B-Base`. Está orientado a razonamiento lógico corto y preguntas de conocimiento en chino, con soporte también para inglés, y pensado para experimentación en dispositivos de borde y despliegue local con llama.cpp o Transformers.

Técnicamente es un transformer de estilo Qwen3 con 28 capas y dimensión oculta 896. Se ha obtenido mediante ajuste fino con LoRA (posteriormente fusionado) y destilación propia sobre el modelo base, seguido de una interpolación lineal de pesos entre dos ramas: `W(soup46) = 0.54 × merged_logic_teacher_v8 + 0.46 × merged_selfdistill`. La versión `soup46` corresponde al punto de equilibrio (54%:46%) hallado en un barrido de proporciones de interpolación.

Su relevancia radica en que documenta de forma explícita el proceso de fusión de pesos y la evaluación por niveles de cuantización en un modelo de 0,3B, lo que lo convierte en un caso de estudio útil para quienes investigan recetas de destilación, interpolación de pesos y evaluación de modelos pequeños en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer estilo Qwen3 (28 capas, dimensión oculta 896) |
| Parametros totales | 302.830.976 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (referencia), Q8_0, Q4_K_M, Q4_1 (GGUF) |
| Idiomas soportados | chino (zh), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16), GGUF (BF16, Q8_0, Q4_K_M, Q4_1) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base `taobao-mnn/MNN-Pocket-0.3B-Base`: un transformer denso de estilo Qwen3 con 28 capas y dimensión oculta 896, sin cambios estructurales respecto al base. No se ha realizado un reentrenamiento completo de todos los parámetros ni se ha sustituido por un base de mayor tamaño.

El proceso de construcción parte del base y genera dos ramas mediante ajuste fino con adaptadores LoRA (fusionados después en los pesos) y datos de destilación propia con replay: una rama de lógica (`merged_logic_teacher_v8`) y otra de autodestilación/replay (`merged_selfdistill`). La versión publicada interpola linealmente ambas ramas sobre 310 tensores comunes en BF16 con la proporción 54%:46%, sin fases de entrenamiento adicionales tras la interpolación. El autor no aporta detalles sobre número de tokens, composición del dataset ni uso de RLHF o DPO. La model card menciona etiquetas think en el contexto de la plantilla de conversación (`chat_template.jinja`), pero no se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto en chino e inglés, con foco declarado en lógica corta y preguntas de conocimiento.
- Razonamiento de tipo cerrado (sin contexto recuperado) en conjuntos de lógica y razonamiento de 100 ítems.
- Preguntas de conocimiento en modalidad abierta con RAG, siempre que el usuario aporte su propio índice y servicio de recuperación (no incluidos en el repositorio).
- Conversación mediante plantilla de chat (`chat_template.jinja`) y pipeline `text-generation`.
- Compatibilidad con endpoints tipo TGI y despliegue con llama.cpp a través de los GGUF publicados.
- Soporte de tool calling y function calling: no disponible.
- Capacidades de agente y razonamiento multi-paso: no disponibles.
- Capacidades de visión, audio o modo de razonamiento explícito: no disponibles.

## Casos de uso

- Prototipos educativos de lógica corta en chino: el modelo permite demostrar cadenas de razonamiento breve y juicios de verdadero/falso en un entorno local sin GPU dedicada, gracias a su tamaño de 0,3B parámetros y a los GGUF cuantizados.
- Línea base de investigación en QA de conocimiento: sirve como referencia cerrada para comparar recetas de ajuste fino, destilación e interpolación de pesos, ya que el autor documenta métricas por conjunto de evaluación y por cuantización.
- Validación de pipelines de inferencia en llama.cpp y Transformers: el repositorio incluye BF16 safetensors y GGUF en cuatro niveles, lo que permite verificar integración de plantillas de chat y formatos de pesos en entornos de borde.
- Evaluación de RAG en chino: los resultados de las subconjuntos `fact`, `clean43` y `clean41` se obtuvieron con `BAAI/bge-m3` y un índice de 958.335 fragmentos de Wikipedia en chino, por lo que el modelo puede utilizarse para reproducir esa configuración si el usuario construye su propio índice.
- Despliegue en dispositivos con memoria muy limitada: la versión Q4_K_M (aproximadamente 38% del tamaño del BF16) y Q4_1 (aproximadamente 36%) permiten ejecutar inferencia en CPU o en GPU de gama de entrada, asumiendo las pérdidas de precisión documentadas.
- Estudio de compromisos de cuantización: las tablas del autor muestran cómo varían la precisión y la estabilidad (tasa de bucles, repetición, longitud media) entre BF16, Q8_0, Q4_K_M y Q4_1, lo que lo hace útil como banco de pruebas de dichos compromisos.

## Benchmarks y rendimiento

Los datos disponibles provienen de tres conjuntos internos pequeños (`logic100`, `newtpl`, `eval150`) y comparan el base con `soup46 v1.0.0`. El propio autor advierte de que las muestras son reducidas y que las variaciones de ±1 son ruido de muestreo.

| Evaluacion | Modalidad | Metrica | Base | soup46 v1.0.0 | Cambio |
|---|---|---|---:|---:|---:|
| `logic100` | cerrado | correctos / 100 | 60 | 69 | +9 |
| `newtpl` | cerrado | strict correctos / 100 | 50 | 65 | +15 |
| `newtpl` | cerrado | fair correctos / 100 | 66 | 66 | 0 |
| `eval150` | mixto (abierto `fact` 50 + cerrado `reason100` 100) | correctos / 150 | 104 | 107 | +3 |
| `eval150` · `fact` (`knowledge50`) | abierto con RAG | correctos / 50 | 36 | 38 | +2 |
| `eval150` · `reason` (`reason100`) | cerrado | correctos / 100 | 68 | 69 | +1 |
| `eval150` · `clean43` | abierto con RAG | correctos / 43 | 34 | 36 | +2 |
| `eval150` · `clean41` | abierto con RAG | correctos / 41 | 33 | 36 | +3 |

Estabilidad y longitud de salida (cap = respuestas que alcanzan el límite de 400 caracteres; loops>0 = respuestas con bucles detectados; rep>.3 = respuestas con repetitividad superior a 0,3; media en caracteres):

| Evaluacion | Modalidad | Base: cap / loops>0 / rep>.3 / media | soup46: cap / loops>0 / rep>.3 / media |
|---|---|---|---|
| `logic100` | cerrado | 35 / 19 / 4 / 409 | 1 / 13 / 3 / 304 |
| `newtpl` | cerrado | 22 / 16 / 2 / 376 | 3 / 11 / 1 / 284 |
| `eval150` · `fact` | abierto con RAG | 0 / 0 / 0 / 178 | 1 / 0 / 2 / 138 |
| `eval150` · `reason` | cerrado | 16 / 8 / 2 / 322 | 13 / 8 / 0 / 316 |

Nota de interpretación: las filas de `fact`, `clean43` y `clean41` corresponden a evaluación abierta con recuperación (`BAAI/bge-m3`, top-3 sobre 958.335 fragmentos de Wikipedia en chino, índice reducido con PCA a 512 dimensiones e int8) y no son comparables con resultados en modo cerrado. El total de `eval150` es mixto. El autor no publica comparativas con otros modelos de la misma categoría.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 0,6 GB de pesos (el repositorio ocupa 0,6 GB), más overhead de activaciones y KV cache; el dato exacto no está disponible.
- VRAM estimada en Q8_0: aproximadamente 53% del tamaño BF16 según el autor.
- VRAM estimada en Q4_K_M: aproximadamente 38% del tamaño BF16.
- VRAM estimada en Q4_1: aproximadamente 36% del tamaño BF16.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU consumer con al menos 1-2 GB de VRAM libre debería ser suficiente, pero el autor no publica pruebas por modelo concreto.
- Cabe en GPU consumer: sí, en principio, dado el tamaño de 0,3B parámetros; no se especifican modelos concretos.
- Opciones de despliegue: llama.cpp (GGUF), Transformers, Text Generation Inference (tag `text-generation-inference` y `endpoints_compatible`).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MNN-Pocket-0.3B-Logic-Teacher-soup46 | 302.830.976 | no disponible | `logic100` 69/100, `eval150` 107/150 (mixto) | Apache 2.0 | Hugging Face, ModelScope, GitHub |
| `taobao-mnn/MNN-Pocket-0.3B-Base` | no disponible en la información | no disponible | `logic100` 60/100, `eval150` 104/150 (mixto) | Apache 2.0 | Hugging Face (modelo base) |
| Otros modelos de 0,3B de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

El autor no proporciona comparativas con modelos de terceros de tamaño similar; la única comparación documentada es frente a su propio modelo base.

## Limitaciones y advertencias

- Derivado no oficial: no está respaldado por taobao-mnn, el proyecto MNN ni los autores de MNN-Pocket; la model card lo indica de forma explícita.
- No apto para usos de alto riesgo: el autor desaconseja su uso en decisiones médicas, legales, financieras, de seguridad o que afecten a derechos o bienes.
- No es adecuado para recuperación factual de alta precisión, matemáticas complejas de largo alcance, generación de código complejo, razonamiento de contexto largo ni tareas de producción que exijan consistencia estricta.
- Sin alineamiento de seguridad específico: puede generar contenido erróneo, obsoleto, sesgado, incompleto o inapropiado; requiere revisión humana y salvaguardas de dominio.
- Los resultados de conocimiento (`fact`, `clean43`, `clean41`) dependen de un índice externo de Wikipedia en chino con `BAAI/bge-m3` que no se distribuye con el modelo; cargar el modelo en modo cerrado no reproduce esas cifras.
- Las evaluaciones proceden de tres conjuntos internos pequeños (100, 100 y 150 ítems); no equivalen a una evaluación exhaustiva de capacidades ni de seguridad. Las preguntas, respuestas y salidas por ítem no se publican.
- Sensibilidad al prompt, a los parámetros de generación, al backend y a la implementación de la evaluación; el autor recomienda revalidar en la tarea propia.
- Las cuantizaciones Q8_0, Q4_K_M y Q4_1 muestran retrocesos de precisión y estabilidad respecto a BF16; no deben interpretarse con las métricas del BF16.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia pública de uso en producción.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero deben respetarse las obligaciones de atribución (archivo `NOTICE`).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lhaody/MNN-Pocket-0.3B-Logic-Teacher-soup46
- GGUF en Hugging Face: https://huggingface.co/lhaody/MNN-Pocket-0.3B-Logic-Teacher-soup46-GGUF
- Modelo en ModelScope: https://www.modelscope.cn/models/dyang00/MNN-Pocket-0.3B-Logic-Teacher-soup46
- GGUF en ModelScope: https://www.modelscope.cn/models/dyang00/MNN-Pocket-0.3B-Logic-Teacher-soup46-GGUF
- Repositorio GitHub: https://github.com/newlhaody00/MNN-Pocket-0.3B-Logic-Teacher-soup46
- Modelo base: https://huggingface.co/taobao-mnn/MNN-Pocket-0.3B-Base
- `BAAI/bge-m3` en Hugging Face: https://huggingface.co/BAAI/bge-m3
- `BAAI/bge-m3` en ModelScope: https://modelscope.cn/models/BAAI/bge-m3
- Wikipedia en chino: https://zh.wikipedia.org
- Volcados de Wikimedia en chino: https://dumps.wikimedia.org/zhwiki/

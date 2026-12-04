# EuroVis2027-1181/LLaVA-OneVision-2-8B-SciVisCap

## Resumen

LLaVA-OneVision-2-8B-SciVisCap es un adaptador LoRA (Low-Rank Adaptation) publicado por el usuario EuroVis2027-1181 sobre el modelo multimodal LLaVA-OneVision-2-8B-Instruct, desarrollado originalmente por el equipo LMMS-Lab. El adaptador está especializado en la generación de pies de figura (captioning) de visualizaciones científicas (SciVis), un dominio en el que los modelos generalistas suelen producir descripciones genéricas o incorrectas por falta de familiaridad con las convenciones gráficas propias de la visualización de datos.

El repositorio contiene únicamente los pesos del adaptador (0,1 GB), no el modelo completo, y se distribuye bajo licencia Apache 2.0. Está entrenado sobre el dataset SciVisCap, también publicado por el mismo autor, durante 3 épocas con rango LoRA 8, alpha 32 y una longitud máxima de secuencia de 8.192 tokens. El modelo base es un transformer multimodal de 8.000 millones de parámetros con capacidad de procesamiento imagen-texto.

La relevancia de esta ficha es limitada pero concreta: se trata de un artefacto de investigación muy específico, con cero descargas y cero interacciones en el momento de la consulta, orientado a un caso de uso de nicho (descripción automática de figuras científicas). Resulta útil como ejemplo de adaptación paramétricamente eficiente de un VLM para un dominio técnico, pero no debe considerarse un modelo listo para producción general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer multimodal LLaVA-OneVision-2-8B-Instruct |
| Parametros totales | 8B (modelo base); adaptador LoRA de rango 8 (tamaño no disponible) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens (longitud máxima de secuencia en entrenamiento) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantización depende del modelo base) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre LLaVA-OneVision-2-8B-Instruct, un modelo de visión-lenguaje que combina un codificador visual con un decoder de lenguaje de 8.000 millones de parámetros y que emplea un proyector para alinear representaciones visuales y textuales. La adaptación se realiza mediante LoRA con rango 8 y alpha 32, lo que implica que solo se entrenan las matrices de bajo rango inyectadas en determinadas capas del modelo base, manteniendo congelados el resto de pesos. Esto reduce drásticamente el coste de entrenamiento y el tamaño del artefacto resultante (0,1 GB frente a los aproximadamente 16 GB del modelo completo en precisión de 16 bits).

El entrenamiento se llevó a cabo durante 3 épocas (checkpoint final) con un tamaño de batch de 8, tasa de aprendizaje 1e-4 con schedule coseno y warmup ratio de 0,1, sobre el dataset SciVisCap, que no está descrito en detalle en la información disponible (número de pares imagen-texto, composición o procedencia de las figuras). No se documenta el uso de RLHF ni DPO, ni innovaciones técnicas adicionales más allá del ajuste LoRA. Tampoco se especifica si el adaptador se aplicó únicamente al decoder de lenguaje o también al proyector multimodal.

## Capacidades

- Generación de descripciones textuales de visualizaciones científicas (gráficos, diagramas, mapas de calor, etc.), tarea principal para la que fue entrenado.
- Procesamiento imagen-texto: acepta una imagen y un prompt textual y devuelve texto, heredando la interfaz del modelo base LLaVA-OneVision-2-8B-Instruct.
- Razonamiento visual básico y respuesta a preguntas sobre imágenes, en la medida en que lo conserva el modelo base tras el ajuste LoRA.
- Soporte multilingüe: no disponible (no se documenta qué idiomas maneja el adaptador ni el modelo base).
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (modo thinking, audio, vídeo): no disponible.

## Casos de uso

- Descripción automática de figuras en artículos científicos: el adaptador puede generar pies de figura para gráficos y diagramas de publicaciones de visualización científica, reduciendo el trabajo manual de autores y editores.
- Indexación y búsqueda semántica de figuras en repositorios de papers: al producir descripciones textuales normalizadas, permite construir índices de búsqueda sobre figuras de congresos como EuroVis.
- Asistencia a revisores y editores: generación de borradores de descripción para verificar que una figura se explica de forma coherente con su contenido.
- Accesibilidad: producción de texto alternativo para figuras científicas en publicaciones y plataformas docentes, mejorando la accesibilidad para lectores con discapacidad visual.
- Enriquecimiento de datasets de SciVis: etiquetado automático de figuras para entrenar o evaluar otros modelos de captioning en el dominio.
- Prototipado de investigación en adaptación de VLMs: sirve como referencia reproducible de un ajuste LoRA de bajo rango sobre un modelo de 8B para un dominio técnico concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA en sí ocupa 0,1 GB, pero requiere cargar el modelo base LLaVA-OneVision-2-8B-Instruct. En precisión FP16, el modelo base necesita aproximadamente 16 GB de VRAM; en cuantización de 8 bits, en torno a 8-9 GB; en 4 bits, alrededor de 5-6 GB (estimaciones orientativas, no confirmadas en la información disponible).
- GPU recomendadas: A100 (40/80 GB) o H100 para FP16 sin cuantizar; RTX 4090 (24 GB) para FP16 con margen; RTX 3090/4080 (16-24 GB) para cuantización de 8 bits.
- Cabe en GPU de consumo: sí, en tarjetas con al menos 16 GB de VRAM si se cuantiza el modelo base; en 24 GB es viable en FP16.
- Opciones de despliegue: al ser un adaptador PEFT, debe cargarse junto con el modelo base mediante la librería `peft` y `transformers`. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI con este adaptador concreto.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LLaVA-OneVision-2-8B-SciVisCap (este) | 8B + LoRA r8 | 8.192 tokens | SciVis captioning | Apache 2.0 | Hugging Face, 0 descargas |
| LLaVA-OneVision-2-8B-Instruct (base) | 8B | no disponible | Visión-lenguaje general | no disponible en la informacion | Hugging Face (lmms-lab-encoder) |
| Otros adaptadores SciVis | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables específicos de captioning de visualizaciones científicas ni de sus resultados, por lo que la comparación cuantitativa no está disponible.

## Limitaciones y advertencias

- Artefacto de investigación sin validación externa: cero descargas y cero likes en el momento de la consulta; no hay evidencia de evaluación independiente.
- Es un adaptador LoRA, no un modelo autónomo: requiere descargar y cargar el modelo base LLaVA-OneVision-2-8B-Instruct, con el coste de almacenamiento y VRAM asociado.
- Dominio muy restringido: el ajuste sobre SciVisCap puede degradar el rendimiento en tareas generales de visión-lenguaje respecto al modelo base (olvido catastrófico parcial), aunque no se documenta ninguna evaluación al respecto.
- Riesgo de alucinación: como todo VLM, puede describir elementos inexistentes en la figura o malinterpretar ejes, escalas y leyendas; no se han publicado métricas de fidelidad.
- Idiomas: no se documenta qué idiomas soporta el adaptador ni si el entrenamiento fue monolingüe.
- Dataset de entrenamiento no descrito: se desconoce el tamaño, la procedencia y la licencia de SciVisCap, lo que dificulta evaluar sesgos y cobertura.
- Licencia Apache 2.0 declarada, pero el modelo base puede tener condiciones adicionales no verificadas en la información disponible; conviene revisar la licencia del modelo base antes de un uso comercial.
- No apto para producción sin evaluación previa: sin benchmarks, sin pruebas de robustez y sin documentación de latencia, no se recomienda su despliegue en entornos críticos.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/EuroVis2027-1181/LLaVA-OneVision-2-8B-SciVisCap
- Modelo base: https://huggingface.co/lmms-lab-encoder/LLaVA-OneVision-2-8B-Instruct
- Dataset SciVisCap: https://huggingface.co/datasets/EuroVis2027-1181/SciVisCap

# barozp/Qwen4-33B-A3B-Pruned-GGUF

## Resumen

Qwen4-33B-A3B-Pruned-GGUF es una cuantización GGUF del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario barozp. La particularidad del artefacto es que no se trata de una cuantización convencional: el autor ha eliminado 26 de los 256 expertos enrutados de cada capa (un 10,2 % del total), conservando 230 expertos por capa, y ha recortado el router en consecuencia. El resultado es un modelo de mezcla de expertos (MoE) con 32,54 mil millones de parámetros efectivos en lugar de los 35 B del original, empaquetado en cuatro niveles de cuantización de baja precisión (IQ1_M, IQ2_XXS, IQ2_XS e IQ2_S).

La relevancia del artefacto reside en su metodología de evaluación: el autor mide la divergencia KL (KLD) frente al modelo original sin podar y la compara, tamaño contra tamaño, con las cuantizaciones dinámicas de Unsloth. En los niveles más agresivos (IQ1_M e IQ2_XXS) el modelo podado supera a Unsloth con margen estadísticamente significativo (10,5σ y 6,1σ respectivamente), lo que sugiere que la poda de expertos poco utilizados es una vía eficiente para reducir el tamaño de descarga sin degradar proporcionalmente la calidad.

El modelo está pensado para despliegue en llama.cpp y entornos compatibles con GGUF, con licencia Apache 2.0 y una arquitectura MoE heredada íntegramente de Qwen4-35B-A3B. No se han publicado datos sobre longitud de contexto, idiomas soportados ni resultados de benchmarks de tareas en la información disponible más allá de MMLU-Pro y GSM8K parciales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer, derivada de Qwen4-35B-A3B |
| Parámetros totales | 53.021.161.344 (53,02 B) según safetensors del modelo base; 32,54 B en el modelo podado según la model card |
| Parámetros activos | 3 B (heredado de la nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S (con engram IQ4_NL en todos los niveles) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivos divididos en dos partes por nivel: backbone y engram) |

## Arquitectura y entrenamiento

El modelo es una poda de expertos del Qwen4-35B-A3B original. La arquitectura subyacente es un transformer con mezcla de expertos: 41 capas (0–39 más una capa MTP —multi-token prediction— en la posición 40), cada una con 256 expertos enrutados en el modelo original. El autor conserva 230 expertos por capa (un 89,8 %), eliminando 26 por capa, y recorta el router para que coincida con los índices conservados. Los índices de los expertos mantenidos se publican en el archivo `keep_l230.json`, con 41 listas de 230 índices.

No hay entrenamiento adicional, fine-tuning, merging ni recuantización: cada tensor conservado mantiene el tipo de cuantización y los bytes de las cuantizaciones dinámicas de Unsloth, de las que se parte. La poda se aplica sobre los GGUF de Unsloth y el router se ajusta para reflejar únicamente los expertos supervivientes. El modelo incluye un "engram" (tensor IQ4_NL byte-idéntico en todos los archivos, con sha256 cd720cc0…53da) que se mantiene constante entre niveles y permite comparar únicamente los backbones. La capa MTP está presente en el backbone y se reporta su tamaño tanto con como sin ella.

La selección de expertos se fijó antes de abrir el conjunto de evaluación sellado (GovReport test split) y ningún experto se eligió sobre él, aunque los niveles publicados sí se decidieron a partir de esos resultados. El texto de selección original fue pg19 (libros), por lo que los márgenes reportados en pg19 son optimistas.

## Capacidades

- Generación de texto conversacional: el tag `conversational` indica que el modelo está orientado a diálogo multi-turno.
- Razonamiento y conocimiento general: evaluado en MMLU-Pro (12.032 ítems) con un 74,28 en el nivel IQ1_M.
- Razonamiento matemático: evaluado en GSM8K, con resultado empatado frente a UD-IQ1_S según la model card.
- Mezcla de expertos con enrutamiento dinámico: 230 expertos por capa, 3 B de parámetros activos por token.
- Compatibilidad con llama.cpp y endpoints compatibles (tag `endpoints_compatible`).
- Capacidades multilingües: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Despliegue en hardware de gama media con memoria limitada: el nivel IQ1_M ocupa 9,91 GB de backbone (9,47 GB sin MTP) más 11,52 GB de engram, con una descarga total de 21,43 GB. Permite ejecutar un MoE de 3 B activos en equipos con 24 GB de VRAM o incluso en configuraciones con memoria unificada, allí donde el modelo original de 35 B no cabría con cuantizaciones de baja precisión.
- Evaluación comparativa de técnicas de poda de expertos: el artefacto incluye métricas de KLD, top-1 agreement y comparaciones estadísticas (σ) frente a Unsloth, lo que lo convierte en un caso de estudio reproducible para investigadores que trabajen en compresión de MoE.
- Generación de texto conversacional en local: el tag `conversational` y la licencia Apache 2.0 permiten integrarlo en asistentes de escritorio o herramientas de productividad sin dependencia de la nube, siempre que se acepte la degradación propia de las cuantizaciones de 1–2 bits.
- Razonamiento general y respuesta a preguntas: con un 74,28 en MMLU-Pro en el nivel IQ1_M, es adecuado para tareas de conocimiento general y QA donde no se requiera precisión de nivel frontier.
- Procesamiento de documentos gubernamentales e informes largos: la evaluación se realizó sobre GovReport (informes del gobierno de EE. UU.), lo que sugiere un comportamiento razonable en texto administrativo y técnico denso, aunque la longitud de contexto no está documentada.
- Investigación en eficiencia de inferencia: la comparación de KLD por tamaño de backbone entre niveles (0,1660 en IQ1_M frente a 0,1020 en IQ2_S) permite a ingenieros de sistemas elegir el punto de equilibrio entre tamaño de descarga y fidelidad al modelo original para sus pipelines.
- Experimentación con llama.cpp en entornos de CI: la estructura de archivos divididos (backbone + engram) y la disponibilidad de `keep_l230.json` facilitan la automatización de pruebas de regresión de calidad tras cambios en el runtime.

## Benchmarks y rendimiento

Los datos disponibles son métricas de fidelidad (KLD y top-1 agreement) frente al modelo sin podar Q8_0, no benchmarks de tareas completos. Se midieron sobre 64 × 2048 tokens de un conjunto sellado de GovReport.

| Archivo | Backbone | KLD | Unsloth al mismo tamaño | Diferencia | Top-1 agreement |
|---|---|---|---|---|---|
| IQ1_M | 9,91 GB | 0,1660 ± 0,0013 | 0,1837 | −9,6 % (menor), +10,5σ | 82,55 % |
| IQ2_XXS | 10,88 GB | 0,1380 ± 0,0011 | 0,1474 | −6,4 % (menor), +6,1σ | 84,23 % |
| IQ2_XS | 11,87 GB | 0,1179 ± 0,0010 | 0,1192 | −1,1 % (menor), +0,9σ | 85,44 % |
| IQ2_S | 12,80 GB | 0,1020 ± 0,0010 | 0,0988 | +3,2 % (mayor), −2,7σ | 86,68 % |

Referencia de Unsloth sobre el mismo texto:

| Archivo Unsloth | Backbone | KLD | Top-1 agreement |
|---|---|---|---|
| UD-IQ1_S | 9,75 GB | 0,1905 ± 0,0013 | 81,26 % |
| UD-IQ1_M | 10,83 GB | 0,1490 ± 0,0011 | 83,34 % |
| UD-IQ2_XXS | 11,88 GB | 0,1189 ± 0,0010 | 85,08 % |
| UD-IQ2_XS | 12,95 GB | 0,0959 ± 0,0008 | 86,63 % |

En pg19 (texto de selección, márgenes optimistas): IQ1_M 0,3232 frente a 0,3800 de Unsloth; IQ2_XXS 0,2624 frente a 0,3143; IQ2_XS 0,2221 frente a 0,2568; IQ2_S 0,1836 frente a 0,2177.

Comparación de tareas frente a UD-IQ1_S (conjuntos de test completos, engram IQ4_NL en ambos brazos):

| Tarea | UD-IQ1_S (9,75 GB) | IQ1_M (9,91 GB) | Δ (IC 95 %) |
|---|---|---|---|
| MMLU-Pro, 12.032 ítems | 72,76 | 74,28 | +1,52 [+0,80, +2,25] |
| GSM8K | empatado | empatado | no disponible |

No se han publicado resultados de benchmarks adicionales (HumanEval, MATH, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el backbone IQ1_M ocupa 9,91 GB (9,47 GB sin MTP) y el engram IQ4_NL 11,52 GB; la descarga total es de 21,43 GB. El nivel IQ2_S requiere 12,80 GB de backbone más 11,52 GB de engram (24,32 GB de descarga).
- GPU recomendadas: no disponibles en la información proporcionada. Por tamaño, un backbone de ~10–13 GB más engram de ~11,5 GB encaja en GPUs de 24 GB (RTX 3090, RTX 4090, A10G) si se carga el engram en memoria; para despliegues con mayor margen se necesitarían A100 o H100.
- ¿Cabe en GPU de consumo? El backbone IQ1_M (9,47 GB sin MTP) sí cabe en GPUs de 12 GB o más; el conjunto completo con engram requiere 24 GB o memoria unificada.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), y por extensión cualquier runtime compatible con GGUF. El tag `endpoints_compatible` sugiere compatibilidad con endpoints de inferencia estándar.
- Latencia y throughput: no disponibles en la información proporcionada. Al ser un MoE con 3 B de parámetros activos, el coste computacional por token es sustancialmente menor que el de un modelo denso de 32,54 B, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-33B-A3B-Pruned (este) | 32,54 B (3 B activos) | no disponible | Apache 2.0 | GGUF | 230/256 expertos por capa, niveles IQ1_M–IQ2_S |
| Qwen4-35B-A3B (original) | 35 B (3 B activos) | no disponible | Apache 2.0 | safetensors, GGUF | Referencia sin podar; mayor tamaño de descarga |
| Unsloth Qwen4-35B-A3B-GGUF | 35 B (3 B activos) | no disponible | Apache 2.0 | GGUF | Cuantizaciones dinámicas UD-IQ1_S a UD-IQ2_XS; peor KLD que este modelo en IQ1_M e IQ2_XXS al mismo tamaño |
| Poindexter-Labs Lite | no disponible | no disponible | no disponible | GGUF | Bundle de 15,98 GB con engram Q2_0 propio; menor descarga total que este artefacto |

La comparación principal es frente a las cuantizaciones de Unsloth del mismo modelo base: a igual tamaño de backbone, este modelo podado obtiene menor KLD en IQ1_M (0,1660 frente a 0,1837) e IQ2_XXS (0,1380 frente a 0,1474), está a la par en IQ2_XS y queda por detrás en IQ2_S (0,1020 frente a 0,0988). El autor indica explícitamente que para niveles superiores a IQ2_M las cuantizaciones de Unsloth son la mejor opción.

## Limitaciones y advertencias

- La poda elimina 26 expertos por capa (10,2 %); aunque la selección se hizo sin mirar el conjunto de evaluación, la capacidad del modelo queda reducida de forma permanente e irreversible.
- Los niveles publicados se eligieron a partir de los resultados en GovReport, por lo que ese conjunto no es estrictamente held-out para la decisión de qué niveles publicar (el autor lo reconoce).
- Los márgenes en pg19 son optimistas porque ese fue el texto de selección de método, número de expertos y archivos candidatos.
- En IQ2_S el modelo queda por detrás de Unsloth (−2,7σ, +3,2 % de KLD); no es la mejor opción en ese nivel.
- Las cuantizaciones de 1–2 bits (IQ1_M, IQ2_XXS) implican degradación de calidad inherente; el top-1 agreement del 82,55 % en IQ1_M indica que aproximadamente uno de cada seis tokens predichos difiere del modelo de referencia.
- El encabezado GGUF (`general.name` y `size_label`) se hereda del archivo fuente de Unsloth y describe el modelo sin podar; solo `expert_count` (230) refleja el valor podado, lo que puede confundir a herramientas que lean esos metadatos.
- No hay información sobre sesgos, idiomas soportados, longitud de contexto ni comportamiento en tool calling; no se debe asumir que conserva todas las capacidades del modelo base.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo podado en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/barozp/Qwen4-33B-A3B-Pruned-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizaciones de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Referencia Q8_0 (ggml-org): no disponible como enlace directo en la información proporcionada
- Paper, blog o demo: no disponible en la información proporcionada

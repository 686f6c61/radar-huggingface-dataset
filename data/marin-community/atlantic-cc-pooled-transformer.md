# marin-community/atlantic-cc-pooled-transformer

## Resumen

Atlantic-CC pooled transformer es un clasificador de texto pequeno (25,9 millones de parametros) desarrollado por marin-community como pieza intermedia de la cascada de clasificadores que construyo el corpus Atlantic-CC, un procesamiento de 17,1 billones de tokens de Common Crawl alojado por Common Crawl. Su funcion es asignar a una pagina web completa una probabilidad P(useful), es decir, la probabilidad de que el contenido sea util para el preentrenamiento de modelos de lenguaje, leyendo hasta 8.192 tokens de ModernBERT y agrupandolos en ventanas de 64.

El modelo no es un generador de texto ni un asistente conversacional: es una herramienta de filtrado de datos a escala web. Se situa en la segunda etapa de una cascada de tres clasificadores (fastText, este pooled transformer y un clasificador ModernBERT), y su papel es descartar rapidamente paginas claramente inutiles y derivar los casos dudosos al siguiente clasificador, mas costoso.

Es relevante porque documenta una metodologia reproducible de curacion de datos a gran escala: el paper asociado (arXiv:2612.02061) describe como la curacion generativa produce datos mas grandes y de mayor calidad para preentrenar LLMs. La arquitectura es una variante de transformer con pooling por ventanas, entrenada desde cero durante una epoca sobre 88,8 millones de paginas, con licencia OpenMDW-1.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con pooling por ventanas (marin_pooled_transformer), tokenizador de ModernBERT-base |
| Parametros totales | 25.946.624 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens ModernBERT |
| Tipos de cuantizacion | no disponible (la model card recomienda cargar en float32; el modelo redondea internamente las entradas de sus productos matriciales a bfloat16) |
| Idiomas soportados | no disponible (no evaluado por idioma) |
| Licencia | OpenMDW-1.1 (tokenizador Apache-2.0, de ModernBERT-base) |
| Formato de pesos | safetensors (con codigo custom); se menciona tambien un checkpoint original Levanter en `levanter/` |

## Arquitectura y entrenamiento

Se trata de un transformer pequeno con un mecanismo de pooling por ventanas de 64 tokens sobre la salida del encoder, lo que permite agregar la informacion de una pagina completa (hasta 8.192 tokens) en una unica puntuacion P(useful). El tokenizador es el de ModernBERT-base. Internamente, el modelo redondea las entradas de sus productos matriciales a bfloat16, replicando la numerica de los TPUs que puntuaron Atlantic-CC, aunque los pesos deben cargarse en float32.

El entrenamiento se realizo desde cero durante una sola epoca sobre 88,8 millones de paginas procedentes de 3.117 WARCs de Common Crawl. Las etiquetas se obtuvieron segun si un pipeline de extraccion basado en LLM conservaba o no cada pagina; es decir, el modelo destila el criterio de utilidad de ese pipeline. Internamente se le denomina "pooled-90M", en referencia al tamano del conjunto de datos. En evaluacion alcanzo un mejor F1 de 0,8483 sobre 6.477 paginas de 89 WARCs reservados. La reproducibilidad es alta: sobre 2.000 documentos publicados, el codigo reproduce las puntuaciones almacenadas con una mediana de |ΔP| de 2,4e-7 (maximo 6,0e-4) y enruta todos ellos igual que produccion.

## Capacidades

- Clasificacion binaria de paginas web: devuelve P(useful) para el contenido principal de una pagina.
- Procesamiento de paginas largas: lee hasta 8.192 tokens, con pooling en ventanas de 64.
- Filtrado en cascada: opera con umbrales definidos (P ≥ 0,8883 conserva, P < 0,079 descarta, valores intermedios se derivan al clasificador ModernBERT).
- Normalizacion especifica: espera texto de contenido principal de resiliparse-rs, con espacios colapsados, en minusculas y truncado a 65.536 caracteres antes de la tokenizacion.
- No soporta tool calling, agentes, razonamiento multi-paso, vision ni audio.
- Capacidades multilingues: no evaluadas ni documentadas por idioma.

## Casos de uso

- Construccion de corpus de preentrenamiento: filtrar volcados de Common Crawl para retener paginas con contenido util antes de entrenar un LLM, usando el modelo como etapa intermedia de la cascada.
- Limpieza de datasets web propios: puntuar paginas rastreadas y descartar automaticamente las que caigan por debajo del umbral de 0,079, reduciendo el coste de revision manual.
- Deduplicacion y priorizacion de crawls: ordenar paginas por P(useful) para procesar primero el contenido de mayor valor en pipelines con presupuesto limitado.
- Investigacion sobre curacion de datos: reproducir el pipeline Atlantic-CC y estudiar el efecto de la calidad de datos en el preentrenamiento, dado que el paper y el codigo estan publicados.
- Enrutado inteligente en pipelines de datos: usar los umbrales del modelo para decidir que paginas requieren un clasificador mas caro (ModernBERT) y cuales pueden resolverse con este modelo pequeno.
- Auditoria de extraccion de contenido: detectar paginas mal extraidas o con boilerplate (menus, "Home | About | Log in") que el modelo puntua como no utiles, como control de calidad del extractor.
- Filtrado a gran escala en CPU/GPU modestas: al tener solo 25,9 M de parametros, puede ejecutarse sobre millones de paginas con recursos limitados.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Mejor F1 (evaluacion) | 0,8483 |
| Conjunto de evaluacion | 6.477 paginas de 89 WARCs reservados |
| Reproducibilidad (2.000 documentos) | mediana \|ΔP\| 2,4e-7; maximo 6,0e-4 |
| Tasa de aceptacion en la cascada v1.0 | 18,3% de las paginas que pasaron fastText |
| Tasa de derivacion al siguiente clasificador | 34,5% |
| Tasa de descarte | 47,1% |

No se han publicado en la informacion disponible comparaciones con MMLU, HumanEval, GSM8K ni otros benchmarks de LLM, ya que el modelo no es un generador de texto.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en float32 para los 25,9 M de parametros (el repo ocupa 0,2 GB); en la practica el cuello de botella es el tamano de lote y la longitud de secuencia (hasta 8.192 tokens).
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; tambien funciona en CPU para volumenes moderados.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en CPU.
- Opciones de despliegue: transformers con `trust_remote_code=True` (uso documentado); existe una implementacion en JAX en el repositorio de GitHub. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, y al ser un clasificador con codigo custom su soporte en esos motores no esta garantizado.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia |
|---|---|---|---|---|
| Atlantic-CC pooled transformer | 25,9 M | 8.192 tokens | Clasificacion P(useful) | OpenMDW-1.1 |
| Atlantic-CC ModernBERT (mismo proyecto) | no disponible | no disponible | Clasificacion P(useful), etapa final de la cascada | no disponible |
| fastText (etapa inicial de la cascada) | no disponible | no disponible | Clasificacion rapida de paginas | no disponible |

No se dispone de datos de rendimiento comparables entre estas etapas en la informacion proporcionada, salvo las tasas de enrutado de la cascada. No se han identificado otros modelos publicos equivalentes de filtrado de Common Crawl con los que comparar.

## Limitaciones y advertencias

- Hereda la nocion de "contenido util" de un unico pipeline de extraccion basado en LLM; no se evaluo por idioma, dominio ni con textos de otros extractores.
- No es un filtro de toxicidad, seguridad, informacion personal, valor educativo ni licencias.
- Las puntuaciones cercanas a los umbrales 0,079 y 0,8883 dependen de detalles de coma flotante; otro hardware puede enrutar de forma distinta algunas paginas.
- Requiere la normalizacion exacta de la cascada (resiliparse-rs, espacios colapsados, minusculas, truncado a 65.536 caracteres) para reproducir el comportamiento de produccion.
- La model card lo describe como artefacto de investigacion no probado adecuadamente y potencialmente inseguro; uso en produccion bajo responsabilidad del usuario.
- Licencia OpenMDW-1.1: conviene revisar sus terminos para uso comercial; el tokenizador es Apache-2.0 (ModernBERT-base).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/marin-community/atlantic-cc-pooled-transformer
- Clasificador ModernBERT de la cascada: https://huggingface.co/marin-community/atlantic-cc-modernbert
- Paper (arXiv): https://arxiv.org/abs/2612.02061
- Repositorio del proyecto: https://github.com/marin-community/atlantic-cc
- Documentacion de clasificadores: https://github.com/marin-community/atlantic-cc/blob/main/docs/classifiers.md
- Comunidad en Discord: https://discord.gg/fFmDdZsQzV

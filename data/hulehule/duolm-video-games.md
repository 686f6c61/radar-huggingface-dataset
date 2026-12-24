# hulehule/DuoLM-Video-Games

## Resumen
DuoLM-Video-Games es un modelo de ranking de candidatos (pipeline `text-ranking`) desarrollado por el usuario hulehule y publicado en Hugging Face el 22 de octubre de 2026. Está orientado a recomendación personalizada en el dominio de videojuegos y se obtiene mediante destilación de conocimiento a partir de un modelo profesor, según indican las etiquetas del repositorio. Utiliza la librería `duolm` y se distribuye en formato safetensors con licencia Apache 2.0.

El modelo parte de Qwen/Qwen3-0.6B-Base (y referencia también a Qwen/Qwen3-Embedding-0.6B), por lo que su arquitectura subyacente es un transformer denso de aproximadamente 0,6 mil millones de parámetros, aunque los metadatos del Hub suman 1.191.827.456 parámetros de pesos completos, lo que sugiere posibles copias adicionales de cabezales o pesos duplicados. Su propósito es puntuar y ordenar listas de candidatos (ítems de videojuegos) en función de texto, dentro de sistemas de recomendación.

Su relevancia radica en que aborda el ranking de candidatos con un modelo de lenguaje compacto ajustado por destilación, lo que permite desplegar personalización a bajo coste computacional frente a enfoques basados en modelos de gran tamaño. El repositorio es de acceso restringido (gated) y requiere aceptar las condiciones en Hugging Face antes de la descarga.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso derivado de Qwen3-0.6B-Base (según etiquetas base_model); detalles específicos de la arquitectura DuoLM no disponibles |
| Parametros totales | 1.191.827.456 (metadatos de pesos del Hub); el modelo base Qwen3-0.6B tiene ~0,6B |
| Parametros activos | No disponible (no es MoE según la información) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizaciones publicadas no indicadas) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
No se dispone de una descripción detallada de la arquitectura DuoLM en la información proporcionada. Las etiquetas indican que el modelo es un fine-tune de Qwen/Qwen3-0.6B-Base, con referencia adicional a Qwen/Qwen3-Embedding-0.6B como modelo base, y que se apoya en la librería `duolm` para su carga e inferencia. El pipeline declarado es `text-ranking`, con etiquetas de recomendación y personalización de candidatos y destilación de conocimiento.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. La única referencia a un documento técnico es el identificador arXiv 2610.24481 incluido en las etiquetas del repositorio, del que no se detallan contenidos en los datos aportados.

## Capacidades
- Ranking de candidatos basado en texto: puntúa y ordena listas de ítems (juegos) según relevancia o preferencia personalizada.
- Personalización: el pipeline `personalized-recommendation` sugiere capacidad de adaptar el ranking al perfil del usuario.
- Destilación de conocimiento: orientado a imitar el comportamiento de un modelo profesor en la tarea de ranking.
- Procesamiento de texto en inglés únicamente.
- Integración con la librería `duolm` para su ejecución.
- No se dispone de información sobre tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de razonamiento extendido.

## Casos de uso
- Ranking de catálogo en tiendas de videojuegos: el modelo puede ordenar una lista de candidatos (juegos recuperados por un sistema previo) y reordenarlos según la probabilidad de relevancia para el usuario, reduciendo la dependencia de modelos de mayor tamaño.
- Sistemas de recomendación en dos fases: integrado como re-ranker tras un recuperador (recall) para la fase de ranking en pipelines de recomendación personalizada.
- Personalización de tiendas digitales y plataformas de suscripción de juegos: sirve para ordenar recomendaciones por perfil de usuario con un modelo compacto desplegable en infraestructura limitada.
- Investigación sobre destilación en recomendación: al ser un modelo derivado de un profesor, puede servir como referencia para estudiar el impacto de la destilación en tareas de ranking.
- Reordenación de resultados de búsqueda en el dominio de videojuegos: dado el pipeline `text-ranking`, aplicable a búsquedas textuales dentro de catálogos.
- Evaluación comparativa de modelos compactos en tareas de ranking: su tamaño de ~0,6B y licencia Apache 2.0 lo hacen adecuado como línea base en experimentos de personalización.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en float16/BF16: aproximadamente 2,4 GB para los pesos de ~1.191.827.456 parámetros, más overhead de activaciones y contexto (que depende de la longitud de secuencia, no disponible).
- En cuantización de 8 bits: ~1,2 GB de pesos; en 4 bits: ~0,6 GB, sin datos oficiales de cuantizaciones publicadas.
- GPU recomendadas: no hay recomendaciones oficiales en la información; por tamaño, cabría en GPU de consumo como RTX 3060, RTX 4070 o RTX 4090 para inferencia, aunque no está confirmado.
- Opciones de despliegue: la librería declarada es `duolm`; no se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DuoLM-Video-Games | 1.191.827.456 (metadatos); ~0,6B base | No disponible | Sin benchmarks publicados | Apache 2.0 | Acceso restringido (gated) |
| Qwen/Qwen3-0.6B-Base | ~0,6B | No disponible | Sin datos en esta ficha | Apache 2.0 (según el modelo base) | Público en Hugging Face |
| Qwen/Qwen3-Embedding-0.6B | ~0,6B | No disponible | Sin datos en esta ficha | Apache 2.0 (según el modelo base) | Público en Hugging Face |

No se han identificado otros modelos de ranking de candidatos en la información proporcionada; la comparação se limita a los modelos base declarados.

## Limitaciones y advertencias
- El modelo solo está entrenado/evaluado en inglés (`en`), por lo que su uso en castellano y otros idiomas no está garantizado.
- No se han publicado benchmarks, por lo que no es posible verificar su calidad frente a alternativas.
- Acceso restringido: el repositorio es gated y requiere aceptar las condiciones en Hugging Face; el uso comercial está cubierto por Apache 2.0, pero debe revisarse cualquier condición adicional asociada al acceso.
- La discrepancia entre los ~0,6B parámetros del modelo base y los 1.191.827.456 parámetros reportados en los metadatos del Hub debe verificarse antes de dimensionar despliegues.
- No se dispone de información sobre sesgos, riesgo de alucinación, límites de contexto ni comportamiento en producción.
- La dependencia de la librería `duolm` puede limitar la compatibilidad con ecosistemas de despliegue estándar.

## Enlaces
- Hugging Face: https://huggingface.co/hulehule/DuoLM-Video-Games
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B-Base
- Modelo base alternativo: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B
- Paper (arXiv 2610.24481): https://arxiv.org/abs/2610.24481

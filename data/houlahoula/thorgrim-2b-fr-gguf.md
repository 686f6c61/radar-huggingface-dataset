# houlahoula/thorgrim-2b-fr-GGUF

## Resumen

thorgrim-2b-fr es un modelo de generación de texto en francés obtenido mediante un ajuste fino con LoRA sobre el modelo base Qwen/Qwen3.5-2B, y posteriormente destilado a partir del profesor mistral-small-latest (API de Mistral). Lo desarrolla el usuario houlahoula y su propósito es encarnar a Thorgrim Brasenclume, un personaje no jugador enano herrero del universo de Dungeons & Dragons (Reinos Olvidados), con personalidad, historia familiar y forma de hablar propias.

El modelo responde únicamente en francés, en primera persona y manteniéndose en el papel del personaje. No es un modelo de propósito general, sino un artefacto de rol conversacional orientado a la interpretación de un personaje concreto. El checkpoint de entrenamiento declarado es Qwen/Qwen3.5-2B y la referencia de estudiante para la destilación es unsloth/Qwen3.5-2B-GGUF en cuantización Q4_K_M.

Con 1.881.825.088 parámetros reales (según los safetensors del repositorio), se distribuye como GGUF cuantizado en Q4_K_M, con un tamaño de repositorio de 1,3 GB. La información pública disponible es muy escasa: no hay resultados de benchmarks, no se declara licencia y el número de descargas y likes es cero en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen/Qwen3.5-2B), ajuste fino con LoRA y destilación |
| Parámetros totales | 1.881.825.088 (1,88 B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q4_K_M (única publicada en el repositorio) |
| Idiomas soportados | Francés (fr) |
| Licencia | No disponible |
| Formato de pesos | GGUF (Q4_K_M); el modelo base es safetensors, pero el artefacto publicado es GGUF |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo Qwen/Qwen3.5-2B, un transformer decoder-only de aproximadamente 1,88 mil millones de parámetros. Sobre esa base se aplicó un ajuste fino con LoRA para dotar al modelo de la persona de Thorgrim Brasenclume, y posteriormente un proceso de destilación cuyo profesor fue mistral-small-latest a través de la API de Mistral. El resultado se exportó como GGUF autónomo de solo texto en cuantización Q4_K_M.

La model card no detalla el volumen de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. Tampoco se especifica la configuración de LoRA (rango, alpha, capas objetivo). La innovación técnica declarada se limita al uso combinado de LoRA y destilación desde un profesor de mayor tamaño para transferir el estilo y el conocimiento del personaje a un modelo pequeño.

## Capacidades

- Generación de texto conversacional en francés, en primera persona y manteniéndose en el papel del personaje.
- Interpretación de rol con personalidad, historia, familia y forma de hablar definidas (enano herrero de Reinos Olvidados).
- Respuesta restringida al francés; no se declara soporte de otros idiomas.
- No se declara soporte de tool calling ni function calling.
- No se declara soporte de agentes ni razonamiento multi-paso.
- No se declara capacidad de visión, audio ni modo de pensamiento (thinking mode).
- Capacidad multilingüe: no disponible (solo francés).

## Casos de uso

- Interpretación de personaje en partidas de rol: el modelo encarna a Thorgrim Brasenclume en conversaciones con jugadores, manteniendo coherencia de personalidad y trasfondo gracias al ajuste fino específico sobre ese personaje.
- Generación de diálogos para módulos de Dungeons & Dragons: útil para redactar intervenciones del PNJ en escenarios de Reinos Olvidados sin necesidad de un modelo grande.
- Prototipado de NPC conversacionales en videojuegos: al ser un GGUF de 1,3 GB, puede ejecutarse en local para pruebas de diálogo ramificado con un personaje fijo.
- Asistencia a Dungeon Masters: generación rápida de respuestas del herrero en francés durante una sesión, con bajo coste computacional.
- Demostración de ajuste fino con LoRA y destilación: sirve como ejemplo reproducible de cómo adaptar un modelo de 2 B a una persona concreta mediante un profesor vía API.
- Despliegue en hardware modesto para pruebas de rol: al caber en cuantización Q4_K_M, permite experimentar con inferencia local en equipos de gama consumer.
- Evaluación de fidelidad de personaje: caso de estudio para medir hasta qué punto un modelo pequeño mantiene detalles de una ficha de personaje sin desviarse.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La propia model card indica que no se reporta ningún resultado de evaluación y advierte de que un modelo pequeño puede equivocarse en los detalles de la ficha del personaje.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5-2 GB en cuantización Q4_K_M (tamaño del archivo de 1,3 GB más overhead de contexto y caché KV).
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM; tarjetas como RTX 3060, RTX 4060, RTX 4090 o superiores son suficientes y holgadas.
- Cabe en GPU consumer: sí, en la práctica totalidad de GPU dedicadas modernas e incluso en algunas integradas con memoria unificada suficiente.
- Opciones de despliegue: llama.cpp (la model card muestra el comando `llama cli -m thorgrim-2b-fr-Q4_K_M.gguf`), Ollama, LM Studio y otros runners compatibles con GGUF. vLLM y TGI no están indicados de forma explícita para este artefacto GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| thorgrim-2b-fr | 1,88 B | No disponible | Francés | No disponible | GGUF Q4_K_M | Ajuste LoRA + destilación para un personaje concreto |
| Qwen/Qwen3.5-2B (base) | ~2 B | No disponible | Multilingüe | No disponible | Safetensors | Modelo generalista del que deriva |
| unsloth/Qwen3.5-2B-GGUF | ~2 B | No disponible | Multilingüe | No disponible | GGUF | Referencia de estudiante usada en la destilación |

La comparación con alternativas de la misma categoría (modelos pequeños de rol o de personaje) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo responde en francés; no se declara soporte de castellano ni de otros idiomas.
- Riesgo de alucinación sobre los detalles de la ficha del personaje: la propia model card advierte de que un modelo pequeño puede equivocarse en esos datos.
- No se declara licencia, por lo que el uso comercial queda sin garantías jurídicas explícitas y requiere contactar con el autor.
- El alcance es muy restringido: está diseñado para interpretar a un personaje concreto y no como modelo de propósito general.
- No se declaran capacidades de tool calling, agentes, visión ni razonamiento multi-paso.
- No hay benchmarks publicados que permitan estimar su calidad frente a alternativas.
- El repositorio no tiene descargas ni likes, lo que indica ausencia de validación por parte de la comunidad.
- La fecha de creación indicada (2026-12-07) es futura respecto a la fecha habitual de consulta, lo que conviene verificar antes de usarlo en producción.
- El contenido generado pertenece a un universo de ficción; los hechos que emite no deben tratarse como información real.

## Enlaces

- Hugging Face: https://huggingface.co/houlahoula/thorgrim-2b-fr-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Estudiante de referencia GGUF: https://huggingface.co/unsloth/Qwen3.5-2B-GGUF
- Profesor (API Mistral): https://mistral.ai (mistral-small-latest)
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.

# 4everImmortality/dafeiyu-qwen35-9b-dora

## Resumen

El modelo `dafeiyu-qwen35-9b-dora` es un adaptador PEFT (LoRA con la variante DoRA) desarrollado por el usuario 4everImmortality sobre el modelo base Qwen/Qwen3.5-9B. Se trata de un ajuste fino orientado a la personificación de un personaje de rol, concretamente una VTuber de anime llamada "Dafeiyu" (大肥鱼), pensado para generación de texto conversacional en chino e inglés. El repositorio contiene únicamente los pesos del adaptador (0,3 GB), no el modelo completo, por lo que requiere cargar primero el modelo base.

La relevancia de este modelo es limitada y de nicho: se trata de un experimento histórico del autor, que en su propia model card remite al modelo GGUF actual (versión 1.0.0) como el que se usa en producción para su estudio de VTuber. Por tanto, esta ficha describe un artefacto de investigación más que un modelo listo para producción general.

Arquitectura, número de parámetros y contexto heredan las características del modelo base Qwen3.5-9B, del que no se proporcionan detalles específicos en la información disponible. No se han publicado datos de benchmarks ni especificaciones técnicas detalladas del adaptador.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT (DoRA) sobre transformer Qwen3.5-9B (detalles del base no disponibles) |
| Parámetros totales | 9B (modelo base); adaptador no disponible en número de parámetros |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (heredada del base Qwen3.5-9B) |
| Tipos de cuantización | no disponible (el adaptador se distribuye en safetensors; el base admite las cuantizaciones que soporte) |
| Idiomas soportados | chino (zh), inglés (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/DoRA); requiere el modelo base Qwen/Qwen3.5-9B |

## Arquitectura y entrenamiento

El artefacto es un adaptador DoRA (Weight-Decomposed Low-Rank Adaptation), una variante de LoRA que descompone los pesos en magnitud y dirección para mejorar la capacidad de ajuste con el mismo presupuesto de parámetros. Se aplica sobre el transformer Qwen3.5-9B, cuyas características arquitectónicas específicas (número de capas, atención, contexto nativo) no se detallan en la información proporcionada.

El entrenamiento se orientó a roleplay y personificación de una VTuber de anime, según las etiquetas del repositorio (anime, vtuber, roleplay, dafeiyu). El autor ofrece un archivo `training_metrics.json` con el registro de entrenamiento, pero no se han publicado en la información disponible el número de tokens, la composición del dataset ni si hubo etapas de RLHF o DPO. El uso previsto es cargar el base con su plantilla de chat nativa y aplicar el adaptador mediante PEFT.

## Capacidades

- Generación de texto conversacional en chino e inglés.
- Roleplay e interpretación de personaje (VTuber "Dafeiyu") con estilo consistente.
- Conversación multi-turno orientada a entretenimiento y streaming.
- Hereda las capacidades generales del modelo base Qwen3.5-9B (razonamiento, código, matemáticas), aunque el ajuste está especializado en personificación y puede degradar el rendimiento general.
- Soporte de tool calling: no confirmado para el adaptador (depende del base).
- Capacidades multimodales, de audio o de visión: no disponibles.
- Modo de razonamiento extendido: no disponible en la información.

## Casos de uso

- Personificación de VTuber en directo: el adaptador reproduce el estilo del personaje "Dafeiyu" para respuestas en chat durante emisiones, cargando el base Qwen3.5-9B y aplicando el adaptador con PEFT.
- Chatbot de rol para comunidades de anime: despliegue de un asistente conversacional con personalidad fija en foros o Discord, en chino o inglés.
- Prototipado de personajes: servir como punto de partida para experimentar con DoRA sobre un base de 9B y evaluar la fidelidad de la personificación.
- Investigación sobre ajuste eficiente: estudiar el efecto de DoRA frente a LoRA en tareas de roleplay con presupuesto reducido (adaptador de 0,3 GB).
- Generación de diálogos para fan fiction o guiones: producir intervenciones coherentes con el personaje en chino e inglés.
- Reproducción de experimentos: el autor publica `training_metrics.json`, lo que permite replicar el pipeline de entrenamiento con la plantilla de chat nativa del base.
- Integración en demos de streaming: usar el adaptador junto con el base para pruebas de interacción en tiempo real antes de migrar a la versión GGUF de producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El adaptador pesa 0,3 GB, pero requiere cargar el modelo base Qwen3.5-9B completo en memoria.
- VRAM estimada para el base en precisión completa (FP16/BF16): aproximadamente 18 GB, más overhead del adaptador y del contexto.
- VRAM estimada con cuantización de 8 bits: en torno a 9-10 GB; con 4 bits: en torno a 5-6 GB.
- GPU recomendadas para FP16: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB).
- Cabe en GPU de consumo con cuantización: RTX 4090, RTX 3090 (24 GB) en FP16 ajustado; RTX 4080/4070 Ti (16 GB) o inferiores solo con cuantización de 8 o 4 bits.
- Opciones de despliegue: PEFT + Transformers para cargar el adaptador; vLLM o TGI si se fusiona el adaptador con el base; llama.cpp/Ollama solo tras convertir el modelo fusionado a GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| dafeiyu-qwen35-9b-dora | 9B (base) + adaptador | no disponible | no disponible | safetensors (PEFT/DoRA) | Adaptador de rol sobre Qwen3.5-9B |
| dafeiyu-qwen35-9b-gguf | 9B (base) | no disponible | no disponible | GGUF | Versión actual en producción según el autor |
| Qwen/Qwen3.5-9B | 9B | no disponible | no disponible | safetensors | Modelo base sin ajuste de personaje |

No se dispone de datos de rendimiento para establecer comparaciones cuantitativas con alternativas de roleplay de la misma categoría.

## Limitaciones y advertencias

- El repositorio contiene solo el adaptador; no es un modelo autónomo y requiere el base Qwen/Qwen3.5-9B y PEFT para funcionar.
- El autor lo describe como un experimento histórico; la versión recomendada para uso real es el GGUF 1.0.0 del mismo autor.
- El ajuste de personaje puede degradar capacidades generales (razonamiento, código, matemáticas) respecto al base.
- Idiomas limitados a chino e inglés; el castellano no está soportado de forma declarada.
- Licencia no disponible: no se puede confirmar el uso comercial; conviene verificar la licencia del modelo base y del adaptador antes de desplegar.
- Riesgo de alucinación y de respuestas fuera de personaje, habitual en adaptadores de roleplay con datasets pequeños.
- Sesgos del dataset de entrenamiento no documentados.
- Sin benchmarks publicados: el rendimiento real no está validado de forma objetiva.
- Popularidad muy baja (94 descargas, 0 likes) y sin mantenimiento reciente más allá de noviembre de 2026.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/4everImmortality/dafeiyu-qwen35-9b-dora
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Versión GGUF actual del autor: https://huggingface.co/4everImmortality/dafeiyu-qwen35-9b-gguf
- Métricas de entrenamiento: https://huggingface.co/4everImmortality/dafeiyu-qwen35-9b-dora/blob/main/training_metrics.json

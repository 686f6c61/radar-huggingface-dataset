# bartowski/Ateron_Gemma-4-GemClone-31B-GGUF

## Resumen

Ateron_Gemma-4-GemClone-31B es un modelo de lenguaje de 30.697.345.596 parámetros (aproximadamente 31B) desarrollado por Ateron mediante la fusión (merge) de varios finetunes de Gemma 4 31B, tomando el modelo instruct de Gemma 4 31B como base común. Está orientado a roleplay y escritura creativa de formato largo, es decir, ficción narrativa y conversaciones con personajes. La versión aquí descrita es la cuantización GGUF realizada por bartowski usando llama.cpp (release b12843) con optimización imatrix.

El modelo se distribuye bajo licencia Apache 2.0 y declara soporte únicamente para inglés. Su pipeline declarado es "any-to-any", lo que refleja la capacidad multimodal del modelo base (texto, imagen y audio con fichero mmproj). No incorpora decodificación especulativa según la documentación del autor de la cuantización.

La relevancia de esta ficha radica en que ofrece un checkpoint fusionado de 31B en formato GGUF con un abanico amplio de cuantizaciones (desde bf16 hasta IQ3_M), lo que permite desplegarlo en hardware de consumo con pérdidas de calidad controladas, algo útil para quienes trabajan con generación creativa y roleplay en local.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Gemma 4 31B); detalles de capas y atención no disponibles |
| Parámetros totales | 30.697.345.596 (~31B) |
| Parámetros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | bf16, Q8_0, Q6_K_L, Q6_K, Q6_K_S, Q5_K_M, Q5_K_S, Q4_K_L, Q4_1, Q4_K_M, IQ4_NL, Q4_K_S, Q4_0, IQ4_XS, IQ3_M, Q3_K_L (lista parcial en la información disponible) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base original) |

## Arquitectura y entrenamiento

El modelo es el resultado de una fusión de varios finetunes de Gemma 4 31B mediante mergekit, tomando como base común el modelo instruct de Gemma 4 31B. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO en los finetunes fusionados. La model card indica que el propósito es roleplay y escritura creativa, con soporte de entrada multimodal (texto, imagen y audio mediante fichero mmproj) heredado del modelo base.

La innovación técnica destacable en esta distribución es el uso de imatrix para la cuantización con llama.cpp, que mejora la calidad de las cuantizaciones de baja precisión al calibrar los pesos con estadísticas de activaciones. No se declara decodificación especulativa. El formato de prompt emplea tokens especiales de turno (`<|turn>`, `<turn|>`) y un canal de pensamiento (`<|channel>thought`), e incluye un formato específico para definición de herramientas (tool declarations) en el prompt de sistema.

## Capacidades

- Generación de texto para ficción narrativa de formato largo y conversaciones de roleplay con personajes.
- Escritura creativa: continuación de relatos, diálogo de personajes y estilo narrativo.
- Razonamiento con canal de pensamiento explícito mediante el canal `thought` del formato de prompt.
- Soporte de tool calling / function calling mediante declaraciones de herramientas en el prompt de sistema.
- Capacidad multimodal de entrada: texto, imagen y audio (requiere fichero mmproj para imagen y audio).
- Capacidades multilingües limitadas al inglés según la model card.
- No se documentan capacidades de agentes multi-paso ni modos de razonamiento extendido más allá del canal thought.

## Casos de uso

- Roleplay conversacional con personajes: el modelo está específicamente fusionado para mantener personajes coherentes en conversaciones multi-turno, con un formato de prompt que separa sistema, usuario y modelo.
- Escritura de ficción de formato largo: adecuado para generar capítulos, continuar relatos y mantener consistencia narrativa en textos extensos, gracias a sus 31B parámetros.
- Asistente de escritura creativa en local: desplegado con llama.cpp u Ollama, permite generar borradores y variaciones de escenas sin enviar datos a servicios externos.
- Generación de diálogos para guiones o videojuegos: el formato de turnos y el canal de pensamiento facilitan producir diálogos con intención y matices de personaje.
- Integración con herramientas en flujos de chat: el soporte de declaraciones de herramientas permite conectar el modelo a funciones externas (por ejemplo, consultar precios de acciones) dentro de una interfaz conversacional.
- Prototipado de experiencias multimodales: con el fichero mmproj, se pueden construir demos que reciban imagen o audio además de texto para narrativas interactivas.
- Evaluación de técnicas de merge y cuantización: útil para investigadores que comparan la calidad de distintas cuantizaciones (Q4_K_M frente a Q6_K, por ejemplo) sobre un mismo checkpoint fusionado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización: bf16 ~61,41 GB; Q8_0 ~32,64 GB; Q6_K ~26,96 GB; Q5_K_M ~23,50 GB; Q4_K_M ~19,52 GB; IQ4_XS ~17,23 GB; IQ3_M ~16,40 GB.
- GPU recomendadas: A100 80 GB o H100 para bf16; A100 40 GB o RTX 6000 Ada para Q8_0 y Q6_K; RTX 4090 (24 GB) para Q5_K_M, Q4_K_M e inferiores.
- Cabe en GPU de consumo: sí, con cuantizaciones Q5_K_M y menores en tarjetas de 24 GB (RTX 3090, RTX 4090); Q4_K_M e IQ4_XS en tarjetas de 16-20 GB con margen ajustado.
- Opciones de despliegue: llama.cpp (versión b12843 o superior), Ollama, y servidores compatibles con GGUF; los endpoints declarados son compatibles con la API de OpenAI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Ateron_Gemma-4-GemClone-31B (GGUF) | ~31B | No disponible | Apache 2.0 | GGUF | Merge orientado a roleplay; multimodal con mmproj |
| Gemma 4 31B instruct (base) | ~31B | No disponible | No disponible en la información | safetensors / GGUF | Modelo base común de la fusión; propósito general |
| Otros finetunes de Gemma 4 31B fusionados | ~31B | No disponible | No disponible | No disponible | Componentes del merge; no se detallan |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo declara soporte de inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- Al ser un merge de finetunes orientados a roleplay, puede presentar sesgos de estilo y contenido propios de los datos de ficción creativa.
- Riesgo de alucinación inherente a los modelos de lenguaje de 31B, especialmente en tareas factuales fuera del dominio creativo.
- La longitud de contexto no está documentada; conviene verificarla empíricamente antes de usarla en producción con ventanas largas.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las licencias de los finetunes fusionados y del modelo base Gemma 4, que pueden imponer condiciones adicionales.
- Las cuantizaciones de baja precisión (IQ3_M y Q3_K_L) pueden degradar la coherencia narrativa y el seguimiento de instrucciones; se recomienda Q4_K_M o superior para producción.
- El modelo está pensado para roleplay y escritura creativa; su fiabilidad en tareas de razonamiento técnico o código no está documentada.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/bartowski/Ateron_Gemma-4-GemClone-31B-GGUF
- Modelo base original: https://huggingface.co/Ateron/Gemma-4-GemClone-31B
- llama.cpp (release b12843): https://github.com/ggml-org/llama.cpp/releases/tag/b12843
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp/
- Cuantización Q4_K_M recomendada: https://huggingface.co/bartowski/Ateron_Gemma-4-GemClone-31B-GGUF/blob/main/Ateron_Gemma-4-GemClone-31B-Q4_K_M.gguf

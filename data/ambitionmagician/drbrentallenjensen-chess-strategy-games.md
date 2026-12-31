# ambitionmagician/drbrentallenjensen-chess-strategy-games

## Resumen

`ambitionmagician/drbrentallenjensen-chess-strategy-games` es un modelo especializado en ajedrez y juegos de estrategia de tablero, publicado por el investigador independiente Dr. Brent Allen Jensen (Radical Blueprinting Research) bajo el identificador de la cuenta `ambitionmagician`. Se trata de un ajuste fino con LoRA sobre `HuggingFaceTB/SmolLM2-360M-Instruct`, un transformer de 361.821.120 parámetros, entrenado exclusivamente con 1014 pares de instrucción sobre un único dominio (ajedrez: aperturas, estrategia de medio juego, estructura de peones, finales, táctica y análisis de partidas).

El modelo se distribuye en formato GGUF cuantizado a Q4_K_M (unos 271 MB), lo que permite ejecutarlo íntegramente en local, sin nube, sin cuenta y sin suscripción. Su propuesta es ser un compañero de estudio offline que responde en lenguaje natural sobre teoría ajedrecística y reconoce sus propios límites. La relevancia actual reside en su enfoque de evaluación: el autor publica cifras medidas sobre un examen sellado de 80 preguntas (token-F1 de 0,2920 frente a 0,2105 del modelo base, delta de +0,0815) en lugar de afirmaciones genéricas de rendimiento.

No es un motor de ajedrez ni un sistema de búsqueda: es un modelo conversacional compacto orientado a educación y análisis en primera pasada. No hay datos de arquitectura propios más allá de la del modelo base, ni información sobre longitudes de contexto o idiomas soportados en los metadatos del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM2-360M-Instruct); ajuste fino con LoRA r16/a32, seq 256, effbatch 8, lr 2e-4 con scheduler cosine |
| Parametros totales | 361.821.120 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF Q4_K_M (version publicada; ~271 MB / 270.590.400 bytes) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado), con pesos resultantes del merge de LoRA sobre el modelo base |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer decoder-only de `SmolLM2-360M-Instruct`, con 361.821.120 parámetros. El proceso de adaptación consistió en un ajuste fino con LoRA de rango 16 y alpha 32, secuencia de 256 tokens, batch efectivo de 8 y tasa de aprendizaje 2e-4 con decaimiento cosine, ejecutado en CPU en fp32. Posteriormente se fusionaron los adaptadores en los pesos base y se cuantizó el resultado a GGUF Q4_K_M.

El conjunto de entrenamiento consta de 1014 pares de instrucción curados a mano, orientados exclusivamente al dominio ajedrecístico, con 300 pasos de entrenamiento. El autor señala explícitamente que no mezcla materias distintas en un mismo adaptador. No se documenta el número total de tokens de entrenamiento, la composición detallada del dataset ni si hubo etapas de RLHF o DPO adicionales sobre el ajuste LoRA. La evaluación se realizó sobre un examen sellado de 80 preguntas separado antes del entrenamiento: token-F1 de 0,2920 frente a 0,2105 del base (delta +0,0815) y NLL de respuesta de referencia de 2,7623 frente a 3,0065.

## Capacidades

- Generación de texto conversacional en el dominio de ajedrez: aperturas, medio juego, estructura de peones, finales, táctica y análisis de partidas propias.
- Formato instructivo y conversacional (etiqueta `conversational` en el Hub, derivado de una Instruct).
- Explicación en lenguaje natural de conceptos estratégicos (especialista de estudio, no motor de cálculo).
- Respuestas de primera pasada y borrador para razonamiento ajedrecístico; admite preguntas multi-turno dentro del dominio.
- Integración con el Pro Kit de pago del autor, que añade una biblioteca de referencia con RAG y embeddings para fundamentar respuestas en fuentes offline.
- Compatible con endpoints del Hub (`endpoints_compatible`).
- No dispone de capacidades de visión, audio, tool calling ni function calling documentadas.

## Casos de uso

- Estudio de aperturas offline: el modelo explica planes y estructuras típicas de aperturas, útil en entornos sin conexión o con restricciones de privacidad.
- Análisis guiado de partidas propias: permite describir una posición o partida en texto y obtener comentarios estratégicos de primera pasada, sin usar motor de análisis.
- Entrenamiento táctico explicado: identifica temas tácticos y justifica el porqué de un movimiento, como material de estudio para principiantes e intermedios.
- Revisión de finales y técnica elemental: sirve para repasar conceptos de finales de peones, torre y alfil mediante preguntas directas.
- Generador de material didáctico: apoyar a entrenadores o aficionados en la creación de explicaciones y ejercicios de teoría ajedrecística.
- Asistente de estudio en solitario: como compañero de repaso nocturno, el modelo mantiene conversaciones sobre conceptos que el usuario quiere afianzar, siempre dentro de un uso educativo.
- Integración en flujos locales mediante Ollama, llama.cpp o LM Studio para añadir un asistente de ajedrez dentro de una herramienta de estudio propia.

## Benchmarks y rendimiento

Evaluación interna y propia del autor, sobre un examen sellado de 80 preguntas sintéticas del dominio, antes del entrenamiento:

| Metrica | Modelo especializado | Modelo base (SmolLM2-360M-Instruct) | Delta |
|---|---|---|---|
| Token-F1 | 0,2920 | 0,2105 | +0,0815 |
| NLL de respuesta de referencia | 2,7623 | 3,0065 | -0,2442 (mejor) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor advierte que estas cifras provienen de una distribución sintética y sirven como evidencia de que el ajuste tuvo efecto, no como garantía de rendimiento en problemas del mundo real.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB con la cuantización Q4_K_M publicada (~271 MB de pesos más caché de contexto).
- Cabe sobradamente en cualquier GPU de consumo, incluida una iGPU o incluso ejecución en CPU.
- GPU recomendadas: no se requiere ninguna en particular; una RTX 3050, RTX 4060 o modelos inferiores son suficientes. Una GPU de gama alta es innecesaria.
- Despliegue: Ollama (`ollama run ambitionmagician/drbrentallenjensen-chess-strategy-games`), llama.cpp y LM Studio; también es compatible con endpoints del Hub.
- Latencia y throughput estimados: no disponibles en la información proporcionada; dado el tamaño (360M parámetros cuantizados a 4 bits), la ejecución en CPU es viable aunque no se documentan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ambitionmagician/drbrentallenjensen-chess-strategy-games` | 361 M | no disponible | Especialista en ajedrez y juegos de estrategia | Apache 2.0 | GGUF en Hub y Ollama |
| `HuggingFaceTB/SmolLM2-360M-Instruct` | 362 M | 8.192 tokens | Modelo instructivo generalista | Apache 2.0 | Hugging Face |
| Modelos de ajedrez basados en SmolLM2 u otros LMM de 125 M-1,5 B | no disponible | no disponible | Especialistas de dominio | variable | variable |

El único comparador directo bien documentado es el propio modelo base, contra el que el autor reporta la delta de +0,0815 en token-F1 y una reducción de NLL de 3,0065 a 2,7623. Para otros especialistas de ajedrez (por ejemplo, ajustes sobre TinyLlama o modelos de 1-2 B cuantizados a GGUF), no hay datos comparativos publicados en la información disponible que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Sesgo de dominio: entrenado con 1014 pares de instrucción de origen y autoría propios; no hay información sobre validación externa ni sobre sesgos de contenido.
- Riesgo de alucinación: el autor advierte explícitamente que un especialista compacto "puede ser fluido y equivocado" y recomienda verificar cualquier dato relevante con fuentes primarias.
- No es un motor de ajedrez: no realiza búsqueda, no calcula jugadas ni evaluaciones y no debe usarse como motor en partidas con rating (prohibición por fair-play).
- Contexto e idiomas: no disponibles; al derivarse de un base con soporte mayoritario de inglés, cabe esperar peor calidad en otros idiomas, pero no está documentado.
- Licencia Apache 2.0: permite uso comercial, aunque el autor etiqueta el modelo como "Education/study aid only" y recomienda seguir las reglas de juego limpio.
- El Pro Kit (RAG + embeddings) se distribuye en Gurmroad y es de pago; el modelo gratuito por sí solo no incluye la biblioteca de fundamentación.
- Las métricas reportadas provienen de un examen sintético interno; no hay evaluación independiente ni comparaciones con benchmarks estandarizados.
- 0 descargas y 0 likes en el Hub: disponibilidad y soporte de la comunidad no están demostrados.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/ambitionmagician/drbrentallenjensen-chess-strategy-games)
- [Modelo base: SmolLM2-360M-Instruct](https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct)
- [Pro Kit (RAG y embeddings) en Gumroad](https://drbrentallenjensen.gumroad.com/l/emgvaw)
- [Perfil del autor en Hugging Face](https://huggingface.co/ambitionmagician)

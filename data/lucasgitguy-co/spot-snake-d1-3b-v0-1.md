# Lucasgitguy-co/spot-snake-d1-3B-v0.1

## Resumen

Spot Snake d1-3B v0.1 es un modelo de decisión derivado de LiquidAI/d1-3B, desarrollado por Lucasgitguy-co. No es un modelo de propósito general: ha sido post-entrenado específicamente para elegir movimientos en el juego Spot's Biscuit Snake, un entorno tipo Snake en el que el propio juego propone una serie de movimientos seguros y el modelo debe ordenarlos y seleccionar uno. El modelo aprende de un dataset propio de decisiones (spot-snake-decisions-v0.1) imitando a un profesor heurístico que maximiza el espacio libre disponible.

Arquitectura y tamaño heredados del modelo base: 3.123.483.888 parámetros totales en pesos safetensors, con la arquitectura multimodal lfm2_vl de Liquid AI (torre de visión más transformer de lenguaje). El ajuste se realizó mediante un adaptador de rango 8 que después se fusionó con el modelo base fijado, por lo que los pesos publicados son los pesos completos fusionados en bf16.

Su relevancia es acotada pero concreta: demuestra un flujo completo de post-entrenamiento de un modelo de decisión para un dominio cerrado, con métricas de acuerdo con el profesor (99,82 % en test retenido) y artefactos reproducibles (adaptador, GGUF, JSON de métricas y de recuperación). No debe confundirse con un jugador óptimo ni con un modelo conversacional general: su única tarea medida es el ranking de movimientos seguros.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | lfm2_vl (torre de visión + transformer de lenguaje, base LiquidAI/d1-3B) |
| Parámetros totales | 3.123.483.888 |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | bf16 (safetensors), GGUF F16, GGUF Q4_K_M |
| Idiomas soportados | no disponible |
| Licencia | lvw-license-snake-1.0 (LFM Open License v1.0 para el modelo derivado + Apache-2.0 para las contribuciones nuevas) |
| Formato de pesos | safetensors (bf16), GGUF (F16 y Q4_K_M), adaptador de rango 8 en formato propio (no PEFT) |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/d1-3B en la revisión `051bcc464b`, un modelo multimodal con arquitectura lfm2_vl que incluye una torre de visión y un transformer de lenguaje. El post-entrenamiento no modifica la torre de visión: el adaptador entrenado es de rango 8, en un formato propio del autor (no PEFT), y se fusionó posteriormente con el modelo base fijado. El primer guardado completo se quedó sin disco, por lo que los pesos publicados se reconstruyeron mediante esa fusión; según la model card, no se reentrenó nada y el proceso queda documentado en `recovery.json`.

Los datos de entrenamiento provienen del dataset spot-snake-decisions-v0.1: el juego genera estados y ofrece los movimientos marcados como seguros, y el modelo aprende a ordenarlos imitando a un profesor heurístico que conserva el mayor espacio libre. Se entrenaron 2 épocas y se seleccionó el mejor checkpoint. No se documentan número de tokens, composición detallada del dataset ni uso de RLHF o DPO; el objetivo declarado es únicamente la coincidencia con el profesor, no la puntuación de juego. El código de inferencia es el upstream de d1 incluido en el repo y requiere `trust_remote_code=True`.

## Capacidades

- Selección de movimientos en Spot's Biscuit Snake: ordena y elige entre los movimientos que el propio juego ya marca como seguros.
- Decisión sobre estado del juego: recibe un estado y una pregunta de elección, y devuelve el movimiento preferido.
- Inferencia multimodal heredada del modelo base (torre de visión intacta), aunque no se documenta su uso para esta tarea.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags) y con llama.cpp para los GGUF.
- Interfaz conversacional heredada del modelo base (tag `conversational`).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües específicas.

## Casos de uso

- Automatización de partidas en Spot's Biscuit Snake: el modelo recibe el estado y la lista de movimientos seguros y devuelve la elección, integrándose en el bucle del juego mediante `scripts/serve.py`.
- Servidor local de decisiones vía HTTP: con `llama-server -m gguf/model-Q4_K_M.gguf --port 8099` se expone `POST /v1/systemone` para consultar decisiones desde el juego o desde un cliente externo.
- Prototipado de agentes para entornos de rejilla: el modelo sirve como ejemplo reproducible de cómo post-entrenar un LLM pequeño para ranking de acciones en un dominio cerrado con reglas de seguridad externas.
- Evaluación de pipelines de cuantización: los GGUF F16 y Q4_K_M permiten comparar la coincidencia de decisión frente a safetensors (100 % en el subconjunto de 32 filas) en un caso real de despliegue.
- Investigación sobre imitación de heurísticas: útil para estudiar hasta qué punto un modelo de 3B puede replicar un profesor determinista (99,82 % de acuerdo en test) y qué errores residuales comete.
- Docencia y reproducción de flujos de fine-tuning: el repo incluye adaptador, métricas, JSON de recuperación e instrucciones en el repo del dataset, lo que facilita reproducir el entrenamiento y el merge.
- Base para experimentos de visión en juegos: al conservar la torre de visión del modelo base, puede explorarse la sustitución del estado textual por capturas del tablero, aunque esto no está validado en la información disponible.

## Benchmarks y rendimiento

La model card solo publica acuerdo con el profesor (teacher agreement), que mide la frecuencia con la que el modelo elige un movimiento aceptado por el profesor heurístico. No es puntuación de juego, ni tasa de victoria, ni velocidad; esos datos no se han medido.

| Comprobación | Acuerdo con el profesor |
|---|---|
| Modelo base, validación | 97,82 % (1.785 filas) |
| Mejor de 2 épocas, validación | 99,61 % (1.785 filas) |
| Checkpoint seleccionado, test retenido | 99,82 % (1.708 filas) |
| Ficheros guardados recargados, subconjunto de test | 100,00 % (32 filas) |
| model-f16.gguf, mismo movimiento que safetensors | 100,00 % (32 filas) |
| model-Q4_K_M.gguf, mismo movimiento que safetensors | 100,00 % (32 filas) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6,3 GB en bf16 solo para pesos (3,12 B de parámetros), más overhead de activaciones y del runtime; en Q4_K_M el peso baja a alrededor de 2 GB, aunque no se dispone de cifra oficial.
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño, una GPU consumer con 8-12 GB de VRAM debería poder cargar la versión Q4_K_M; la versión bf16 requiere al menos 8 GB y margen adicional.
- Cabe en GPU consumer: previsiblemente sí en cuantización Q4_K_M; no confirmado por el autor.
- Opciones de despliegue: `transformers>=5.22,<6` con `trust_remote_code=True` y safetensors; llama.cpp en revisión `1b6935b` o posterior para los GGUF; servidor local con `scripts/serve.py`.
- Latencia y throughput: no disponibles. El modelo base es de 3B parámetros y la tarea es de una sola elección entre pocos movimientos, pero no se publican medidas.

## Comparativa con modelos similares

No se dispone de modelos comparables documentados en la información proporcionada. Como referencia estructural, el propio modelo base LiquidAI/d1-3B es el punto de partida, pero no es un modelo de decisión para este juego.

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Spot Snake d1-3B v0.1 | 3,12 B | no disponible | Ranking de movimientos en Spot's Biscuit Snake | lvw-license-snake-1.0 | Hugging Face (safetensors + GGUF) |
| LiquidAI/d1-3B (base) | 3,12 B | no disponible | Modelo multimodal general | licencia de Liquid AI | Hugging Face |
| Alternativas de decisión para juegos | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo ordena movimientos que el juego ya marca como seguros; es imprescindible mantener las comprobaciones de colisión del propio juego.
- El profesor es una heurística, no un jugador óptimo; igualarlo es el objetivo declarado, no superar el rendimiento humano ni maximizar puntuación.
- Las puntuaciones de confianza no están calibradas después del entrenamiento.
- No se han medido puntuación de juego, tasa de victoria ni velocidad; el acuerdo con el profesor no es un indicador de calidad de juego.
- La licencia lvw-license-snake-1.0 combina la LFM Open License v1.0 (con su límite de uso comercial, heredado de los pesos de Liquid AI) y Apache-2.0 para las contribuciones nuevas; no es posible relicenciar como MIT o Apache-2.0 simple. Revisar `LICENSE`, `NOTICE` y `licenses/` antes de cualquier uso comercial.
- El proyector de visión no se puede convertir con la versión fijada de llama.cpp según la model card; para visión hay que usar `mmproj-d1-3B-F16.gguf` de LiquidAI/d1-3B-GGUF y no está probado.
- Los pesos publicados se reconstruyeron fusionando el adaptador guardado con el modelo base fijado tras un fallo de disco; el proceso queda registrado en `recovery.json`, pero conviene verificar la integridad antes de usos críticos.
- No hay información sobre idiomas soportados, sesgos conocidos ni riesgo de alucinación medido para esta tarea concreta.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del repositorio; auditar antes de desplegar en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lucasgitguy-co/spot-snake-d1-3B-v0.1
- Dataset de decisiones: https://huggingface.co/datasets/Lucasgitguy-co/spot-snake-decisions-v0.1
- Colección Spot Snake models: https://huggingface.co/collections/Lucasgitguy-co/spot-snake-models-6aec255c05f37ecf15f1fe33
- Modelo base: https://huggingface.co/LiquidAI/d1-3B
- GGUF del modelo base: https://huggingface.co/LiquidAI/d1-3B-GGUF
- Juego Spot's Biscuit Snake: https://github.com/Gitguy268/spot-snake
- Herramienta de calibración: https://github.com/Gitguy268/lvw-calibrate
- Informe técnico (paper): docs/paper.md y docs/paper.pdf dentro del repositorio del modelo
- Cita BibTeX: docs/citation.bib dentro del repositorio del modelo

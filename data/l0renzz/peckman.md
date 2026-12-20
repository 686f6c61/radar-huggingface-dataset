# l0renzz/peckman

## Resumen

Peckman es un modelo de lenguaje de 361.821.120 parámetros especializado en juego competitivo dentro del entorno Cockpit Gym, en la categoría bantam-text. Lo desarrolla el usuario l0renzz (lorrenz.bsky.social) y se publica bajo licencia Apache 2.0 en Hugging Face. Su función no es la generación de texto general, sino emitir 26 controles por turno para pilotar un luchador aviar en partidas con física de juego estándar; su movimiento característico es "Grab & Peck", en el que un ala sujeta al rival mientras la cabeza golpea.

Técnicamente es un ajuste fino de SmolLM2-360M-Instruct de Hugging Face, con el adaptador fusionado en los pesos finales. El entrenamiento combinó imitación de movimientos exitosos, búsqueda de aperturas y auto-juego contra luchadores anteriores. La última ronda de aprendizaje por refuerzo disputó 768 combates de entrenamiento repartidos en 32 lotes, y las partidas de desarrollo seleccionaron la actualización 640 de 1.024 actualizaciones del optimizador.

Su relevancia es acotada pero clara: es un ejemplo reproducible de cómo un modelo de lenguaje pequeño (clase 360M) puede convertirse en un agente de control para un entorno de juego mediante RL, y sirve como referencia para quienes investigan agentes lúdicos de bajo coste computacional. No hay información publicada sobre idiomas soportados ni sobre rendimiento en benchmarks de lenguaje general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de SmolLM2-360M-Instruct); no se detalla configuración interna |
| Parametros totales | 361.821.120 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan cuantizaciones publicadas) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de SmolLM2-360M-Instruct, un transformer decoder-only de 361.821.120 parámetros, y se especializa mediante un proceso de ajuste fino con adaptador que posteriormente se fusiona en los pesos. El entrenamiento combinó tres componentes: imitación de movimientos exitosos, búsqueda de aperturas y auto-juego contra versiones anteriores del luchador. La fase final de aprendizaje por refuerzo ejecutó 768 combates de entrenamiento en 32 lotes, con 1.024 actualizaciones del optimizador; las partidas de desarrollo eligieron la actualización 640 como checkpoint final.

La innovación técnica destacable no está en la arquitectura, sino en el bucle de entrenamiento: el modelo aprende a emitir 26 controles por turno bajo las restricciones de dígitos greedy y el formato de observación del árbitro de Cockpit Gym. No se documentan detalles sobre volumen de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO en el sentido habitual de modelos conversacionales.

## Capacidades

- Control de un luchador aviar en Cockpit Gym: emite 26 controles por turno según el formato de observación del árbitro.
- Movimiento característico "Grab & Peck": sujeta al oponente con un ala y golpea con la cabeza bajo la física estándar del juego.
- Juego contra oponentes estáticos ("Standing"), aleatorios y scripts de dos turnos o de longitud completa.
- Aperturas aprendidas mediante búsqueda y auto-juego.
- Recuperación parcial tras una apertura fallida (documentada como debilidad).
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, multilingüismo, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Evaluación de agentes de juego en Cockpit Gym: el modelo se carga con el árbitro oficial y se enfrenta a oponentes de referencia (Standing, Random con semillas 100-109, scripts de dos turnos y scripts completos) para medir tasas de victoria en un entorno reproducible.
- Investigación en aprendizaje por refuerzo aplicado a modelos pequeños: sirve como caso de estudio de un bucle RL completo (768 combates, 32 lotes, 1.024 actualizaciones) sobre un transformer de 360M con adaptador fusionado.
- Generación de oponentes sintéticos: al ser un luchador entrenado por auto-juego, puede usarse como sparring para entrenar o validar versiones posteriores del mismo entorno.
- Benchmark de control de bajo coste: con 361M parámetros y pesos safetensors de 1,4 GB en el repositorio, es viable ejecutarlo en una GPU de consumo para experimentos de agentes lúdicos sin infraestructura dedicada.
- Estudio de estrategias de apertura: las partidas de desarrollo y los scripts de dos turnos permiten analizar cómo el modelo elige aperturas y cómo reacciona cuando la apertura inicial falla.
- Docencia y demostraciones de RL con transformers: el modelo ilustra cómo un modelo de lenguaje instructivo se reconvierte en política de control mediante imitación más auto-juego, con métricas locales publicadas.

## Benchmarks y rendimiento

El autor publica resultados de evaluación local en partidas contra oponentes de referencia, desde ambas esquinas y a tres distancias. No hay benchmarks de lenguaje general (MMLU, HumanEval, GSM8K) en la información disponible.

| Oponente | Victorias | Empates | Derrotas |
|---|---:|---:|---:|
| Standing | 5 | 1 | 0 |
| Random, semillas 100 a 109 | 50 | 0 | 10 |
| Scripts de dos turnos no vistos que sujetan después | 28 | 0 | 8 |
| Scripts de longitud completa | 20 | 4 | 12 |

Además, en un ejercicio separado contra un modelo anterior, Peckman ganó 5 de 18 combates tras una apertura forzada sin puntuación. El autor advierte de que los combates espejados pueden estar correlacionados y de que los resultados de la escalera pública pueden diferir.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 361.821.120 parámetros en safetensors (repositorio de 1,4 GB), la inferencia en fp32 ronda los 1,4 GB de pesos y en fp16/bf16 aproximadamente 0,7 GB, más overhead de activaciones y del entorno de juego.
- GPU recomendadas: no se especifican; por tamaño, cabe en GPU de consumo como RTX 3060, RTX 4060 o RTX 4090, y en aceleradores de datacenter (A100, H100) sin problema.
- Cabe en GPU de consumo: sí, por el tamaño del modelo (clase 360M); no hay requisitos publicados específicos.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag incluido en los metadatos) y endpoints compatibles; no se documentan integraciones con vLLM, llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Peckman (l0renzz) | 361.821.120 | No disponible | Resultados locales de juego (ver tabla anterior); sin benchmarks de lenguaje | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| SmolLM2-360M-Instruct (Hugging Face) | 361.821.120 (mismo base) | No disponible en la información proporcionada | No disponible en esta ficha | Apache 2.0 | Hugging Face |
| SmolLM2-360M (base, Hugging Face) | 361.821.120 | No disponible en la información proporcionada | No disponible en esta ficha | Apache 2.0 | Hugging Face |

La comparativa se limita al modelo base y su variante instructiva, ya que no se aportan datos de otros agentes de juego comparables. Peckman no es un modelo de propósito general: su rendimiento debe evaluarse en Cockpit Gym, no en tareas de lenguaje.

## Limitaciones y advertencias

- Modelo de propósito muy específico: está entrenado para jugar en Cockpit Gym y no debe usarse como asistente conversacional general.
- Recuperación tras una apertura fallida: el autor la identifica explícitamente como debilidad (5 victorias de 18 en el ejercicio de apertura forzada sin puntuación).
- Correlación en combates espejados: los resultados locales pueden estar sesgados cuando ambos bandos son el mismo modelo.
- Resultados de la escalera pública: pueden diferir de las evaluaciones locales publicadas.
- Idiomas soportados: no disponibles; no hay garantía de comportamiento multilingüe.
- Longitud de contexto: no disponible; el formato de observación del árbitro impone restricciones de dígitos greedy que condicionan la salida.
- Sesgos conocidos: no documentados.
- Riesgo de alucinación: no evaluado en la información disponible; en el contexto de juego se manifiesta como movimientos subóptimos o inválidos bajo las restricciones del árbitro.
- Licencia Apache 2.0: permite uso comercial con atribución y avisos correspondientes; el modelo base SmolLM2 también es Apache 2.0.
- Advertencia de producción: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no se documentan pruebas fuera del entorno Cockpit Gym.

## Enlaces

- Hugging Face: https://huggingface.co/l0renzz/peckman
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct
- Cockpit Gym (repositorio): https://github.com/ruggsea/cockpit-gym
- Documentación de entrada al árbitro: https://github.com/ruggsea/cockpit-gym/blob/834735d55a1c9400cb0ebc852e52d8eb0ef96240/docs/enter.md
- Perfil del autor: lorrenz.bsky.social

# beeahk/buttercup-clash-royale-ai-model

## Resumen

Buttercup es un modelo de IA para Clash Royale desarrollado por el usuario beeahk (firmado como "B)"). Resuelve el problema de la toma de decisiones en partidas de Clash Royale: dado un estado de batalla, decide si esperar, jugar una carta o activar una habilidad de héroe, qué carta jugar y dónde colocarla en el tablero. Se trata de un modelo de 32,6 millones de parámetros entrenado mediante aprendizaje por imitación (behaviour cloning) sobre aproximadamente 227 000 repeticiones humanas re-simuladas tick a tick con la herramienta crforge.

El modelo no incluye la capa de percepción ni de actuación: solo decide. El usuario debe aportar su propio sistema para leer el estado del tablero y ejecutar las acciones. Es relevante ahora porque demuestra que un modelo pequeño (32,6 M de parámetros, repo de 0,1 GB) puede alcanzar un nivel competitivo en un juego de estrategia en tiempo real cuando se entrena con datos de alta calidad re-simulados con precisión de tick, aunque su rendimiento fuera del entorno del autor es incierto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política espacial y recurrente en PyTorch; no se detalla la arquitectura interna) |
| Parametros totales | 32,6 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (usa historial de jugadas de ambos bandos y cartas reveladas del rival; sin longitud especificada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | buttercup-attribution-license (licencia propia con atribución obligatoria) |
| Formato de pesos | checkpoint PyTorch (`buttercup-e8.pt`, cargado con `torch.load`) |

## Arquitectura y entrenamiento

El modelo se implementa en PyTorch y se estructura en torno a un módulo espacial (`model.spatial`) que procesa el tablero como una rejilla de 32×18 unidades, junto con la mano propia, la siguiente carta, el elixir, el mazo, el historial de jugadas de ambos lados y las cartas reveladas del rival. La salida se descompone en tres cabezas: una compuerta de temporización con logits para esperar, jugar o activar habilidad; una cabeza de selección de carta sobre las ranuras de la mano; y una cabeza de colocación sobre 576 casillas del tablero. El código de carga sugiere componentes recurrentes (`recurrent_policy_v2`) y de política espacial (`spatial_decision_policy_v2`), aunque la model card no detalla la arquitectura interna.

El entrenamiento es de aprendizaje por imitación (behaviour cloning) sobre unas 227 000 repeticiones humanas re-simuladas con precisión de tick mediante crforge, usando datos del juego en la versión 16.635.3. No se menciona RLHF, DPO ni refuerzo por preferencias. Las métricas de validación reportadas son 92,7 % de precisión en la decisión jugar/esperar y 67,8 % de precisión en la selección de carta de la mano.

## Capacidades

- Decisión de temporización: elegir entre esperar, jugar una carta o activar una habilidad de héroe.
- Selección de carta de la mano.
- Colocación espacial de la carta en una rejilla de 576 casillas.
- Procesamiento del estado de batalla: unidades en rejilla 32×18, mano, siguiente carta, elixir, mazo, historial de jugadas y cartas reveladas del rival.
- Juego con casi cualquier mazo, siempre que sus cartas estén cubiertas por los datos de entrenamiento.
- No incluye visión por computador ni control del dispositivo; requiere un arnés externo para leer el estado y ejecutar acciones.

## Casos de uso

- Agente de juego automatizado en partidas en vivo: integrado en un arnés que capture el estado del tablero y ejecute las acciones, Buttercup decide cada jugada con baja latencia (el autor menciona unos 50 ms añadidos por su sistema de búsqueda, no incluido en el modelo).
- Investigación en aprendizaje por imitación para juegos de estrategia en tiempo real: sirve como caso de estudio de behaviour cloning sobre repeticiones re-simuladas con precisión de tick.
- Entrenamiento de bots de refuerzo: puede usarse como política inicial o generador de datos para RL posterior, dado que el autor permite reentrenar y redistribuir con atribución.
- Análisis de decisiones tácticas: la salida descompuesta (temporización, carta, casilla) permite estudiar qué decisiones toma el modelo en estados concretos de partida.
- Prototipado de asistentes de entrenamiento para jugadores: el modelo puede sugerir jugadas a partir de un estado de batalla registrado.
- Benchmark de pipelines de re-simulación de partidas: el modelo y crforge forman un flujo completo de extracción de datos, entrenamiento y evaluación.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Precisión jugar/esperar (validación) | 92,7 % |
| Precisión de selección de carta de la mano (validación) | 67,8 % |
| Nivel en ladder reportado por el autor | ~11 000 trofeos, cartas de nivel 13-14 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. El rendimiento reportado corresponde al entorno del autor con sistemas auxiliares (búsqueda a pocos segundos, reflejos programados contra Hog Rider y Goblin Barrel y reglas de remate de torres) que no están incluidos en el modelo publicado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 32,6 M de parámetros en punto flotante de 32 bits, los pesos ocupan aproximadamente 130 MB, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con soporte PyTorch; no se especifican modelos concretos.
- Cabe en GPU consumer: sí, con margen amplio.
- Opciones de despliegue: inferencia directa con PyTorch (`torch.load` y `torch.inference_mode()`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible; el autor indica que su sistema de búsqueda externo añadía unos 50 ms por decisión.

## Comparativa con modelos similares

No se han identificado modelos comparables en la información disponible. Buttercup es un modelo específico de Clash Royale entrenado por un autor individual, sin alternativas públicas documentadas en la model card ni en los metadatos proporcionados.

## Limitaciones y advertencias

- Puede rendir peor fuera del entorno personal del autor; el modelo nunca se probó sin los sistemas auxiliares (búsqueda, reflejos programados, reglas de remate) que no se incluyen.
- Algunas cartas nuevas o raras apenas aparecen o no aparecen en los datos de entrenamiento (por ejemplo, Minion Giant, Barbarian King y algunas formas de héroe), lo que puede provocar errores contra ellas.
- No incluye percepción ni actuación: sin un arnés externo que lea el tablero y ejecute las acciones, el modelo no juega por sí solo.
- La carga del checkpoint usa `torch.load(..., weights_only=False)`, que ejecuta pickle; solo deben cargarse ficheros de confianza.
- Licencia con atribución obligatoria: cualquier uso, modificación o redistribución debe mostrar el crédito "Buttercup by B)" en un lugar visible (pantalla de créditos, página about, README o descripción de vídeo o stream). No se detallan restricciones adicionales para uso comercial más allá de la atribución.
- El sistema de búsqueda no está incluido y, según el autor, probablemente no se incluya.
- No hay información sobre sesgos, alucinación ni cobertura multilingüe porque no es un modelo de lenguaje.

## Enlaces

- Hugging Face: https://huggingface.co/beeahk/buttercup-clash-royale-ai-model
- crforge (herramienta de re-simulación): https://github.com/voonhous/crforge
- Licencia: LICENSE en el repositorio de Hugging Face

# fourlastor/ygo-model-releases

## Resumen

`ygo-model-releases` es un repositorio de pesos publicados por el desarrollador fourlastor que reúne las redes neuronales entrenadas con refuerzo (reinforcement learning) del proyecto `ygo-training`, capaces de jugar duelos de Yu-Gi-Oh!. El repositorio no es un modelo de lenguaje, sino un catálogo versionado de redes de ajedrez-like para un juego de cartas, con pesos en formato `safetensors` (1,2 GB en total), ficheros de definición de entrada y vectores de salida para validar portabilidades.

El problema que resuelve es la distribución reproducible de agentes de juego: cada red se publica con el mismo checksum SHA-256 que en su release original en GitHub, junto a `releases.json`, que ordena las redes de la más reciente a la más antigua e incluye metadatos como el tag de release, título, fecha de publicación, URL, red, hash y `seat_view` (`shown` o `full`). La entrada del modelo (qué información del duelo ve y cómo se codifica) está definida por el proyecto `ygo-model-input`.

Es relevante en el nicho de game AI porque ofrece un formato limpio y auditable para cargar agentes entrenados sin depender del código de entrenamiento, y porque separa explícitamente la licencia de los pesos (Apache 2.0) de la del motor de juego y los scripts de cartas (AGPLv3), lo que obliga a revisar la cadena de licencias antes de integrarlo en un producto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal de política/valor para reinforcement learning; arquitectura interna no disponible |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible (no es un modelo de lenguaje) |
| Tipos de cuantización | No disponible; pesos en `safetensors` (y `.pt` en el repositorio de entrenamiento) |
| Idiomas soportados | No disponible (dominio de juego de cartas, no texto multilingüe) |
| Licencia | Apache 2.0 para los pesos; el motor y scripts de cartas son AGPLv3 |
| Formato de pesos | `safetensors`; también `NETWORK.pt` en ygo-training |

## Arquitectura y entrenamiento

No se detalla la arquitectura interna de las redes en la información disponible (ni capas, ni tamaño de embedding, ni tipo de red). Se sabe que el entrenamiento se realizó mediante reinforcement learning sobre duelos de Yu-Gi-Oh! con el proyecto `ygo-training`, y que cada red se acompaña de un fichero `NETWORK.json` que describe cómo lee su entrada. El proyecto `ygo-model-input` define exactamente qué información del duelo se muestra a la red y cómo se convierte en vector de entrada; los ficheros `NETWORK.outputs.json` contienen las respuestas esperadas a los vectores de prueba de ese proyecto, presumiblemente para verificar implementaciones portadas.

El repositorio incluye dos tipos de vista de asiento (`seat_view`): `shown`, que corresponde a la información abierta del duelo, y `full`, que corresponde a todo lo que un jugador puede saber. Las redes con `seat_view` distinto de `full` se excluyen cuando el programa necesita mostrar el estado completo. No consta información sobre número de tokens/duelos de entrenamiento, composición del dataset, ni uso de RLHF/DPO (en este dominio no aplican directamente).

## Capacidades

- Juego de duelos de Yu-Gi-Oh! mediante política aprendida por refuerzo, en los dos asientos.
- Inferencia determinista verificable mediante los vectores de salida (`NETWORK.outputs.json`) para comprobar portabilidades.
- Metadatos completos por red: release, título, fecha, URL, SHA-256, `seat_view`.
- Compatibilidad con entornos que carguen `safetensors` y con las herramientas de `ygo-training` que usan `.pt`.
- No es un modelo de lenguaje: no dispone de generación de texto, tool calling, agentes multi-paso, razonamiento matemático, visión ni capacidades multilingües.

## Casos de uso

- Motor de partidas de Yu-Gi-Oh! con oponente automático: cargar la red más reciente de `releases.json` y mostrar su `seat_view` correspondiente en un simulador o cliente para partidas contra la IA.
- Validación de portabilidad a otros lenguajes o motores: ejecutar los vectores de `NETWORK.outputs.json` y comparar los hashes y salidas antes de integrar la red en un stack nuevo.
- Benchmarking de agentes: comparar redes de releases distintas sobre los mismos duelos usando el mismo `seat_view` y el mismo motor AGPLv3.
- Análisis de agentes de juego: estudiar decisiones de política en situaciones concretas del duelo cargando pesos con `safetensors` y trazando entradas/salidas.
- Reproducibilidad de experimentos: el SHA-256 de cada red permite fijar una versión exacta en un pipeline de evaluación o en una publicación técnica.
- Educación en RL: usar el repositorio como ejemplo de publicación limpia de pesos (checksums, contratos de entrada/salida, separación de licencias) en un curso o taller.
- Integración en herramientas de escritorio: al ser pesos `safetensors` de 1,2 GB en total, se pueden distribuir o descargar redes individuales según necesidad, sin arrastrar el repositorio de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio completo ocupa 1,2 GB, por lo que una red individual es sustancialmente menor, pero no se especifica el tamaño de cada una.
- GPU recomendadas: no disponible.
- Cabe en GPU consumer: presumiblemente sí para redes individuales, pero no se confirma en la información proporcionada.
- Opciones de despliegue: carga directa de `safetensors` desde cualquier runtime compatible; herramientas propias de `ygo-training` (`.pt`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de red.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible en la información proporcionada. Los proyectos comparables de game AI para juegos de cartas o tablero (por ejemplo, redes de AlphaZero-like o agentes de poker) no se mencionan en la documentación; no se pueden dar cifras ni comparaciones fiables sin datos.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no sirve para generación de texto, código, visión ni tareas de propósito general.
- Solo cubre el juego Yu-Gi-Oh! según la implementación del motor y los scripts de cartas del ecosistema `ygo-training`.
- La licencia de los pesos es Apache 2.0, pero para jugar o integrar en producción es necesario el motor de duelos y los scripts de cartas, licenciados bajo AGPLv3; esta copyleft puede afectar a la distribución del producto final.
- La arquitectura, tamaño por red y rendimiento real no están documentados en la información disponible, lo que dificulta estimar recursos y calidad antes de descargar.
- El comportamiento de cada red depende de `seat_view`; usar una red `shown` en un contexto que requiera `full` puede dar entradas incompatibles y la propia doc indica que se excluyen en esos casos.
- Riesgo de alucinación no aplica en el sentido habitual, pero sí la posibilidad de decisiones subóptimas o ilegales según la versión del motor; conviene validar con los `outputs.json` antes de confiar en la red.
- Sesgos conocidos: no disponible.
- Uso comercial: permitido para los pesos por Apache 2.0, pero debe revisarse el cumplimiento de AGPLv3 del motor y scripts de cartas.

## Enlaces

- Hugging Face: https://huggingface.co/fourlastor/ygo-model-releases
- Repositorio de entrenamiento: https://github.com/fourlastor/ygo-training
- Releases del entrenamiento: https://github.com/fourlastor/ygo-training/releases
- Definición de entrada: https://github.com/fourlastor/ygo-model-input

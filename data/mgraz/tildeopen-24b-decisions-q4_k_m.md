# mgraz/TildeOpen-24b-decisions-Q4_K_M

## Resumen

TildeOpen-24b-decisions-Q4_K_M es una derivación del modelo TildeOpen-30b de TildeAI, publicada por el usuario mgraz, que transforma un modelo generativo de lenguaje en un modelo especializado en ranking de opciones. En lugar de generar texto, recibe una petición y entre dos y cien alternativas (en inglés o letón) y devuelve una puntuación JSON para cada una, sumando el 100 %, donde la puntuación más alta indica la elección del modelo.

Técnicamente, conserva los primeros 48 de los 60 bloques transformer del TildeOpen-30b original, congela sus pesos y sustituye la generación de texto por dos cabezas de ranking entrenadas por separado: decisions-v01, que puntúa usando solo las representaciones internas, y v01-hybrid (por defecto), que añade 42 características hechas a mano para números y negación. Ambas cabezas comparten un único GGUF de 14,25 GB y se ejecutan con un runner incluido orientado a Apple Silicon.

Su relevancia radica en ser un ejemplo de reutilización de un modelo base grande para una tarea concreta de selección y ranking, con una interfaz muy simple (JSON o JSON Lines) y un formato cuantizado Q4_K_M que permite ejecutarlo en un Mac de 24 GB de memoria. El modelo base pesa aproximadamente 24.059 millones de parámetros según los metadatos del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (48 de los 60 bloques originales de TildeOpen-30b) con dos cabezas de ranking |
| Parametros totales | 24.059.123.712 (metadatos Hub); GGUF de 14,25 GB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens por petición formateada más una opción |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | letón (lv), inglés (en) |
| Licencia | no disponible |
| Formato de pesos | GGUF |
| Modelo base | TildeAI/TildeOpen-30b |
| Tamano del repo | 14,3 GB |
| Backends | CPU y Metal (Apple Silicon) |
| Cabezas disponibles | decisions-v01 y v01-hybrid (por defecto) |

## Arquitectura y entrenamiento

El modelo parte de TildeOpen-30b, del que se conservan los primeros 48 bloques transformer con sus pesos congelados. Sobre esas representaciones se entrenaron dos cabezas de ranking independientes que sustituyen a la generación de texto: decisions-v01 puntúa las opciones utilizando únicamente las representaciones internas del modelo, mientras que v01-hybrid añade 42 características hechas a mano centradas en números y negación. Ambas cabezas se empaquetan en un único GGUF de 14,25 GB y se sirven mediante un runner incluido en el repositorio.

No se ha publicado información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se empleó RLHF o DPO en el proceso de ajuste de las cabezas. Tampoco se detalla la innovación técnica del entrenamiento más allá de la congelación de bloques y el uso de características manuales en la cabeza híbrida. La inferencia se limita a 512 tokens por petición formateada más una opción, lo que restringe el tamaño de las alternativas y del contexto.

## Capacidades

- Ranking de opciones: recibe una petición y entre 2 y 100 alternativas y devuelve una puntuación JSON por opción que suma 100 %.
- Selección de la mejor opción: la puntuación más alta identifica la elección del modelo.
- Dos modos de puntuación: decisions-v01 (solo representaciones internas) y v01-hybrid (con 42 características manuales para números y negación).
- Soporte de entrada en JSON y JSON Lines para procesamiento por lotes.
- Idiomas: inglés y letón.
- No es un modelo generativo: no produce texto libre, solo puntuaciones de ranking.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documentan capacidades de visión, audio ni modo de razonamiento (thinking).

## Casos de uso

- Clasificación de intenciones en asistentes: dada una petición del usuario y un conjunto cerrado de intenciones (por ejemplo, "generador de eco" frente a "filtro de ruido"), el modelo devuelve la puntuación de cada una y permite enrutar la solicitud al módulo adecuado.
- Desambiguación de comandos en interfaces conversacionales: con un máximo de 512 tokens por petición más una opción, encaja en escenarios de selección entre alternativas cortas, como elegir entre varias acciones disponibles.
- Selección de respuestas candidatas en pipelines de generación: si un sistema genera varias respuestas y necesita elegir la más adecuada, el modelo puede puntuarlas entre 2 y 100 opciones y sumar al 100 %.
- Procesamiento por lotes de decisiones: el soporte de JSON Lines permite evaluar miles de peticiones de ranking de forma secuencial con el runner incluido, útil para tareas de anotación o evaluación.
- Filtrado de opciones con restricciones numéricas y de negación: la cabeza v01-hybrid, con sus 42 características manuales, es adecuada para casos donde los números o la negación son determinantes en la elección.
- Despliegue local en Apple Silicon: con un Mac de 24 GB de memoria y el backend Metal, se puede ejecutar el modelo en local para tareas de ranking sin depender de servicios externos.
- Evaluación comparativa de cabezas: el cambio entre decisions-v01 y v01-hybrid permite comparar el efecto de las características manuales en la calidad del ranking sobre un mismo conjunto de peticiones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el GGUF ocupa 14,25 GB; el repositorio completo pesa 14,3 GB. En Apple Silicon se ha probado en un Mac con 24 GB de memoria.
- GPU recomendadas: no se especifican GPU dedicadas; el soporte documentado es CPU y Metal (Apple Silicon).
- Cabe en GPU de consumo: no hay datos explícitos; por tamaño de pesos (14,25 GB en Q4_K_M) requeriría al menos una GPU con más de 16 GB de VRAM, aunque no está verificado en la documentación.
- Opciones de despliegue: runner propio incluido en el repositorio (decide.py) con backends CPU y Metal; el build descarga y verifica llama.cpp. No se documenta compatibilidad con vLLM, Ollama, TGI ni llama.cpp directo fuera del runner.
- Latencia y throughput: no disponibles.
- Requisitos de entorno: Python arm64 3.9–3.12, Xcode Command Line Tools, CMake, numpy 1.26.4; para Metal, torch 2.5.1.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El modelo base TildeOpen-30b es el único referente directo mencionado, pero no se ofrecen datos de rendimiento ni de licencia que permitan una comparación cuantitativa.

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TildeOpen-24b-decisions-Q4_K_M | 24.059.123.712 (metadatos Hub) | 512 tokens por petición más opción | Ranking de opciones | no disponible | Hugging Face (mgraz) |
| TildeOpen-30b (base) | no disponible | no disponible | Generación de texto | no disponible | Hugging Face (TildeAI) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo generativo: solo produce puntuaciones de ranking entre 2 y 100 opciones; no puede usarse para generación de texto libre.
- Contexto muy limitado: cada petición formateada más una opción debe caber en 512 tokens, lo que restringe la longitud de las alternativas y del enunciado.
- Idiomas limitados a inglés y letón; no se documenta soporte para castellano ni otros idiomas.
- Licencia no disponible: no se especifican términos de uso comercial, por lo que debe verificarse antes de un despliegue en producción.
- El autor declara no estar afiliado a Tilde; el modelo deriva de TildeOpen-30b y hereda las condiciones de su licencia, que no se detallan.
- Sesgos y riesgo de alucinación: no se documentan sesgos conocidos ni tasas de error; al ser un modelo de ranking, el riesgo se manifiesta como elecciones incorrectas entre opciones, no como texto inventado.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad del ranking frente a alternativas.
- Despliegue orientado a Apple Silicon: el soporte documentado es CPU y Metal; no se garantiza funcionamiento en otras plataformas sin adaptación.
- Las cabezas de ranking se entrenaron por separado y comparten GGUF; el cambio entre ellas se hace por línea de comandos, sin documentación sobre cuándo elegir cada una más allá de la presencia de números y negación.

## Enlaces

- Hugging Face: https://huggingface.co/mgraz/TildeOpen-24b-decisions-Q4_K_M
- Modelo base: https://huggingface.co/TildeAI/TildeOpen-30b

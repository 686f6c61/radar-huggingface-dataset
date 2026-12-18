# mgraz/TildeOpen-24b-decisions-Q4_K_M

## Resumen

TildeOpen-24b-decisions-Q4_K_M es una cuantización GGUF Q4_K_M de un modelo derivado de TildeAI/TildeOpen-30b, publicado por el usuario mgraz. No es un modelo generativo: se han conservado los primeros 48 de los 60 bloques transformer del modelo base, se han congelado sus pesos y se ha sustituido la generación de texto por dos cabezas de ranking entrenadas por separado. El modelo recibe una petición y entre 2 y 100 opciones en inglés o letón, y devuelve una puntuación JSON para cada opción que suma el 100 %, siendo la puntuación más alta la elección del modelo.

El artefacto incluye dos cabezas que comparten un único GGUF de 14,25 GB y un runner propio: `decisions-v01`, que puntúa las opciones usando solo las representaciones internas del modelo, y `v01-hybrid` (por defecto), que añade 42 características hechas a mano para números y negación. Los pesos completos del modelo cuantizado son 24.059.123.712 parámetros (24,06 mil millones), y el repositorio ocupa 14,3 GB. Es relevante ahora como ejemplo de reutilización de un LLM grande como extractor de representaciones para una tarea acotada de selección, con despliegue local en Apple Silicon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (48 de los 60 bloques del modelo base, pesos congelados) con dos cabezas de ranking entrenadas por separado |
| Parametros totales | 24.059.123.712 (24,06 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (cada petición formateada más una opción debe caber en 512 tokens) |
| Tipos de cuantizacion | GGUF Q4_K_M |
| Idiomas soportados | Letón (lv) e inglés (en) |
| Licencia | No disponible |
| Formato de pesos | GGUF (14,25 GB compartidos por ambas cabezas) |

## Arquitectura y entrenamiento

El modelo parte de TildeAI/TildeOpen-30b y conserva solo los primeros 48 de sus 60 bloques transformer, con los pesos congelados. Sobre esas representaciones internas se entrenaron dos cabezas de ranking independientes: `decisions-v01`, que puntúa las opciones únicamente a partir de las representaciones del modelo, y `v01-hybrid`, que combina esas representaciones con 42 características hechas a mano orientadas a números y negación. Ambas cabezas comparten un único archivo GGUF de 14,25 GB y se ejecutan mediante el runner incluido en el repositorio.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La única indicación sobre evaluación es que `v01-hybrid` mostró un sesgo fuerte hacia una intención en Banking77-LV, y que ninguna de las dos cabezas incluye la calibración bancaria experimental.

## Capacidades

- Selección y ranking entre 2 y 100 opciones dadas, devolviendo una puntuación JSON por opción que suma el 100 %.
- Procesamiento de peticiones en inglés y letón.
- Dos modos de puntuación: `decisions-v01` (solo representaciones internas) y `v01-hybrid` (representaciones más 42 características hechas a mano para números y negación).
- Entrada por línea de comandos, JSON y JSON Lines (procesamiento por lotes).
- Ejecución en CPU y en Metal (Apple Silicon).
- No es un modelo generativo: no produce texto libre, no soporta tool calling ni razonamiento multi-paso, y no tiene capacidades de visión, audio ni modo de razonamiento.

## Casos de uso

- Clasificación de intenciones en atención al cliente: dado un mensaje del usuario y una lista de intenciones predefinidas, el modelo devuelve la puntuación de cada una; es adecuado porque evita generar texto y reduce la tarea a un ranking acotado, aunque en Banking77-LV `v01-hybrid` mostró sesgo hacia una intención.
- Enrutamiento de peticiones en pipelines de agentes: seleccionar entre herramientas o flujos disponibles puntuando cada opción, con la ventaja de que las puntuaciones son comparables y suman 100 %.
- Desambiguación de opciones en formularios o asistentes: elegir entre 2 y 100 alternativas con una ventana de 512 tokens por petición más opción, suficiente para preguntas cortas.
- Evaluación de respuestas candidatas: puntuar varias respuestas generadas por otro modelo y seleccionar la mejor según las representaciones internas.
- Procesamiento por lotes de decisiones: el soporte de JSON Lines permite clasificar grandes volúmenes de peticiones en local sin infraestructura de servidor.
- Despliegue local en Apple Silicon: el runner incluido y el backend Metal permiten ejecutar el modelo en un Mac con 24 GB de memoria, útil para prototipos y entornos sin GPU dedicada.
- Filtrado de opciones con restricciones numéricas o de negación: la cabeza `v01-hybrid` incorpora 42 características hechas a mano para números y negación, pensadas para comparaciones de ese tipo, aunque el autor advierte de que puede equivocarse con confianza en comparaciones numéricas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única referencia de evaluación es cualitativa: `v01-hybrid` mostró un sesgo fuerte hacia una intención en Banking77-LV, y ninguna cabeza incluye la calibración bancaria experimental.

## Requisitos de hardware

- VRAM/memoria estimada: el GGUF compartido ocupa 14,25 GB; el autor indica que se ha probado en un Mac con 24 GB de memoria.
- GPU recomendadas: no disponible; el entorno probado es Apple Silicon con backend Metal.
- Compatibilidad con GPU de consumo: no se documenta para GPUs NVIDIA/AMD; en Apple Silicon cabe en equipos con 24 GB de memoria unificada.
- Opciones de despliegue: runner propio incluido en el repositorio (`decide.py` con `build.sh`, que descarga y verifica llama.cpp), backends `cpu` y `metal`. No se mencionan vLLM, Ollama ni TGI.
- Requisitos de entorno: Python arm64 3.9–3.12, Xcode Command Line Tools, CMake, `numpy==1.26.4` y, para Metal, `torch==2.5.1`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TildeOpen-24b-decisions-Q4_K_M | 24,06 mil millones (48 bloques congelados) | 512 tokens por petición más opción | Ranking de 2–100 opciones | No disponible | GGUF en Hugging Face |
| TildeAI/TildeOpen-30b | 30 mil millones (según nombre) | No disponible | Generación de texto | No disponible | Hugging Face |
| Alternativas de ranking con LLM | No disponible | No disponible | Ranking de opciones | No disponible | No disponible |

No se dispone de datos de rendimiento de modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Las puntuaciones son relativas al conjunto de opciones suministrado; no son probabilidades absolutas de corrección.
- Ambas cabezas pueden equivocarse con confianza, especialmente en comparaciones numéricas.
- `v01-hybrid` mostró un sesgo fuerte hacia una intención en Banking77-LV; ninguna cabeza incluye la calibración bancaria experimental.
- Límite estricto de 512 tokens por petición formateada más una opción.
- Solo soporta letón e inglés.
- No es un modelo generativo: no sirve para tareas de texto libre, tool calling ni razonamiento multi-paso.
- La licencia no está disponible, por lo que el uso comercial no puede verificarse.
- El modelo no está afiliado a Tilde; es una derivación publicada por un tercero (mgraz).
- El repositorio tiene 0 descargas y 0 likes, sin pipeline declarado; no hay evidencia de uso en producción.
- El despliegue documentado se limita a Apple Silicon con el runner incluido; no hay integración documentada con servidores de inferencia estándar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mgraz/TildeOpen-24b-decisions-Q4_K_M
- Modelo base: https://huggingface.co/TildeAI/TildeOpen-30b

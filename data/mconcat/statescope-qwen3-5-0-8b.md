# mconcat/statescope-qwen3.5-0.8b

## Resumen

Statescope-qwen3.5-0.8b es un conjunto de diccionarios de interpretabilidad por capa (per-layer dictionaries) construido sobre el modelo base Qwen/Qwen3.5-0.8B, desarrollado por el usuario mconcat. No se trata de un modelo generativo nuevo, sino de un artefacto de análisis que permite reconstruir y manipular el flujo residual y las salidas de la MLP de cada capa del modelo base mediante representaciones dispersas interpretables. El repositorio incluye dos diccionarios por capa (uno para el estado y otro para la MLP) más un lector en Python.

La relevancia del proyecto reside en su enfoque de interpretabilidad mecanicista: el diccionario de estado reconstruye el residual stream como una combinación de pocos grupos activos, cada uno formado por cuatro direcciones aprendidas que definen un marco, y las coordenadas de un token en ese marco constituyen su código. El diccionario de la MLP reconstruye la salida de esa subcapa como una suma de transformaciones lineales de bajo rango con compuertas que se abren al superar un umbral aprendido en una dirección de entrada.

El modelo base Qwen3.5-0.8B es un transformer de aproximadamente 0,8 mil millones de parámetros. El conjunto statescope ocupa 29,4 GB en el repositorio, lo que refleja la cantidad de diccionarios almacenados para todas las capas. La licencia es MIT. El proyecto está vinculado a los artículos arXiv 2505.21364 y 2601.04480, y la model card incluye un estudio detallado sobre cómo el modelo decide romper líneas en texto envuelto, inspirado en el trabajo de Gurnee et al. (2026) sobre Claude 3.5 Haiku.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Diccionarios de interpretabilidad por capa sobre transformer Qwen3.5-0.8B (estado y MLP por capa) |
| Parámetros totales | No disponible (modelo base ~0,8B; el conjunto de diccionarios no se expresa en parámetros) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | No disponible (el repositorio contiene diccionarios y lector Python; el modelo base usa safetensors) |

## Arquitectura y entrenamiento

El conjunto statescope se compone de dos diccionarios por capa del transformer Qwen3.5-0.8B. El diccionario de estado reconstruye el residual stream (la corriente residual que las capas van propagando) mediante grupos activos, cada uno definido por un marco de cuatro direcciones aprendidas; las coordenadas de un token en ese marco son su código. El diccionario de la MLP reconstruye la salida de la capa como una suma de transformaciones de bajo rango sobre la entrada, cada una con una compuerta que se abre cuando una lectura a lo largo de una dirección de entrada supera un umbral aprendido, escalando la escritura de la transformación.

Según la model card, los diccionarios se entrenaron sin la tarea de conteo de caracteres, y posteriormente se demostró que capturan circuitos concretos del modelo base. El estudio de ejemplo analiza cómo el modelo decide romper líneas: la cabeza recurrente 10 del mixer de la capa 9 actúa como reloj, reiniciándose en el primer token de cada línea, y la suma de logaritmos de los factores de decaimiento de memoria de la cabeza cae linealmente con el conteo de caracteres. Se identificaron grupos y transformaciones específicas (grupo 4885 en capa 9, transformación 189 en capa 8, transformaciones 410 y 1749 en capa 9, cabeza 13 en capa 12, transformación 2490 en capa 13, grupo 15458) que participan en el cómputo. Los experimentos de edición de estado y de compuertas demuestran que manipular estos componentes altera la preferencia del modelo por el salto de línea frente al espacio, con métricas de patch share de 0,328 y 0,353, y cambios en el margen de salto de línea que cruzan -3 en distintos puntos según la edición aplicada. También se comparan las direcciones del marco con direcciones de un SAE escalar disperso y con componentes principales, con retención del efecto del 85-99 % según el caso.

## Capacidades

- Reconstrucción de activaciones internas del modelo base Qwen3.5-0.8B (resid_mid, mlp_out, resid_post) a partir de los diccionarios.
- Visualización de grupos activos para un token dado y de las transformaciones de la MLP que se disparan.
- Edición de códigos de grupo y de compuertas de transformación, con decodificación de vuelta a vectores.
- Seguimiento de cómputos demostrados a través de capas mediante unidades nombradas (cabezas, grupos, transformaciones).
- Análisis de circuitos específicos: conteo de caracteres, memoria de ancho de líneas previas y decisión de salto de línea.
- No es un modelo generativo: no produce texto, no soporta tool calling ni agentes, y sus capacidades son de análisis e intervención sobre el modelo base.
- Soporte multilingüe: no disponible (depende del modelo base, no documentado en esta ficha).

## Casos de uso

- Investigación en interpretabilidad mecanicista: usar los diccionarios para identificar qué grupos y transformaciones se activan ante un input concreto y reconstruir el flujo residual, facilitando el análisis de circuitos internos del modelo base.
- Estudio de circuitos de conteo y formato: reproducir el experimento de la model card sobre cómo el modelo decide romper líneas, variando anchos y conteos para analizar el comportamiento de la cabeza 10 de la capa 9 y las transformaciones asociadas.
- Edición de comportamiento mediante intervención de estado: modificar códigos de grupo o compuertas para inducir cambios controlados en la salida (por ejemplo, forzar saltos de línea antes), útil para estudiar causalidad interna.
- Validación de métodos de atribución: comparar las direcciones del marco con las de un SAE escalar o con componentes principales, midiendo la retención del efecto sobre el margen de salto de línea, como se documenta en la model card.
- Docencia y divulgación: emplear el lector Python y los diccionarios para mostrar de forma práctica cómo se descompone la activación de un transformer en unidades interpretables.
- Auditoría de sesgos y comportamiento: analizar qué unidades se activan en distintos tipos de texto para detectar patrones internos asociados a decisiones de formato o contenido.
- Desarrollo de herramientas de interpretabilidad: usar el código de statescope como base para construir lectores y visualizadores propios sobre otros modelos (el autor planea conjuntos para más modelos).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye métricas de experimentos de interpretabilidad (patch share de 0,328 y 0,353; retención del efecto del 85,1 % al 99,5 % según el método; medianas de longitud de línea generada de 86, 43, 43, 37 y 34 caracteres en distintas condiciones), pero no benchmarks estándar de rendimiento del modelo base ni del conjunto.

## Requisitos de hardware

- El conjunto de diccionarios ocupa 29,4 GB en disco; se requiere espacio suficiente para descargarlo completo.
- El modelo base Qwen3.5-0.8B puede ejecutarse en GPU de consumo; en bfloat16 requiere aproximadamente 1,6 GB de VRAM solo para los pesos, más memoria para activaciones y diccionarios.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para el modelo base y los diccionarios de una capa; para trabajar con varias capas simultáneamente se recomienda 16 GB o más (RTX 4090, A100, H100).
- El ejemplo de la model card usa `device_map="cuda"` y `dtype=torch.bfloat16`, y carga diccionarios por capa (`<folder>/state/L9`, `<folder>/mlp/L9`), lo que permite un uso escalonado de memoria.
- Opciones de despliegue: el lector statescope en Python con PyTorch y transformers; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, ya que no es un modelo generativo desplegable.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Proyecto | Tipo | Modelo base | Licencia | Disponibilidad |
|---|---|---|---|---|
| statescope-qwen3.5-0.8b | Diccionarios de interpretabilidad por capa | Qwen3.5-0.8B | MIT | Hugging Face, 0 descargas |
| SAE escalar disperso (mencionado en la model card) | Autoencoder disperso para direcciones de decodificación | No especificado | No disponible | Referenciado en el estudio |
| Componentes principales sobre cambios del mixer (mencionado en la model card) | Análisis de subespacios | No especificado | No disponible | Referenciado en el estudio |

No se dispone de información sobre otros conjuntos de diccionarios por capa comparables publicados con la misma metodología; el autor indica que planea conjuntos para otros modelos.

## Limitaciones y advertencias

- No es un modelo generativo: no debe esperarse que produzca texto, responda preguntas ni soporte tool calling; es un artefacto de análisis sobre Qwen3.5-0.8B.
- Los diccionarios están entrenados específicamente para Qwen3.5-0.8B; no son transferibles a otros modelos sin reentrenamiento.
- El estudio de ejemplo se centra en una tarea concreta (conteo de caracteres y saltos de línea); la cobertura de otros circuitos y comportamientos no está documentada.
- El repositorio tiene 0 descargas y 1 like, lo que indica una validación comunitaria muy limitada; el código y los pesos deben verificarse con los scripts incluidos (`demo/verify_release.py`).
- La licencia MIT permite uso comercial, pero el modelo base Qwen3.5-0.8B tiene su propia licencia que debe respetarse por separado.
- Riesgo de alucinación: no aplica directamente al conjunto, pero las interpretaciones derivadas de los diccionarios pueden ser incompletas o engañosas si se generalizan más allá de los experimentos documentados.
- Sesgos: no documentados en la información disponible; dependen del modelo base y de los datos usados para entrenar los diccionarios.
- Limitaciones de idioma y contexto: no disponibles; dependen del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/mconcat/statescope-qwen3.5-0.8b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Repositorio de código: https://github.com/mconcat/statescope
- Figuras del estudio de conteo: https://statescope.ai/#example
- Artículo arXiv 2505.21364: https://arxiv.org/abs/2505.21364
- Artículo arXiv 2601.04480: https://arxiv.org/abs/2601.04480

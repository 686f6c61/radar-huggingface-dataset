# glory-hyeok/mg-select-pi0-fast-libero-base

## Resumen

`glory-hyeok/mg-select-pi0-fast-libero-base` es un checkpoint de robótica basado en pi0-FAST (familia pi0 de Physical Intelligence, construida sobre PaliGemma), ajustado mediante fine-tuning estándar sobre el conjunto de datos LIBERO. Lo publica el usuario glory-hyeok como material de reproducción del trabajo "MG-Select: Verifier-free Test-Time Sampling for Vision-Language-Action Models" (ICLR 2026), cuyo objetivo es mejorar la selección de acciones en modelos visión-lenguaje-acción (VLA) sin necesidad de un verificador externo, mediante muestreo en tiempo de inferencia.

El modelo resuelve el problema de la generación de trayectorias de acción discretas en tareas de manipulación robótica: recibe observaciones visuales y estado del robot y emite tokens de acción del vocabulario FAST (1275 tokens presentes en los datos de entrenamiento). Es relevante porque el método MG-Select propone una alternativa práctica al re-ranking con verificadores, y este checkpoint permite reproducir tanto la decodificación greedy como el muestreo best-of-n descrito en el artículo.

El repositorio ocupa 10,9 GB e incluye los pesos en formato de parámetros de entrenamiento (EMA), estadísticas de normalización de LIBERO y el vocabulario de acciones. El autor advierte explícitamente de que este checkpoint se entrenó con el código publicado para la liberación del código y no es el que respalda las tablas del artículo, por lo que sus resultados pueden diferir.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) basada en pi0-FAST, construida sobre PaliGemma |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Gemma Terms of Use (derivado de Gemma); código bajo Apache-2.0 |
| Formato de pesos | Parámetros de entrenamiento (EMA) en `params/`, más `assets/` con JSON de normalización y vocabulario de acciones |

## Arquitectura y entrenamiento

El modelo es un ajuste fino estándar de pi0-FAST, un modelo visión-lenguaje-acción que combina un backbone de visión-lenguaje (PaliGemma) con una cabeza de predicción de acciones discretas tokenizadas mediante FAST. La configuración de entrenamiento es `pi0_fast_libero` del código liberado, partiendo de `pi0_fast_base` y tomando el checkpoint del paso 9999. Los datos de entrenamiento provienen del conjunto `physical-intelligence/libero`, que cubre las cuatro suites de LIBERO (Spatial, Object, Goal y Long).

La innovación asociada al trabajo es MG-Select, un esquema de muestreo en tiempo de inferencia sin verificador: en lugar de decodificar de forma greedy, se generan varias candidatas (best-of-n) con temperatura controlada y se puntúan mediante una referencia de texto y estado (`text+state`) con temperatura de referencia 8.0. El vocabulario de acciones contiene 1275 tokens FAST que aparecen en los datos de entrenamiento, y las puntuaciones de confianza de MG-Select se calculan sobre esos tokens. El repositorio incluye además las estadísticas de normalización (`assets/libero/norm_stats.json`) necesarias para la inferencia.

## Capacidades

- Generación de acciones robóticas discretas tokenizadas (FAST) a partir de observaciones visuales y estado del robot.
- Ejecución de tareas de manipulación en los cuatro entornos de LIBERO: Spatial, Object, Goal y Long.
- Decodificación greedy y muestreo best-of-n con MG-Select (parámetros `best-of-n`, `temperature`, `reference` y `ref-temperature`).
- Integración con el ecosistema openpi mediante la librería `openpi` y el script `scripts/serve_policy.py`.
- No se documentan capacidades de tool calling, agentes multi-paso, multilingüismo ni visión general fuera del pipeline VLA.

## Casos de uso

- Evaluación reproducible en LIBERO: el checkpoint permite lanzar el benchmark con el cliente del repositorio y comparar decodificación greedy frente a MG-Select en las cuatro suites (40 tareas, 50 ensayos por tarea con semilla de entorno 7).
- Investigación sobre selección de acciones sin verificador: sirve como punto de partida para experimentar con el número de candidatas (best-of-n), la temperatura de muestreo y la referencia `text+state`.
- Manipulación robótica en entornos simulados de laboratorio: adecuado para tareas de alcance espacial, manejo de objetos, cumplimiento de objetivos y secuencias largas en el simulador LIBERO.
- Servicio de políticas mediante `serve_policy.py`: el modelo puede desplegarse como servidor de política y conectarse a un cliente de benchmark, útil para pruebas de integración de pipelines de robótica.
- Línea base para fine-tuning posterior: al ser un ajuste fino estándar sobre pi0-FAST con datos LIBERO, es un candidato razonable como inicialización para nuevos conjuntos de tareas de manipulación.
- Reproducción de resultados de artículos: el vocabulario de acciones y las estadísticas de normalización incluidos permiten replicar exactamente el protocolo de evaluación descrito en el README.

## Benchmarks y rendimiento

| Método | Tasa de éxito (%) |
|---|---|
| Greedy decoding | 91,9 |

Medición sobre 4 suites x 10 tareas x 50 ensayos, semilla de entorno 7; tasa de éxito media en porcentaje. El README indica que MG-Select se promedia sobre tres semillas de política, pero no se proporciona el valor numérico de MG-Select para este checkpoint. El autor advierte de que este checkpoint no es el que respalda las tablas del artículo, por lo que sus resultados pueden diferir de los publicados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el repositorio pesa 10,9 GB, lo que da una cota inferior aproximada para cargar los pesos, pero no se especifica el consumo real en inferencia).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: `scripts/serve_policy.py` del repositorio MG-Select con `uv run`, usando la configuración `pi0_fast_libero` y el directorio del checkpoint.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Variante | Datos de entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|
| `glory-hyeok/mg-select-pi0-fast-libero-base` | Fine-tuning estándar de pi0-FAST | LIBERO | Gemma Terms of Use | Hugging Face |
| `glory-hyeok/mg-select-pi0-fast-libero-joint` | Variante conjunta del mismo trabajo | LIBERO | Gemma Terms of Use | Hugging Face |
| pi0-FAST base (`pi0_fast_base`) | Modelo base previo al ajuste | no disponible | Gemma Terms of Use | no disponible |

No se dispone de datos comparativos de parámetros, contexto ni rendimiento frente a otros modelos VLA en la información proporcionada.

## Limitaciones y advertencias

- El autor advierte de que este checkpoint se entrenó con el código liberado y no es el que respalda las tablas del artículo; los resultados pueden diferir de los publicados.
- Los pesos son un derivado de Gemma y están sujetos a los Gemma Terms of Use; el uso comercial debe revisarse frente a dichos términos.
- El modelo está especializado en las tareas de LIBERO y no se documentan capacidades fuera de ese dominio.
- No se han publicado datos sobre sesgos, tasas de alucinación ni comportamiento en idiomas distintos del inglés.
- No se especifican requisitos de hardware ni rendimiento en producción (latencia, throughput).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso.
- La licencia del código (Apache-2.0) y la de los pesos (Gemma Terms of Use) son distintas y deben tratarse por separado.

## Enlaces

- Hugging Face: https://huggingface.co/glory-hyeok/mg-select-pi0-fast-libero-base
- Variante joint: https://huggingface.co/glory-hyeok/mg-select-pi0-fast-libero-joint
- Paper (arXiv): https://arxiv.org/abs/2510.05681
- Código: https://github.com/suhyeok-jang/MG-Select
- Página del proyecto: https://suhyeok-jang.github.io/MG-Select/
- OpenReview: https://openreview.net/forum?id=UD4Rw8MOEK
- Dataset LIBERO: https://huggingface.co/datasets/physical-intelligence/libero
- Gemma Terms of Use: https://ai.google.dev/gemma/terms

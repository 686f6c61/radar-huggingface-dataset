# glory-hyeok/mg-select-pi0-fast-libero-joint

## Resumen

MG-Select pi0-FAST LIBERO joint es un checkpoint de un modelo vision-language-action (VLA) para control robótico, desarrollado por glory-hyeok como parte del trabajo "MG-Select: Verifier-free Test-Time Sampling for Vision-Language-Action Models" (ICLR 2026). El modelo se basa en pi0-FAST, una arquitectura VLA de Physical Intelligence construida sobre PaliGemma, y se ha afinado sobre el conjunto de datos LIBERO (tareas de manipulación robótica en simulador) con una estrategia de entrenamiento conjunto que aplica dropout aleatorio sobre las condiciones de texto y estado.

La relevancia de este checkpoint es que acompaña a la publicación del código del método MG-Select, una técnica de muestreo en tiempo de inferencia sin verificador externo que selecciona entre varias trayectorias candidatas generadas por el modelo de política. El autor advierte explícitamente que este checkpoint no es el que respalda las tablas del paper, por lo que sus resultados pueden diferir de los publicados. El repo ocupa 10,9 GB e incluye pesos en formato de parámetros de entrenamiento, estadísticas de normalización y el vocabulario de acciones FAST.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) basada en pi0-FAST sobre PaliGemma |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Gemma Terms of Use (pesos derivados de Gemma); código Apache-2.0 |
| Formato de pesos | parámetros de entrenamiento openpi (directorio `params/`, EMA) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura pi0-FAST, un VLA que combina un backbone de visión-lenguaje (PaliGemma) con una cabeza de política que genera acciones robóticas como tokens discretos mediante el esquema FAST (Frequency-space Action Sequence Tokenization). El vocabulario de acciones contiene 1275 tokens FAST presentes en los datos de entrenamiento, y las puntuaciones de confianza de MG-Select se calculan sobre ese conjunto.

El entrenamiento se realizó con la configuración `pi0_fast_libero_joint` del código liberado, partiendo de `pi0_fast_base` y hasta el paso 9999. La estrategia "joint" aplica dropout aleatorio de la condición de texto y/o del estado, lo que permite al modelo operar con condiciones parciales o ausentes. Los datos provienen del dataset `physical-intelligence/libero`. El checkpoint corresponde a los pesos EMA escritos por el script de entrenamiento. No se dispone de información sobre el número de tokens de entrenamiento, la composición detallada del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de acciones robóticas discretas tokenizadas mediante FAST para tareas de manipulación en el entorno LIBERO.
- Condicionamiento multimodal: entrada de observaciones visuales más condición de texto y estado, con soporte para dropout de cualquiera de las dos condiciones.
- Evaluación en cuatro suites de LIBERO: Spatial, Object, Goal y Long.
- Muestreo en tiempo de inferencia con MG-Select: generación de N trayectorias candidatas y selección sin verificador externo basada en puntuaciones de confianza sobre el vocabulario de acciones.
- Decodificación greedy como modo alternativo de inferencia.
- No se documentan capacidades de tool calling, agentes multi-paso, visión general, audio ni modo de razonamiento explícito.

## Casos de uso

- Evaluación de políticas VLA en benchmarks de manipulación: el checkpoint se usa con el cliente de benchmark del repositorio MG-Select para medir tasas de éxito en las cuatro suites de LIBERO, permitiendo reproducir o comparar configuraciones de muestreo.
- Investigación en muestreo en tiempo de inferencia: sirve como base para experimentar con `best-of-n`, temperatura y temperatura de referencia en políticas VLA sin necesidad de entrenar un verificador.
- Estudio de robustez a condiciones faltantes: gracias al dropout conjunto de texto y estado, el modelo permite analizar cómo se degrada o mantiene el rendimiento cuando falta la instrucción textual o el estado del robot.
- Desarrollo de pipelines de control robótico en simulador: integrable mediante `scripts/serve_policy.py` como servidor de política para entornos LIBERO.
- Comparación de estrategias de entrenamiento: el checkpoint "joint" puede contrastarse con la variante `mg-select-pi0-fast-libero-base` para aislar el efecto del dropout de condiciones.
- Referencia para fine-tuning posterior: los pesos EMA y las estadísticas de normalización (`norm_stats.json`) y el vocabulario de acciones (`action_vocab.json`) sirven como punto de partida para adaptar pi0-FAST a otras tareas de manipulación.

## Benchmarks y rendimiento

| Método | Tasa de éxito (%) |
|---|---|
| MG-Select* (N=4) | 92,8 |

Datos del autor: 4 suites x 10 tareas x 50 ensayos, semilla de entorno 7; tasa de éxito media en porcentaje; MG-Select promediado sobre tres semillas de política. El autor indica que este checkpoint no es el que respalda las tablas del paper, por lo que los resultados pueden diferir de los publicados. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repo ocupa 10,9 GB en disco, lo que da una cota inferior aproximada del espacio necesario para cargar los pesos.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: servidor de política del repositorio MG-Select (`scripts/serve_policy.py` con `uv`), librería `openpi`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Base | Estrategia | Licencia | Disponibilidad |
|---|---|---|---|---|
| mg-select-pi0-fast-libero-joint (este) | pi0-FAST | Entrenamiento joint con dropout de texto/estado | Gemma Terms of Use | Hugging Face, repo 10,9 GB |
| mg-select-pi0-fast-libero-base | pi0-FAST | Variante base del mismo trabajo | Gemma Terms of Use | Hugging Face (`glory-hyeok/mg-select-pi0-fast-libero-base`) |
| pi0-FAST (base) | PaliGemma | Modelo VLA base de Physical Intelligence | Gemma Terms of Use | no disponible en la información proporcionada |

No se dispone de datos de parámetros, contexto ni rendimiento de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El autor advierte que este checkpoint no es el que respalda las tablas del paper; sus resultados pueden diferir de los publicados.
- Entrenado exclusivamente sobre LIBERO (manipulación en simulador); no hay evidencia de generalización a robots físicos u otros entornos.
- Licencia Gemma Terms of Use: los pesos son un derivado de Gemma y están sujetos a esas condiciones, con restricciones para uso comercial que deben revisarse antes de producción. El código del repositorio MG-Select es Apache-2.0.
- Riesgo de alucinación en el sentido de generar trayectorias de acción no válidas o poco fiables; el método MG-Select mitiga parcialmente este riesgo mediante selección entre candidatas, pero no lo elimina.
- El modelo depende del vocabulario de acciones FAST y de las estadísticas de normalización incluidas en el repo; usarlo fuera de ese esquema requiere recalibrar.
- No se documentan sesgos conocidos, limitaciones de idioma ni datos de cuantización.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica escasa validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/glory-hyeok/mg-select-pi0-fast-libero-joint
- Variante base: https://huggingface.co/glory-hyeok/mg-select-pi0-fast-libero-base
- Paper (arXiv): https://arxiv.org/abs/2510.05681
- Código: https://github.com/suhyeok-jang/MG-Select
- Página del proyecto: https://suhyeok-jang.github.io/MG-Select/
- OpenReview: https://openreview.net/forum?id=UD4Rw8MOEK
- Dataset LIBERO: https://huggingface.co/datasets/physical-intelligence/libero
- Términos de Gemma: https://ai.google.dev/gemma/terms

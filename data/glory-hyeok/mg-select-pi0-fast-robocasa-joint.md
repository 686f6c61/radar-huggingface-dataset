# glory-hyeok/mg-select-pi0-fast-robocasa-joint

## Resumen

MG-Select pi0-FAST RoboCasa joint es un checkpoint de un modelo vision-language-action (VLA) para robótica, desarrollado por glory-hyeok en el contexto del artículo "MG-Select: Verifier-free Test-Time Sampling for Vision-Language-Action Models" (ICLR 2026). Se trata de un fine-tuning de pi0-FAST (construido sobre PaliGemma) entrenado sobre el subconjunto RoboCasa de 24 tareas atómicas de cocina con 100 demostraciones por tarea.

El checkpoint implementa la estrategia de entrenamiento conjunto del artículo, consistente en dropout aleatorio de las condiciones de texto y/o estado, y corresponde a la variante MG-Select* del paper. Se publica como material de reproducción del código del artículo, no como el checkpoint exacto detrás de las tablas principales, por lo que sus resultados pueden diferir de los publicados.

Su relevancia radica en que demuestra un método de muestreo en tiempo de test sin verificador (best-of-N con puntuación de confianza sobre el vocabulario de acciones FAST) aplicado a manipulación robótica, con una mejora medible sobre decodificación greedy en el benchmark RoboCasa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action pi0-FAST (basada en PaliGemma) con vocabulario de acciones FAST |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Gemma Terms of Use (derivado de Gemma); codigo Apache-2.0 |
| Formato de pesos | no disponible (directorio `params/` con pesos EMA del script de entrenamiento) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de pi0-FAST, una arquitectura vision-language-action que hereda el backbone de PaliGemma y utiliza un vocabulario de tokens de acción FAST (1487 tokens en el dataset RoboCasa de 300 demostraciones). El checkpoint se entrena con la configuración `pi0_fast_robocasa_100demos_joint` del código liberado, partiendo de `pi0_fast_base`, hasta el paso 4999.

El entrenamiento utiliza la estrategia conjunta del artículo: dropout aleatorio de la condición de texto y/o de la condición de estado. Los datos provienen de `lerobot_robocasa/robocasa_kitchen_24tasks_100demos`, con 24 tareas atómicas de cocina y 100 demostraciones por tarea. El checkpoint incluye estadísticas de normalización (`norm_stats.json`) y el vocabulario de acciones (`action_vocab.json`) necesarios para la inferencia y para el cálculo de las puntuaciones de confianza de MG-Select.

La innovación destacable es MG-Select, un método de muestreo en tiempo de test sin verificador que genera N muestras con temperatura y selecciona la de mayor confianza según una referencia de texto, mejorando la tasa de éxito frente a la decodificación greedy.

## Capacidades

- Generación de acciones robóticas para manipulación en entornos de cocina simulados (RoboCasa).
- Control de tareas pick-and-place y tareas atómicas de 24 tipos.
- Muestreo best-of-N en tiempo de test (MG-Select) con puntuación de confianza sobre el vocabulario de acciones FAST.
- Condicionamiento multimodal: observaciones visuales, texto e estado del robot, con dropout de condiciones durante el entrenamiento.
- Decodificación greedy y decodificación con temperatura configurable.
- No se documentan capacidades de tool calling, agentes multi-paso, visión general fuera del dominio robótico ni multilingüismo.

## Casos de uso

- Evaluación de políticas VLA en RoboCasa: el checkpoint sirve como referencia reproducible para comparar decodificación greedy frente a MG-Select en 24 tareas de cocina con texturas generativas y semilla de entorno 7.
- Investigación en muestreo en tiempo de test: permite reproducir el método MG-Select (N=4, temperatura 0.5, referencia de texto con temperatura 4.0) y estudiar el efecto del best-of-N en políticas VLA.
- Desarrollo de pipelines de manipulación robótica simulada: integrable mediante `scripts/serve_policy.py` del repositorio para servir la política en el simulador RoboCasa v0.2.
- Estudio de robustez condicional: el entrenamiento con dropout de texto y estado permite analizar el comportamiento del modelo cuando falta una modalidad de condición.
- Benchmarking de métodos de selección de acciones: el vocabulario de 1487 tokens FAST y las estadísticas de normalización facilitan experimentos comparativos con otras estrategias de selección.
- Base para fine-tuning en tareas de cocina adicionales: al partir de pi0-FAST y liberar el código de entrenamiento, puede adaptarse a otros conjuntos de demostraciones RoboCasa.

## Benchmarks y rendimiento

| Metodo | Tasa de exito (%) |
|---|---|
| Decodificacion greedy | 20.0 / 40.5 |
| MG-Select* (N=4) | 22.0 / 44.3 |

Resultados sobre 24 tareas x 50 episodios, texturas generativas, semilla de entorno 7; tasa de éxito en %, tareas pick-and-place / todas las tareas; MG-Select promediado sobre tres semillas de política. Simulador: RoboCasa v0.2 con robosuite `3cacd1d` + `232ce7d`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repositorio ocupa 10.9 GB, lo que da una cota inferior del espacio en disco necesario.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: servidor de políticas del repositorio MG-Select (`scripts/serve_policy.py` con configuración `pi0_fast_robocasa_100demos_joint`); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MG-Select pi0-FAST RoboCasa joint (este) | no disponible | no disponible | 20.0/40.5 greedy; 22.0/44.3 MG-Select* | Gemma Terms of Use | Hugging Face (0 descargas) |
| MG-Select pi0-FAST RoboCasa base | no disponible | no disponible | no disponible | Gemma Terms of Use | Hugging Face (`glory-hyeok/mg-select-pi0-fast-robocasa-base`) |
| pi0-FAST base | no disponible | no disponible | no disponible | Gemma Terms of Use (derivado de PaliGemma) | no disponible |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El checkpoint no es el utilizado en las tablas del artículo, por lo que sus resultados pueden diferir de los publicados.
- Entrenado únicamente en 24 tareas atómicas de cocina de RoboCasa con 100 demostraciones por tarea; la generalización fuera de ese dominio no está documentada.
- Las tasas de éxito son bajas en términos absolutos (20.0-44.3 %), lo que limita su uso directo en producción robótica real.
- Licencia Gemma Terms of Use: los pesos son un derivado de Gemma y su uso comercial está sujeto a dichos términos; el código del repositorio es Apache-2.0.
- No se documentan sesgos, riesgos de alucinación ni comportamiento multilingüe.
- Requiere assets específicos (`norm_stats.json` y `action_vocab.json`) copiados al directorio `assets/` para funcionar correctamente.
- Dependencia de una versión concreta del simulador (RoboCasa v0.2 con commits específicos de robosuite), lo que puede afectar a la reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/glory-hyeok/mg-select-pi0-fast-robocasa-joint
- Variante base: https://huggingface.co/glory-hyeok/mg-select-pi0-fast-robocasa-base
- Paper (arXiv): https://arxiv.org/abs/2510.05681
- Paper (OpenReview): https://openreview.net/forum?id=UD4Rw8MOEK
- Codigo: https://github.com/suhyeok-jang/MG-Select
- Pagina del proyecto: https://suhyeok-jang.github.io/MG-Select/
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms

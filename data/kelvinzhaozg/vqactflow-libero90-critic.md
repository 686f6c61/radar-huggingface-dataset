# kelvinzhaozg/VQActFlow-LIBERO90-Critic

## Resumen

VQActFlow-LIBERO90-Critic es un crítico de factibilidad contrastivo desarrollado por Zhigen Zhao y colaboradores, diseñado para guiar en tiempo de inferencia la política VQActFlow en el benchmark de manipulación robótica LIBERO-90. No es un modelo de lenguaje: es un componente auxiliar de un sistema de robótica que puntúa tripletas de observación, instrucción y secuencia de código en el espacio de probabilidades del codebook de un VQVAE congelado, y cuyo gradiente se emplea para dirigir el flujo generativo de la política hacia selecciones de codebook factibles.

El modelo se entrena con un objetivo InfoNCE sobre entradas simplex con ruido, en pasos de tiempo del flujo t entre 0,3 y 1,0, usando negativos que incluyen secuencias de código de otras ventanas temporales del mismo episodio. Está emparejado de forma estricta con el checkpoint `kelvinzhaozg/VQActFlow-LIBERO90-Policy`, del que reutiliza su encoder visual congelado, por lo que no puede guiar una política distinta.

Su relevancia es acotada pero concreta: forma parte del sistema descrito en el artículo arXiv:2606.21600 y es el crítico que produce las filas guiadas de la Tabla I del paper, mejorando la tasa de éxito en LIBERO-90 de 72,3% a 74,3% con peso CFG 1,0 y de 77,6% a 80,5% con peso CFG 2,0. Con 90,3 millones de parámetros y 0,4 GB de repositorio, es un artefacto de investigación especializado, no un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Crítico contrastivo sobre encoder visual congelado de la política VQActFlow; opera en el espacio de codebook de un VQVAE |
| Parametros totales | 90.287.112 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de robótica, no lingüístico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

El crítico se apoya en el encoder visual congelado de la política VQActFlow-LIBERO90-Policy y evalúa tripletas de observación, instrucción y secuencia de código en el espacio de probabilidades del codebook del VQVAE de acciones congelado (checkpoint `VQActFlow-LIBERO90-VQVAE`). Se entrena con un objetivo contrastivo InfoNCE sobre entradas simplex con ruido en pasos de flujo t entre 0,3 y 1,0; los negativos incluyen secuencias de código extraídas de otras ventanas temporales del mismo episodio, lo que obliga al crítico a discriminar la factibilidad temporal y no solo la apariencia. En inferencia, su gradiente se usa para guiar el flujo de la política hacia selecciones de codebook factibles, comenzando la guía en t = 0,3.

El entrenamiento se realizó durante 100.000 pasos sobre demostraciones de LIBERO-90 (dataset `kelvinzhaozg/libero_90`, derivado del benchmark LIBERO), con el VQVAE y la política congelados. Es importante usar `scripts/train_critic.py` en lugar de `lerobot-train` estándar, ya que este último omite los negativos temporales del mismo episodio. La configuración completa está en `train_config.json`.

## Capacidades

- Puntuación de factibilidad de tripletas (observación, instrucción, secuencia de código) en el espacio del codebook del VQVAE.
- Guía por gradiente del flujo generativo de la política VQActFlow durante la inferencia.
- Discriminación temporal de secuencias de código mediante negativos del mismo episodio en distintas ventanas.
- Integración con el pipeline de evaluación de LIBERO-90 a través del código de VQActFlow.
- No soporta tool calling, agentes, generación de texto, visión general, audio ni capacidades multilingües.

## Casos de uso

- Evaluación guiada de políticas robóticas en LIBERO-90: se emplea junto con la política VQActFlow para elevar la tasa de éxito en tareas de manipulación, con pesos CFG de 1,0 o 2,0 según el compromiso entre éxito y coste computacional.
- Reproducción de resultados del artículo arXiv:2606.21600: permite regenerar las filas guiadas de la Tabla I usando el comando de evaluación documentado en la model card.
- Investigación en guiado por críticos en modelos generativos de acciones: sirve como referencia para estudiar cómo un crítico contrastivo en espacio de codebook influye en el muestreo de flujos.
- Análisis de factibilidad de secuencias de acciones discretas: el crítico puede puntuar candidatos sin ejecutar la política completa, útil para estudiar el espacio de codebook del VQVAE.
- Ablaciones sobre el peso de guía: al variar `cfg_guidance_weight` y `guidance_weight_max` se puede medir la sensibilidad del éxito frente a la intensidad de la guía.
- Base para extensiones a otros benchmarks de manipulación: la metodología (InfoNCE con negativos temporales sobre simplex con ruido) es reutilizable, aunque este checkpoint concreto solo funciona con la política emparejada.

## Benchmarks y rendimiento

| Configuración | Tasa de éxito LIBERO-90 |
|---|---|
| Política sin guía | 72,3% (CFG 1,0) / 77,6% (CFG 2,0) |
| Política con crítico (guiada) | 74,3% (CFG 1,0) / 80,5% (CFG 2,0) |

Datos correspondientes a la Tabla I del artículo arXiv:2606.21600. No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 90,3 millones de parámetros en safetensors y un repositorio de 0,4 GB, el crítico en sí es ligero, pero la evaluación completa requiere cargar también la política y el VQVAE emparejados, además del entorno de simulación LIBERO.
- GPU recomendadas: no disponibles en la información proporcionada; el sistema completo (política, VQVAE y crítico) cabe con holgura en GPUs de consumo actuales, aunque la simulación LIBERO y el tamaño del entorno condicionan el requisito real.
- Cabe en GPU de consumo: sí, por el tamaño del crítico; el cuello de botella es el resto del stack.
- Opciones de despliegue: código propio de VQActFlow (`scripts/eval.py`), no stock LeRobot; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VQActFlow-LIBERO90-Critic | 90,3 M | No disponible | Crítico de factibilidad para guía de política robótica | Apache 2.0 | Hugging Face |
| VQActFlow-LIBERO90-Policy | No disponible | No disponible | Política VFM para LIBERO-90 | No disponible en la información | Hugging Face |
| VQActFlow-LIBERO90-VQVAE | No disponible | No disponible | Tokenizador de acciones | No disponible en la información | Hugging Face |

No se dispone de información sobre críticos comparables de otros autores en la documentación proporcionada.

## Limitaciones y advertencias

- Acoplamiento estricto: solo guía el checkpoint `kelvinzhaozg/VQActFlow-LIBERO90-Policy`; no funciona con otras políticas porque depende de su encoder visual congelado.
- Requiere el código de VQActFlow; no es cargable con LeRobot estándar.
- El entrenamiento debe hacerse con `scripts/train_critic.py`; usar `lerobot-train` omite los negativos temporales y degrada el crítico.
- Ámbito limitado al benchmark LIBERO-90 y a tareas de manipulación simuladas; no es un modelo de propósito general.
- No se documentan sesgos, riesgos de alucinación ni restricciones idiomáticas porque no es un modelo lingüístico.
- Licencia Apache 2.0: permite uso comercial, pero la dependencia del código y los checkpoints emparejados condiciona su explotación práctica.
- Las métricas de éxito reportadas provienen de un único artículo y una única configuración de evaluación; no hay validación independiente en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kelvinzhaozg/VQActFlow-LIBERO90-Critic
- VQVAE emparejado: https://huggingface.co/kelvinzhaozg/VQActFlow-LIBERO90-VQVAE
- Política emparejada: https://huggingface.co/kelvinzhaozg/VQActFlow-LIBERO90-Policy
- Dataset LIBERO-90: https://huggingface.co/datasets/kelvinzhaozg/libero_90
- Artículo: https://arxiv.org/abs/2606.21600
- Repositorio de código: https://github.com/zhigenzhao/VQActFlow
- Benchmark LIBERO: https://github.com/Lifelong-Robot-Learning/LIBERO

# HorizonRobotics/HWM-0

## Resumen

HWM-0 es un modelo del mundo (*world model*) con capacidades de vision-language-action (VLA) desarrollado por Horizon Robotics, orientado a robótica y aprendizaje de políticas de control. El modelo combina percepción visual, comprensión del lenguaje y generación de acciones sobre un espacio de observación y control continuo, lo que le permite actuar como simulador aprendido del entorno robótico y como política de actuación directa.

La versión publicada en Hugging Face es un checkpoint de *mid-training* que inicializa el post-entrenamiento posterior y que, según la model card, puede ejecutarse directamente sobre los benchmarks LIBERO, LIBERO-Plus y LIBERO-Pro. El repositorio ocupa 17,3 GB en formato safetensors, con licencia Apache 2.0 y librería propia (`hwm`) basada en diffusers.

Su relevancia radica en tres factores: es un checkpoint liberado con pesos abiertos y licencia permisiva, se acompaña de scripts de evaluación reproducibles, y se enmarca en un informe técnico completo (arXiv:2612.24933) que documenta el escalado del aprendizaje robótico mediante modelado unificado del mundo. La fecha de creación del repositorio es el 25 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (world model con capacidades vision-language-action; libreria `hwm` basada en diffusers) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna ni el procedimiento de entrenamiento: no se especifican número de parámetros, capas, tipo de backbone ni número de tokens de entrenamiento. Lo que sí se declara es que se trata de un *world model* con capacidades de vision-language-action, empaquetado como un directorio `HWM0Pipeline` que se ejecuta mediante scripts de evaluación dedicados.

El checkpoint publicado corresponde a una fase de *mid-training* que inicializa el post-entrenamiento. Según la documentación, ese checkpoint es capaz de ejecutar directamente los benchmarks LIBERO, LIBERO-Plus y LIBERO-Pro, lo que indica que el entrenamiento intermedio ya produce una política instruccional utilizable sin necesidad de completar la fase de post-entrenamiento. El informe técnico asociado se titula "HWM-0 Technical Report: Scaling Robot Learning through Unified World Modeling" y pertenece a la categoría `cs.RO`.

No hay información disponible en el material proporcionado sobre composición del dataset, volumen de tokens, uso de RLHF/DPO ni innovaciones técnicas concretas más allá de la propia noción de modelado unificado del mundo.

## Capacidades

- **Generación de acciones robóticas**: el modelo produce acciones a partir de observaciones visuales e instrucciones, según se desprende de su etiqueta `vision-language-action`.
- **Modelado del mundo**: simulación aprendida de la dinámica del entorno robótico, útil para planificación y evaluación contrafactual.
- **Control instruccional en benchmarks LIBERO**: ejecución directa sobre LIBERO, LIBERO-Plus y LIBERO-Pro desde el checkpoint de mid-training.
- **Comprensión visual**: componentes de percepción visual implícitos en la tarea VLA; el detalle concreto no está disponible.
- **Soporte de tool calling / function calling**: no disponible.
- **Soporte de agentes y razonamiento multi-paso**: no disponible.
- **Capacidades multilingües**: no disponibles (los idiomas no están declarados en la model card).
- **Capacidades especiales** (modo *thinking*, visión, audio, decodificación especulativa): no disponible en la información proporcionada.

## Casos de uso

- **Evaluación de políticas robóticas en LIBERO, LIBERO-Plus y LIBERO-Pro**: descargando el directorio `HWM0Pipeline` completo y ejecutando los scripts de evaluación del repositorio con el flag `--model`, se obtienen métricas de éxito en tareas manipulativas de esos benchmarks. Es el uso principal documentado por el autor.
- **Inicialización de experimentos propios de post-entrenamiento**: el checkpoint está explícitamente pensado para inicializar la fase de post-entrenamiento, por lo que equipos investigadores interesados en ajuste de políticas robóticas pueden partir de él sin entrenar desde cero.
- **Simulación aprendida para planificación de manipulación**: dado su papel de *world model*, puede emplearse para generar predicciones del resultado de acciones candidatas y evaluarlas antes de ejecutar en el robot real.
- **Investigación en aprendizaje robótico a gran escala**: el informe técnico asocia el modelo al escalado mediante modelado unificado del mundo, así que sirve como referencia reproducible para estudios de escalabilidad en robótica.
- **Generación de datos sintéticos de demostración**: un world model como este puede producir trayectorias plausibles condicionadas a instrucciones, útiles para aumentar datasets de entrenamiento; el detalle de calidad no está documentado en la información disponible.
- **Integración en pipelines de investigación VLA**: el formato safetensors y la licencia Apache 2.0 permiten empaquetar el modelo en pipelines propios de evaluación o despliegue en entornos de laboratorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica únicamente que el checkpoint permite ejecutar LIBERO, LIBERO-Plus y LIBERO-Pro directamente, sin proporcionar cifras de éxito.

## Requisitos de hardware

- **VRAM estimada para inferencia**: no disponible de forma explícita; el repositorio pesa 17,3 GB en safetensors, lo que sugiere un modelo de aproximadamente 8-9 mil millones de parámetros en precisión de 16 bits como orden de magnitud orientativo, pero este cálculo no está confirmado por la documentación.
- **GPU recomendadas**: no disponible; no se especifican modelos concretos como A100, H100 o RTX 4090.
- **Compatibilidad con GPU de consumo**: no disponible.
- **Opciones de despliegue**: la vía documentada es la librería `hwm` con los scripts de evaluación del repositorio GitHub; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput estimados**: no disponibles.

## Comparativa con modelos similares

No se dispone de datos suficientes en la información proporcionada para comparar HWM-0 con alternativas concretas. La categoría (world model con visión-lenguaje-acción para robótica) incluye trabajos publicados en el dominio, pero no hay cifras de parámetros, contexto ni rendimiento de HWM-0 que permitan construir una comparativa rigurosa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| HWM-0 (HorizonRobotics) | no disponible | no disponible | Apache 2.0 | Pesos en Hugging Face, safetensors |
| Alternativas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- **Documentación técnica incompleta en la model card**: no se publican arquitectura, número de parámetros, contexto, idiomas ni datos de entrenamiento en la información disponible.
- **Ausencia de benchmarks cuantitativos**: no hay cifras de rendimiento verificables; cualquier comparación con otros modelos queda sin sustento numérico.
- **Checkpoint de mid-training**: no es la versión final de post-entrenamiento, por lo que su comportamiento puede diferir respecto a la versión completa del modelo.
- **Dependencia de código propio**: la ejecución requiere la librería `hwm` y los scripts del repositorio, lo que añade un paso de integración específico.
- **Condiciones de los assets de benchmark**: la model card advierte de que el código y los assets de los benchmarks tienen términos separados de la licencia del modelo.
- **Riesgo de alucinación y sesgos**: no hay evaluación publicada en la información disponible.
- **Uso comercial**: la licencia Apache 2.0 permite uso comercial, pero exige conservar el archivo `LICENSE`, marcar los archivos modificados y mantener los avisos de copyright y atribución de `NOTICE.md`.
- **Integridad de los pesos**: la model card recomienda verificar `SHA256SUMS` tras la descarga; conviene hacerlo antes de cualquier despliegue.

## Enlaces

- [Hugging Face: HorizonRobotics/HWM-0](https://huggingface.co/HorizonRobotics/HWM-0)
- [Repositorio en GitHub](https://github.com/HorizonRobotics/HWM)
- [Scripts de evaluación LIBERO](https://github.com/HorizonRobotics/HWM/tree/main/examples/benchmarks)
- [Informe técnico (arXiv:2612.24933)](https://arxiv.org/abs/2612.24933)
- [Licencia Apache 2.0](https://huggingface.co/HorizonRobotics/HWM-0/blob/main/LICENSE)
- [Avisos legales NOTICE.md](https://huggingface.co/HorizonRobotics/HWM-0/blob/main/NOTICE.md)
- [Citation file CITATION.cff](https://huggingface.co/HorizonRobotics/HWM-0/blob/main/CITATION.cff)

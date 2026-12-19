# Amazon-FAR/Ora-DFlash2-BF16

## Resumen

Ora-DFlash2-BF16 es el borrador (drafter) en precisión BF16 del sistema Ora, un modelo de 9B parámetros desarrollado por Amazon FAR que razona en lenguaje natural y controla dos brazos robóticos a 30 Hz. Este repositorio no contiene el modelo principal, sino el componente de decodificación especulativa DFlash2, un transformer de seis capas que propone bloques de tokens que la política Ora verifica antes de emitir las acciones del robot.

El drafter utiliza características extraídas de ocho capas de la política Ora para generar sus propuestas de tokens, lo que lo convierte en un componente acoplado a la arquitectura del modelo base y no en un modelo autónomo. Su relevancia radica en que permite acelerar la inferencia del sistema completo manteniendo la frecuencia de control de 30 Hz necesaria para tareas robóticas en tiempo real.

La versión BF16 está pensada para casos en los que se necesitan pesos de referencia o cuando la GPU y el runtime no pueden acelerar FP8 o NVFP4. El repositorio ocupa 5,3 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 6 capas (drafter de decodificacion especulativa DFlash2) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (referencia); el sistema Ora soporta tambien FP8 y NVFP4 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Ora-DFlash2-BF16 es un drafter de decodificación especulativa de seis capas que propone bloques de tokens para que la política Ora los verifique y produzca las acciones del robot. El mecanismo de especulación se apoya en características de ocho capas de la política Ora, de modo que el drafter no funciona de forma aislada sino como parte del pipeline de inferencia del modelo de 9B.

El modelo base Ora razona en palabras y controla dos brazos robóticos a 30 Hz, lo que implica requisitos estrictos de latencia. La decodificación especulativa con este drafter reduce el coste de generación de tokens sin degradar la calidad de las acciones. No se han publicado detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO; el autor indica que el paper, el código de entrenamiento y la infraestructura de RL están pendientes de publicación.

## Capacidades

- Decodificación especulativa: propone bloques de tokens que la política Ora verifica antes de emitir acciones.
- Acoplamiento a la política Ora: consume características de ocho capas del modelo base de 9B parámetros.
- Control robótico de dos brazos a 30 Hz como parte del sistema completo Ora.
- Razonamiento en lenguaje natural dentro del sistema Ora (el drafter por sí solo no razona de forma autónoma).
- No se dispone de información sobre soporte de tool calling, agentes, multilingüismo ni modos especiales en este componente.

## Casos de uso

- Aceleración de inferencia robótica en tiempo real: el drafter propone bloques de tokens que la política Ora verifica, permitiendo mantener el control de dos brazos a 30 Hz sin sacrificar la calidad de las acciones.
- Despliegue en GPUs sin aceleración FP8 o NVFP4: la versión BF16 sirve como referencia cuando el hardware o el runtime no soportan los formatos cuantizados del sistema Ora.
- Validación y depuración del pipeline de decodificación especulativa: al ser los pesos de referencia en BF16, resulta adecuado para comparar la calidad de las propuestas frente a las versiones cuantizadas.
- Integración en entornos de investigación en robótica: permite reproducir el comportamiento del sistema Ora en laboratorios que trabajan con control de brazos robóticos y necesitan pesos sin pérdida de precisión.
- Benchmarking de latencia del sistema completo: útil para medir la ganancia de throughput que aporta la especulación frente a la decodificación autoregresiva estándar de la política Ora.
- Desarrollo de variantes del drafter: al estar los pesos en BF16 y bajo Apache 2.0, se puede partir de ellos para experimentar con nuevas configuraciones de especulación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 5,3 GB en BF16; la VRAM real depende del tamaño exacto de parámetros del drafter, que no está disponible.
- GPU recomendadas: no disponible. El sistema Ora completo (modelo de 9B más drafter) requiere una GPU capaz de sostener 30 Hz de control robótico.
- Cabe en GPU de consumo: no disponible; el tamaño de 5,3 GB en BF16 sugiere que podría caber en GPUs de consumo con suficiente VRAM, pero no se confirma en la información proporcionada.
- Opciones de despliegue: no disponible. El autor enlaza un README de GitHub con instrucciones de uso, pero no se detallan runtimes concretos (vLLM, llama.cpp, Ollama, TGI).
- Latencia y throughput estimados: no disponible; el requisito del sistema es de 30 Hz para el control de los brazos robóticos.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Este componente es un drafter de decodificación especulativa acoplado a la política Ora, por lo que no tiene equivalentes directos publicados en la información disponible.

## Limitaciones y advertencias

- El drafter no es un modelo autónomo: depende de las características de ocho capas de la política Ora y de su verificación para producir salidas válidas.
- No se han publicado datos sobre sesgos, riesgo de alucinación ni comportamiento fuera del dominio robótico.
- No hay información sobre idiomas soportados ni sobre capacidades multilingües.
- La licencia Apache 2.0 permite uso comercial, pero el sistema completo Ora puede tener condiciones adicionales no detalladas en esta ficha.
- El paper, el código de entrenamiento y la infraestructura de RL están pendientes de publicación, lo que limita la reproducibilidad y la evaluación independiente.
- El alcance del recuento de parámetros no está verificado; no se debe inferir el tamaño del modelo ni la VRAM a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/Amazon-FAR/Ora-DFlash2-BF16
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/Amazon-FAR/Ora
- Sitio del proyecto: https://ora-omni.github.io
- GitHub: https://github.com/amazon-far/Ora#usage
- Colección de checkpoints: https://huggingface.co/collections/Amazon-FAR/ora-6b20afcb4bc1fc17457e350c

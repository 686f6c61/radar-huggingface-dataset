# capsize/spikeforge-fashion-conv-net

## Resumen

`capsize/spikeforge-fashion-conv-net` es un checkpoint de red neuronal de impulsos (SNN, *spiking neural network*) de tipo convolucional, publicado por el autor capsize dentro del proyecto SpikeForge. Resuelve una tarea muy acotada: clasificación de imágenes de Fashion-MNIST (10 clases de prendas de vestir) a partir de entradas codificadas como trenes de impulsos a lo largo de 25 pasos temporales.

El modelo se entrenó con la librería `snntorch` sobre el split completo de entrenamiento de Fashion-MNIST durante 5 épocas, con semilla 0 y en CUDA, empleando neuronas LIF convolucionales y función de sustitución (surrogate) ATan para la retropropagación. El propio autor lo describe como una configuración de referencia con hiperparámetros estándar, no como un intento ajustado de alcanzar el estado del arte.

Su relevancia es fundamentalmente práctica y educativa: sirve como punto de partida reproducible para experimentar con computación neuromórfica, exportación a NIR (Neuromorphic Intermediate Representation) y flujos de trabajo de SpikeForge, con un peso de solo 46 789 bytes y licencia BSD-3-Clause permisiva. No es un modelo de lenguaje ni un modelo multimodal: no genera texto, no razona y no soporta tool calling.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de impulsos convolucional (SNN, topología `conv_net`, neuronas LIF con surrogate ATan) |
| Parametros totales | no disponible (el fichero de pesos ocupa 46 789 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen 28x28 con 25 pasos temporales) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (clasificación de imágenes; sin capacidades lingüísticas) |
| Licencia | BSD-3-Clause (pesos); datos de entrenamiento MIT |
| Formato de pesos | PyTorch (`fashion-conv-net.pt`), con soporte de exportación a NIR |
| Framework | `snntorch` / PyTorch, empaquetado en la librería `spikeforge` |
| Dataset | `zalando-datasets/fashion_mnist` (MIT) |
| Pasos temporales | 25 |
| Épocas de entrenamiento | 5 |
| Semilla | 0 |
| SHA-256 de pesos | `c54077a48ab4bc0d37d963e8d5c9ac02a81e8d24ad03ee2215b35a46b2cda451` |

## Arquitectura y entrenamiento

El modelo es una SNN convolucional construida sobre `snntorch`, con neuronas *leaky integrate-and-fire* (LIF) y una función de sustitución ATan para permitir el entrenamiento mediante retropropagación a través del tiempo (BPTT). La entrada se presenta como una secuencia de 25 pasos temporales, de modo que la inferencia acumula actividad de impulsos a lo largo de esos pasos antes de emitir la clase predicha. La topología declarada es `conv_net`, y el checkpoint se distribuye como un único fichero `fashion-conv-net.pt` de 46 789 bytes.

El entrenamiento se realizó sobre el split completo de entrenamiento de Fashion-MNIST (60 000 imágenes de 28x28 en escala de grises, 10 clases) durante 5 épocas, con semilla 0 y ejecución en CUDA. No se documenta el número de tokens ni de muestras procesadas por época, ni la composición detallada del dataset más allá de la referencia a Zalando SE (2017, licencia MIT). Tampoco se documenta el uso de RLHF, DPO ni técnicas de ajuste fino; es un entrenamiento supervisado estándar de clasificación. El autor indica explícitamente que se trata de una configuración de referencia con hiperparámetros de serie, no de un intento optimizado de alcanzar el estado del arte. La reproducibilidad está cubierta por el script `scripts/train_reference_models.py --only fashion-conv-net`.

## Capacidades

- Clasificación de imágenes de Fashion-MNIST en 10 clases (camiseta, pantalón, jersey, vestido, abrigo, sandalia, camisa, zapatilla, bolso, botín).
- Inferencia sobre trenes de impulsos con 25 pasos temporales, apta para simuladores neuromórficos.
- Exportación a NIR (Neuromorphic Intermediate Representation) para su despliegue en hardware neuromórfico compatible.
- Integración con el ecosistema SpikeForge (`spikeforge-hub inspect reference/fashion-conv-net`).
- No soporta generación de texto, razonamiento, código ni matemáticas.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Sin capacidades multilingües: no procesa lenguaje natural.
- Sin modo de razonamiento explícito, visión general, audio ni otras modalidades.

## Casos de uso

- Docencia e investigación en SNN: el checkpoint sirve como ejemplo mínimo y reproducible de red convolucional de impulsos entrenada con `snntorch`, útil para cursos y laboratorios sobre computación neuromórfica.
- Validación de pipelines de SpikeForge: al ser un modelo de referencia con SHA-256 documentado y script de entrenamiento incluido, permite comprobar que la instalación de `spikeforge` y `spikeforge-hub` funciona de extremo a extremo.
- Experimentación con exportación a NIR: el modelo puede convertirse a la representación intermedia NIR para probar flujos de despliegue en simuladores o hardware neuromórfico (por ejemplo, Loihi o SpiNNaker) sin partir de cero.
- Benchmark base para comparar estrategias de codificación de impulsos: con 83,9 % de precisión sobre 10 000 muestras, sirve como línea base frente a variantes con distinto número de pasos temporales, neuronas o surrogates.
- Prototipado de bajo consumo: al tratarse de una SNN de tamaño reducido (46 789 bytes de pesos), es adecuada para explorar inferencia de bajo consumo en dispositivos con restricciones energéticas antes de escalar a tareas reales.
- Estudio de la brecha entre ANN y SNN: permite medir cuánta precisión se pierde al pasar de una CNN convencional a una SNN con los mismos datos y comparar curvas de entrenamiento con 5 épocas y 25 pasos.

## Benchmarks y rendimiento

Los únicos datos disponibles son los declarados por el autor en el model-index, marcados como no verificados (`verified: false`).

| Tarea | Dataset | Métrica | Valor | Muestras | Verificado |
|---|---|---|---|---|---|
| Clasificación de imágenes | `zalando-datasets/fashion_mnist` | Accuracy | 83,9 % | 10 000 (held-out) | No |

No se han publicado resultados de benchmarks adicionales en la información disponible. No hay comparación con modelos ANN de referencia ni con otras SNN en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB. El fichero de pesos ocupa 46 789 bytes y la entrada es de 28x28 con 25 pasos temporales, por lo que el modelo cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se especifica ninguna; el entrenamiento se realizó en CUDA, pero la inferencia puede ejecutarse en CPU sin problema.
- Cabe en GPU consumer: sí, en cualquier GPU con soporte CUDA (incluso modelos muy antiguos) y también en CPU.
- Opciones de despliegue: PyTorch y `snntorch` (framework nativo), `spikeforge` / `spikeforge-hub` para inspección y carga, y exportación a NIR para simuladores neuromórficos. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles. No se publican mediciones de latencia ni de rendimiento en la model card.

## Comparativa con modelos similares

No se han publicado comparativas en la información disponible. Como referencia cualitativa, el modelo se sitúa en la categoría de SNN convolucionales de referencia sobre Fashion-MNIST entrenadas con `snntorch`, pero no se dispone de datos de parámetros, contexto ni rendimiento de alternativas concretas para elaborar una tabla comparativa rigurosa.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `capsize/spikeforge-fashion-conv-net` | no disponible (46 789 bytes de pesos) | no aplica | 83,9 % accuracy en Fashion-MNIST (held-out, 10 000 muestras) | BSD-3-Clause | Hugging Face |
| Alternativas SNN sobre Fashion-MNIST | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El autor declara explícitamente que es una configuración de referencia con hiperparámetros estándar, no un intento ajustado de alcanzar el estado del arte; la precisión de 83,9 % debe interpretarse en ese contexto.
- El resultado de 83,9 % está marcado como no verificado (`verified: false`) en el model-index; no ha sido reproducido de forma independiente en la información disponible.
- El modelo solo clasifica las 10 clases de Fashion-MNIST; no generaliza a otras tareas de visión ni a imágenes fuera de esa distribución.
- No es un modelo de lenguaje: no genera texto, no razona, no soporta tool calling ni agentes. Cualquier uso en esos escenarios sería un error de categoría.
- No se documentan sesgos específicos, pero al entrenarse solo con Fashion-MNIST hereda las limitaciones de ese dataset (imágenes de 28x28 en escala de grises, dominio muy restringido).
- Riesgo de alucinación: no aplica en el sentido habitual de modelos generativos, pero sí existe riesgo de clasificación errónea fuera de la distribución de entrenamiento.
- Licencia BSD-3-Clause en los pesos y MIT en los datos de entrenamiento: permisivas para uso comercial, con la obligación de mantener el aviso de copyright y la cláusula de no respaldo.
- El repositorio tiene un tamaño de 0,0 GB y 0 descargas y 0 likes en el momento de la consulta; es un artefacto de referencia de un proyecto, no un modelo con adopción contrastada.
- No se documenta el número de parámetros totales, la composición exacta de la arquitectura ni mediciones de latencia o consumo energético, lo que limita la evaluación en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/capsize/spikeforge-fashion-conv-net
- Sitio del proyecto SpikeForge: https://spikeforge.net/
- Hub de SpikeForge: https://spikeforge.net/hub/
- Repositorio GitHub de SpikeForge: https://github.com/Capsize-Games/spikeforge
- Dataset Fashion-MNIST: https://huggingface.co/datasets/zalando-datasets/fashion_mnist
- Atribución del dataset (Zalando SE): https://tech.zalando.com

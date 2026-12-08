# M3rcyzzz/AIO1

## Resumen

AIO1 es una red neuronal preentrenada de aproximadamente 131 millones de parámetros (131.005.519 según los pesos en safetensors) diseñada para control avanzado de procesos multivariable (advanced process control, APC). No es un modelo de lenguaje: es un modelo de política entrenado por refuerzo que, a partir del histórico en lazo cerrado de un proceso industrial, infiere la dinámica de la planta, los tiempos muertos y la deriva operativa, y emite directamente incrementos de actuador. Lo desarrolla el autor independiente M3rcyzzz bajo licencia MIT.

Su propuesta técnica central es una interfaz de instrumento adimensional: una única batería de pesos sirve para plantas distintas siempre que se normalicen las variables de proceso, de consigna y de actuación con sus escalas, límites, slew rate y emparejamiento de lazos. El modelo se distribuye como pesos PyTorch/safetensors con un módulo de carga (`modeling_aio`) y una clase `Controller` que expone un método `step()` para calcular el movimiento de control.

Es relevante ahora porque aborda un nicho poco cubierto por los modelos abiertos: el control de procesos industriales con aprendizaje por refuerzo, empaquetado como artefacto reutilizable (pesos + API de inferencia) en lugar de un paper con código disperso. La ficha se basa únicamente en la información pública disponible del repositorio.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal preentrenada para control de procesos; topología interna no detallada en la información disponible |
| Parámetros totales | 131.005.519 |
| Parámetros activos | no disponible (no es un modelo MoE según la información disponible) |
| Longitud de contexto | no disponible (opera sobre ventanas de histórico de lazo cerrado; longitud no especificada) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (modelo numérico, no lingüístico) |
| Licencia | MIT |
| Formato de pesos | safetensors, librería pytorch |

## Arquitectura y entrenamiento

La información pública describe AIO1 como una red neuronal preentrenada para control avanzado de procesos multivariable, entrenada mediante aprendizaje por refuerzo (pipeline declarado: reinforcement-learning). El modelo recibe un paquete codificado (`M.encode`) con las variables controladas, sus valores previos, las consignas actual y anterior, las escalas, límites inferior y superior, indicadores de seguimiento, comandos de actuador actuales y previos, límites de actuador, slew rate, emparejamiento de lazos, tiempo de muestreo y signo de ganancia emparejada. A partir de ese paquete, el controlador emite incrementos de actuador que se escalan por el slew rate y se recortan a los límites.

No se detalla en la información disponible la topología interna (número de capas, tipo de bloques, mecanismos de atención o recurrencia), el volumen de tokens o episodios de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF/DPO. La innovación destacable es el enfoque de interfaz adimensional: un único conjunto de pesos pretende generalizar entre plantas al normalizar las magnitudes físicas, lo que evita reentrenar por cada proceso. Los repositorios asociados AIOGym2 y Hflash sugieren un entorno de simulación y una herramienta de entrenamiento o despliegue, aunque sus detalles no están incluidos en la información proporcionada.

## Capacidades

- Inferencia de dinámica de planta, tiempos muertos y deriva operativa a partir del histórico en lazo cerrado.
- Emisión directa de incrementos de actuador para control multivariable.
- Gestión de límites de actuador, slew rate (velocidad máxima de cambio) y emparejamiento de lazos con signo de ganancia.
- Operación con interfaz de instrumento adimensional, lo que permite reutilizar los mismos pesos entre procesos normalizados.
- Carga e inferencia en CPU (el ejemplo de uso emplea `device="cpu"`).
- Integración programática mediante el módulo `modeling_aio` y la clase `Controller`.
- Soporte de tool calling / function calling: no disponible (no es un modelo de lenguaje).
- Soporte de agentes y razonamiento multi-paso conversacional: no disponible.
- Capacidades multilingües: no disponible (modelo numérico).
- Capacidades especiales: no disponible más allá del control de procesos.

## Casos de uso

- Control de columnas de destilación: el modelo recibe las temperaturas, presiones y caudales de la columna, junto con sus consignas y los límites de válvulas, y emite incrementos de actuador para mantener el punto de ebullición. Es adecuado porque maneja múltiples lazos acoplados y tiempos muertos propios de estos procesos.
- Regulación de reactores químicos: con la historia de temperatura, concentración y caudal de refrigerante, el controlador ajusta la apertura de válvulas respetando el slew rate para evitar oscilaciones térmicas. La interfaz adimensional permite reutilizar los pesos entre reactores de distinta escala.
- Gestión de hornos y calderas: el modelo infiere la deriva operativa y corrige la consigna de combustible o aire de combustión, manteniendo la temperatura dentro de banda con límites de actuador configurables.
- Control de bombas y lazos de caudal: usando el emparejamiento de lazos y el signo de ganancia, el controlador genera incrementos de velocidad de bomba que respetan los límites mínimo y máximo y el slew rate del variador.
- Sustitución o complemento de controladores PID en plantas con interacción entre lazos: al modelar la dinámica multivariable, puede reducir el desajuste que aparece cuando varios PID compiten por el mismo actuador.
- Simulación y entrenamiento en AIOGym2: el modelo puede emplearse como política base o de referencia en entornos de simulación de procesos para comparar estrategias de control antes del despliegue en planta.
- Prototipado en CPU: al cargarse en CPU, permite validar la lógica de control y la codificación de paquetes en un portátil antes de mover la inferencia a un servidor industrial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 131 millones de parámetros en precisión completa (FP32) los pesos ocupan aproximadamente 0,52 GB; en FP16, alrededor de 0,26 GB. El ejemplo de la model card ejecuta la inferencia en CPU.
- GPU recomendadas: no se especifican en la información disponible; por tamaño, cualquier GPU con al menos 1-2 GB de memoria libre es suficiente (por ejemplo, RTX 3060, RTX 4090, A100, H100).
- Cabe en GPU de consumo: sí, con amplio margen, en cualquier GPU consumer moderna.
- Opciones de despliegue: carga mediante `huggingface_hub.snapshot_download` y el módulo `modeling_aio` con PyTorch; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de control de procesos por refuerzo con pesos abiertos.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, código ni respuestas conversacionales; cualquier uso en ese sentido carece de soporte.
- La información pública no detalla la topología interna, el dataset de entrenamiento ni el procedimiento de RL, lo que dificulta auditar su comportamiento.
- El enfoque de interfaz adimensional asume que las variables se normalizan correctamente con escalas, límites y slew rate; una codificación errónea del paquete puede producir movimientos de actuador incorrectos.
- Riesgo de alucinación en el sentido de dinámicas inferidas erróneas: en lazos no representados en el entrenamiento, el modelo puede generar incrementos de actuador no válidos; se recomienda validación en simulación (AIOGym2) antes de operar en planta.
- No se documentan sesgos conocidos ni limitaciones idiomáticas por tratarse de un modelo numérico.
- Licencia MIT: permite uso comercial y modificación, pero se recomienda revisar el archivo LICENSE del repositorio para confirmar los términos exactos.
- Advertencia de producción: el control de procesos industriales implica riesgos de seguridad; el modelo debe desplegarse con límites de actuador, watchdog y supervisión humana, y no como único mecanismo de control en lazos críticos.

## Enlaces

- Hugging Face: https://huggingface.co/M3rcyzzz/AIO1
- ModelScope: https://www.modelscope.cn/models/M3rcyzzz/AIO1
- Repositorio AIOGym2: https://github.com/M3rcyzzz/AIOGym2
- Repositorio Hflash: https://github.com/M3rcyzzz/Hflash
- Progreso en vivo: https://m3rcyzzz.club/aio/

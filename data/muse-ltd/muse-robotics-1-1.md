# Muse-Ltd/Muse-Robotics-1.1

## Resumen

Muse-Robotics-1.1 es un modelo vision-language-action (VLA) desarrollado por Muse-Ltd para manipulación robótica condicionada por lenguaje natural. Con aproximadamente 121,7 millones de parámetros, es una evolución del modelo Muse-Robotics-1 con un ajuste fino más prolongado sobre una mezcla mayor de demostraciones reales de robot y aumentación de instrucciones que le confiere cobertura multilingüe práctica en siete idiomas. Su pipeline en Hugging Face es `robotics` y se publica bajo licencia MIT.

La arquitectura es compacta y auto-contenida: recibe dos vistas de cámara de 224×224 píxeles, un vector de estado propioceptivo y una instrucción en lenguaje natural, y produce un chunk de dieciséis acciones. Todo el modelo —codificador visual, codificador de lenguaje, fusión, deliberación y generador de acciones— se entrena de extremo a extremo desde inicialización aleatoria, sin recurrir a backbones preentrenados profundos.

Su relevancia actual radica en que demuestra que un VLA de ~120 M de parámetros puede entrenarse de forma tractable en hardware modesto manteniendo un mecanismo de "pensamiento" latente (ocho tokens de plan refinados en tres iteraciones) que separa la percepción de la generación de acciones. Es un modelo orientado a investigación y prototipado en robótica de manipulación, no a despliegues de propósito general.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) con transformer de fusión y tokens de plan latentes |
| Parámetros totales | 121.710.745 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (tokenizador BPE de 8192 entradas; instrucciones de longitud arbitraria) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés, chino, español, alemán, francés, japonés y coreano |
| Licencia | MIT |
| Formato de pesos | Safetensors (librería PyTorch) |

## Arquitectura y entrenamiento

El modelo sigue un diseño en tres etapas. Primero, un codificador visual ViT de escala pequeña, compartido entre las dos vistas de cámara (exterior y muñeca), divide cada fotograma en parches de 16×16 píxeles con codificaciones posicionales sinusoidales 2D y un embedding aprendido de tipo de vista. En paralelo, un codificador de lenguaje de seis capas bidireccional procesa la instrucción con un tokenizador BPE a nivel de byte de 8192 entradas, con símbolos dedicados para relleno, límites de secuencia e instrucción vacía. Ambos codificadores están igualados en anchura para concatenarse sin proyección intermedia.

La secuencia heterogénea (tokens visuales, lingüísticos y el token de estado proyectado) se procesa mediante un stack "perceive" de doce capas con pre-normalización y feed-forward de factor cuatro, que construye una memoria compartida entre modalidades. Sobre esa memoria, ocho tokens de plan latentes aprendidos se refinan en tres iteraciones de un bloque transformer compartido con auto-atención, cross-attention hacia la memoria y actualización feed-forward, con un embedding de iteración distinto en cada paso. La representación pooled del plan condiciona el generador de acciones, que emite dieciséis acciones por paso de control.

El entrenamiento se realiza de extremo a extremo desde inicialización aleatoria sobre demostraciones reales de robot, con aumentación por traducción para las siete lenguas y normalización de estado y acción calculada sobre la distribución de entrenamiento e incrustada en el fichero de configuración. No se especifican en la información disponible el número de tokens, la composición exacta del dataset ni si se aplicó RLHF o DPO.

## Capacidades

- Manipulación robótica condicionada por lenguaje natural: genera chunks de dieciséis acciones a partir de instrucciones arbitrarias, incluidas instrucciones vacías.
- Percepción multimodal: procesa simultáneamente dos vistas RGB de 224×224 y un vector propioceptivo de posición de articulaciones o efector final y estado de la pinza.
- Razonamiento latente: ocho tokens de plan refinados en tres iteraciones actúan como cuello de botella diferenciable entre percepción y acción.
- Multilingüismo: instrucciones en inglés, chino, español, alemán, francés, japonés y coreano con el mismo tokenizador y modelo.
- Entrenamiento completo: todos los parámetros son ajustables de extremo a extremo desde la inicialización 1.0.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión general, audio ni modo de pensamiento explícito con etiquetas think.

## Casos de uso

- Investigación en VLA compactos: servir como base reproducible de ~120 M de parámetros para estudiar el efecto de los tokens de plan latentes en tareas de manipulación, con entrenamiento viable en una sola GPU de gama media.
- Prototipado de pick-and-place condicionado por lenguaje: integrar el modelo en un bucle de control que reciba dos cámaras y el estado del robot y ejecute los chunks de dieciséis acciones para tareas de recogida y colocación en laboratorio.
- Manipulación de cajones y contenedores: la memoria cross-modal del stack perceive asocia términos como "cajón" con regiones de la imagen, lo que permite entrenar apertura y cierre de contenedores con instrucciones cortas.
- Evaluación multilingüe de políticas robóticas: comparar el rendimiento de la misma tarea con instrucciones en español, alemán o japonés sin cambiar de modelo ni de tokenizador.
- Aumentación de datos y ablaciones: al ser totalmente entrenable, permite congelar selectivamente codificadores y medir la contribución de cada módulo (visión compartida, fusión, deliberación) en el éxito de la tarea.
- Despliegue en hardware embebido de laboratorio: con 121,7 M de parámetros y pesos safetensors de ~0,5 GB, es candidato para inferencia en GPUs de consumo dentro de plataformas robóticas de investigación.
- Base para ajuste fino en dominios específicos: partir de los pesos publicados y reentrenar con demostraciones propias de un robot concreto, aprovechando la normalización incrustada en la configuración.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 121,7 M de parámetros en FP32 los pesos ocupan aproximadamente 0,49 GB, y en FP16/BF16 alrededor de 0,24 GB, a lo que hay que sumar activaciones de dos flujos de vídeo de 224×224 y el estado del robot.
- GPU recomendadas: no especificadas por el autor; por tamaño, cualquier GPU con al menos 4-8 GB de VRAM debería ser suficiente para inferencia en precisión reducida.
- GPU de consumo: previsiblemente cabe en RTX 3060, RTX 4060, RTX 4090 y similares, aunque el dato no está confirmado en la información disponible.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; al ser un modelo de robótica con pipeline propio, el despliegue esperado es mediante PyTorch y el código específico del autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Muse-Robotics-1.1 | 121,7 M | No disponible | MIT | VLA compacto con tokens de plan latentes |
| Muse-Robotics-1 | No disponible | No disponible | MIT (presumible) | Versión previa, mismo diseño base |
| Alternativas VLA de gran escala (p. ej. RT-2, OpenVLA) | No disponible en la información proporcionada | No disponible | No disponible | VLA basados en backbones preentrenados de mayor tamaño |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos comparables en la información proporcionada, por lo que la comparación cuantitativa no está disponible.

## Limitaciones y advertencias

- Modelo de investigación: no se documentan evaluaciones formales de robustez, seguridad ni generalización fuera de la distribución de entrenamiento.
- Riesgo de alucinación motora: al generar acciones directamente, una instrucción ambigua o fuera de distribución puede producir trayectorias incorrectas sin señal de error explícita.
- Sesgos de datos: el comportamiento depende de la mezcla de demostraciones reales, cuya composición no se detalla; pueden existir sesgos hacia objetos, entornos o morfologías concretas.
- Cobertura multilingüe basada en aumentación por traducción: la calidad en español, alemán, francés, japonés, coreano y chino puede ser inferior a la del inglés.
- Contexto: no se especifica una longitud máxima de instrucción; el tokenizador BPE de 8192 entradas limita el vocabulario efectivo.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantías ni asume responsabilidad por daños derivados del uso en robots reales.
- Sin soporte documentado de cuantización, tool calling ni despliegue en servidores de inferencia estándar, lo que complica la integración en producción.
- Normalización incrustada en la configuración: cambiar de robot o de distribución de estados requiere recalcular las estadísticas y reentrenar.

## Enlaces

- Hugging Face: https://huggingface.co/Muse-Ltd/Muse-Robotics-1.1
- Paper de referencia citado en los tags: https://arxiv.org/abs/2403.12945
- Paper de referencia citado en los tags: https://arxiv.org/abs/2410.24164

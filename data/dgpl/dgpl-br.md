# dgpl/dgpl-br

## Resumen

DGPL-BR es un modelo neuronal de decisión denominado por su autor "System-1", desarrollado por Durbhasi Gurukulam Private Limited (DGPL). Se presenta como un modelo no autorregresivo de 48,8 millones de parámetros diseñado para percepción robótica en tiempo real, selección de trayectorias en vehículos autónomos y planificación de acciones espaciales. Su salida consiste en un embedding latente continuo de 256 dimensiones junto con distribuciones de probabilidad softmax, generadas directamente por los pesos de la red en el orden de milisegundos de un solo dígito.

El modelo se distribuye en dos artefactos principales: un binario ONNX optimizado a nivel 3 de grafo (94,6 MB) pensado para dispositivos edge, C++, Python y WebAssembly en navegador, y un checkpoint completo de PyTorch (133 MB). No es un modelo de lenguaje generativo: no produce texto autoregresivamente, sino representaciones latentes de acción espacial y probabilidades de decisión.

Su relevancia radica en la latencia: el autor reporta 16,77 ms por inferencia en ONNX Runtime sobre CPU y 61,06 ms en PyTorch CPU con batch de 1, frente a los 2.915,73 ms que atribuye a una línea base de LLM de 0,8B/2B parámetros. La información pública disponible es escasa (11 descargas y 1 like en el momento de redactar esta ficha), por lo que debe tratarse como un modelo experimental de nicho.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal no autorregresiva de decisión (detalles de capas no disponibles) |
| Parametros totales | 48,8 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la entrada de ejemplo usa 128 tokens) |
| Tipos de cuantizacion | No disponible (se distribuye en ONNX y PyTorch sin indicar cuantizaciones) |
| Idiomas soportados | No disponible |
| Licencia | GPL-3.0 |
| Formato de pesos | ONNX (94,6 MB) y PyTorch .pt (133 MB) |

## Arquitectura y entrenamiento

La model card describe el modelo como no autorregresivo y de "System-1", en contraposición a los LLM autorregresivos de razonamiento secuencial. La entrada es una secuencia de tokens de hasta 128 posiciones (el ejemplo de código tokeniza una cadena descriptiva del estado, como "speed_50kmh_turn_left_dist_20m", mapeando cada carácter a un ID mediante `ord(ch) + 100`). La salida incluye un vector latente agrupado de 256 dimensiones y distribuciones softmax de probabilidad de decisión.

No se especifican en la información disponible el número de capas, la dimensión oculta, el mecanismo de atención ni la composición del dataset de entrenamiento. Tampoco se detalla si hubo aprendizaje por refuerzo, aunque las etiquetas incluyen `reinforcement-learning` y `multimodal`, lo que sugiere entrenamiento con señal de recompensa y entradas de más de una modalidad, sin que se aporten detalles verificables. La innovación declarada es la inferencia directa de la decisión a través de los pesos en una sola pasada, sin generación token a token.

## Capacidades

- Decisión en tiempo real: produce un embedding latente de acción espacial de 256 dimensiones por inferencia.
- Clasificación probabilística: emite distribuciones softmax sobre opciones de decisión.
- Percepción robótica y planificación de acciones espaciales según la descripción del autor.
- Selección de trayectorias para vehículos autónomos.
- Entrada multimodal declarada mediante etiqueta, sin documentación de las modalidades concretas.
- Inferencia en navegador vía WebAssembly con `onnxruntime-web`.
- Despliegue en dispositivos edge mediante ONNX Runtime con optimización de grafo completa.
- No soporta generación de texto, tool calling ni razonamiento multi-paso de forma documentada.

## Casos de uso

- Selección de trayectoria en vehículos autónomos: el modelo recibe una descripción codificada del estado (velocidad, giro, distancia) y devuelve un vector latente de acción y probabilidades, con latencia de 16,77 ms en CPU que encaja en bucles de control a decenas de hercios.
- Control de robots móviles en edge: al ejecutarse en ONNX Runtime sobre CPU o WebAssembly, puede desplegarse en hardware embebido sin GPU dedicada para decisiones de navegación de baja latencia.
- Simulación web interactiva: la variante WebAssembly permite ejecutar la política de decisión íntegramente en el navegador del cliente, útil para demos, teleoperación o formación sin backend.
- Filtrado previo de decisiones en pipelines híbridos: usar el modelo como capa rápida de decisión que descarte opciones antes de invocar un planner o LLM más costoso, reduciendo el coste computacional agregado.
- Prototipado de investigación en RL: su tamaño de 48,8 M y su checkpoint PyTorch facilitan experimentos de ajuste fino o destilación en entornos simulados de robótica.
- Evaluación de arquitecturas no autorregresivas: sirve como referencia para comparar latencias frente a enfoques generativos en tareas de decisión, dado que el autor publica cifras de speedup frente a LLM de 0,8B/2B.

## Benchmarks y rendimiento

Los únicos datos publicados son de latencia, no de calidad de decisión:

| Entorno | Batch | Latencia | Aceleracion vs LLM autorregresivo |
|---|---|---|---|
| ONNX Runtime (CPU / WebAssembly) | 1 | 16,77 ms | 173,8x |
| PyTorch CPU (`torch.no_grad`) | 1 | 61,06 ms | 47,7x |
| Linea base LLM 0,8B/2B | 1 | 2.915,73 ms | 1,0x |

No se han publicado resultados de benchmarks de calidad (precisión de decisión, éxito de trayectoria, MMLU, HumanEval, GSM8K ni equivalentes en robótica) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo es de 48,8 M de parámetros y los artefactos ocupan 94,6 MB (ONNX) y 133 MB (PyTorch), por lo que cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no se especifican; el autor enfatiza ejecución en CPU y WebAssembly, por lo que no requiere GPU.
- Cabe en GPU consumer: sí, con amplio margen (cualquier GPU con más de 1 GB de memoria libre).
- Opciones de despliegue: ONNX Runtime (CPU, con optimización de grafo nivel 3), `onnxruntime-web` (WebAssembly en navegador) y PyTorch con `torch.no_grad`.
- Latencia y throughput: 16,77 ms por inferencia en ONNX Runtime CPU y 61,06 ms en PyTorch CPU, con batch de 1 según el autor; el throughput agregado no se documenta.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de decisión no autorregresiva para robótica con especificaciones verificables. La única referencia comparativa es la línea base genérica de LLM de 0,8B/2B parámetros citada por el autor para medir latencia, que no es un competidor funcional directo.

## Limitaciones y advertencias

- Documentación muy escasa: no se detallan arquitectura interna, dataset, proceso de entrenamiento ni métricas de calidad, lo que impide validar su rendimiento real en tareas de decisión.
- Tokenización rudimentaria en el ejemplo: el mapeo carácter a ID (`ord(ch) + 100`) no es un tokenizador entrenado, lo que sugiere una integración frágil con entradas de texto libre.
- Riesgo de decisiones erróneas en entornos de seguridad crítica: sin benchmarks de éxito de trayectoria ni validación externa, no es apto para producción en conducción autónoma real sin evaluación propia.
- Idiomas y multimodalidad no documentados: las etiquetas indican multimodal, pero no se especifican las modalidades ni el tratamiento lingüístico.
- Licencia GPL-3.0: es copyleft fuerte; su integración en productos propietarios puede obligar a liberar el código derivado, lo que restringe el uso comercial cerrado.
- Adopción mínima: 11 descargas y 1 like en el momento de la consulta, sin evidencia de comunidad ni mantenimiento a largo plazo.
- Fechas de creación y actualización del repositorio (septiembre de 2026) posteriores a la fecha habitual de referencia; conviene verificar la vigencia del artefacto antes de integrarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dgpl/dgpl-br
- Sitio web de la organización: https://durbhasigurukulam.com

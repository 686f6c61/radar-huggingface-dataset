# Dongkkka/k1_sonic_wbwam_pairs_100K

## Resumen

WB-WAM K1 SONIC Pairs at 100,000 steps es un checkpoint de ajuste fino del modelo de política robótica WB-WAM (World-Body World Action Model), especializado en tareas de manipulación de cajas con el robot humanoide ROBOTIS K1 en el simulador MuJoCo. Lo desarrolla el usuario Dongkkka partiendo del checkpoint de mid-training WB-WAM-Pretrain-Midtrain de la organización WB-WAM, y se distribuye con licencia Apache 2.0.

El modelo resuelve el problema de generar acciones motrices de cuerpo completo para un robot bípedo a partir de observaciones visuales (cámara de cabeza en RGB) y propiocepción medida. La particularidad del checkpoint es que emite acciones en el espacio nativo de tokens SONIC: cada fila de acción de 128 dimensiones contiene dos tokens consecutivos de 64 dimensiones, que se aplican secuencialmente a 50 Hz sobre cada intervalo de observación de 25 Hz.

Es relevante para la comunidad de robótica aprendida porque publica un pipeline completo de post-entrenamiento sobre un modelo base abierto, con configuración resuelta, estadísticas de normalización y contexto de texto cacheado. El repositorio ocupa 12 GB y acumula 21 descargas, lo que refleja un uso incipiente. El propio autor advierte de que el éxito de tarea en bucle cerrado y la transferencia a hardware real no se han medido para este checkpoint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | WB-WAM (World-Body World Action Model), modelo de política visomotora sobre VAE Wan; detalles internos de capas no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (condicionado por contexto de texto cacheado en `prompt.pt`) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en `.pt`, sin versiones GGUF ni cuantizadas) |
| Idiomas soportados | no disponible (modelo de robótica, no de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`.pt`), con `config.yaml`, `dataset_stats.json`, `prompt.pt` y `SHA256SUMS` |

## Arquitectura y entrenamiento

El checkpoint adapta WB-WAM, un modelo de política que combina un codificador de propiocepción (`proprio_encoder`) con un módulo principal (`mot`) y que se apoya en el VAE Wan para el procesamiento visual. La entrada son imágenes RGB de la cámara de cabeza más la propiocepción medida del robot; la salida es una secuencia de tokens de acción en el espacio nativo SONIC. En esta representación se desactivó la pérdida de cinemática directa (forward-kinematics loss), lo que implica que el modelo no se supervisa contra posiciones articulares explícitas sino directamente contra tokens.

El post-entrenamiento partió del checkpoint de mid-training `midtrain/step_020560.pt` y completó 100.000 pasos de optimizador. Los datos provienen de una captura de simulación del K1 con 100 episodios, divididos en 90 de entrenamiento y 10 reservados para validación. No se especifican el número de tokens de entrenamiento ni la composición detallada del dataset más allá de la tarea de recoger, transportar y colocar cajas. Tampoco se documenta el uso de RLHF, DPO ni otras técnicas de alineación, algo esperable en un modelo de control motor.

## Capacidades

- Generación de acciones de cuerpo completo para el robot humanoide ROBOTIS K1 en tareas de manipulación de cajas (pickup, carry, placement).
- Condicionamiento multimodal: imagen RGB de cámara de cabeza y propiocepción medida.
- Emisión de acciones en el espacio nativo de tokens SONIC, con dos tokens de 64 dimensiones por fila de 128 dimensiones.
- Control a dos escalas temporales: observación a 25 Hz y aplicación de acciones a 50 Hz.
- Ejecución en simulación MuJoCo mediante el pipeline upstream de WB-WAM.
- No se documentan capacidades de tool calling, razonamiento multi-paso, generación de texto, visión general, audio ni multilingüismo.

## Casos de uso

- Investigación en manipulación bípeda simulada: usar el checkpoint como punto de partida para reproducir la tarea de recogida y colocación de cajas del K1 en MuJoCo, aprovechando la configuración resuelta y las estadísticas de normalización incluidas.
- Ajuste fino sobre nuevas tareas de cajas: el checkpoint sirve como inicialización para post-entrenar con capturas adicionales, ya que parte de un mid-training genérico y ya está adaptado al espacio de acciones SONIC.
- Evaluación de representaciones de acción: permite comparar el rendimiento de tokens SONIC nativos frente a otras representaciones (por ejemplo, posiciones articulares) al haberse desactivado la pérdida de cinemática directa.
- Generación de datos sintéticos de trayectorias: ejecutar rollouts en MuJoCo para producir pares observación-acción que alimenten otros modelos o políticas de imitación.
- Estudio de transferencia sim-to-real: aunque no medida, la política puede desplegarse en un K1 real con el decodificador latente SONIC compatible y el mapeo de propiocepción correspondiente, como base para experimentos de transferencia.
- Docencia y reproducibilidad: el paquete incluye sumas de verificación SHA256 y rutas portables, lo que facilita replicar el entrenamiento y auditar el pipeline en cursos o laboratorios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que el éxito de tarea en bucle cerrado y la transferencia a hardware real permanecen sin medir para este checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repositorio de 12 GB incluye pesos y artefactos, por lo que se requiere al menos una GPU con memoria suficiente para cargar el modelo y el VAE Wan upstream.
- GPU recomendadas: no disponibles de forma específica; por el tamaño del artefacto se recomienda una GPU de datacenter (A100, H100) o una consumer de gama alta (RTX 4090, 24 GB) para inferencia en FP16.
- Cabe en consumer GPU: probablemente en RTX 4090 y modelos con 24 GB o más, aunque no confirmado por el autor.
- Opciones de despliegue: fábrica de modelos upstream de WB-WAM (carga de `step_100000.pt` con `config.yaml`), VAE Wan upstream y decodificador latente SONIC compatible con el K1; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el bucle de control opera a 50 Hz para acciones y 25 Hz para observaciones, pero no se publican tiempos de inferencia medidos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WB-WAM K1 SONIC Pairs (este) | no disponible | no disponible | sin medir en bucle cerrado | Apache 2.0 | Hugging Face |
| WB-WAM-Pretrain-Midtrain (base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Otras políticas robóticas open source (p. ej. RT-2, OpenVLA) | no comparable directamente | no comparable | no comparable | varía | varía |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoría; la información proporcionada solo describe el modelo base y este checkpoint.

## Limitaciones y advertencias

- El éxito de tarea en bucle cerrado no se ha medido; no hay garantía de que la política complete las tareas de forma fiable.
- La transferencia a hardware real (sim-to-real) no está evaluada.
- El entrenamiento se basa en solo 100 episodios (90 de entrenamiento), lo que limita la diversidad y puede provocar sobreajuste a la captura concreta.
- La pérdida de cinemática directa está desactivada, por lo que no hay supervisión explícita de posiciones articulares; esto puede afectar a la interpretabilidad y a la generalización.
- Requiere el VAE Wan upstream y un decodificador latente SONIC compatible con el K1, además del mapeo de propiocepción correcto; sin ellos el checkpoint no es utilizable.
- No se documentan sesgos, pero al ser un modelo entrenado en simulación con un único robot y una única tarea, su comportamiento fuera de ese dominio es incierto.
- Riesgo de alucinación no aplica en el sentido de lenguaje, pero sí de acciones no válidas o inseguras en entornos no simulados.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y el VAE Wan upstream pueden tener condiciones adicionales que deben verificarse.
- El repositorio no incluye idiomas ni capacidades de texto; no debe emplearse como modelo de lenguaje.

## Enlaces

- Hugging Face: https://huggingface.co/Dongkkka/k1_sonic_wbwam_pairs_100K
- Pesos upstream PICO: https://huggingface.co/WB-WAM/WB-WAM-Pretrain-Midtrain/tree/01b66d7c83d9d14d9db09522f288305a89f12b15/midtrain
- Código fuente WB-WAM: https://github.com/WB-WaM/WB-WAM-Official/tree/6a9bf12d6c36d42ec66ee2aa7235ea2058175c40

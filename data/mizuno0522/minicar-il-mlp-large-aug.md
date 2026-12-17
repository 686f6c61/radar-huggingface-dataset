# mizuno0522/minicar-il-mlp-large-aug

## Resumen

minicar-il-mlp-large-aug es una política de conducción de tamaño reducido entrenada mediante imitation learning (behavior cloning) para un minicoche autónomo, desarrollada por el autor de Hugging Face mizuno0522 dentro del proyecto "Mini-car Imitation Lab" (AI Programming Lab 2026). Recibe siete observaciones tabulares derivadas de la pose y del mapa del circuito (error transversal, error de rumbo, velocidad y cuatro valores de curvatura a distintas distancias) y predice dos acciones: ángulo de dirección y velocidad objetivo. No emplea imágenes de cámara.

El modelo es un perceptrón multicapa (MLP) de tres capas ocultas de 256 unidades entrenado con scikit-learn sobre 827 filas registradas a 20 Hz (41,3 s, dos vueltas) de un conductor demostrador en el simulador jetracer_sim, con aumento de datos por desplazamiento lateral. Su relevancia es didáctica: sirve para estudiar covariate shift, comparar tamaños de modelo y entender por qué las métricas offline no bastan para elegir una política de conducción.

Se distribuye en formato skops (1.093 KB, 134.146 pesos) bajo licencia MIT, con etiquetas en inglés y japonés, y está pensado exclusivamente para simulación, no para conducir un vehículo real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Perceptrón multicapa (MLP) con capas ocultas 256-256-256, entrada estandarizada; implementado en scikit-learn |
| Parametros totales | 134.146 pesos |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo tabular sin ventana de contexto; entrada fija de 7 observaciones) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés y japonés (etiquetas de la model card; el modelo no procesa lenguaje) |
| Licencia | MIT |
| Formato de pesos | skops (model.skops, 1.093 KB) |

## Arquitectura y entrenamiento

El modelo es un MLP de regresión tabular con tres capas ocultas de 256 neuronas cada una, entrenado con scikit-learn y con las observaciones estandarizadas. La entrada son siete variables calculadas a partir de la pose y el mapa del circuito M-05: error transversal (m), error de rumbo (rad), velocidad (m/s) y curvatura a +0,3, +0,6, +1,0 y +1,5 m (1/m). La salida son dos valores: ángulo de dirección (rad, saturación cerca de ±27°) y velocidad objetivo 0,3 s por delante (m/s).

Los datos de entrenamiento provienen de una demostración del conductor "Good driver (sim)" grabada en el simulador jetracer_sim (modelo cinemático con retardo de dirección de primer orden y límite de aceleración lateral) sobre el circuito M-05: 827 filas a 20 Hz (41,3 s, dos vueltas), de las cuales 819 muestras en movimiento (> 0,3 m/s) se usaron para entrenar. La vuelta 3 se reservó para validación, resultando en 3.871 muestras de entrenamiento y 266 de validación. Se aplicó aumento de datos por desplazamiento lateral: las observaciones se desplazan ±6 y ±12 cm lateralmente y ±8° en rumbo, etiquetándose con un término correctivo de dirección. El entrenamiento tardó 33,89 s en CPU con semilla 0 (una sola ejecución) y con parada temprana.

## Capacidades

- Regresión tabular de dos salidas: ángulo de dirección y velocidad objetivo a partir de siete observaciones.
- Política de conducción por behavior cloning para el circuito M-05 del simulador jetracer_sim.
- Generalización limitada a estados cercanos a los visitados por el demostrador gracias al aumento por desplazamiento lateral.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües reales: las etiquetas en inglés y japonés son metadatos de la model card, no procesamiento de lenguaje.
- No dispone de modo de razonamiento (thinking), visión, audio ni otras modalidades.
- Inferencia muy rápida: 0,60 ms por decisión (una fila a acción) en CPU de la máquina de entrenamiento, equivalente a unos 17 Hz en bucle cerrado.

## Casos de uso

- Docencia en imitation learning: el modelo sirve como ejemplo mínimo y reproducible para explicar behavior cloning, con un pipeline completo de descarga, inspección de tipos skops y predicción en pocas líneas de código.
- Estudio de covariate shift: al comparar su comportamiento en bucle cerrado (8,3 cm de RMS transversal frente a 1,8 cm del demostrador) con las métricas offline (1,02° de MAE de dirección), permite ilustrar por qué el error offline no predice el rendimiento real.
- Comparación de tamaños de modelo: junto a sus hermanos (linear, MLP-tiny, MLP-small, MLP-base y gradient boosting), permite analizar el compromiso entre número de pesos, tamaño de fichero, latencia y rendimiento en circuito.
- Validación de pipelines de simulación: puede integrarse en el simulador jetracer_sim para probar cambios en el modelo cinemático, el retardo de dirección o el límite de aceleración lateral sin reentrenar.
- Prototipado de controladores ligeros: con 134.146 pesos y 0,60 ms de latencia, sirve como referencia para estimar requisitos de cómputo de políticas tabulares en un ordenador de a bordo.
- Generación de datos sintéticos de aumento: el esquema de desplazamiento lateral ±6/±12 cm y ±8° de rumbo puede reutilizarse como receta para aumentar otras demostraciones de conducción.
- Evaluación de robustez en bucle cerrado: sus 3 contactos con pared y 3 vueltas completadas en hasta 3 vueltas permiten definir criterios de aceptación para políticas candidatas en simulador.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados):

| Etapa | Metrica | Este modelo | Demostrador |
|---|---|---|---|
| Offline (vuelta reservada) | MAE de dirección | 1,02° | No disponible |
| Offline (vuelta reservada) | MAE de velocidad objetivo | 0,013 m/s | No disponible |
| Bucle cerrado (hasta 3 vueltas) | Mejor vuelta | 14,10 s | 13,60 s |
| Bucle cerrado | Vueltas completadas | 3 | 2 |
| Bucle cerrado | Contactos con pared | 3 | 0 |
| Bucle cerrado | RMS de error transversal | 8,3 cm | 1,8 cm |
| Velocidad | Latencia por decisión | 0,60 ms | No disponible |

Comparación con modelos hermanos entrenados sobre la misma demostración y partición:

| Modelo | Tamano | Fichero | Latencia | MAE direccion | Mejor vuelta | Contactos con pared |
|---|---|---|---|---|---|---|
| Linear + aug | 16 pesos | 19 KB | 0,65 ms | 3,00° | 15,45 s | 6 |
| MLP-tiny + aug | 82 pesos | 43 KB | 0,75 ms | 2,46° | 14,00 s | 6 |
| MLP-small + aug | 434 pesos | 47 KB | 0,52 ms | 1,64° | 13,90 s | 0 |
| MLP-base + aug | 4.802 pesos | 81 KB | 0,52 ms | 1,16° | 14,05 s | 2 |
| MLP-large + aug (este modelo) | 134.146 pesos | 1.093 KB | 0,60 ms | 1,02° | 14,10 s | 3 |
| Gradient boosting + aug | 24.400 nodos de árbol | 3.226 KB | 5,98 ms | 1,03° | 13,90 s | 0 |

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo es tabular y se ejecuta en CPU con scikit-learn (fichero de 1.093 KB).
- GPU recomendadas: no se requiere GPU; el autor midió la latencia en la CPU de la máquina de entrenamiento (por ejemplo, Colab).
- Cabe en cualquier ordenador convencional; un ordenador de a bordo más lento incrementará la latencia respecto a los 0,60 ms medidos.
- Opciones de despliegue: carga mediante huggingface_hub y skops.io (sio.load), inspeccionando previamente los tipos con sio.get_untrusted_types. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput: 0,60 ms por decisión (una fila a acción); el bucle cerrado del simulador ejecuta la política a unos 17 Hz.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MAE direccion | Mejor vuelta | Contactos | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| minicar-il-mlp-large-aug | 134.146 pesos | No aplica | 1,02° | 14,10 s | 3 | MIT | Hugging Face |
| minicar-il-mlp-small-aug | 434 pesos | No aplica | 1,64° | 13,90 s | 0 | MIT | Hugging Face |
| minicar-il-mlp-base-aug | 4.802 pesos | No aplica | 1,16° | 14,05 s | 2 | MIT | Hugging Face |
| minicar-il-gbm-aug | 24.400 nodos | No aplica | 1,03° | 13,90 s | 0 | MIT | Hugging Face |

El modelo más grande obtiene el menor error offline, pero en bucle cerrado no supera a MLP-small ni a gradient boosting, que logran vueltas más rápidas y cero contactos con pared con un tamaño mucho menor.

## Limitaciones y advertencias

- Covariate shift: si el coche deriva hacia estados que el demostrador nunca visitó, la política puede no saber recuperarse y el error crece; es más visible en MLP sin aumento de datos.
- Riesgo de alucinación no aplicable en el sentido habitual, pero sí de predicciones erróneas fuera de la distribución de entrenamiento.
- Evaluado únicamente en simulación; fuera de alcance conducir un coche real tal cual, otros circuitos o entornos con personas u obstáculos.
- Entrenado con una sola ejecución (semilla 0) y una demostración de 41,3 s; la variabilidad entre semillas no está caracterizada.
- El bag de la demostración no está publicado, lo que limita la reproducción exacta del entrenamiento.
- Dependencia de la versión de scikit-learn y de la inspección de tipos skops antes de cargar el fichero por motivos de seguridad.
- Licencia MIT: permite uso comercial, pero el modelo está diseñado como material didáctico y no como componente de producción.
- Las métricas del model-index están marcadas como no verificadas por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mizuno0522/minicar-il-mlp-large-aug
- Modelo hermano Linear + aug: https://huggingface.co/mizuno0522/minicar-il-linear-aug
- Modelo hermano MLP-tiny + aug: https://huggingface.co/mizuno0522/minicar-il-mlp-tiny-aug
- Modelo hermano MLP-small + aug: https://huggingface.co/mizuno0522/minicar-il-mlp-small-aug
- Modelo hermano MLP-base + aug: https://huggingface.co/mizuno0522/minicar-il-mlp-base-aug
- Modelo hermano Gradient boosting + aug: https://huggingface.co/mizuno0522/minicar-il-gbm-aug
- Referencia End-to-End Learning for Self-Driving Cars (arXiv:1604.07316): https://arxiv.org/abs/1604.07316
- Referencia sobre aprendizaje por imitación (arXiv:1011.0686): https://arxiv.org/abs/1011.0686
- Referencia sobre covariate shift (arXiv:1810.03993): https://arxiv.org/abs/1810.03993
- Referencia sobre documentación de datasets (arXiv:1803.09010): https://arxiv.org/abs/1803.09010

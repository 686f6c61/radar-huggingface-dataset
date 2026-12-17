# mizuno0522/minicar-il-mlp-tiny-aug

## Resumen

`minicar-il-mlp-tiny-aug` es una política de conducción compacta entrenada por imitación (behavior cloning) para un mini-coche autónomo en el simulador `jetracer_sim`. La desarrolla el autor `mizuno0522` como material didáctico del laboratorio "Mini-car Imitation Lab" (AI Programming Lab 2026) y su objetivo es mapear siete observaciones derivadas de la pose y el mapa del circuito (error transversal, error de rumbo, velocidad y cuatro curvaturas a distintas distancias) a dos acciones: ángulo de dirección y velocidad objetivo.

No es un modelo de lenguaje ni una red neuronal profunda: se trata de un perceptrón multicapa (MLP) de una sola capa oculta con 8 neuronas, implementado con scikit-learn y serializado en formato `skops`. Con apenas 82 pesos y un fichero de 43 KB, su interés no está en la capacidad bruta, sino en servir como caso de estudio reproducible sobre covariate shift, aumentación de datos laterales y comparación de tamaños de modelo en aprendizaje por imitación.

Su relevancia actual es metodológica: el autor publica una familia de modelos hermanos (desde una regresión lineal hasta un MLP de 134.146 pesos y un gradient boosting) entrenados con la misma demostración y el mismo split, lo que permite analizar la relación entre error offline, rendimiento en bucle cerrado, latencia y tamaño de fichero en robótica embebida.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MLP (perceptrón multicapa) con una capa oculta de 8 neuronas, implementado en scikit-learn |
| Parámetros totales | 82 pesos |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo tabular sin ventana de contexto; entrada fija de 7 observaciones) |
| Tipos de cuantización | No disponible (no se documentan esquemas de cuantización; el modelo se distribuye en formato `skops`) |
| Idiomas soportados | Inglés (en) y japonés (ja) en la documentación de la model card; el modelo en sí no procesa texto |
| Licencia | MIT |
| Formato de pesos | `skops` (`model.skops`, 43 KB) |
| Pipeline | `tabular-regression` |
| Entrada | 7 observaciones: error transversal (m), error de rumbo (rad), velocidad (m/s) y curvatura a +0,3 / +0,6 / +1,0 / +1,5 m (1/m) |
| Salida | 2 acciones: ángulo de dirección (rad, saturación ≈ ±27°) y velocidad objetivo 0,3 s hacia delante (m/s) |
| Preprocesado | Estandarización de observaciones |

## Arquitectura y entrenamiento

La arquitectura es un MLP mínimo de una capa oculta con 8 neuronas, entrenado con scikit-learn sobre observaciones estandarizadas. El modelo genera dos salidas continuas (dirección y velocidad objetivo) a partir de siete variables cinemáticas y geométricas calculadas a partir de la pose y el mapa del circuito M-05, sin usar imágenes de cámara. El entrenamiento se realizó en CPU en 3,69 s con semilla 0 (una única ejecución) y con parada temprana.

Los datos provienen de una demostración del conductor "Good driver (sim)" grabada en `sim_good.zip` desde el simulador `jetracer_sim` (modelo cinemático con retardo de dirección de primer orden y límite de aceleración lateral). El conjunto original tiene 827 filas a 20 Hz (41,3 s, 2 vueltas), de las que se usaron 819 muestras en movimiento (velocidad > 0,3 m/s). El split reserva la vuelta 3 para validación, con 3.871 muestras de entrenamiento y 266 de validación. El demostrador logró una mejor vuelta de 13,60 s, 0 contactos con el muro y un RMS de error transversal de 1,8 cm.

La innovación técnica destacable es la aumentación por desplazamiento lateral: las observaciones se desplazan ±6 y ±12 cm en sentido lateral y ±8° en rumbo, etiquetándose con un término correctivo de dirección. Esta técnica busca mitigar el covariate shift propio del behavior cloning, en el que la política acumula errores al entrar en estados no visitados por el demostrador.

## Capacidades

- Generación de acciones de conducción: dirección (rad) y velocidad objetivo (m/s) a partir de 7 observaciones tabulares.
- Regresión tabular de dos salidas continuas con estandarización interna de entradas.
- Control en bucle cerrado dentro del simulador `jetracer_sim`, a unos 17 Hz de frecuencia de decisión.
- Recuperación parcial frente a desviaciones laterales gracias a la aumentación de datos con término correctivo de dirección.
- Inferencia en CPU con latencia de 0,75 ms por decisión (1 fila → acción) medida en la máquina de entrenamiento.
- No dispone de soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni capacidades multilingües de texto: es un regresor tabular, no un modelo generativo.
- No emplea etiquetas think ni modos de razonamiento explícito.

## Casos de uso

- Material didáctico de aprendizaje por imitación: sirve para ilustrar behavior cloning, covariate shift y el efecto de la aumentación lateral en un curso de robótica, ya que el modelo entero cabe en 82 pesos y se entrena en menos de 4 s en CPU.
- Comparación de tamaños de modelo en robótica embebida: al existir modelos hermanos con 16, 82, 434, 4.802 y 134.146 pesos entrenados con el mismo split, permite analizar el compromiso entre error offline (MAE de dirección de 3,00° a 1,02°), rendimiento en bucle cerrado (mejor vuelta entre 13,90 s y 15,45 s), contactos con el muro (0 a 6) y tamaño de fichero (19 KB a 1.093 KB).
- Despliegue en ordenadores de a bordo con recursos muy limitados: con 43 KB y 0,75 ms por decisión, el modelo puede ejecutarse en microcontroladores o SBC de gama baja donde un MLP grande o un gradient boosting (3.226 KB y 5,98 ms por decisión) resultaría excesivo.
- Prototipado rápido de políticas de conducción en simulación: permite iterar sobre el pipeline de observaciones (errores de pose y curvaturas) antes de invertir en redes más grandes o en percepción por cámara.
- Estudio de la brecha entre métricas offline y rendimiento en bucle cerrado: el modelo tiene un MAE de dirección de 2,46° offline pero 6 contactos con el muro en bucle cerrado, lo que lo convierte en un ejemplo claro de por qué las métricas offline no bastan para seleccionar una política.
- Referencia base para experimentos de aumentación de datos: al estar documentada la aumentación (±6/±12 cm lateral, ±8° de rumbo) y existir versiones sin aumentación en la familia, se puede medir su impacto real en recuperación tras desviaciones.
- Integración en pipelines de evaluación automatizada: el formato `skops` permite cargarlo con `skops.io` y ejecutar barridos de evaluación en bucle cerrado sobre el simulador sin dependencias de GPU.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados):

| Etapa | Métrica | Este modelo | Demostrador |
|---|---|---|---|
| Offline (vuelta reservada) | MAE de dirección | 2,458° | — |
| Offline (vuelta reservada) | MAE de velocidad objetivo | 0,026 m/s | — |
| Bucle cerrado (hasta 3 vueltas) | Mejor vuelta | 14,00 s | 13,60 s |
| Bucle cerrado | Vueltas completadas | 3 | 2 |
| Bucle cerrado | Contactos con el muro | 6 | 0 |
| Bucle cerrado | RMS de error transversal | 6,6 cm | 1,8 cm |
| Velocidad | Latencia por decisión (1 fila → acción) | 0,75 ms | — |

Comparación con modelos hermanos entrenados con la misma demostración y el mismo split:

| Modelo | Tamaño | Fichero | Latencia | MAE de dirección | Mejor vuelta | Contactos con el muro |
|---|---|---|---|---|---|---|
| Linear + aug | 16 pesos | 19 KB | 0,65 ms | 3,00° | 15,45 s | 6 |
| MLP-tiny + aug (este modelo) | 82 pesos | 43 KB | 0,75 ms | 2,46° | 14,00 s | 6 |
| MLP-small + aug | 434 pesos | 47 KB | 0,52 ms | 1,64° | 13,90 s | 0 |
| MLP-base + aug | 4.802 pesos | 81 KB | 0,52 ms | 1,16° | 14,05 s | 2 |
| MLP-large + aug | 134.146 pesos | 1.093 KB | 0,60 ms | 1,02° | 14,10 s | 3 |
| Gradient boosting + aug | 24.400 nodos de árbol | 3.226 KB | 5,98 ms | 1,03° | 13,90 s | 0 |

El simulador en bucle cerrado emplea un modelo cinemático con 80 ms de retardo de dirección y un límite de aceleración lateral de 4,41 m/s². La latencia se midió en la CPU de la máquina de entrenamiento (por ejemplo, Colab); un ordenador de a bordo pequeño será más lento.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo es un regresor de scikit-learn de 82 pesos y 43 KB que se ejecuta en CPU.
- GPU recomendadas: no requiere GPU; cualquier CPU sirve.
- Cabe en cualquier GPU de consumo y en microcontroladores o SBC de gama baja, dado su tamaño de fichero (43 KB) y su latencia de 0,75 ms por decisión.
- Opciones de despliegue: carga directa con `skops.io` (`skops.io.load`) tras descargar `model.skops` mediante `huggingface_hub`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo tabular de este tipo.
- Latencia y throughput estimados: 0,75 ms por decisión en la CPU de entrenamiento, lo que permite ejecutar la política a unos 17 Hz en el simulador; el autor advierte de que un ordenador de a bordo pequeño será más lento.
- Nota de seguridad: la model card recomienda inspeccionar los tipos no confiables con `skops.io.get_untrusted_types` antes de cargar el fichero, y pasar esa lista como `trusted` al cargar.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MAE de dirección (offline) | Mejor vuelta (bucle cerrado) | Contactos con el muro | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| minicar-il-linear-aug | 16 pesos | No aplica | 3,00° | 15,45 s | 6 | MIT | Hugging Face |
| minicar-il-mlp-tiny-aug (este modelo) | 82 pesos | No aplica | 2,46° | 14,00 s | 6 | MIT | Hugging Face |
| minicar-il-mlp-small-aug | 434 pesos | No aplica | 1,64° | 13,90 s | 0 | MIT | Hugging Face |
| minicar-il-mlp-base-aug | 4.802 pesos | No aplica | 1,16° | 14,05 s | 2 | MIT | Hugging Face |
| minicar-il-mlp-large-aug | 134.146 pesos | No aplica | 1,02° | 14,10 s | 3 | MIT | Hugging Face |
| minicar-il-gbm-aug | 24.400 nodos de árbol | No aplica | 1,03° | 13,90 s | 0 | MIT | Hugging Face |

La comparativa muestra que reducir el error offline no garantiza mejor rendimiento en bucle cerrado: `mlp-small` y `gbm` logran 0 contactos con el muro con 434 pesos y 24.400 nodos respectivamente, mientras que `mlp-large` (134.146 pesos) obtiene 3 contactos y una vuelta de 14,10 s. `mlp-tiny` queda en un punto intermedio razonable en tamaño (43 KB) pero con 6 contactos con el muro.

## Limitaciones y advertencias

- Covariate shift: cuando el coche se desvía hacia estados que el demostrador nunca visitó, la política puede no saber recuperarse y el error crece; el efecto es más visible en los MLP sin aumentación.
- Sesgo hacia el circuito y el demostrador: el modelo está entrenado exclusivamente en el circuito M-05 de `jetracer_sim` con el conductor "Good driver (sim)" y los parámetros por defecto del simulador; no se ha validado en otros circuitos.
- Evaluación solo en simulación: el autor excluye explícitamente el uso para conducir un coche real tal cual, así como cualquier entorno con personas u obstáculos.
- Métricas offline insuficientes: el MAE de dirección de 2,46° offline convive con 6 contactos con el muro en bucle cerrado; no deben usarse métricas offline aisladas para seleccionar el modelo.
- Dependencia de la pose y del mapa: las 7 observaciones se calculan a partir de la pose y el mapa del circuito, sin percepción por cámara; el modelo no es aplicable en entornos sin localización precisa.
- Datos no publicados: el rosbag de la demostración no se publica, lo que limita la reproducibilidad exacta del entrenamiento.
- Entrenamiento de una sola ejecución con semilla 0: no se reporta variabilidad entre semillas ni intervalos de confianza.
- Licencia MIT: permite uso comercial y modificación, pero no incluye garantías; el uso previsto es material didáctico en simulación.
- Riesgo de alucinación: no aplica en el sentido de modelos generativos, pero sí existe riesgo de acciones incorrectas fuera de la distribución de entrenamiento.
- Seguridad de carga: el formato `skops` puede contener tipos no confiables; la model card recomienda inspeccionarlos antes de cargar el fichero.
- Latencia dependiente del hardware: los 0,75 ms por decisión se midieron en la CPU de entrenamiento; en un ordenador de a bordo pequeño la latencia será mayor y podría afectar al control a 17 Hz.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mizuno0522/minicar-il-mlp-tiny-aug
- Modelo hermano Linear + aug: https://huggingface.co/mizuno0522/minicar-il-linear-aug
- Modelo hermano MLP-small + aug: https://huggingface.co/mizuno0522/minicar-il-mlp-small-aug
- Modelo hermano MLP-base + aug: https://huggingface.co/mizuno0522/minicar-il-mlp-base-aug
- Modelo hermano MLP-large + aug: https://huggingface.co/mizuno0522/minicar-il-mlp-large-aug
- Modelo hermano Gradient boosting + aug: https://huggingface.co/mizuno0522/minicar-il-gbm-aug
- Ficha de datos del modelo: DATASHEET.md (referenciado en la model card, sin URL directa disponible)
- Papers citados en los tags: arXiv:1604.07316, arXiv:1011.0686, arXiv:1810.03993, arXiv:1803.09010
- Repositorio del simulador `jetracer_sim`: no disponible
- Demo: no disponible

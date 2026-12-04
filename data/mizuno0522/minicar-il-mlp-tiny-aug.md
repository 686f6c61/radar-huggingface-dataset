# mizuno0522/minicar-il-mlp-tiny-aug

## Resumen

minicar-il-mlp-tiny-aug es una política de conducción autónoma de tamaño muy reducido entrenada mediante imitación (behavior cloning) para un minicoche en el simulador jetracer_sim. Lo desarrolla el usuario mizuno0522 en el contexto del laboratorio docente "Mini-car Imitation Lab" (AI Programming Lab 2026) y se publica como material didáctico para estudiar imitación, cambio de distribución (covariate shift) y comparación de tamaños de modelo en simulación.

El modelo no es un transformer ni un modelo de lenguaje: es un perceptrón multicapa (MLP) de una sola capa oculta con 8 neuronas, implementado con scikit-learn y serializado en formato skops. Recibe 7 observaciones tabulares derivadas de la pose y del mapa del circuito (error transversal, error de rumbo, velocidad y cuatro curvaturas a distintas distancias) y devuelve dos acciones: ángulo de dirección en radianes y velocidad objetivo 0,3 s por delante. No procesa imágenes de cámara.

Su relevancia es metodológica más que de rendimiento: con solo 82 pesos y 43 KB de fichero, sirve como referencia mínima en una familia de modelos hermanos (lineal, MLP de varios tamaños y gradient boosting) entrenados sobre la misma demostración y la misma partición, lo que permite analizar cómo escala el error offline frente al comportamiento en bucle cerrado. La evaluación en simulación en bucle cerrado es la clave: un error offline bajo no garantiza una conducción estable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Perceptrón multicapa (MLP) con una capa oculta de 8 neuronas, implementado en scikit-learn; estandarización de observaciones |
| Parametros totales | 82 pesos |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada tabular fija de 7 observaciones; no hay ventana de contexto) |
| Tipos de cuantizacion | no aplica (pesos en coma flotante dentro de un objeto skops; no se documentan cuantizaciones) |
| Idiomas soportados | en, ja (solo a efectos de documentación; el modelo no procesa texto) |
| Licencia | MIT |
| Formato de pesos | skops (.skops, 43 KB) |

## Arquitectura y entrenamiento

La arquitectura es un MLP de una única capa oculta con 8 neuronas sobre 7 entradas estandarizadas y 2 salidas (dirección y velocidad objetivo), lo que suma 82 pesos. El entrenamiento se realizó con scikit-learn sobre 819 muestras en movimiento extraídas de una bolsa de conducción (rosbag) del demostrador "Good driver (sim)" en el circuito M-05 de jetracer_sim, a 20 Hz durante 41,3 s y 2 vueltas. La partición usa la vuelta 3 como validación, con 3871 muestras de entrenamiento y 266 de validación (el conjunto crece por la aumentación). El entrenamiento completo tardó 3,69 s en CPU con semilla 0 y una sola ejecución, con parada temprana.

La innovación técnica principal es la aumentación por desplazamiento lateral: las observaciones se desplazan ±6 y ±12 cm en sentido transversal y ±8° en rumbo, y se etiquetan con un término correctivo de dirección. Esto mitiga parcialmente el covariate shift, el problema central del behavior cloning: cuando el coche entra en estados que el demostrador nunca visitó, la política puede no saber recuperarse. El simulador de bucle cerrado emplea un modelo cinemático con 80 ms de retardo de dirección y un límite de aceleración lateral de 4,41 m/s², y la política se ejecuta a unos 17 Hz.

## Capacidades

- Regresión tabular de 7 observaciones a 2 acciones continuas: ángulo de dirección (rad, izquierda positivo, satura cerca de ±27°) y velocidad objetivo 0,3 s por delante (m/s).
- Conducción autónoma en bucle cerrado dentro del simulador jetracer_sim, circuito M-05, a partir de pose y mapa (sin cámara).
- Recuperación parcial frente a desviaciones laterales y de rumbo gracias a la aumentación con término correctivo.
- Inferencia muy ligera: 0,75 ms por decisión en CPU de máquina de entrenamiento (por ejemplo, Colab).
- Capacidades multilingües: no aplica; el modelo no procesa lenguaje. Los idiomas declarados (en, ja) corresponden solo a la documentación.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.

## Casos de uso

- Docencia de imitation learning: usar el modelo como ejemplo mínimo de behavior cloning en un curso, comparando su comportamiento con el demostrador y con los modelos hermanos de mayor tamaño para ilustrar el efecto del covariate shift.
- Análisis de escalado de modelos: emplearlo como extremo inferior de la familia (lineal, MLP-tiny, MLP-small, MLP-base, MLP-large, gradient boosting) para estudiar la relación entre número de pesos, error offline y éxito en bucle cerrado.
- Validación de pipelines de simulación: integrarlo como política de referencia en jetracer_sim para comprobar que el bucle de control, el retardo de dirección y el límite de aceleración lateral funcionan correctamente antes de probar políticas más complejas.
- Pruebas de despliegue en hardware embebido: con 43 KB y 0,75 ms de latencia en CPU, sirve para verificar la cadena de carga con skops y la integración en un ordenador de a bordo pequeño antes de sustituirlo por un modelo mayor.
- Estudio de aumentación de datos: comparar esta variante aumentada con la versión sin aumentación de la misma familia para medir el impacto del desplazamiento lateral y de rumbo en la estabilidad en bucle cerrado.
- Reproducción de experimentos: dado que la bolsa original no se publica, el modelo permite reproducir la evaluación offline y en bucle cerrado sobre la vuelta de validación descrita en la model card, siempre que se disponga de un simulador equivalente.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados por un tercero):

| Etapa | Métrica | Este modelo | Demostrador |
|---|---|---|---|
| Offline (vuelta de validación) | MAE de dirección | 2,46° | — |
| Offline (vuelta de validación) | MAE de velocidad objetivo | 0,026 m/s | — |
| Bucle cerrado (hasta 3 vueltas) | Mejor vuelta | 14,00 s | 13,60 s |
| Bucle cerrado | Vueltas completadas | 3 | 2 |
| Bucle cerrado | Contactos con el muro | 6 | 0 |
| Bucle cerrado | RMS de error transversal | 6,6 cm | 1,8 cm |
| Velocidad | Latencia por decisión | 0,75 ms | — |

Comparación con modelos hermanos entrenados sobre la misma demostración y partición:

| Modelo | Tamaño | Fichero | Latencia | MAE dirección | Mejor vuelta | Contactos con muro |
|---|---|---|---|---|---|---|
| Linear + aug | 16 pesos | 19 KB | 0,65 ms | 3,00° | 15,45 s | 6 |
| MLP-tiny + aug (este) | 82 pesos | 43 KB | 0,75 ms | 2,46° | 14,00 s | 6 |
| MLP-small + aug | 434 pesos | 47 KB | 0,52 ms | 1,64° | 13,90 s | 0 |
| MLP-base + aug | 4.802 pesos | 81 KB | 0,52 ms | 1,16° | 14,05 s | 2 |
| MLP-large + aug | 134.146 pesos | 1093 KB | 0,60 ms | 1,02° | 14,10 s | 3 |
| Gradient boosting + aug | 24.400 nodos de árbol | 3226 KB | 5,98 ms | 1,03° | 13,90 s | 0 |

## Requisitos de hardware

- VRAM: no aplica; el modelo corre en CPU y ocupa 43 KB en disco, por lo que cabe en cualquier dispositivo con memoria para el intérprete de Python y scikit-learn.
- GPU: no necesaria ni soportada de forma nativa; no hay backend de GPU documentado para este modelo.
- GPU de consumo: irrelevante; el cuello de botella es el intérprete, no el cómputo.
- Despliegue: carga mediante huggingface_hub y skops (sio.load con tipos de confianza inspeccionados previamente); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 0,75 ms por decisión en la CPU de la máquina de entrenamiento; la política se ejecuta a unos 17 Hz en el simulador. En un ordenador de a bordo pequeño la latencia será mayor, según advierte el autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MAE dirección | Mejor vuelta | Contactos con muro | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| minicar-il-mlp-tiny-aug | 82 pesos | no aplica | 2,46° | 14,00 s | 6 | MIT | Hugging Face |
| minicar-il-mlp-small-aug | 434 pesos | no aplica | 1,64° | 13,90 s | 0 | MIT | Hugging Face |
| minicar-il-mlp-base-aug | 4.802 pesos | no aplica | 1,16° | 14,05 s | 2 | MIT | Hugging Face |
| minicar-il-gbm-aug | 24.400 nodos de árbol | no aplica | 1,03° | 13,90 s | 0 | MIT | Hugging Face |

La comparación con modelos de lenguaje de gran escala no procede: se trata de un regresor tabular específico de una tarea y un simulador concretos.

## Limitaciones y advertencias

- Covariate shift: si el coche deriva hacia estados que el demostrador nunca visitó, la política puede no saber recuperarse y el error crece; es el problema central del behavior cloning y el más visible en MLP sin aumentación.
- Evaluación solo en simulación: el autor excluye explícitamente el uso en un coche real tal cual, en otros circuitos o en entornos con personas u obstáculos.
- Contactos con el muro: 6 contactos frente a 0 del demostrador, con un RMS de error transversal de 6,6 cm frente a 1,8 cm; el comportamiento en bucle cerrado es claramente peor que el del demostrador pese a completar 3 vueltas.
- Error offline no concluyente: un MAE bajo no garantiza estabilidad en bucle cerrado; el propio autor insiste en que las cifras offline por sí solas no bastan para elegir modelo.
- Datos no publicados: la bolsa de demostración no se distribuye, lo que dificulta la reproducción exacta del entrenamiento.
- Entrenamiento limitado: una sola ejecución con semilla 0, sin estudio de varianza entre semillas.
- Sesgos: no se documentan sesgos sociales; el sesgo relevante es el del demostrador (estilo de conducción, circuito y parámetros del simulador), que la política reproduce.
- Licencia MIT: permite uso comercial, pero el modelo está pensado como material didáctico y no como componente de producción para conducción real.
- Idiomas: los campos en y ja solo afectan a la documentación; el modelo no procesa texto y no tiene capacidades lingüísticas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mizuno0522/minicar-il-mlp-tiny-aug
- Modelo hermano lineal: https://huggingface.co/mizuno0522/minicar-il-linear-aug
- Modelo hermano MLP-small: https://huggingface.co/mizuno0522/minicar-il-mlp-small-aug
- Modelo hermano MLP-base: https://huggingface.co/mizuno0522/minicar-il-mlp-base-aug
- Modelo hermano MLP-large: https://huggingface.co/mizuno0522/minicar-il-mlp-large-aug
- Modelo hermano gradient boosting: https://huggingface.co/mizuno0522/minicar-il-gbm-aug
- Ficha de datos del entrenamiento (referenciada en la model card): DATASHEET.md en el repositorio del modelo
- Paper de referencia sobre conducción con redes (arXiv:1604.07316): https://arxiv.org/abs/1604.07316
- Paper de referencia sobre covariate shift (arXiv:1011.0686): https://arxiv.org/abs/1011.0686
- Paper de referencia sobre modelos tabulares (arXiv:1810.03993): https://arxiv.org/abs/1810.03993
- Paper de referencia sobre datasheets (arXiv:1803.09010): https://arxiv.org/abs/1803.09010

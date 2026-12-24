# FurkanNar/talos-sindy

## Resumen

Talos-SINDy es un modelo de identificacion de sistemas que captura las ecuaciones de movimiento de un robot humanoide volador de 6 grados de libertad simulado, equipado con cuatro propulsores en extremidades (palmas y botas). Lo publica FurkanNar en Hugging Face bajo libreria `sklearn`, con licencia MIT y un unico tensor de coeficientes en `model.safetensors`. No es un modelo de lenguaje: es un conjunto de 14 ecuaciones diferenciales dispersas que aproximan la dinamica del robot a partir de datos de vuelo simulado.

El modelo se obtiene con SINDy con control: una regresion Lasso (MSE + L1, `alpha = 1e-08`) por cada ecuacion de estado sobre una biblioteca de 101 terminos candidatos informada por fisica, seguida de un reajuste por minimos cuadrados y poda. El resultado final retiene 88 coeficientes no nulos de 1414 valores posibles (14 x 101), con un estado de 14 dimensiones (posicion, velocidad, cuaternion, velocidad angular y masa) y 10 entradas (cuatro empujes, tres fuerzas externas y tres momentos externos).

Su relevancia reside en la precision: al provenir los datos de un simulador con fisica conocida, los coeficientes aprendidos se pueden comparar con los valores verdaderos, y el error relativo se situa entre 1e-16 y 4e-13 en todas las magnitudes comprobadas (gravedad, inercias, brazos de palanca, consumo de propelente y cinematica de cuaterniones). El error relativo RMS de un paso sobre vuelos reservados es de 4.4e-12 y el error de posicion tras 10 s de integracion es de 2.9e-10 m en mediana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Identificacion de sistemas mediante regresion dispersa (SINDy con control: Lasso por ecuacion + refit por minimos cuadrados y poda); no es una red neuronal |
| Parametros totales | 1414 valores en la matriz de coeficientes (14 x 101), de los cuales 88 son no nulos |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | No disponible; los coeficientes se almacenan en float64 |
| Idiomas soportados | Ingles en la documentacion; el modelo no procesa lenguaje natural |
| Licencia | MIT |
| Formato de pesos | `safetensors` (tensor `coefficients`, float64, forma 14 x 101) acompanado de `config.json` |
| Dimension del estado | 14: x, y, z, vx, vy, vz, qw, qx, qy, qz, wx, wy, wz, m |
| Dimension de la entrada | 10: T_lh, T_rh, T_lf, T_rf (N), Fd_x, Fd_y, Fd_z (N, marco mundial), Md_x, Md_y, Md_z (N m, marco del cuerpo) |
| Biblioteca de candidatos | 101 terminos |
| Libreria | scikit-learn (`sklearn`) |
| Tamano del repositorio | 0.0 GB |
| Pipeline declarado en el Hub | robotics |
| Descargas / likes | 0 descargas, 1 like |

## Arquitectura y entrenamiento

El modelo no emplea una red neuronal sino un esquema de regresion simbolica dispersa. Para cada una de las 14 ecuaciones de estado se construye una biblioteca de 101 terminos candidatos que combina variables de estado y entradas con productos, potencias y productos cruzados de los componentes del cuaternion y de los empujes, incluyendo factores `1/m`. Sobre esa biblioteca se ajusta un Lasso con funcion objetivo MSE + L1 y `alpha = 1e-08`, y despues se aplica un refit por minimos cuadrados sobre los terminos supervivientes, seguido de poda. El modelo se evalua como `x_dot = coefficients @ Theta([x, u])`.

Las ecuaciones recuperadas tienen una forma fisicamente coherente: las derivadas de posicion son identidades (`dx/dt = vx`, etc.), la cinematica de cuaterniones reproduce exactamente el factor 1/2 y la gravedad aparece como termino constante `-9.8066` en `dvz/dt`. En las ecuaciones de velocidad lineal aparecen productos del cuaternion con los empujes escalados por `1/m`, la fuerza externa entra con coeficiente unidad sobre la masa y las ecuaciones angulares contienen los terminos de Euler (`wy wz`, `wx wz`, `wx wy`), los brazos de palanca de cada propulsor y los momentos externos con los inversos de las inercias (`1/Ixx = 0.0769231`, `1/Iyy = 0.0666667`, `1/Izz = 0.4`). La ecuacion de masa modela el consumo de propelente con un termino constante de `-0.12352` kg/s y `-0.000378932` kg/s por newton de empuje en cada uno de los cuatro propulsores.

Los datos de entrenamiento proceden de vuelos simulados de un robot humanoide de 6 grados de libertad con cuatro propulsores. Los conjuntos de evaluacion se dividen en validacion (45 vuelos), test (45 vuelos) y extrapolacion (30 vuelos con alcances de 45 a 80 m, mas largos que cualquiera de los de entrenamiento). No se indica el numero total de muestras de entrenamiento.

## Capacidades

- Prediccion de la derivada del estado de un robot humanoide volador: posicion, orientacion en cuaternion, velocidad lineal, velocidad angular y masa.
- Integracion numerica del modelo para simular trayectorias completas a partir de las entradas de empuje y perturbaciones externas.
- Modelado explicito de fuerzas y momentos externos (rachas de viento o perturbaciones) en marco mundial para fuerzas y marco del cuerpo para momentos.
- Modelado del consumo de propelente en funcion del empuje de cada uno de los cuatro propulsores.
- Representacion interpretable: cada coeficiente corresponde a un termino fisico nombrado, con unidades declaradas en `config.json`.
- Uso como planta dinamica o modelo de referencia en lazos de control, observadores y estimadores de estado.
- Capacidades de tool calling, agentes, razonamiento multi-paso y procesamiento de lenguaje natural: no disponibles, al no ser un modelo de lenguaje.
- Capacidades multimodales (vision, audio): no disponibles.
- Idiomas: la documentacion esta en ingles; el modelo en si no consume ni genera texto.

## Casos de uso

- Diseno de controladores: el modelo proporciona una dinamica diferencialmente explicita y de coste de evaluacion muy bajo, adecuada para sintetizar controladores LQR, MPC o de estructura variable sobre el robot sin necesidad de un simulador fisico completo.
- Integracion en simulacion rapida: la evaluacion `coefficients @ Theta([x, u])` permite integrar trayectorias en segundos para barridos de parametros de control, consumo de propelente o condiciones de viento.
- Validacion de simuladores: los coeficientes recuperados coinciden con los verdaderos con errores relativos del orden de 1e-13, por lo que sirven como comprobacion de que la dinamica del simulador es consistente con las ecuaciones esperadas.
- Estimacion y observacion de estado: un filtro de Kalman extendido o un observador no lineal necesita un modelo de transicion; estas 14 ecuaciones sirven directamente como modelo de prediccion con entradas de empuje conocidas.
- Analisis de consumo de combustible: la ecuacion `dm/dt` descompone el gasto en un termino constante por propulsor y un termino proporcional al empuje, util para planificacion de misiones y estimacion de autonomia.
- Identificacion de parametros fisicos: a partir de los coeficientes se leen directamente inversas de inercias, brazos de palanca de cada propulsor y fracciones de empuje vertical, lo que permite inferir propiedades del robot sin medirlas de forma directa.
- Control robusto frente a perturbaciones: los terminos de fuerza externa entran con coeficiente `1/m` sobre la masa, lo que ayuda a caracterizar la sensibilidad del robot a rachas de viento.

## Benchmarks y rendimiento

El autor publica una comprobacion de fisica frente a los valores verdaderos del simulador (extracto de los terminos mas representativos):

| Magnitud | Termino | Aprendido | Verdadero | Error relativo |
|---|---|---|---|---|
| Gravedad | `1` en dvz/dt | -9.80665 | -9.80665 | 2.1e-13 |
| 1/Ixx | `Md_x` en dwx/dt | 0.0769231 | 0.0769231 | 1.3e-14 |
| 1/Iyy | `Md_y` en dwy/dt | 0.0666667 | 0.0666667 | 1.0e-14 |
| 1/Izz | `Md_z` en dwz/dt | 0.4 | 0.4 | 2.9e-15 |
| (Iyy-Izz)/Ixx | `wy wz` en dwx/dt | 0.961538 | 0.961538 | 1.2e-14 |
| (Izz-Ixx)/Iyy | `wx wz` en dwy/dt | -0.7 | -0.7 | 1.1e-14 |
| (Ixx-Iyy)/Izz | `wx wy` en dwz/dt | -0.8 | -0.8 | 9.7e-16 |
| Fuerza externa / masa | `Fd_x 1/m` en dvx/dt | 1 | 1 | 2.2e-16 |
| Flujo en vacio (x4) | `1` en dm/dt | -0.123517 | -0.123517 | 2.6e-13 |
| Cinematica de cuaternion | `qx wx` en dqw/dt | -0.5 | -0.5 | 3.6e-15 |
| Propelegente por newton, T_lh | `T_lh` en dm/dt | -0.000378932 | -0.000378932 | 1.6e-13 |
| Fraccion vertical, T_lh | `qw^2 T_lh 1/m` en dvz/dt | 0.965926 | 0.965926 | 4.3e-13 |
| Empuje en x, T_lh | `qw qy T_lh 1/m` en dvx/dt | 1.93185 | 1.93185 | 1.1e-14 |
| Brazo de palanca wx, T_lh | `T_lh` en dwx/dt | 0.0354268 | 0.0354268 | 3.3e-15 |
| Brazo de palanca wy, T_lh | `T_lh` en dwy/dt | -0.00965926 | -0.00965926 | 2.7e-15 |
| Brazo de palanca wz, T_lh | `T_lh` en dwz/dt | 0.0155291 | 0.0155291 | 1.3e-15 |
| Fraccion vertical, T_rf | `qw^2 T_rf 1/m` en dvz/dt | 1 | 1 | 1.1e-14 |
| Brazo de palanca wx, T_rf | `T_rf` en dwx/dt | -0.00923077 | -0.00923077 | 2.6e-15 |

Evaluacion sobre vuelos completos retenidos (error relativo RMS de `x_dot` en un paso, peor ecuacion; integracion de 10 s desde el inicio de cada vuelo con los empujes y rachas registrados):

| Conjunto | Vuelos | Error a un paso | Error de posicion a 10 s (mediana / maximo, m) |
|---|---|---|---|
| Validacion | 45 | 4.0e-12 | No disponible |
| Test | 45 | 4.4e-12 | 2.9e-10 / 5.7e-10 |
| Extrapolacion (45-80 m) | 30 | 6.4e-12 | 2.4e-10 / 2.9e-10 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K ni equivalentes) en la informacion disponible, al no tratarse de un modelo de lenguaje.

## Requisitos de hardware

- Inferencia en CPU: el modelo cabe en cualquier CPU moderna; la matriz de coeficientes ocupa 14 x 101 x 8 bytes (unos 11 KB en float64), por lo que no requiere acelerador.
- VRAM estimada: efectivamente nula (menos de 1 MB de datos); no necesita GPU.
- GPU recomendadas: no aplica; cualquier GPU es superflua. Si se integra en un bucle de simulacion en Python, el cuello de botella sera el calculo de la biblioteca de terminos candidatos y no el modelo.
- Opciones de despliegue: carga directa del tensor `coefficients` con `safetensors` y evaluacion con NumPy; el repo declara `sklearn` como libreria, y el propio SINDy se implementa con `pysindy` o con `sklearn.linear_model.Lasso` y `Ridge`. No procede usar vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles de forma explicita; por la forma de la evaluacion (producto de una matriz 14 x 101 por un vector de 101 terminos) cabe esperar microsegundos por paso en CPU.
- Integracion con simuladores: puede acoplarse con `scipy.integrate.solve_ivp` o `odeint` para integracion de trayectorias.

## Comparativa con modelos similares

| Modelo / enfoque | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Talos-SINDy (este modelo) | 1414 valores (88 no nulos) | No aplica | Error a un paso 4.4e-12 en test; posicion a 10 s 2.9e-10 m | MIT | Hugging Face |
| Modelo dinamico derivado de la fisica del simulador | No disponible | No aplica | Exacto por definicion (error 0) | No disponible | No es un artefacto aprendido |
| Red neuronal de dinamica (por ejemplo, MLP entrenada sobre trayectorias) | No disponible | No aplica | No disponible | No disponible | No disponible en la busqueda |
| Modelo de identificacion SINDy sin biblioteca informada por fisica | No disponible | No aplica | No disponible | No disponible | No disponible en la busqueda |

No se han encontrado en la informacion disponible otros modelos publicados en el Hub comparables en tarea y formato. Frente a un modelo dinamico analitico del simulador, Talos-SINDy aproxima sus coeficientes con errores relativos por debajo de 1e-13; frente a aproximaciones por redes neuronales, sacrifica generalizacion fuera de distribucion a cambio de interpretabilidad exacta de terminos y coste computacional minimo.

## Limitaciones y advertencias

- Valido unicamente para el robot humanoide volador de 6 grados de libertad con cuatro propulsores de la simulacion; no generaliza a otros robots, configuraciones de propulsores ni a masas o inercias distintas sin reidentificar los coeficientes.
- Los coeficientes describen un simulador, no un robot fisico: si la plataforma real presenta friccion, holguras, retardo en los actuadores o linealiidades no modeladas, la prediccion se degradara.
- El termino constante de consumo de propelente (`-0.12352` kg/s) y el termino lineal por newton son especificos del modelo de propulsor simulado.
- Riesgo de extrapolacion: aunque se evalua en vuelos de hasta 80 m, mas largos que los de entrenamiento, el conjunto de extrapolacion proviene del mismo simulador; no hay garantia fuera del regimen simulado.
- La licencia MIT permite uso comercial y modificacion, pero exige conservar el aviso de copyright y de licencia; no hay garantias de aptitud para un fin concreto.
- El modelo no es un modelo de lenguaje: no debe interpretarse ni documentarse como tal, y no aplican consideraciones de sesgo linguistico ni de alucinacion en texto.
- Almacenamiento en float64: si se convierte a float32 o cuantiza, se perdera parte de la precision de 1e-13 en los coeficientes fisicos, que es precisamente el valor diferencial del modelo.
- El repositorio declara un tamano de 0.0 GB y 0 descargas: no hay evidencia de uso externo ni de mantenimiento continuado.
- La biblioteca de 101 candidatos y su generacion completa dependen del `config.json`; sin ese archivo no es posible reproducir la evaluacion `Theta([x, u])` a partir del tensor de coeficientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FurkanNar/talos-sindy
- Perfil del autor: https://huggingface.co/FurkanNar
- Archivo de pesos: https://huggingface.co/FurkanNar/talos-sindy/resolve/main/model.safetensors
- Configuracion (nombres de terminos y unidades): https://huggingface.co/FurkanNar/talos-sindy/resolve/main/config.json
- Paper original de SINDy (documentacion de referencia): no disponible en la informacion proporcionada
- Repositorio `pysindy`: no disponible en la informacion proporcionada
- Demos o blogs adicionales: no disponibles en la informacion proporcionada

# FurkanNar/talos-sindy

## Resumen

Talos SINDy es un conjunto de ecuaciones de movimiento dispersas aprendidas mediante identificación de sistemas (SINDy con control) a partir de vuelos simulados de un robot humanoide volador de 6 grados de libertad, equipado con cuatro propulsores en extremidades (palmas y botas). Lo desarrolla FurkanNar y se publica en Hugging Face como un fichero `model.safetensors` que contiene una matriz de coeficientes de tamaño 14x101 en precisión float64, con 88 coeficientes no nulos.

No es un modelo de lenguaje ni una red neuronal profunda: es un modelo dinámico interpretable del tipo `x_dot = coefficients @ Theta([x, u])`, donde `Theta` es una biblioteca de 101 términos candidatos construidos con conocimiento físico (productos de cuaterniones, velocidades angulares, empujes y masas). El estado tiene 14 variables (posición, velocidad, cuaternión, velocidad angular y masa) y la entrada tiene 10 variables (cuatro empujes, fuerza externa y momento externo).

Su relevancia radica en que los coeficientes aprendidos coinciden con los valores físicos reales del simulador con errores relativos del orden de 1e-13 a 1e-16, y en que la integración de las ecuaciones durante 10 segundos reproduce la trayectoria con errores de posición del orden de 1e-10 metros, incluso en vuelos de extrapolación de 45 a 80 metros más largos que los de entrenamiento. Es un ejemplo de identificación simbólica de dinámicas para robótica con interpretabilidad total.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresión dispersa SINDy con control (Lasso MSE + L1 por ecuación de estado, refit por mínimos cuadrados y poda) sobre biblioteca de 101 términos candidatos |
| Parámetros totales | 1414 (matriz de coeficientes 14x101 en float64; 88 no nulos) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo dinámico, no secuencial); estado de 14 variables y entrada de 10 variables |
| Tipos de cuantizacion | No disponible (pesos en float64; no se documentan cuantizaciones) |
| Idiomas soportados | No aplica (no es un modelo de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | safetensors (`model.safetensors`, array float64 de forma (14, 101)) |

## Arquitectura y entrenamiento

El modelo se obtiene mediante SINDy con control: para cada una de las 14 ecuaciones de estado se ajusta una regresión Lasso (error cuadrático medio más penalización L1) sobre una biblioteca de 101 términos candidatos construidos a partir del estado y de las entradas con estructura física (productos de componentes del cuaternión, velocidades angulares, empujes multiplicados por `1/m`, etc.). Tras el ajuste se realiza un refit por mínimos cuadrados sobre los términos seleccionados y una poda, lo que deja 88 coeficientes no nulos con `alpha = 1e-08`.

Los datos de entrenamiento provienen de un simulador de vuelo de un robot humanoide de 6 grados de libertad con cuatro propulsores (palma izquierda, palma derecha, bota izquierda y bota derecha), con fuerzas externas de ráfaga y momentos externos como perturbaciones. Las ecuaciones resultantes incluyen la cinemática del cuaternión (`dqw/dt = -0.5 qx wx - 0.5 qy wy - 0.5 qz wz`, etc.), la gravedad (`-9.8066` en `dvz/dt`), los términos de Coriolis/Euler en las velocidades angulares (`0.96154 wy wz`, `-0.7 wx wz`, `-0.8 wx wy`) y el consumo de propelente (`dm/dt = -0.12352 - 0.00037893 * suma de empujes`). No se documenta el número de tokens ni el tamaño del conjunto de datos, aunque sí el reparto de vuelos: 45 de validación, 45 de test y 30 de extrapolación.

## Capacidades

- Predicción de la derivada del estado (14 variables) a partir del estado actual y de las 10 entradas de control y perturbación.
- Integración numérica para simular trayectorias completas de vuelo del robot humanoide volador.
- Identificación interpretable de parámetros físicos: gravedad, inercia inversa (`1/Ixx`, `1/Iyy`, `1/Izz`), brazos de palanca de cada propulsor, consumo de propelente por newton y fracciones de empuje vertical.
- Modelado de perturbaciones externas (fuerzas de ráfaga en marco mundo y momentos en marco cuerpo).
- Cinemática de cuaterniones exacta (derivadas de `qw`, `qx`, `qy`, `qz`).
- No dispone de generación de texto, razonamiento, código, visión, tool calling, agentes ni capacidades multilingües, al no ser un modelo de lenguaje.

## Casos de uso

- Diseño de controladores basados en modelo: las ecuaciones explícitas permiten derivar linealizaciones, funciones de Lyapunov o controladores LQR/MPC para el robot volador sin necesidad de entrenar una red neuronal.
- Simulación rápida de trayectorias: integrar las 14 ecuaciones con un solver ODE para predecir vuelos de 10 segundos con errores de posición del orden de 1e-10 metros, útil para prototipado de maniobras.
- Validación de simuladores: comparar los coeficientes aprendidos con los parámetros físicos conocidos del simulador (inercia, gravedad, brazos de palanca) para detectar discrepancias en el modelo de dinámica.
- Estimación de consumo de propelente: la ecuación `dm/dt` permite planificar misiones acotando el gasto de combustible en función de los empujes aplicados en cada extremidad.
- Control robusto ante ráfagas: los términos de fuerza y momento externos permiten diseñar compensaciones explícitas de perturbaciones en el lazo de control.
- Análisis de extrapolación: usar los vuelos de 45 a 80 metros (más largos que los de entrenamiento) para evaluar la fidelidad del modelo dinámico fuera del régimen visto.
- Docencia e investigación en identificación simbólica: ejemplo reproducible de SINDy con control aplicado a robótica aérea con resultados cuantitativos frente a la física real.

## Benchmarks y rendimiento

| Split | Vuelos | Error relativo RMS a un paso (peor ecuación) | Error de posición en rollout a 10 s (mediana / máximo, m) |
|---|---|---|---|
| Validación | 45 | 4.0e-12 | No disponible |
| Test | 45 | 4.4e-12 | 2.9e-10 / 5.7e-10 |
| Extrapolación (45-80 m) | 30 | 6.4e-12 | 2.4e-10 / 2.9e-10 |

Verificación física: los coeficientes aprendidos coinciden con los valores verdaderos del simulador con errores relativos entre 9.7e-16 y 4.3e-13 en 33 términos comprobados (gravedad, inercias inversas, términos de Coriolis/Euler, brazos de palanca de los cuatro propulsores, consumo de propelente, fracciones de empuje vertical y horizontal, y cinemática del cuaternión).

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB (matriz de 14x101 en float64, unos 11 KB de pesos); el coste real lo determina el solver ODE, no el modelo.
- GPU recomendadas: no se requiere GPU; el cálculo es trivial y cabe en CPU.
- Cabe en cualquier GPU consumer y en cualquier CPU moderna; no hay requisito mínimo relevante.
- Opciones de despliegue: carga directa del fichero `model.safetensors` con la librería `safetensors` o `numpy`, e integración con `pysindy` o un solver ODE (SciPy, `solve_ivp`). No aplica vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Estado / entradas | Parámetros | Error a un paso | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Talos SINDy | SINDy con control (regresión dispersa) | 14 / 10 | 1414 (88 no nulos) | 4.4e-12 (test) | No disponible | Hugging Face |
| SINDy clásico (sin control) | Regresión dispersa sobre biblioteca | Solo estado | No disponible | No disponible | No disponible | Librería pysindy |
| Red neuronal de dinámica (p. ej. MLP o Neural ODE) | Aproximador universal de dinámicas | No disponible | Órdenes de 10^4 a 10^6 | No disponible | No disponible | Múltiples repositorios |
| Modelo físico analítico del robot | Ecuaciones de Newton-Euler | 14 / 10 | 0 (cerrado) | Exacto por construcción | No disponible | No disponible |

No se han publicado comparativas con modelos alternativos en la información disponible; la tabla anterior recoge únicamente categorías de referencia, no resultados medidos.

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente con datos de un simulador concreto de un robot humanoide volador de cuatro propulsores; no se garantiza su validez para otra geometría, masa o configuración de propulsores.
- Los errores tan bajos (1e-12 a 1e-16) reflejan que los datos de entrenamiento provienen de un simulador con física conocida; en datos reales de robot físico el ruido de sensores y las dinámicas no modeladas degradarán la precisión.
- La biblioteca de 101 términos está fijada a mano con conocimiento físico; términos ausentes (por ejemplo, fricción aerodinámica no lineal o efectos de suelo) no pueden ser descubiertos por el modelo.
- No se documenta la licencia, por lo que no se puede confirmar el uso comercial sin consultar al autor.
- No es un modelo de lenguaje: no admite prompts, generación de texto, tool calling ni agentes; cualquier uso en esos contextos sería un error de aplicación.
- La precisión float64 es necesaria para mantener los errores reportados; una conversión a float32 o inferior podría introducir desviaciones apreciables en integraciones largas.
- No se documentan sesgos ni riesgos de alucinación en el sentido habitual, pero sí existe el riesgo de extrapolación incorrecta fuera del dominio de entrenamiento (vuelos más largos de 80 m o empujes fuera de rango no están validados).

## Enlaces

- Hugging Face: https://huggingface.co/FurkanNar/talos-sindy
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.

# FurkanNar/talos-sindy

## Resumen

Talos SINDy es un modelo de identificacion de sistemas que aprende las ecuaciones de movimiento de un robot humanoide volador de 6 grados de libertad simulado, equipado con cuatro propulsores en extremidades (palmas y botas). Lo desarrolla FurkanNar y se distribuye como un objeto de scikit-learn con coeficientes en formato safetensors. No es una red neuronal: es un conjunto de 14 ecuaciones diferenciales dispersas obtenidas mediante SINDy con control (una regresion Lasso MSE + L1 por ecuacion de estado sobre una biblioteca de candidatos informada por fisica, seguida de reajuste por minimos cuadrados y poda).

El estado tiene 14 variables (posicion, velocidad lineal, cuaternion, velocidad angular y masa) y la entrada 10 controles (empuje por extremidad y perturbaciones externas de fuerza y momento). La biblioteca contiene 101 terminos candidatos y la solucion final retiene 88 coeficientes no nulos con alpha de Lasso igual a 1e-08, lo que da un total de 1.414 pesos en float64. El interes actual radica en que valida el enfoque de descubrimiento de ecuaciones sobre datos simulados: los coeficientes recuperados coinciden con los valores fisicos verdaderos con errores relativos del orden de 1e-13 a 1e-16, y la integracion a 10 s reproduce posiciones con error mediano de 2,9e-10 m en test.

Es una pieza util para quien quiera modelos de dinamica interpretables y ligeros en lugar de aproximadores opacos, especialmente en robotica aerea, control basado en modelos y simulacion hibrida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresion dispersa SINDy (Lasso MSE + L1 por ecuacion de estado, reajuste por minimos cuadrados y poda); no es una red neuronal |
| Parametros totales | 1414 (matriz de coeficientes float64 de 14 x 101) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de identificacion de sistemas, no lenguaje) |
| Tipos de cuantizacion | No disponible (coeficientes en float64 safetensors; no se publican variantes cuantizadas) |
| Idiomas soportados | Ingles (metadato de la model card); no aplica al modelo en si |
| Licencia | MIT |
| Formato de pesos | safetensors (model.safetensors con array `coefficients` de 14 x 101 en float64); config.json con nombres de terminos |

## Arquitectura y entrenamiento

El modelo se construye con la libreria PySINDy y se serializa como estimador de scikit-learn. Para cada una de las 14 ecuaciones de estado se resuelve una regresion Lasso sobre una biblioteca de 101 terminos candidatos construidos a partir del estado x (14 variables) y las entradas u (10), incluyendo productos cruzados y potencias de las componentes del cuaternion y de los empujes ponderados por 1/m. Tras la seleccion dispersa (alpha = 1e-08) se aplica un reajuste por minimos cuadrados sobre los terminos supervivientes y se poda el resultado hasta 88 coeficientes no nulos.

Los datos de entrenamiento provienen de un simulador con fisica conocida, de modo que los coeficientes aprendidos se pueden contrastar con los valores reales. El conjunto de evaluacion incluye 45 vuelos de validacion, 45 de test y 30 de extrapolacion; estos ultimos son vuelos de 45 a 80 m, mas largos que cualquier vuelo de entrenamiento. No se emplea RLHF, DPO ni ajuste por preferencia: el procedimiento es puramente de regresion dispersa sobre trayectorias simuladas. La innovacion clave es la recuperacion de constantes fisicas con precision numerica casi exacta (por ejemplo, gravedad -9,80665 con error relativo 2,1e-13, 1/Ixx = 0,0769231 con 1,3e-14, o el termino `-0.5 qx wx` de la cinematica de cuaterniones con 3,6e-15).

## Capacidades

- Prediccion de derivadas de estado (x_dot) para un robot humanoide volador de 6 GDL con cuatro propulsores, como funcion explicita de estado y controles.
- Integracion de trayectorias mediante las ecuaciones aprendidas; el rollout a 10 s reproduce la posicion con error mediano de 2,9e-10 m en test y 2,4e-10 m en extrapolacion.
- Modelado de dinamica traslacional (posicion y velocidad lineal), rotacional (cuaternion, velocidad angular) y de consumo de propelente (ecuacion de masa con caudal de 0 N y consumo por newton).
- Incluye explicitamente los terminos de perturbacion externa: fuerza Fd en marco mundo y momento Md en marco cuerpo.
- Recuperacion de parametros fisicos interpretables: masas e inercias implicitas, brazos de palanca por propulsor y participacion del empuje vertical.
- Evaluacion reproducible de error a un paso y en rollout sobre vuelos no vistos y de extrapolacion.
- Uso dentro de pipelines de scikit-learn; no dispone de tool calling, agentes, razonamiento multi-paso, vision, audio ni capacidades multilingues.

## Casos de uso

- Control predictivo basado en modelo (MPC) para un humanoide volador en simulacion: las ecuaciones explicitas permiten derivar jacobianos y linealizaciones en el punto de operacion con coste computacional minimo, sin redes neuronales.
- Diseno y validacion de controladores LQR o de retroceso dinamico: al tener coeficientes interpretables (por ejemplo, 0,076923 = 1/Ixx) se pueden calcular ganancias analiticas y comprobar su coherencia con la planta simulada.
- Simulacion hibrida y gemelos digitales: se sustituye la fisica del simulador por el modelo aprendido para reproducir vuelos completos con perturbaciones arbitrarias (Fd, Md), con un error de rollout subnanometrico en este caso.
- Estimacion y consumo de propelente: la ecuacion dm/dt permite estimar el gasto en funcion del tiempo y de los empujes aplicados, util en planificacion de misiones con autonomia limitada.
- Benchmark de metodos de descubrimiento de ecuaciones: el escenario sirve como caso de referencia para comparar SINDy, regresion simbolica o identificacion de sistemas en dinamica de robots con acoplamientos rotacionales.
- Control robusto ante rafagas: los terminos Fd_x, Fd_y, Fd_z se identifican con coeficiente exacto 1 (con 1/m), lo que permite construir observadores de perturbacion con confianza en la estructura del modelo.
- Docencia e investigacion en fisica computacional: los coeficientes recuperados coinciden con las constantes reales, de modo que el modelo sirve para ilustrar recuperacion exacta de leyes fisicas a partir de datos.

## Benchmarks y rendimiento

| Split | Vuelos | Error relativo RMS a un paso (peor ecuacion) | Error de posicion en rollout a 10 s (mediana / max, m) |
|---|---|---|---|
| val | 45 | 4,0e-12 | No disponible |
| test | 45 | 4,4e-12 | 2,9e-10 / 5,7e-10 |
| extrapolacion | 30 | 6,4e-12 | 2,4e-10 / 2,9e-10 |

Los vuelos de extrapolacion (45-80 m) son mas largos que cualquier vuelo de entrenamiento.

Verificacion fisica frente al simulador (extracto de 32 terminos; todos con error relativo entre 9,7e-16 y 4,3e-13):

| Magnitud | Termino | Aprendido | Verdadero | Error relativo |
|---|---|---|---|---|
| Gravedad | `1` en dvz/dt | -9,80665 | -9,80665 | 2,1e-13 |
| 1/Ixx | `Md_x` en dwx/dt | 0,0769231 | 0,0769231 | 1,3e-14 |
| 1/Iyy | `Md_y` en dwy/dt | 0,0666667 | 0,0666667 | 1,0e-14 |
| 1/Izz | `Md_z` en dwz/dt | 0,4 | 0,4 | 2,9e-15 |
| (Iyy - Izz)/Ixx | `wy wz` en dwx/dt | 0,961538 | 0,961538 | 1,2e-14 |
| (Izz - Ixx)/Iyy | `wx wz` en dwy/dt | -0,7 | -0,7 | 1,1e-14 |
| (Ixx - Iyy)/Izz | `wx wy` en dwz/dt | -0,8 | -0,8 | 9,7e-16 |
| Fuerza de rafaga / masa | `Fd_x 1/m` en dvx/dt | 1 | 1 | 2,2e-16 |
| Caudal en vacio (x4) | `1` en dm/dt | -0,123517 | -0,123517 | 2,6e-13 |
| Cinematica 1/2 | `qx wx` en dqw/dt | -0,5 | -0,5 | 3,6e-15 |
| Propelente por newton T_lh | `T_lh` en dm/dt | -0,000378932 | -0,000378932 | 1,6e-13 |
| Participacion vertical T_lh | `qw^2 T_lh 1/m` en dvz/dt | 0,965926 | 0,965926 | 4,3e-13 |
| Empuje x via qw qy T_lh | `qw qy T_lh 1/m` en dvx/dt | 1,93185 | 1,93185 | 1,1e-14 |
| Brazo de palanca wx T_lh | `T_lh` en dwx/dt | 0,0354268 | 0,0354268 | 3,3e-15 |
| Brazo de palanca wy T_lh | `T_lh` en dwy/dt | -0,00965926 | -0,00965926 | 2,7e-15 |
| Brazo de palanca wz T_lh | `T_lh` en dwz/dt | 0,0155291 | 0,0155291 | 1,3e-15 |
| Empuje x via qw qy T_rf | `qw qy T_rf 1/m` en dvx/dt | 2 | 2 | 5,2e-15 |

No se han publicado resultados de benchmarks estandar de IA (MMLU, HumanEval, GSM8K) porque no aplican a este modelo.

## Requisitos de hardware

- Memoria: 1414 coeficientes en float64 ocupan unos 11 KB; el modelo completo cabe en cualquier equipo, CPU incluida.
- VRAM estimada: menos de 1 MB; no requiere GPU.
- GPU recomendadas: ninguna en particular; funciona igual en CPU, A100, H100 o RTX 4090.
- Cabe en cualquier GPU de consumo y en microcontroladores si se trasladan las ecuaciones explicitas.
- Despliegue: mediante scikit-learn o PySINDy en Python; las ecuaciones aprendidas se pueden exportar a C, Rust o codigo de control. Formatos de servicio tipo vLLM, llama.cpp, Ollama o TGI no aplican.
- Latencia y throughput: no disponibles en la informacion proporcionada; con 88 coeficientes por evaluacion de x_dot el coste es despreciable frente a cualquier red neuronal.
- La integracion de trayectorias exige un integrador numerico (por ejemplo, Runge-Kutta) con paso adecuado; el error de rollout reportado se refiere a ese procedimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Talos SINDy (este modelo) | 1414 coeficientes float64 | No aplica | Error a un paso 4,4e-12 (test); rollout 10 s con 2,9e-10 m de mediana | MIT | Hugging Face |
| FurkanNar/talos-sindy2 | No disponible | No aplica | No disponible | No disponible | Hugging Face (referenciado como nueva version) |
| Modelos de identificacion neuronal (MLP o redes de dinamica) | No disponible | No aplica | No disponible | No disponible | No disponible |
| Regresion simbolica sobre las mismas trayectorias | No disponible | No aplica | No disponible | No disponible | No disponible |

No hay en la informacion proporcionada datos de rendimiento de alternativas comparables; la comparativa de rendimiento con otros modelos de identificacion de sistemas no esta disponible.

## Limitaciones y advertencias

- El modelo se aprende sobre trayectorias de un simulador con fisica conocida; extrapolar a robots reales exige reentrenar o validar con datos de hardware.
- Solo cubre un robot humanoide volador concreto con cuatro propulsores en palmas y botas; no transfiere directamente a otra morfologia o numero de actuadores.
- Las entradas son 10 controles y 14 estados; no hay capacidad de lenguaje, vision ni razonamiento general.
- La calidad depende del muestreo de los vuelos de entrenamiento; la extrapolacion evaluada llega a 80 m, pero no se reportan condiciones de vuelo extremas ni empujes fuera de rango.
- La poda deja 88 coeficientes de 101 candidatos; si se cambia la biblioteca de terminos o el alpha, hay que repetir el entrenamiento.
- Existe una version posterior declarada en la model card (`FurkanNar/talos-sindy2`); el mantenimiento de esta primera version puede discontinuarse.
- Uso comercial permitido por la licencia MIT, sin restricciones adicionales conocidas.
- El documento de la model card estaba truncado en la busqueda; faltan partes de config.json y de la descripcion de archivos.
- Los metadatos del Hub declaran 0 descargas y 1 like, por lo que el soporte de la comunidad es practicamente nulo.

## Enlaces

- Hugging Face: https://huggingface.co/FurkanNar/talos-sindy
- Version posterior referenciada: https://huggingface.co/FurkanNar/talos-sindy2 (según la model card)
- No se han encontrado otros enlaces a papers, blogs, repositorios o demos en la informacion disponible.

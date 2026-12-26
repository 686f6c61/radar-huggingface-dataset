# FurkanNar/talos-sindy2

## Resumen

Talos v2 es un conjunto de ecuaciones de movimiento esparsas y legibles por humanos, identificadas mediante SINDy con control (regresión Lasso sobre una biblioteca de candidatos informada por la física), para un robot humanoide volador de 6 grados de libertad con cuatro propulsores en extremidades (palmas y botas) cuyos miembros articulados se mueven. Lo desarrolla FurkanNar y se publica en Hugging Face bajo identificador `FurkanNar/talos-sindy2`, con licencia MIT y pipeline declarado `robotics`.

El modelo no es una red neuronal conventional, sino un sistema de regresión lineal esparsa sobre unos 337 términos candidatos por ecuación de estado, con 154 coeficientes no nulos (Lasso, alpha = 1e-07) y refit final por mínimos cuadrados. Sustituye a Talos v1, que modelaba los miembros como rígidos; v2 incorpora las articulaciones (hombros, codos, muñecas, caderas, rodillas y tobillos) parametrizadas mediante cosenos, senos y brazos de palanca extraídos de puntos clave 3D.

Su relevancia radica en que produce un modelo dinámico interpretable, con 14 estados y 34 entradas, que expone explícitamente las ecuaciones de dinámica identificadas, lo que lo hace útil como base para control, simulación y análisis de sistemas robóticos de propulsión distribuida. El repositorio es pequeño (0.0 GB) y cuenta con 4.718 parámetros en los metadatos del Hub, correspondientes a los coeficientes del modelo identificado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresion lineal esparsa tipo SINDy (una regresion Lasso MSE + L1 por ecuacion de estado sobre biblioteca de candidatos fisicos; no es una red neuronal) |
| Parametros totales | 4.718 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (modelo dinamico, no secuencial); 14 estados y 34 entradas |
| Tipos de cuantizacion | no disponible (los pesos son coeficientes de regresion, no pesos de red) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo aproxima la derivada del estado como una combinacion lineal de funciones candidatas, con la forma de las ecuaciones de SINDy con control: derivada de x igual a la transpuesta de Xi multiplicada por Theta(x, u). El vector de estado tiene 14 componentes (posicion x, y, z; velocidades; cuaternion qw, qx, qy, qz; velocidades angulares wx, wy, wz; y la masa m). Las entradas son 34: cuatro empujes T_lh, T_rh, T_lf, T_rf en newtons, fuerzas externas Fd_x, Fd_y, Fd_z, momentos Md_x, Md_y, Md_z y las caracteristicas geometricas de los miembros: cos y sin del angulo de cabeceo total con el angulo de balanceo del hombro, mas el brazo de palanca r x d en sus componentes x, y, z por miembro.

Las caracteristicas de los miembros se derivan de la cinematica directa mediante Rodrigues y el producto de exponenciales; los angulos articulares se extraen de puntos clave 3D con atan2 del producto cruz y el producto escalar, de modo que se preserva el signo y la precision cerca de theta = 0, imitando una captura de movimiento real. El entrenamiento consiste en una regresion Lasso (MSE + L1) por ecuacion de estado sobre 337 terminos candidatos, seguida de un refit por minimos cuadrados y poda, con 154 coeficientes no nulos finales. Los datos de entrenamiento provienen de vuelos simulados del robot Iron con perturbaciones de viento; el autor no detalla en la card el numero de episodios ni de pasos de simulacion. SINDy no recibe la dinamica fisica: debe deducirla de la biblioteca de candidatos.

## Capacidades

- Identificacion de dinamica: predice la derivada de 14 variables de estado a partir del estado y de 34 entradas, de forma interpretable.
- Modelado de miembros articulados: representa geometria variable de propulsor mediante cosenos, senos y brazos de palanca.
- Manejo de perturbaciones: acepta fuerzas y momentos externos (Fd y Md) como entradas, permitiendo modelar viento.
- Modelo de propulsion: capta una ley afin de consumo de combustible, con la masa decreciendo con el empuje.
- Salida esparsa y legible: 154 coeficientes no nulos en 14 ecuaciones, aptos para inspeccion.
- No soporta tool calling, agentes, capacidades multilingues ni vision/audio.
- No hay modo de razonamiento ni etiquetas think.

## Casos de uso

- Diseno de controladores de vuelo: permite usar las ecuaciones identificadas para disenar controladores de 6-DOF sobre un robot con cuatro propulsores, ya que la forma analitica del modelo facilita el analisis de estabilidad y el control basado en modelo.
- Simulacion rapida en bucle: al ser un sistema de regresion lineal con 14 estados y 34 entradas, su evaluacion es muy ligera y resulta adecuada para simulaciones por lotes o experimentos de barrido de parametros.
- Analisis de perturbaciones: al exponer explicitamente los terminos ligados a fuerzas y momentos externos, permite estudiar la respuesta a rafagas de viento en un robot humanoide volador.
- Integracion en una pila de percepcion y control: las caracteristicas de los miembros derivadas de puntos clave 3D permiten conectar el modelo con captura de movimiento o estimacion de pose, reduciendo la brecha respecto al robot real.
- Verificacion de modelos de ruptura: sirve como referencia para contrastar con modelos de dinamicа aprendidos por redes neuronales en tareas de identificacion de sistemas roboticos.
- Investigacion en fisica informada: puede usarse como caso de estudio de identificacion esparsa con bibliotecas de candidatos crecientes (337 terminos) y evaluacion de poda y refit.
- Planificacion de consumo de propelente: la cuarta ecuacion identificada describe la masa restante en funcion del empuje, util para estimar autonomia en trayectorias candidatas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia: el modelo tiene 4.718 parametros; evaluarlo cabe en CPU, sin necesidad de GPU.
- GPU recomendadas: no se requiere GPU; cualquier CPU sirve para la evaluacion en tiempo real de las ecuaciones.
- Consumer GPU: innecesaria.
- Opciones de despliegue: no hay despliegue de servidor neural estandar; el repositorio publica safetensors y el autor no documenta integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / estado | Licencia |
|---|---|---|---|---|
| Talos v2 | SINDy esparso con miembros articulados | 4.718 (metadatos) | 14 estados, 34 entradas | MIT |
| Talos v1 | SINDy esparso con miembros rigidos | no disponible | no disponible | no disponible |
| Regresiones multi-salida lineales | Identificacion clasica | no disponible | no disponible | no disponible |
| Redes neuronales de dinamica | Modelos de aprendizaje de dinamica | no disponible | no disponible | no disponible |

La ventaja de Talos v2 frente a v1 es el modelado de la cinematica de los miembros; frente a modelos neuronales, su interpretabilidad y peso reducido.

## Limitaciones y advertencias

- El modelo se entrena sobre dinamica simulada; el traslado al robot real puede requerir recalibracion.
- Solo aplica al robot concreto Iron y a su configuracion de propulsores y articulaciones.
- La card no documenta sesgos en sentido linguistico ni de datos, por no ser un modelo de lenguaje, pero puede heredar imprecisiones de la simulacion.
- Al contar con 4.718 parametros y estructura muy esparsa, la generalizacion a condiciones no vistas (impactos, fallos de propulsor, saturaciones) no esta garantizada.
- Licencia MIT: permite uso comercial y modificacion, pero no se ha publicado una declaracion de responsabilidad ni garantias.
- No se publican datos sobre el numero de episodios de entrenamiento, composicion del dataset ni validacion, lo que dificulta evaluar su calidad.
- El repositorio tiene 0 descargas y 0 likes en el momento consultado; falta validacion externa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/FurkanNar/talos-sindy2
- Repositorio Talos v1 (referenciado por el autor): https://huggingface.co/FurkanNar/talos-sindy
- Paper, blog y demos: no disponibles en la informacion proporcionada.

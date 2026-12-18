# dow0w/smolvla-libero-test-time-verifier

## Resumen

`dow0w/smolvla-libero-test-time-verifier` es un modelo verificador de 5,03 millones de parametros desarrollado por el usuario dow0w que puntua fragmentos de acciones candidatos generados por una politica SmolVLA congelada en tareas de manipulacion robotica del benchmark LIBERO. No es una politica Vision-Language-Action en si, sino un modulo complementario que, en cada paso de decision, recibe K candidatos de accion, les asigna una puntuacion de resultado de episodio y permite ejecutar el candidato mejor valorado sin modificar los pesos de la politica original.

El modelo combina un MLP de dinamica que predice el cambio del estado del robot en 26 dimensiones durante 10 pasos y un clasificador con atencion sobre estados, alimentados por caracteristicas DINOv2 ViT-S/14 de las vistas de camara, embeddings de lenguaje de SmolVLA y el estado propioceptivo. Un unico verificador cubre las 40 tareas de LIBERO (libero_spatial, libero_object, libero_goal y libero_10) mediante la instruccion en lenguaje.

Su relevancia radica en que mejora la tasa de exito de la politica congelada de un 69,3 % a un 80,8 % (K = 5) en 12.000 episodios de evaluacion, con un coste de inferencia de aproximadamente 1,05 ms por paso para puntuar los cinco candidatos. Se distribuye con licencia Apache 2.0 y pesos en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Verificador compuesto: proyeccion lineal de lenguaje, MLP de dinamica con 4 bloques residuales y clasificador con una capa de self-attention |
| Parametros totales | 5.028.969 (5,03 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo autoregresivo; procesa una observacion y K candidatos de 10 pasos) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (recibe embeddings de lenguaje de SmolVLA, no texto directo) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (requiere PyTorch; incluye `verifier.py`, `features.py`, `load.py`) |

## Arquitectura y entrenamiento

El verificador (`PaperGate`) se compone de tres modulos. La proyeccion de lenguaje es una capa lineal de 960 a 64 dimensiones (61.504 parametros) que transforma la media de los embeddings de tokens de la instruccion producidos por SmolVLA. El MLP de dinamica (3.927.972 parametros) tiene una capa de entrada, cuatro bloques residuales de anchura 512 con anchura interna 808, LayerNorm, ReLU y dropout 0,1, y predice el cambio del estado del robot de 26 dimensiones para cada uno de los 10 pasos; los cambios se acumulan sobre el estado actual. El clasificador con atencion sobre estados (1.039.493 parametros) usa posiciones aprendidas, una capa de self-attention de 8 cabezas y anchura 256, FFN de 512, pooling con query aprendida y una cabeza 256 → 128 → 64 → 1. Las entradas y los cambios de estado predichos se estandarizan con estadisticas fijas almacenadas como buffers del checkpoint (no entrenadas).

Las entradas son: `robot` (26,), que combina el estado propioceptivo de 8 dimensiones entregado a la politica, 9 posiciones articulares y 9 velocidades articulares; `image` (768,), con caracteristicas CLS de DINOv2 ViT-S/14 (`facebook/dinov2-small`) de las vistas de agente y de muneca (384 cada una); `language` (960,), media de los embeddings de tokens de SmolVLA; y `actions` (10, 7), los primeros 10 pasos de un fragmento candidato de 50 pasos. La salida es un logit por candidato cuya sigmoide es la puntuacion de resultado de episodio en [0, 1].

El entrenamiento sigue un esquema iterativo de auto-reentrenamiento (algoritmo 2 del articulo) con la politica SmolVLA (`HuggingFaceVLA/smolvla_libero`) congelada en todo momento. En la ronda 1 se ejecuta la politica sin verificar 10 veces por tarea (400 episodios) y se entrena el verificador con esas trayectorias. En las rondas 2 a 15 se despliega la politica guiada por el verificador de la ronda anterior con best-of-K (K = 5), 10 rollouts por tarea, y los episodios nuevos se acumulan a los anteriores. Un unico verificador sirve para las 40 tareas en cada ronda.

## Capacidades

- Puntuacion de candidatos de accion: asigna un logit y una puntuacion en [0, 1] a cada uno de los K fragmentos candidatos de 10 pasos, pensada para ordenar candidatos dentro del mismo paso de decision.
- Prediccion de dinamica del robot: estima el cambio del estado de 26 dimensiones a lo largo de los 10 pasos del fragmento candidato.
- Cobertura multitarea: un solo modelo cubre las 40 tareas de LIBERO (libero_spatial, libero_object, libero_goal y libero_10), seleccionando la tarea mediante la entrada de lenguaje.
- Integracion con politicas congeladas: funciona como capa de verificacion en tiempo de test sin reentrenar la politica base.
- Entrada multimodal: consume caracteristicas visuales DINOv2 de dos vistas, embeddings de lenguaje de SmolVLA y estado propioceptivo.
- No es un modelo generativo: no produce texto, codigo ni acciones por si mismo; requiere una politica SmolVLA que genere los candidatos.
- No dispone de tool calling, modo de razonamiento extendido ni capacidades de audio.

## Casos de uso

- Mejora de politicas VLA ya desplegadas: en un brazo robotico que ejecuta una politica SmolVLA congelada, el verificador permite muestrear K = 5 fragmentos de accion por paso y ejecutar el mejor valorado, elevando la tasa de exito de 69,3 % a 80,8 % sin reentrenar la politica.
- Manipulacion en tareas de alta precision: en `libero_object`, donde la politica base alcanza un 88,4 %, el verificador la lleva a un 96,3 %, lo que resulta util en escenarios de recogida y colocacion de objetos.
- Tareas de largo horizonte: en `libero_10`, la suite mas dificil, la tasa pasa de 46,3 % a 57,6 %, lo que ayuda en secuencias de manipulacion de multiples pasos.
- Investigacion en verificacion en tiempo de test: el modelo sirve como referencia reproducible para estudiar best-of-K, calibracion de puntuaciones y auto-reentrenamiento iterativo en robotica.
- Evaluacion comparativa de politicas: permite medir la ganancia marginal de anadir verificacion a una politica dada bajo un protocolo comun (400 episodios por unidad de test, semillas fijas).
- Filtrado de candidatos en entornos simulados LIBERO: en pipelines de evaluacion automatizada, el verificador descarta fragmentos con baja probabilidad de exito antes de ejecutarlos en el simulador.
- Prototipado de bajo coste computacional: con 5,03 M de parametros y 1,05 ms para puntuar cinco candidatos en una RTX PRO 6000, puede anadirse a un bucle de control existente con sobrecoste de inferencia minimo (el paso de decision pasa de 321,3 ms a 350,6 ms).

## Benchmarks y rendimiento

Resultados sobre 30 unidades de test (12.000 episodios) con estados iniciales de evaluacion generados de forma independiente a los de entrenamiento:

| Metrica | Politica base | Con verificador (K = 5) |
|---|---|---|
| Todos (30 unidades de test) | 69,3 ± 2,3 % | 80,8 ± 1,8 % |
| Intervalo de confianza al 95 % de la media | [68,4; 70,2] | [80,1; 81,5] |
| libero_spatial | 67,1 % | 82,7 % |
| libero_object | 88,4 % | 96,3 % |
| libero_goal | 75,5 % | 86,7 % |
| libero_10 | 46,3 % | 57,6 % |

La diferencia global es de +11,5 puntos porcentuales, con test exacto de McNemar sobre los mismos episodios p = 1,0e-129. Tres semillas de entrenamiento del verificador alcanzan 80,8 ± 1,8 %, 81,2 ± 1,7 % y 80,8 ± 1,5 %; el checkpoint publicado corresponde a la semilla 0. Una unica unidad de test varia unos 2 puntos porcentuales, por lo que una evaluacion de 400 episodios no basta para comparar dos condiciones. El error de calibracion esperado de la puntuacion es 0,092 segun el articulo.

Rendimiento de inferencia medido en una NVIDIA RTX PRO 6000: puntuar K = 5 candidatos tarda 1,05 ± 0,02 ms; un paso de decision completo tarda 350,6 ± 1,5 ms con verificador frente a 321,3 ± 4,2 ms con la politica sin verificar (media ± desviacion estandar sobre 100 mediciones).

## Requisitos de hardware

- VRAM para inferencia: el checkpoint tiene 5,03 M de parametros (unos 20 MB en fp32), por lo que la memoria del verificador es despreciable; el consumo dominante proviene de la politica SmolVLA congelada, del extractor DINOv2 ViT-S/14 y de los tensores de entrada.
- GPU recomendadas: el articulo reporta mediciones en NVIDIA RTX PRO 6000; por tamano, cualquier GPU con suficiente VRAM para SmolVLA y DINOv2 deberia poder ejecutar el verificador, aunque no se publican mediciones en otras GPU.
- GPU de consumo: el verificador en si cabe en cualquier GPU de consumo moderna; la viabilidad del sistema completo depende de la politica base y del extractor de caracteristicas, no del verificador.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; la carga se realiza con `load_verifier` y la puntuacion con `score_candidates` desde `load.py`, sobre PyTorch (dispositivo configurable, `cuda` en el ejemplo).
- Latencia y throughput: 1,05 ± 0,02 ms para K = 5 candidatos y 350,6 ± 1,5 ms por paso de decision completo en RTX PRO 6000.

## Comparativa con modelos similares

No se dispone de comparativas publicadas frente a otros verificadores de tiempo de test para politicas VLA en la informacion proporcionada. La referencia mas directa es la propia politica base sin verificador:

| Sistema | Parametros | Contexto / horizonte | Exito en LIBERO (30 unidades) | Licencia |
|---|---|---|---|---|
| SmolVLA congelado sin verificador | No disponible en la ficha | Fragmentos de 50 pasos, 10 ejecutados | 69,3 ± 2,3 % | No disponible en la ficha |
| SmolVLA + este verificador (K = 5) | 5,03 M (solo verificador) | Fragmentos de 50 pasos, 10 ejecutados | 80,8 ± 1,8 % | Apache 2.0 |

## Limitaciones y advertencias

- La puntuacion no es una probabilidad calibrada de exito: el error de calibracion esperado es 0,092 y solo debe usarse para ordenar candidatos del mismo paso de decision.
- Depende por completo de una politica SmolVLA congelada y de un extractor DINOv2 ViT-S/14; no genera acciones por si mismo.
- El rendimiento se ha medido exclusivamente en el benchmark LIBERO en simulacion; no hay evidencia publicada de transferencia a robots reales.
- La evaluacion por unidad de test tiene una variabilidad de unos 2 puntos porcentuales, por lo que comparaciones con 400 episodios son insuficientes.
- La ganancia es menor en tareas de largo horizonte: en libero_10 la tasa con verificador es del 57,6 %, aun por debajo del 60 %.
- El repositorio ocupa 0,0 GB y el modelo tiene 146 descargas y 2 likes en el momento de la consulta; es un artefacto de investigacion con validacion externa limitada.
- No se especifican idiomas soportados ni cuantizaciones; la entrada de lenguaje son embeddings de SmolVLA, no texto libre.
- Aunque la licencia es Apache 2.0, el uso comercial en robotica real exigiria validar el comportamiento fuera del simulador y revisar las licencias de las dependencias (SmolVLA, DINOv2 y LIBERO).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dow0w/smolvla-libero-test-time-verifier
- Codigo de recogida de datos, entrenamiento y evaluacion: https://github.com/Dowon-Study/recovering-latent-capability-in-frozen-vision-language-action-policies-via-test-time-verification
- Politica base SmolVLA para LIBERO: https://huggingface.co/HuggingFaceVLA/smolvla_libero
- Extractor de caracteristicas visuales: https://huggingface.co/facebook/dinov2-small
- Articulo de referencia: *A Test-Time Verification Model for Robot Manipulation Tasks with Frozen Vision-Language-Action Models* (enlace directo no disponible en la informacion proporcionada)

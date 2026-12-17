# muacha/pi05_core14_poltok-v1_inference

## Resumen

`pi05_core14_poltok-v1_inference` es un paquete de codigo de inferencia publicado por el usuario `muacha` para un modelo de robotica basado en la arquitectura pi05 (openpi, de Physical Intelligence). El repositorio no contiene pesos: proporciona el codigo (`overlay/` y `poltok_v1.py`) que se superpone a una instalacion publica de openpi para ejecutar el checkpoint `muacha/pi05_real_side_core14_t14_ep657_poltok-v1`, que si aloja los pesos. La particularidad del sistema es que anade a la entrada RGB una rama de vision por polarizacion procedente de una camara LUCID Phoenix, con la que el modelo fue entrenado en un montaje concreto ("core14", brazo robotico y mesa).

El modelo resuelve el problema de control robotico de extremo a extremo: recibe una imagen lateral, un estado de 15 dimensiones y una instruccion en lenguaje natural, y devuelve una accion (o un chunk de acciones de 1 segundo). Su relevancia actual es acotada: se trata de un experimento de investigacion sobre si la informacion de polarizacion aporta algo al control, no de un modelo listo para produccion. El propio autor advierte que nunca se ha probado en un robot real y que, en evaluacion offline sobre 450 frames de 20 episodios retenidos, la polarizacion no produce diferencias medibles frente a ejecutar el mismo modelo con la rama de polarizacion desactivada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | pi05 (openpi, Physical Intelligence) con rama adicional de polarizacion (`overlay/models/polar_branch.py`, `siglip.py`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la entrada es una imagen lateral + frame LUCID + estado de 15 dimensiones + prompt; sin ventana de contexto textual declarada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el prompt se da en lenguaje natural; el autor indica "las mismas 14 instrucciones" que en `rgb-v3`, sin especificar idiomas) |
| Licencia | no disponible |
| Formato de pesos | no disponible (los pesos viven en el repo `muacha/pi05_real_side_core14_t14_ep657_poltok-v1`; este repo solo contiene codigo de inferencia) |

## Arquitectura y entrenamiento

El sistema es un modelo de politica (policy) para robotica de la familia pi05, distribuido a traves de la libreria openpi en el commit `215abfb217dbac7d5f1273282331b9b1866c0479`. La entrada combina una imagen de camara lateral (D455/D435if), un estado de 15 dimensiones y un prompt de instruccion, y produce acciones; el chunk de prediccion cubre 1 segundo. Sobre esa base, este paquete anade una rama de polarizacion que consume imagenes de una camara LUCID Phoenix: las cuatro imagenes del polarizador (0, 45, 90 y 135 grados) se combinan en imagenes de Stokes, se desenfocan 1 px a 612 x 512, se deforman (warp) al plano situado 5 cm sobre la base del robot y a la vista de la D435if, se redimensionan a 224 x 112 y se rellenan a 224 x 224. Solo entonces se calculan los tres canales que lee la rama: grado de polarizacion (0 a 1), cos(2 * angulo) y sin(2 * angulo), sin normalizacion adicional. El valor de gris es 0.299 R + 0.587 G + 0.114 B dividido por 255.

En entrenamiento se uso una pose de LUCID por sesion de grabacion y una respuesta de canal de 1.016, 1.018, 0.9566 y 1.0094 para 0, 45, 90 y 135 grados. Los pixeles invalidos (S0 <= 1e-4 o fuera de la imagen) nunca entran en promedios, y los parches de 14 x 14 con menos del 75 % de pixeles validos se enmascaran en todas las capas del encoder de polarizacion y en el modelo de lenguaje. El angulo no se rota: se mide en los ejes propios de la LUCID. No se dispone de datos sobre volumen de entrenamiento, numero de tokens, composicion del dataset ni uso de RLHF o DPO.

## Capacidades

- Generacion de acciones roboticas a partir de imagen, estado y prompt, con chunk de 1 segundo.
- Control multimodal: imagen lateral RGB mas, opcionalmente, un frame LUCID en una de dos formas (composite 2 x 2 uint8 RGB, o imagenes de S0/2, grado de polarizacion y angulo en radianes).
- Funcionamiento degradado: con `"observation/polar_enabled": False` el modelo opera solo con la camara lateral, ya que fue entrenado tambien con muestras sin polarizacion.
- Autotest integrado (`selftest`) que compara la inferencia con el codigo de entrenamiento (tolerancia de 0.4 mm en los frames de prueba).
- Comprobacion de calibracion de camaras (`check`) que superpone la vista LUCID sobre la lateral y verifica que los valores impresos q y u esten cerca de 0.
- Servidor HTTP (`serve`) en el puerto configurable, con el mismo contrato de peticion que `rgb_v3.py` mas el frame LUCID.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision general, audio ni modo de pensamiento.

## Casos de uso

- Control de brazo robotico en laboratorio: el modelo recibe la imagen lateral, el estado de 15 dimensiones y un prompt de una de las 14 instrucciones y devuelve un chunk de acciones de 1 segundo. Es adecuado para experimentos de imitacion en un montaje fijo ("core14"), no para entornos cambiantes.
- Investigacion sobre vision por polarizacion en robotica: permite comparar, con el mismo checkpoint, el rendimiento con y sin la rama de polarizacion (`observation/polar_enabled`), lo que sirve para estudiar si la informacion de polarizacion aporta senal en tareas de manipulacion.
- Validacion de calibracion de camaras polarimetricas: el subcomando `check` genera una imagen superpuesta (vista lateral, LUCID y grado de polarizacion) que permite detectar desalineaciones de pose o ganancias de canal mal aplicadas antes de lanzar rollouts.
- Reproduccion de resultados de un checkpoint concreto: el paquete fija el commit de openpi y el procedimiento de descarga, lo que permite reproducir la inferencia de `pi05_real_side_core14_t14_ep657_poltok-v1` en un A100.
- Evaluacion offline de politicas: sobre frames guardados de episodios retenidos se pueden medir errores de posicion (3.29 cm de media en el chunk de 1 s) y acierto de comando de pinza (94.9 %), como paso previo a pruebas en robot.
- Integracion en un pipeline de robotica con servidor HTTP: el subcomando `serve` expone un endpoint que acepta el frame lateral, el estado, el prompt y el frame LUCID, lo que facilita conectar el modelo a un bucle de control externo.
- Pruebas de seguridad en primeras puestas en marcha: aunque el autor no lo recomienda para produccion, el flujo descrito (rollouts lentos, limites de fuerza activados, boton de parada a mano) sirve como protocolo de validacion inicial.

## Benchmarks y rendimiento

Evaluacion offline sobre 450 frames de 20 episodios retenidos, una muestra por frame, con el mismo modelo:

| Metrica | RGB + polarizacion | Mismo modelo, polarizacion desactivada |
|---|---|---|
| Error de posicion, media sobre el chunk de 1 s | 3.29 cm | 3.30 cm |
| Error de posicion tras 1 s | 4.34 cm | 4.34 cm |
| Comando de pinza correcto | 94.9 % | 95.1 % |

El codigo `poltok_v1.py` coincide con el codigo de entrenamiento con una tolerancia de 0.4 mm en estos frames. El autor indica que, offline, la polarizacion no produce una diferencia medible y que estas cifras no indican la tasa de exito de tareas. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: unos 16 GB libres en GPU NVIDIA, segun el autor; se recomienda exportar `XLA_PYTHON_CLIENT_MEM_FRACTION=0.5`.
- Disco: unos 14 GB para los pesos del checkpoint `muacha/pi05_real_side_core14_t14_ep657_poltok-v1`.
- GPU probada: NVIDIA A100 unicamente. No hay datos de rendimiento en otras GPU.
- Cabe en GPU de consumo: no disponible (no se documenta prueba en RTX 4090 ni similares; los 16 GB de VRAM sugeridos dejarian fuera tarjetas de 12 GB o menos).
- Despliegue: el flujo oficial es openpi con `uv` (clon del repositorio en el commit indicado, `uv sync`, `uv pip install -e .`) y ejecucion de `poltok_v1.py` en su propio proceso, sin compartir proceso con `rgb_v3.py`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia: aproximadamente 0.15 s por peticion en A100, medido con grabaciones de Triton e imagenes sinteticas. No se ha procesado ningun frame real de la camara Phoenix.
- Nota de acceso: el repositorio de codigo de inferencia esta marcado como privado en la model card ("needs a login with access"), por lo que la descarga requiere credenciales con permiso.

## Comparativa con modelos similares

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoria. Como referencia cualitativa, el propio autor menciona `rgb-v3` (el modelo base de openpi sin rama de polarizacion, con el mismo contrato de peticion y las mismas 14 instrucciones) y el checkpoint `pi05_real_side_core14_t14_ep657_poltok-v1` (los pesos que este paquete ejecuta). No hay informacion sobre otros modelos pi05 comparables, sus parametros, contexto o licencias.

## Limitaciones y advertencias

- El autor advierte explicitamente de que el modelo no se ha probado en un robot real y recomienda lanzar los primeros rollouts despacio, con limites de fuerza activados y con el boton de parada a mano.
- En evaluacion offline la rama de polarizacion no aporta mejora medible (3.29 cm frente a 3.30 cm; 94.9 % frente a 95.1 % de acierto de pinza), por lo que su utilidad practica no esta demostrada.
- No se ha procesado ningun frame real de la camara Phoenix: las pruebas se hicieron con grabaciones de Triton e imagenes sinteticas.
- La calibracion `lucid_phoenix_20261216.json` tiene una `angle_response` provisional, medida sobre la pared y no sobre un difusor; si la camara se ha movido desde el 16 de diciembre de 2026 hay que introducir una pose nueva.
- La camara Phoenix esta girada solo unos 2 a 3 grados respecto a las poses de entrenamiento; el servidor avisa por encima de 5 grados, pero no corrige la rotacion.
- El repositorio de inferencia esta marcado como privado y requiere inicio de sesion con acceso; la licencia no esta disponible, por lo que no se puede confirmar el uso comercial.
- El codigo `overlay/` proviene de un repositorio privado (`polar-pi05`) y el autor pide no publicarlo.
- No hay datos sobre sesgos, idiomas soportados, riesgos de alucinacion (el modelo genera acciones, no texto libre) ni sobre el comportamiento fuera del montaje "core14" para el que fue entrenado.
- El modelo debe ejecutarse en su propio proceso y no junto a `rgb_v3.py`; no se modifica openpi en disco, lo que limita el aislamiento entre ejecuciones.

## Enlaces

- Repositorio de inferencia: https://huggingface.co/muacha/pi05_core14_poltok-v1_inference
- Checkpoint con los pesos: https://huggingface.co/muacha/pi05_real_side_core14_t14_ep657_poltok-v1
- Repositorio openpi (Physical Intelligence): https://github.com/Physical-Intelligence/openpi
- Commit de openpi requerido: https://github.com/Physical-Intelligence/openpi/tree/215abfb217dbac7d5f1273282331b9b1866c0479

# anatolicvs/film-to-robot

## Resumen

Film to robot es un paquete de artefactos (no un modelo generativo de lenguaje entrenado) publicado por el usuario anatolicvs en Hugging Face bajo el identificador `anatolicvs/film-to-robot`. Contiene los ficheros de un cuaderno de Jupyter que convierte grabaciones de movil de objetos de cocina en un gemelo digital simulado: cada objeto recibe una forma, un peso estimado y una representacion de apariencia mediante 3D Gaussian Splatting, y un robot simulado (el Stanford TidyBot del conjunto MuJoCo Menagerie) ejecuta ordenes en lenguaje natural dentro de un entorno de cocina reconstruido.

El objetivo es un pipeline real2sim que elimina la necesidad de modelado manual: tres videos de movil de unos 13 segundos (lata de Coca-Cola, vaso y pera, procedentes del conjunto WildRGB-D de Xia et al., CVPR 2024) y una reconstruccion de cocina de 1.131.570 gaussianas 3D entrenada sobre 4.470 fotos del conjunto Eyeful Tower de Meta. Sobre ese gemelo se ejecuta aprendizaje por imitacion y se evalua el cumplimiento de ordenes.

Su relevancia actual es metodologica: demuestra un flujo completo de captura con consumidor, reconstruccion 3D gaussiana, simulacion fisica en MuJoCo y control por instrucciones, con resultados medidos y publicados (99 de 100 tareas nuevas resueltas, 73 de 84 ordenes de lenguaje comprendidas, 28,6 dB de PSNR en ocho fotos no vistas) y con todas las limitaciones explicitadas. El repositorio ocupa 0,4 GB y no registra descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es una red neuronal unica: pipeline de reconstruccion 3D con 3D Gaussian Splatting (1.131.570 gaussianas para la cocina) mas simulacion fisica en MuJoCo y control por imitacion |
| Parametros totales | No disponible (el repositorio almacena escenas, mallas y puntos gaussianos, no pesos de un transformer) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible (la entrada es una orden de texto corta; no se especifica ventana) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible; las ordenes de ejemplo y el examen de lenguaje (`talks.json`) estan en ingles |
| Licencia | Mixta: `film_*.mp4` y `phone_check.npz` MIT (WildRGB-D); `kitchen.safetensors` y `kitchen_check*` MIT (Eyeful Tower de Meta); `robot/` MIT en la base, BSD en el brazo Kinova y BSD en la mano Robotiq; `talks.json`, `evidence.json`, `evidence/`, `live.webp` y `programs/` Apache-2.0 |
| Formato de pesos | `safetensors` (escena gaussiana `kitchen.safetensors`), `npz`, `json`, `mp4` y ficheros de malla del robot en `robot/` |

## Arquitectura y entrenamiento

El sistema se organiza en cuatro etapas. Primero, reconstruccion de objetos a partir de video de movil: las trayectorias de camara y la lente vienen dadas por el conjunto WildRGB-D y se usan solo como comprobacion. Segundo, representacion de la escena de cocina como 3D Gaussian Splatting: el fichero `kitchen.safetensors` almacena cuatro tablas con 1.131.570 gaussianas, donde `place` da posiciones en metros con el eje z hacia arriba, `axes` es una matriz 3x3 con los tres semiejes de cada gaussiana, y `colour` y `solid` (opacidad) se guardan como bytes que hay que dividir entre 255. Tercero, construccion del gemelo fisico: cada objeto recibe una malla, una masa estimada y un valor de friccion, y se inserta en MuJoCo junto al robot TidyBot. Cuarto, ejecucion de ordenes: un modelo de lenguaje traduce la instruccion a una secuencia de acciones que el robot simulado lleva a cabo en tiempo real.

No se documenta el numero de tokens, la composicion del conjunto de entrenamiento ni el uso de RLHF o DPO, porque el artefacto no es un modelo de lenguaje entrenado aqui. La innovacion tecnica destacable es la combinacion de Gaussian Splatting con simulacion fisica para obtener un gemelo digital utilizable por un politicas de imitacion, con una evaluacion en dos ejes: tareas fisicas con el objeto desplazado en cada intento y comprension de ordenes generadas por un modelo de lenguaje en 28 roles de persona distintas. Todos los resultados provienen del simulador; ningun robot real se movio.

## Capacidades

- Reconstruccion 3D de objetos de cocina a partir de video de movil (lata, vaso, pera y otros) con forma, peso estimado y apariencia gaussiana.
- Renderizado fotorrealista de la escena mediante 3D Gaussian Splatting, con 28,6 dB de PSNR en ocho fotos no vistas durante el entrenamiento.
- Simulacion fisica de manipulacion en MuJoCo con el robot Stanford TidyBot, incluyendo agarre por friccion.
- Comprension de ordenes en lenguaje natural: 73 de 84 ordenes correctas generadas por un modelo de lenguaje en 28 roles de persona.
- Ejecucion de tareas de recogida y colocacion en tiempo real dentro de la simulacion: 99 de 100 tareas nuevas resueltas, con el objeto a mover desplazado en cada intento.
- Acepta material propio: el cuaderno admite una grabacion de movil nueva del usuario.
- Soporte de tool calling, agentes multi-paso, razonamiento matematico, vision general, audio y modo de pensamiento: no disponibles o no documentados (las capacidades anteriores son las unicas descritas en la model card).

## Casos de uso

- Generacion de gemelos digitales de cocinas y objetos cotidianos para laboratorios de robotica: el pipeline convierte tres videos de 13 segundos y una reconstruccion gaussiana en una escena simulable, lo que permite disponer de entornos de entrenamiento sin escaneres dedicados.
- Entrenamiento y evaluacion de politicas de imitacion en simulacion: el robot TidyBot ejecuta tareas de recogida y colocacion sobre escenas generadas, con 99 de 100 tareas nuevas resueltas, lo que sirve como banco de pruebas reproducible antes de transferir a hardware.
- Evaluacion de interfaces lenguaje-accion: el fichero `talks.json` contiene 28 conversaciones con tres ordenes cada una y su significado, util para medir la tasa de comprension de un interprete de ordenes (73 de 84 en este caso).
- Validacion de reconstrucciones 3D para vision por computador: el conjunto `kitchen_check/` con ocho fotos no vistas y sus camaras permite calcular PSNR de forma objetiva (28,6 dB) frente a otras representaciones como NeRF o mallas texturizadas.
- Prototipado de asistentes domesticos con restricciones de fisica: la estimacion de pesos y friccion, aunque aproximada, permite estudiar agarres fallidos y limites de carga en un entorno sin riesgo.
- Docencia y demostraciones de real2sim2real: el cuaderno y los datos asociados constituyen un ejemplo completo y ejecutable, con visor en vivo (`live.webp` muestra la ventana del cuaderno acelerada tres veces) para explicar el ciclo captura-reconstruccion-simulacion-control.
- Comparacion de motores y herramientas de simulacion: el directorio `programs/` contiene pruebas del gemelo en otros simuladores y comparaciones entre herramientas, reutilizable como referencia metodologica.

## Benchmarks y rendimiento

| Metrica | Resultado | Condiciones |
|---|---|---|
| Exito en tareas nuevas | 99 de 100 | Simulador; en cada tarea se desplaza el objeto que el robot debe recoger |
| Comprension de ordenes de lenguaje | 73 de 84 | Ordenes generadas por un modelo de lenguaje en 28 roles de persona |
| Calidad de reconstruccion de la cocina | 28,6 dB PSNR | Ocho fotos no vistas durante el entrenamiento, con sus camaras |

No se han publicado resultados de benchmarks en la informacion disponible mas alla de estas tres cifras. No hay datos de MMLU, HumanEval, GSM8K ni comparaciones numericas con otros sistemas.

## Requisitos de hardware

- VRAM estimada: el cuaderno necesita una GPU con 15 GB de memoria, segun la model card; es la unica cifra oficial.
- GPU recomendadas: no disponible. Con 15 GB de requisito encajan tarjetas de gama profesional (A100, H100, L40S) y, en consumidor, RTX 4080/4090 con 16 GB o mas; las de 12 GB no cumplen el requisito declarado.
- Cabe en GPU de consumidor: si, en modelos con al menos 15-16 GB de VRAM; no se documenta soporte en tarjetas de 8-12 GB.
- Opciones de despliegue: cuaderno de Jupyter (cuaderno de `real2sim2real` en el repositorio `anatolicvs/intelligentmachinevision`), que descarga los ficheros automaticamente; simulacion con MuJoCo y renderizado gaussiano con PyTorch. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este artefacto.
- Latencia y throughput: no disponibles. La model card indica que el robot ejecuta las ordenes en tiempo real y que el video `live.webp` se muestra acelerado tres veces, pero no aporta cifras de FPS ni de latencia.
- Repositorio: 0,4 GB de almacenamiento, mas el espacio adicional de Python, PyTorch, MuJoCo y dependencias del cuaderno.

## Comparativa con modelos similares

| Sistema | Tipo | Escala | Contexto | Resultado publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Film to robot (anatolicvs) | Pipeline real2sim con 3DGS y MuJoCo | 1.131.570 gaussianas; 3 objetos de video; 4.470 fotos de entrenamiento | Ordenes cortas | 99/100 tareas, 73/84 ordenes, 28,6 dB PSNR | Mixta (MIT, BSD, Apache-2.0) | Hugging Face y GitHub, 0 descargas |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la informacion proporcionada de otros sistemas directamente comparables en este mismo formato (pipeline real2sim con gemelo gaussiano y robot simulado), por lo que no se ofrece una comparacion cuantitativa.

## Limitaciones y advertencias

- Todos los resultados provienen del simulador: no se ha validado la transferencia a un robot real ni el rendimiento con camaras y objetos fuera de las condiciones de WildRGB-D y Eyeful Tower.
- El robot solo conoce los objetos presentes en el video y solo los sujeta por friccion; los agarres dependen de una friccion estimada, no medida.
- Los pesos de los objetos los adivino un modelo de lenguaje a partir de fotos, de modo que las magnitudes fisicas de la simulacion son aproximadas.
- Las tazas son solidas por dentro y las puertas y cajones permanecen cerrados, lo que restringe la manipulacion de contenedores y articulaciones.
- La estimacion de masa y friccion provoca posibles discrepancias entre la simulacion y la realidad; cualquier uso en produccion requiere recalibracion.
- Las ordenes del examen de lenguaje estan en ingles y se generaron con un modelo de lenguaje; no hay evaluacion con usuarios humanos reales ni en otros idiomas.
- La licencia es mixta y por componentes: debe revisarse cada fichero (MIT en los datos de WildRGB-D y Eyeful Tower, MIT/BSD en el robot, Apache-2.0 en los datos y programas propios) antes de un uso comercial o de redistribucion.
- El numero de descargas registradas es 0 y el modelo se publico el 24 de diciembre de 2026, por lo que no existe aun validacion independiente de los resultados publicados por el autor.
- No hay datos sobre sesgos, alucinacion o comportamiento fuera de dominio porque el artefacto no es un modelo generativo de texto.

## Enlaces

- Hugging Face: https://huggingface.co/anatolicvs/film-to-robot
- Repositorio del cuaderno (carpeta `real2sim2real`): https://github.com/anatolicvs/intelligentmachinevision/tree/main/real2sim2real
- Licencias detalladas en la model card: https://huggingface.co/anatolicvs/film-to-robot/blob/main/README.md#licenses
- Imagen de demostracion: https://huggingface.co/anatolicvs/film-to-robot/blob/main/live.webp
- Conjunto WildRGB-D (Xia et al., CVPR 2024) y ficheros de licencia `LICENSE-WildRGB-D` en el propio repositorio
- Conjunto Eyeful Tower (Meta) y fichero de licencia `LICENSE-EyefulTower` en el propio repositorio
- MuJoCo Menagerie (robot Stanford TidyBot): incluido en el directorio `robot/` del repositorio

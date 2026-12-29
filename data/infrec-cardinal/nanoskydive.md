# InfRec-Cardinal/NanoSkyDive

## Resumen

NanoSkyDive es un experimento reproducible de Cardinal AI Lab que investiga si un controlador puede seguir un objetivo hablado, verlo moverse en pantalla y detener sus clics cuando la accion ya se ha ejecutado. El nucleo es un checkpoint de politica de accion de muy pequeno tamano (22.578 parametros, GRU de PyTorch) que recibe caracteristicas de audio mono a 16 kHz, cuatro regiones RGB del fotograma actual y la accion previa entregada; su salida es esperar o hacer clic en una de cuatro ubicaciones.

El problema que aborda es el de la accion guiada por voz en entornos visuales interactivos (computer-use y robotica), sin transcripcion explicita en la red. El repositorio no contiene solo los pesos: la descarga incluye el runtime de computer-use NanoSkyDive, adaptadores de robot y un puente opcional de enrutado con RedBird-2B. La version documentada es v0.6.1.

Es relevante ahora porque explora, con un presupuesto minimo de parametros y un conjunto sintetico controlado, la combinacion de audio-visual multimodal, toma de decisiones de accion y enrutado de modelos, un patron creciente en agentes de computer-use. Los resultados se limitan a una tarea sintetica restringida: elegir entre una baldosa roja o azul segun un color hablado en ingles, con seis voces vistas en entrenamiento y doce disenos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GRU de PyTorch (politica de accion) |
| Parametros totales | 22.578 |
| Parametros activos | No es MoE; no disponible |
| Longitud de contexto | No disponible (entrada basada en caracteristicas de audio, cuatro regiones RGB y accion previa) |
| Tipos de cuantizacion | No disponible (pesos nativos en PyTorch, `native/colors.pt`) |
| Idiomas soportados | Ingles (en) y chino (zh); la tarea del checkpoint usa objetivos hablados en ingles |
| Licencia | MIT |
| Formato de pesos | PyTorch (`colors.pt`); el runtime usa acciones JSON en streaming |

## Arquitectura y entrenamiento

El checkpoint es una GRU de PyTorch con 22.578 parametros que recibe caracteristicas derivadas de audio mono crudo a 16 kHz, cuatro regiones RGB extraidas del fotograma actual y la accion previa entregada. Predice una de dos decisiones: esperar o hacer clic en una de cuatro ubicaciones. No entra ninguna transcripcion en la red; el modelo debe asociar la senal acustica del color con la region visual correspondiente.

El entrenamiento se hizo sobre una repeticion sintetica que combina seis voces vistas durante el entrenamiento (a una velocidad de habla no vista, held-out) con doce disenos de interfaz. El autor informa de comportamiento esperado en 144/144 pares para cada uno de estos cuatro casos: silencio, seleccion por palabra, objetivo desplazado y clic ya entregado. No se incluyen grabaciones de entrenamiento en el repositorio y no se documentan datos de RLHF o DPO. El runtime del repositorio, escrito en Node y Python, anade enrutado opcional con RedBird-2B para clasificar backends de accion compatibles a partir de un objetivo y una captura de pantalla.

## Capacidades

- Seleccion de accion por color hablado: elige baldosa roja o azul a partir de audio mono a 16 kHz sin transcripcion intermedia.
- Control audio-visual multimodal: integra cuatro regiones RGB del fotograma actual y la accion previa para seguir el estado de la interfaz.
- Gestion del objetivo entregado: detecta cuando un clic ya se ha producido y deja de clicar (comportamiento verificado en el caso "delivered click").
- Espera y abstencion: predice "wait" ante silencio o ausencia de objetivo.
- Integracion con enrutado de modelos: el puente opcional con RedBird-2B ordena backends de accion compatibles localmente a partir de un objetivo y una captura de pantalla.
- Runtime de computer-use en Chromium y adaptadores de robot incluidos en la distribucion.
- Tarea estadistica de clasificacion de acciones; no es un modelo generativo de texto.

## Casos de uso

- Demostracion de politica de accion guiada por voz: usar el checkpoint para validar que un controlador de un solo pequeno modelo sigue instrucciones habladas de color y se detiene al completar la accion, dentro del entorno sintetico reproducible del repositorio.
- Automatizacion de tareas repetitivas de escritorio en un corpus controlado: retomar la tarea offline de elegir una de cuatro regiones segun un audio de color, probando el runtime `npm run demo:arm` con controlador scriptado.
- Investigacion en agentes de computer-use: emplear el checkpoint como banco de pruebas de bajo coste para estudiar fusion de audio y vision sin transcripcion, con conjuntos de 12 disenos y 6 voces.
- Integracion en el puente de enrutado: combinar RedBird-2B con el runtime para ordenar backends de accion y decidir cual ejecuta una tarea a partir de objetivo y captura de pantalla.
- Simulacion de robot: ejecutar los adaptadores de robot del repositorio para demostrar la cadena entrada audio+vision, salida accion, con el brazo simulado interactivo del Space.
- Validacion reproducible en CI: lanzar `python -m unittest discover -s native -v` y `npm run bench:cua` para comprobar entrega de acciones y rendimiento del runtime en Chromium.

## Benchmarks y rendimiento

| Prueba | Resultado | Entorno |
|---|---|---|
| Silencio | 144/144 | Repeticion sintetica (6 voces, 12 disenos) |
| Seleccion por palabra | 144/144 | Repeticion sintetica |
| Objetivo desplazado | 144/144 | Repeticion sintetica |
| Clic ya entregado | 144/144 | Repeticion sintetica |

No se han publicado resultados de benchmarks en la informacion disponible sobre MMLU, HumanEval, GSM8K ni sobre vello estandarizado de computer-use o robotica.

## Requisitos de hardware

- VRAM: no disponible; el checkpoint tiene 22.578 parametros (pesos del orden de decenas de microbytes) y cabe en CPU, por lo que la VRAM apenas es un factor.
- GPU recomendadas: no disponible; no se requieren GPU para la inferencia del checkpoint nativo.
- Consumer GPU: cabe en cualquier GPU de consumo e incluso en CPU, si bien los requisitos del runtime de Chromium y Playwright dependen del entorno (Python 3.11+, Node 22.19+).
- Opciones de despliegue: pesos PyTorch con `native/colors.pt`, runtime Node con Playwright/Chromium en navegador, y ejecucion local con `npm run demo:native -- --wav /path/to/blue.wav`; no se documenta vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se proporcionan numeros; el repositorio documenta un bancos de pruebas (`npm run bench:cua`) para medir frame scheduling, acciones JSON en streaming, reutilizacion de imagen de escritorio e inferencia local de RedBird.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria con parametros, contexto, rendimiento, licencia y disponibilidad verificables.

## Limitaciones y advertencias

- Resultados limitados a una tarea sintetica restringida: elegir entre baldosa roja y azul a partir de un color hablado en ingles.
- El habla humana real no esta verificada; solo se han probado seis voces vistas en entrenamiento a una velocidad de habla no vista.
- Paginas web ajenas al conjunto sintetico y rendimiento en hardware real no verificados.
- No se incluyen grabaciones de entrenamiento en el repositorio.
- El checkpoint nativo no es un generador de texto ni un modelo de lenguaje; es una politica de accion de dos acciones sobre cuatro ubicaciones.
- El checkpoint principal usa objetivo hablado en ingles; el runtime y la documentacion soportan ingles y chino.
- El checkpoint se distribuye bajo licencia MIT; RedBird-2B es una descarga separada con su propia licencia comunitaria, cuyas restricciones comerciales no se detallan en la informacion disponible.
- La simulacion del brazo en el Space usa un controlador scriptado, no la politica aprendida; la politica aprendida solo se ejercita con `npm run test:duplex` en macOS con palabras sintetizadas.
- Riesgo de alucinacion no aplicable como en un LLM, pero el modelo puede confundir regiones visuales o disparar falsos clics en escenarios fuera de su distribucion sintetica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/InfRec-Cardinal/NanoSkyDive
- Space de simulacion del brazo: https://huggingface.co/spaces/InfRec-Cardinal/NanoSkyDive
- Codigo fuente y releases: https://github.com/InfRec-Cardinal/NanoSkyDive
- Documentacion en chino (`README.zh-CN.md`): https://huggingface.co/InfRec-Cardinal/NanoSkyDive/blob/main/README.zh-CN.md
- Guia de benchmark: https://github.com/InfRec-Cardinal/NanoSkyDive/blob/main/docs/performance.md
- Guia de configuracion de RedBird-2B: https://github.com/InfRec-Cardinal/NanoSkyDive/blob/main/docs/redbird.md
- RedBird-2B: https://huggingface.co/InfRec-Cardinal/RedBird-2B
- Codigo de arquitectura y entrenamiento: `native/policy.py`, `native/train.py`, `native/README.md` (rutas dentro del repositorio)
- Pesos nativos: `native/colors.pt` (ruta dentro del repositorio)

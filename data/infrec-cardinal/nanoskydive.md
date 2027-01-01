# InfRec-Cardinal/NanoSkyDive

## Resumen

NanoSkyDive es un proyecto de InfRec-Cardinal (Cardinal AI Lab) publicado en Hugging Face bajo el pipeline `robotics`. Combina dos piezas: un checkpoint de politica de accion de apenas 22.578 parametros, una GRU de PyTorch que decide entre esperar o hacer clic en una de cuatro posiciones a partir de audio mono de 16 kHz y cuatro regiones RGB del frame actual, y un runtime de computer-use completo con adaptadores de robot, simulacion de brazo en Chromium y un puente opcional de enrutado (RedB).

El modelo resuelve una pregunta concreta y acotada: si un controlador puede atender un objetivo pronunciado en voz alta, verlo moverse y dejar de hacer clic una vez entregado. La tarea evaluada es elegir entre una baldosa roja y una azul segun el color pronunciado en ingles, sin transcripcion alguna que entre en la red: el audio crudo alimenta la GRU. La version v0.7.1 reporta 12/12 episodios correctos y 24 clics correctos en una pagina Chromium de dos botones con seis voces sinteticas y dos colores.

Es relevante ahora por su enfoque: modelos de decenas de miles de parametros para politicas de accion, con el runtime y los scripts de reproduccion incluidos, frente a la tendencia de usar VLM de miles de millones de parametros para computer-use. No obstante, el alcance experimental es muy limitado (tarea sintetica, repo de 0,0 GB) y no hay evidencia de rendimiento con voz humana ni con sitios reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GRU de PyTorch (red recurrente) sobre features de audio, vision y accion previa |
| Parametros totales | 22.578 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos nativos en PyTorch, `native/colors.pt`) |
| Idiomas soportados | Ingles y chino (segun metadatos); la tarea de politica evaluada usa colores hablados en ingles |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pt`); el resto del repositorio son scripts y runtime en Node/Python |

## Arquitectura y entrenamiento

La politica es una GRU de 22.578 parametros que recibe tres entradas: features extraidas de audio crudo mono a 16 kHz, cuatro regiones RGB del frame actual y la ultima accion entregada. Su salida es discreta: esperar o hacer clic en una de cuatro localizaciones. No hay modulo de reconocimiento de voz ni transcripcion intermedia; el audio entra directamente como features a la red.

El entrenamiento se hizo sobre un conjunto sintetico con seis voces vistas en entrenamiento a una velocidad de habla reservada, combinadas con doce layouts. Los resultados reportados cubren silencio, seleccion de palabra, objetivo movido y clic entregado (144/144 pares por condicion). No se incluyen grabaciones de entrenamiento en el repositorio y no se documenta numero de tokens, composicion del dataset ni uso de RLHF o DPO, algo coherente con una politica pequena supervisada. El repositorio acompania el checkpoint con el runtime de computer-use, adaptadores de robot y, como pieza separada, el router RedB (descarga independiente con su propia licencia).

## Capacidades

- Politica de accion audio-visual: decide esperar o hacer clic en cuatro localizaciones combinando audio de 16 kHz y regiones RGB del frame.
- Computer-use en navegador: el runtime incluye control de Chromium via Playwright con simulacion de brazo.
- Audio-visual sin transcripcion: el audio crudo se usa directamente como entrada de la GRU.
- Control de robot: adaptadores y driver de robot simulado para mover un bloque.
- Enrutado de modelos: puente opcional con RedB, router que ordena backends de accion compatibles a partir de un objetivo y una captura de pantalla.
- Heuristicas dinamicas (v0.7.0): System 2 crea, revisa y retira reglas; System 1 selecciona un System 0 compatible en cada paso y recurre al router cuando no hay coincidencia.
- Multilingue: metadatos en ingles y chino; la tarea de politica evaluada es en ingles.
- Tool calling / function calling: no disponible como capacidad documentada del modelo.
- Razonamiento multi-paso y agentes: el sistema lo cubre a nivel de runtime (planner Qwen3-VL-2B local en las pruebas), no en el checkpoint de 22.578 parametros.

## Casos de uso

- Prototipado de politicas de accion ultraligeras: el checkpoint demuestra que una GRU de 22.578 parametros puede integrar audio y vision para una decision discreta; sirve como linea base reproducible para investigar computer-use sin VLM.
- Control por voz en interfaces sinteticas: seleccionar un boton o baldosa a partir de un color o palabra pronunciada en un entorno controlado, con el runtime de Chromium incluido.
- Simulacion de brazo robotico: los adaptadores y `npm run demo:arm` permiten mover un bloque en simulacion antes de portar la politica a hardware.
- Enrutado de backends de accion: con RedB como puente opcional, ordenar controladores compatibles segun objetivo y captura, util en entornos con varios ejecutores disponibles.
- Evaluacion de heuristicas dinamicas: el modo `--heuristics` permite probar ciclos de System 2 creando y retirando reglas mientras System 1 las aplica paso a paso.
- Docencia y reproduccion: scripts de test (`npm run test:handoff`, `npm run test:planner -- MODEL`, `npm run bench:cua`) permiten verificar latencia de clics, seguimiento de puntero y reproduccion de resultados sin infraestructura.

## Benchmarks y rendimiento

| Prueba | Resultado reportado |
|---|---|
| Handoff v0.7.1 (pagina Chromium de dos botones, 6 voces sinteticas, 2 colores) | 12/12 episodios, 24 clics correctos |
| Replay sintetico (6 voces vistas, velocidad reservada, 12 layouts) | 144/144 pares en silencio, seleccion de palabra, objetivo movido y clic entregado |
| MiniWoB++ (v0.6.3, tres runtimes con modelo de vision compartido) | 16/21 episodios cada uno |
| Planner Qwen3-VL-2B local (v0.7.1) | Reglas funcionales para ambos objetivos moviles |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las cifras anteriores son pruebas internas del proyecto con tarea sintetica.

## Requisitos de hardware

- VRAM para inferencia: practicamente nula; la GRU tiene 22.578 parametros (decenas de KB en `native/colors.pt`). El consumo dominante es Chromium con Playwright y, si se usa, el planner local Qwen3-VL-2B.
- GPU recomendadas: no se documentan. Por tamano, cualquier CPU es suficiente para el checkpoint; para Qwen3-VL-2B conviene una GPU con 8-12 GB de VRAM.
- GPU de consumo: cabe en cualquier GPU de consumo e incluso en Raspberry Pi para el checkpoint; el limite es el navegador y el planner.
- Despliegue: inferencia nativa con Python 3.11+ y `native/requirements.txt`; runtime en Node 22.19+ con Playwright y Chromium. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: el repositorio incluye benchmarks de `bench:cua` (planificacion de frames, JSON en streaming, reutilizacion de imagenes, inferencia local de RedB) pero no se publican cifras concretas en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NanoSkyDive (politica) | 22.578 | no disponible | 12/12 handoff; 144/144 replay | MIT | Hugging Face + GitHub |
| RedB v0.1-2B (router del mismo proyecto) | 2B (por nombre) | no disponible | no disponible | Licencia comunitaria propia | Hugging Face |
| MiniSkydive / FlashCUA (mismo runtime, modelo de vision compartido) | no disponible | no disponible | 16/21 MiniWoB++ (v0.6.3) | no disponible | GitHub del proyecto |
| Qwen3-VL-2B (planner usado en las pruebas) | 2B | no disponible | reglas funcionales en objetivos moviles | no disponible | descarga local |

## Limitaciones y advertencias

- Alcance experimental: la tarea evaluada es elegir entre rojo y azul en una pagina sintetica de dos botones; no hay evidencia con sitios web reales.
- Voz humana: el replay usa seis voces sinteticas vistas en entrenamiento a una velocidad de habla reservada; el habla humana no esta verificada.
- Rendimiento en hardware: no se documentan metricas de latencia ni throughput reales; los resultados son de simulacion.
- Sin transcripcion intermedia: la red consume audio crudo, lo que limita la interpretabilidad y hace que el vocabulario efectivo sea muy reducido (colores).
- Riesgo de alucinacion/accion erronea: al ser una politica generativa discretizada sobre estados visuales, puede producir clics incorrectos fuera de la distribucion de los 12 layouts de entrenamiento.
- Licencia: MIT para el checkpoint; el componente RedB es una descarga separada con su propia licencia comunitaria, a revisar antes de uso comercial.
- No incluye grabaciones de entrenamiento, lo que dificulta auditar sesgos y composicion del dataset.
- Idiomas: metadatos en ingles y chino, pero la unica tarea evaluada es en ingles; el soporte efectivo de chino no esta verificado.
- Madurez: proyecto en version v0.7.1 con cambios frecuentes de arquitectura del runtime (renombrado del router, introduccion de heuristicas); la API interna puede cambiar.

## Enlaces

- Hugging Face: https://huggingface.co/InfRec-Cardinal/NanoSkyDive
- Demo de simulacion del brazo: https://huggingface.co/spaces/InfRec-Cardinal/NanoSkyDive
- Repositorio fuente y releases: https://github.com/InfRec-Cardinal/NanoSkyDive
- README en chino: https://huggingface.co/InfRec-Cardinal/NanoSkyDive/blob/main/README.zh-CN.md
- Documentacion de heuristicas y checks de handoff: https://github.com/InfRec-Cardinal/NanoSkyDive/blob/main/docs/heuristics.md
- Comparativa de runtimes: https://github.com/InfRec-Cardinal/NanoSkyDive/blob/main/docs/comparison.md
- Documentacion de RedB: https://github.com/InfRec-Cardinal/NanoSkyDive/blob/main/docs/redb.md
- Guia de rendimiento: https://github.com/InfRec-Cardinal/NanoSkyDive/blob/main/docs/performance.md
- Router RedB v0.1-2B: https://huggingface.co/InfRec-Cardinal/RedB-v0.1-2B
- Pesos nativos: https://huggingface.co/InfRec-Cardinal/NanoSkyDive/blob/main/native/colors.pt
- Arquitectura: https://huggingface.co/InfRec-Cardinal/NanoSkyDive/blob/main/native/policy.py
- Entrenamiento: https://huggingface.co/InfRec-Cardinal/NanoSkyDive/blob/main/native/train.py
- Model card nativa y limitaciones: https://huggingface.co/InfRec-Cardinal/NanoSkyDive/blob/main/native/README.md

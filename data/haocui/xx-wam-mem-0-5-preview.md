# haocui/xx-wam-mem-0.5-preview

## Resumen
EffectWAM Large (s020000) es un modelo de mundo-accion (world-action model) de 26.700 millones de parametros desarrollado por iFLYTEK y LindenBot, publicado en el Hub bajo el repositorio `haocui/xx-wam-mem-0.5-preview` y respaldado por el informe tecnico arXiv:2611.32053. El modelo aborda el control robotico de proposito general: a partir de observaciones RGB y del estado cartesiano bimanual, genera acciones absolutas EE16 para un brazo ARX X5 en el simulador RoboDojo, integrando ademas memoria de largo horizonte en la politica de accion.

La relevancia del lanzamiento radica en que es una de las pocas politicas abiertas de escala 26B con evaluacion oficial y reproducible en el ranking RoboDojo Sim, con 42 tareas, tres semillas y 6.300 episodios publicados. Su arquitectura combina un codificador de instruccion e imagen RynnBrain-8B ejecutado en CPU, que procesa la primera imagen de la camara de cabeza y el enunciado de la tarea, con una politica de accion en GPU que consume observaciones RGB y estado bimanual de forma continua, con un horizonte de prediccion de 32 pasos y un intervalo de replanificacion de 16.

Se distribuye en formato safetensors con un tamano de repositorio de 234,1 GB, incluye dos exportaciones de politica, estadisticas del conjunto de datos, un manifiesto de modelo, los activos de inferencia de Wan y el componente RynnBrain. La licencia y los idiomas no estan declarados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | World-action model con codificador de vision-lenguaje RynnBrain-8B (CPU) y politica de accion en GPU |
| Parametros totales | 26.700 millones (26.7B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible; horizonte de prediccion de 32 pasos y stride de historial de 25 |
| Tipos de cuantizacion | no disponible; la inferencia oficial usa BF16 |
| Idiomas soportados | ingles (etiqueta `language: en`) |
| Licencia | no disponible |
| Formato de pesos | safetensors (repositorio de 234,1 GB con dos exportaciones de politica) |

## Arquitectura y entrenamiento
EffectWAM Large es un modelo de mundo-accion que separa la comprension de la instruccion de la generacion de acciones. En la simulacion RoboDojo, un RynnBrain-8B se ejecuta en CPU para codificar la primera imagen de la camara de cabeza y la instruccion en lenguaje natural; su representacion alimenta a una politica de accion que se ejecuta en GPU, consume las observaciones RGB y el estado cartesiano bimanual y emite acciones absolutas EE16 para el robot ARX X5. El componente de nombre `xx-wam-mem` y la dimension de evaluacion "Memory" apuntan a un mecanismo de memoria integrado en la politica, aunque el informe tecnico no detalla su formulacion en la informacion disponible.

La inferencia se configura con BF16, semilla de muestreador 1, 10 pasos, shift 1, horizonte de prediccion de 32 pasos, intervalo de replanificacion de 16 y stride de historial de 25. El repositorio incluye los activos de inferencia de Wan, lo que sugiere reutilizacion de un backbone o esquema de difusion generativa para la parte de generacion de acciones, extremo que no se confirma en la informacion proporcionada. No se detallan el numero de tokens de entrenamiento, la composicion del conjunto de datos ni el uso de RLHF o DPO.

## Capacidades
- Generacion de acciones manipulativas continuas en espacio absoluto EE16 para robot bimanual ARX X5.
- Control guiado por instruccion en lenguaje natural mediante el codificador RynnBrain-8B.
- Procesamiento de observaciones RGB multicamara y estado cartesiano bimanual como entrada.
- Planificacion con memoria para tareas de largo horizonte: la dimension "Memory" obtiene 70,11 % de tasa de exito en RoboDojo Sim.
- Replanificacion periodica de la trayectoria con horizonte de 32 pasos y reintento cada 16 pasos.
- Integracion con el adaptador XPolicyLab `policy/XX_WAM_MEM` para instalacion y descarga del checkpoint.
- Capacidades generales de modelo de mundo (world model) dentro del simulador RoboDojo.
- No se documentan capacidades de tool calling, agentes textuales, vision generalista, audio ni razonamiento simbolico fuera del bucle robotico.

## Casos de uso
- Benchmark y comparacion de politicas robotico manipulativas: el modelo sirve como referencia reproducible en el ranking RoboDojo Sim, con 42 tareas, tres semillas y metricas desagregadas por dimension de capacidad, lo que permite contrastar arquitecturas bajo un protocolo comun.
- Investigacion en modelos de mundo para robotica: permite estudiar la combinacion de un codificador vision-lenguaje en CPU y una politica de accion en GPU, midiendo el efecto de la memoria en tareas de largo horizonte (48,92 % de tasa de exito).
- Manipulacion bimanual de precision en simulacion: con 38,92 % de exito en tareas de precision, es adecuado para generar trayectorias EE16 candidatas en entornos controlados antes de validar en hardware ARX X5.
- Aprendizaje por imitacion con instrucciones en lenguaje natural: el modelo acepta ordenes en ingles junto a la imagen inicial, lo que simplifica la generacion de datos etiquetados para entrenar politicas derivadas.
- Evaluacion de estrategias de replanificacion: la configuracion de horizonte 32 y replanificacion 16 permite investigar compromisos entre latencia y robustez ante perturbaciones.
- Generacion sintetica de trayectorias para aumento de datos: las acciones producidas en simulacion pueden servir como pseudoetiquetas para entrenar politicas mas pequenas de menor coste.
- Validacion de transferencia sim-a-real: el hecho de que el modelo se dirija especificamente a ARX X5 facilita disenar protocolos de transferencia desde RoboDojo al robot fisico.

## Benchmarks y rendimiento
Evaluacion oficial en RoboDojo Sim bajo el nombre EffectWAM-Preview (42 tareas, semillas 0, 1 y 2, 6.300 episodios). Cada semilla reporta tasa de exito (%) / puntuacion.

| Capacidad | Tareas | Seed 0 | Seed 1 | Seed 2 | SR medio (%) | Puntuacion media |
|---|---:|---:|---:|---:|---:|---:|
| Generalization | 12 | 35,33 / 39,76 | 37,33 / 41,80 | 34,00 / 39,02 | 35,56 ± 1,37 | 40,19 ± 1,17 |
| Precision | 8 | 40,00 / 47,08 | 38,25 / 45,43 | 38,50 / 45,41 | 38,92 ± 0,77 | 45,97 ± 0,78 |
| Long-Horizon | 8 | 47,75 / 61,85 | 48,50 / 63,94 | 50,50 / 65,26 | 48,92 ± 1,16 | 63,68 ± 1,40 |
| Memory | 6 | 69,33 / 69,55 | 70,33 / 70,72 | 70,67 / 70,83 | 70,11 ± 0,57 | 70,37 ± 0,58 |
| Open | 8 | 18,75 / 19,26 | 15,50 / 16,06 | 14,75 / 15,74 | 16,33 ± 1,74 | 17,02 ± 1,59 |
| **Overall** | **42** | **42,23 / 47,50** | **41,98 / 47,59** | **41,68 / 47,25** | **41,97 ± 0,22** | **47,45 ± 0,14** |

Cada una de las cinco dimensiones contribuye con un 20 % al resultado global segun el protocolo oficial de RoboDojo. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: en BF16, los 26,7B parametros de la politica requieren del orden de 53 GB solo en pesos, mas activaciones y cache; no hay datos oficiales de consumo total.
- El codificador RynnBrain-8B se ejecuta en CPU segun la model card, lo que descarga aproximadamente 16 GB en BF16 del presupuesto de GPU, aunque no se especifica el rendimiento resultante.
- GPU recomendadas: previsiblemente A100 80GB, H100 80GB o H200 para la politica en BF16; no se documentan requisitos oficiales.
- GPU de consumo: con 26,7B en BF16 no cabe en GPUs de 24 GB (RTX 4090, RTX 3090) sin cuantizacion, y no se ofrecen exportaciones cuantizadas en la informacion disponible.
- Opciones de despliegue: adaptador XPolicyLab (`policy/XX_WAM_MEM`) con scripts `install.sh` y `download_checkpoint.sh`; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, habituales en este tipo de politicas no textuales.
- Latencia y throughput: no disponibles. La configuracion de 10 pasos, horizonte 32 y replanificacion 16 define el coste por ciclo de control, pero no se publican tiempos medidos.
- Almacenamiento: el repositorio ocupa 234,1 GB, por lo que se necesita ese espacio en disco ademas de la memoria de GPU.

## Comparativa con modelos similares
No se dispone de datos de modelos comparables en la informacion proporcionada; el ranking RoboDojo Sim publica entradas de otros sistemas, pero sus cifras y especificaciones no aparecen en el material disponible.

| Modelo | Parametros | Contexto / horizonte | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EffectWAM Large (s020000) | 26,7B | Horizonte 32 pasos, replanificacion 16 | 41,97 % SR global en RoboDojo Sim | no disponible | Hugging Face y XPolicyLab |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- La licencia no esta declarada, por lo que el uso comercial no puede asumirse permitido sin consultar al autor.
- El modelo esta disenado para un robot concreto (ARX X5) y acciones EE16 absolutas; su uso con otra cinematica o espacio de accion requiere reentrenamiento o adaptacion.
- Las instrucciones se manejan en ingles; no hay soporte multilingue declarado.
- La tasa de exito global es del 41,97 % en simulacion y la dimension "Open" apenas alcanza el 16,33 %, lo que limita su uso en tareas fuera de distribucion.
- Los resultados proceden exclusivamente de RoboDojo Sim; no hay evidencia publicada de transferencia a robot fisico.
- El repositorio es muy voluminoso (234,1 GB) y la inferencia en BF16 exige GPUs de alta gama, lo que restringe su adopcion en entornos academicos con recursos limitados.
- La version es "preview" y el checkpoint esta fijado a una revision concreta; conviene anclar el identificador de revision para reproducir resultados.
- No hay informacion sobre sesgos del conjunto de datos, composicion del entrenamiento ni riesgos de alucinacion en el sentido textual habitual, al tratarse de un modelo de accion.
- La dependencia de componentes externos (RynnBrain, activos de inferencia de Wan, adaptador XPolicyLab) implica fallos si alguna de las piezas no se instala en la version esperada.

## Enlaces
- Hugging Face: https://huggingface.co/haocui/xx-wam-mem-0.5-preview
- Informe tecnico: https://arxiv.org/abs/2611.32053
- Ranking RoboDojo Sim: https://robodojo-benchmark.com/leaderboard#robodojo
- Protocolo de evaluacion RoboDojo: https://robodojo-benchmark.com/leaderboard/protocol?lang=en

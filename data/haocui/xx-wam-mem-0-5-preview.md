# haocui/xx-wam-mem-0.5-preview

## Resumen

EffectWAM Large (s020000) es un modelo de accion-mundo (world-action model) de 26.700 millones de parametros desarrollado por iFLYTEK y LindenBot, publicado bajo el identificador `haocui/xx-wam-mem-0.5-preview` en Hugging Face. Su proposito es la manipulacion robotica bimanual en simulacion RoboDojo: genera acciones cartesianas absolutas (formato EE16) para un brazo robotico ARX X5 a partir de observaciones RGB y del estado cartesiano de ambos brazos.

El sistema se compone de dos modulos: un codificador RynnBrain-8B que se ejecuta en CPU para procesar la imagen de la camara de cabeza junto con la instruccion en lenguaje natural, y una politica de accion en GPU que consume las observaciones RGB y el estado bimanual. La inferencia se realiza en BF16 con 10 pasos de muestreo, horizonte de prediccion de 32 y un intervalo de replanificacion de 16.

Su relevancia radica en que es un modelo de accion-mundo de gran escala (26,7B) orientado a un benchmark concreto (RoboDojo), con resultados publicados sobre 6.300 episodios y 42 tareas, lo que permite evaluar su rendimiento en tareas de manipulacion bimanual de forma reproducible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | World-action model (no se detalla la arquitectura interna en la model card) |
| Parametros totales | 26,7B |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (inferencia en BF16) |
| Idiomas soportados | ingles (segun la model card) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No se dispone de detalles sobre la arquitectura interna del modelo mas alla de su categorizacion como world-action model. El sistema combina un codificador RynnBrain-8B ejecutado en CPU (que procesa la imagen de la camara de cabeza y la instruccion) con una politica de accion en GPU que recibe observaciones RGB y el estado cartesiano bimanual y produce acciones EE16 absolutas para el robot ARX X5.

No se han publicado en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La evaluacion se realizo sobre el entorno de simulacion RoboDojo con 6.300 episodios repartidos en 42 tareas y tres semillas de simulador. La inferencia utiliza BF16, semilla de muestreo 1, 10 pasos, shift 1, horizonte de prediccion 32, intervalo de replanificacion 16 y stride de historial 25.

## Capacidades

- Generacion de acciones roboticas bimanuales en formato EE16 absolutas para el robot ARX X5.
- Procesamiento de instrucciones en lenguaje natural junto con observaciones visuales RGB (camara de cabeza).
- Condicionamiento sobre el estado cartesiano bimanual del robot.
- Planificacion con horizonte de prediccion de 32 pasos y replanificacion cada 16 pasos.
- Ejecucion en simulacion RoboDojo sobre 42 tareas.
- No se documentan capacidades de tool calling, agentes genericos, vision general, audio ni modo de razonamiento extendido.

## Casos de uso

- Manipulacion bimanual en simulacion RoboDojo: el modelo genera acciones EE16 para el robot ARX X5 a partir de observaciones RGB y estado cartesiano, adecuado para evaluar politicas en el benchmark con 42 tareas y 6.300 episodios.
- Investigacion en world-action models: sirve como referencia de un modelo de 26,7B con resultados reproducibles (33,86% SR medio) para comparar arquitecturas de politica de accion.
- Desarrollo de politicas de control para robots ARX X5: las acciones EE16 absolutas pueden integrarse en pipelines de control del robot en entornos simulados.
- Evaluacion de generalizacion entre semillas de simulador: los resultados publicados en tres semillas (0, 1 y 2) permiten medir la varianza del rendimiento.
- Generacion de datos de entrenamiento por imitacion: las trayectorias generadas en simulacion pueden servir como datos sinteticos para politicas mas ligeras.
- Prototipado de tareas de manipulacion con instrucciones en lenguaje natural: el codificador RynnBrain-8B procesa la instruccion junto con la imagen de la camara de cabeza.

## Benchmarks y rendimiento

Resultados locales del release en RoboDojo (6.300 episodios, 42 tareas, tres semillas de simulador; metricas ponderadas por igual sobre cinco dimensiones de capacidad):

| Semilla de entorno | SR global (%) | Puntuacion global |
|---|---:|---:|
| 0 | 34,05 | 40,31 |
| 1 | 33,45 | 39,86 |
| 2 | 34,08 | 40,77 |
| Media ± SD poblacional | 33,86 ± 0,29 | 40,31 ± 0,37 |

No se han publicado en la informacion disponible resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo tiene 26,7B parametros y se ejecuta en BF16, lo que implica pesos del orden de 53 GB solo para el modelo de accion, mas el codificador RynnBrain-8B en CPU.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano, se requiere al menos una GPU con 80 GB de VRAM (A100/H100) para BF16.
- Cabe en GPU consumer: no disponible; el tamano en BF16 supera la VRAM de GPUs consumer habituales (RTX 4090 con 24 GB).
- Opciones de despliegue: el release se distribuye mediante el adaptador XPolicyLab `policy/XX_WAM_MEM` con scripts `install.sh` y `download_checkpoint.sh`; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; la inferencia usa BF16, 10 pasos de muestreo, horizonte 32 y replanificacion cada 16.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. El modelo se enmarca en la categoria de world-action models para manipulacion robotica, pero no se han incluido alternativas ni sus especificaciones en la informacion disponible.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido.
- Idiomas: solo se indica ingles; no hay soporte multilingue documentado.
- Ambito muy especifico: el modelo esta orientado a simulacion RoboDojo y al robot ARX X5; su transferencia a robots reales no esta documentada.
- Dependencia de dos modulos: requiere ejecutar RynnBrain-8B en CPU junto con la politica en GPU, lo que anade complejidad de despliegue.
- Rendimiento moderado: el SR medio es del 33,86%, por lo que no es adecuado para tareas que requieran alta fiabilidad sin supervision.
- Riesgo de alucinacion en acciones: no se documentan mecanismos de seguridad ni limites de accion.
- Sin datos de sesgos, contexto maximo ni cuantizaciones soportadas.
- El repositorio ocupa 197,3 GB, lo que implica requisitos significativos de almacenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/haocui/xx-wam-mem-0.5-preview
- Informe tecnico (arXiv): https://arxiv.org/abs/2611.32053
- Protocolo RoboDojo: https://robodojo-benchmark.com/leaderboard/protocol?lang=en

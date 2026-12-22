# aegean-ai/picovla-c-clawgrab-v6-bc

## Resumen

picovla-c-clawgrab-v6-bc es un checkpoint de política vision-language-action (VLA) de 1.056.547 parámetros, publicado por aegean-ai y entrenado mediante clonación de comportamiento (BC) sobre demostraciones del experto scripted del entorno simulado ClawGrab v6. El modelo recibe una imagen RGB de 64 x 64 píxeles junto con una instrucción en lenguaje natural que nombra uno de tres cuadrados de colores, y debe controlar una pinza para depositar ese cuadrado en la tolva. Es un caso de estudio de VLA de escala mínima ("PicoVLA-C"), útil para investigar el límite inferior de parámetros necesarios para mapear percepción y lenguaje a acciones continuas.

El entrenamiento consistió en 8.000 actualizaciones de 512 muestras cada una (4,1 millones de ejemplos vistos) y se publican cinco semillas independientes. La semilla 0, fijada antes del entrenamiento y no seleccionada por puntuación, es la que ocupa la rama `main`. El rendimiento intercuartílico medio es del 38,1 % de episodios exitosos desde el inicio de referencia, frente al 70,4 % del experto scripted, lo que lo convierte en un resultado de referencia honesto y reproducible más que en un sistema listo para producción.

Su relevancia actual es metodológica: el repositorio incluye el entorno, el paquete de política, los scripts de entrenamiento y los ficheros de puntuación por episodio, todo bajo licencia Apache 2.0 y con formatos de LeRobot 0.7.1. Es un banco de pruebas pequeño, auditable y de bajo coste computacional para comparar arquitecturas VLA y estrategias de clonación de comportamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) de tipo PicoVLA-C, integrada en LeRobot 0.7.1; detalles de capas y atención no disponibles |
| Parametros totales | 1.056.547 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; la entrada es una imagen de 64 x 64 píxeles más una instrucción de vocabulario reducido |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible; las instrucciones se limitan a un vocabulario pequeño de palabras en inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato de checkpoint de LeRobot 0.7.1) |

## Arquitectura y entrenamiento

El modelo pertenece a la familia PicoVLA-C, una política VLA de escala mínima (alrededor de 1,06 millones de parámetros) que consume una observación visual de 64 x 64 píxeles y una instrucción textual, y produce acciones de control para la pinza. La model card no detalla la disposición de capas, el mecanismo de atención ni el codificador visual empleado, por lo que esos datos figuran como no disponibles.

El entrenamiento es clonación de comportamiento supervisada sobre las demostraciones del experto scripted de ClawGrab v6: 8.000 actualizaciones con lotes de 512 muestras. No se menciona RLHF, DPO ni ningún ajuste por preferencias. Se entrenaron cinco semillas (seed0 a seed4) con el comando `python -m lerobot_policy_picovla.train clone out --policy picovla_c --seed 0`; los ajustes, versiones y mediciones quedan registrados en `training.json` y las puntuaciones episodio a episodio en `scores.json`. La rama `main` contiene seed0, fijada antes del entrenamiento y no elegida por rendimiento, lo que evita el sesgo de selección de checkpoint.

## Capacidades

- Control robótico simulado: genera acciones de pinza para recoger y soltar objetos en el simulador ClawGrab.
- Seguimiento de instrucciones de vocabulario reducido: identifica uno de tres cuadrados de colores nombrado en la instrucción.
- Percepción visual de baja resolución: procesa una única imagen de 64 x 64 píxeles como observación.
- Política de un solo paso por observación, sin memoria explícita documentada de episodios previos.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni modo de pensamiento (no hay etiquetas think en la documentación).
- No tiene capacidades de visión de alta resolución, audio ni generación de texto libre.
- Multilingüismo: no disponible; rechaza instrucciones con palabras fuera de su vocabulario.

## Casos de uso

- Banco de pruebas para investigación en VLA de escala mínima: permite medir cuánto rendimiento se obtiene con ~1 M de parámetros en una tarea de percepción-acción, sirviendo como línea base frente a políticas mayores.
- Evaluación reproducible de clonación de comportamiento: el repositorio publica cinco semillas y las puntuaciones por episodio, de modo que se puede estudiar la varianza entre semillas (35,4 % a 42,8 % desde inicio de referencia) sin reentrenar.
- Desarrollo de entornos de evaluación: el paquete `clawgrab` y el entorno `aegean-ai/clawgrab-env` permiten montar pipelines de evaluación con `lerobot-eval` sobre 500 layouts de test.
- Docencia y formación en robótica: el coste computacional es mínimo y el bucle completo (entorno, política, evaluación) cabe en una GPU de consumo, lo que facilita prácticas de clonación de comportamiento.
- Estudio de robustez ante condiciones iniciales: comparar el rendimiento desde inicio de referencia (38,1 %) frente a inicio aleatorio (11,7 %) ilustra el impacto de la distribución de entrenamiento en políticas visuomotoras.
- Integración en LeRobot: sirve como ejemplo funcional de checkpoint LeRobot 0.7.1 con política externa instalada vía pip, útil para validar versiones y APIs del framework.
- Análisis de sensibilidad al lenguaje: al rechazar palabras fuera de vocabulario, permite estudiar cómo de frágil es el condicionamiento textual en políticas pequeñas.

## Benchmarks y rendimiento

Cada semilla se evalúa sobre los 500 layouts de test de ClawGrab v6 en el último checkpoint. La métrica es la proporción de episodios que terminan con el cuadrado nombrado en la tolva.

| Revision | Inicio de referencia | Inicio aleatorio |
|---|---|---|
| seed0 (rama `main`) | 36,4 % | 10,0 % |
| seed1 | 41,6 % | 13,2 % |
| seed2 | 35,4 % | 8,6 % |
| seed3 | 42,8 % | 13,6 % |
| seed4 | 36,4 % | 11,8 % |
| Media intercuartílica (intervalo 95 %) | 38,1 % (35,7 a 42,4) | 11,7 % (9,1 a 13,5) |
| Experto scripted | 70,4 % | 80,8 % |
| Política aleatoria | 0,0 % | 0,0 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible; los únicos datos son los de la tarea ClawGrab.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 1.056.547 parámetros en safetensors, el peso del modelo ocupa del orden de 2 a 4 MB en punto flotante de 16 o 32 bits, más el coste del codificador visual y del entorno de simulación.
- GPU recomendadas: no se especifican; por el tamaño, cualquier GPU con soporte de PyTorch es suficiente, incluidas GTX 1060 o superiores.
- Cabe en GPU de consumo: sí, con margen amplio; también es viable en CPU para inferencia, aunque la latencia del simulador dominará el tiempo total.
- Opciones de despliegue: `lerobot-eval` con el paquete `lerobot_policy_picovla` y el entorno `clawgrab` (LeRobot 0.7.1). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput estimados: no disponibles; la evaluación de referencia usa `--eval.n_episodes=500 --eval.batch_size=50 --seed=0`.

## Comparativa con modelos similares

No se han identificado en la información disponible modelos comparables de la misma categoría (VLA de ~1 M de parámetros para una tarea simulada concreta). La única referencia interna es el experto scripted de ClawGrab v6, que no es un modelo aprendido sino una política programada.

| Referencia | Parametros | Contexto | Rendimiento (inicio de referencia) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| picovla-c-clawgrab-v6-bc | 1.056.547 | no disponible | 38,1 % (media intercuartílica) | Apache 2.0 | Hugging Face |
| Experto scripted de ClawGrab v6 | no aplica | no aplica | 70,4 % | no disponible | Incluido en el entorno |
| Política aleatoria | no aplica | no aplica | 0,0 % | no aplica | Línea base |

## Limitaciones y advertencias

- Entrenado solo desde el inicio de referencia (pinza sobre la tolva); desde inicio aleatorio falla en la mayoría de episodios (11,7 % de éxito).
- Rechaza instrucciones con palabras fuera de su vocabulario reducido; no generaliza a formulaciones nuevas.
- Funciona únicamente en el simulador ClawGrab; no se ha validado en un robot real.
- La brecha frente al experto scripted es amplia (38,1 % frente a 70,4 %), por lo que no es apto para tareas donde se requiera fiabilidad alta.
- Sesgos conocidos: no documentados; al estar entrenado con demostraciones de un experto scripted, hereda la distribución de estados y acciones de ese experto.
- Riesgo de alucinación: no aplica en el sentido textual, pero sí existe riesgo de acciones erróneas ante entradas fuera de distribución.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y sin garantías; el entorno y los paquetes asociados se distribuyen desde un repositorio de GitHub con su propia licencia, no verificada en la información disponible.
- Dependencia estricta de versiones: requiere LeRobot 0.7.1 y un commit concreto del repositorio `pantelis/eng-ai-agents`, lo que puede dificultar la reproducibilidad a medio plazo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aegean-ai/picovla-c-clawgrab-v6-bc
- Dataset ClawGrab: https://huggingface.co/datasets/aegean-ai/clawgrab
- Entorno de evaluación: https://huggingface.co/aegean-ai/clawgrab-env (revisión e5039c9ca61b95748a6ef9b74ef1b3e150b72413)
- Repositorio con paquetes `lerobot_policy_picovla` y `clawgrab`: https://github.com/pantelis/eng-ai-agents (commit dfdc1dd76343e64249ec0c33d1cb32ad907c8c26)
- Documentación de LeRobot: no disponible en la información proporcionada

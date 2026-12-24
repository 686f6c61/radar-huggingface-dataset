# anatolicvs/pi05-r2s-tidybot-tabletop-lora

## Resumen

`pi05-r2s-tidybot-tabletop-lora` es un conjunto de cuatro checkpoints de ajuste fino con LoRA sobre `pi05_base`, la politica vision-language-action (VLA) de Physical Intelligence publicada a traves del framework openpi. El modelo controla un robot TidyBot (base movil, brazo Kinova Gen3 y pinza Robotiq 2F-85) en una escena de sobremesa simulada en MuJoCo para resolver la tarea "colocar la lata de te en la zona objetivo".

El autor es anatolicvs y el trabajo se enmarca en un ciclo real2sim2real: una escena escaneada de R2S2R proporciona objetos 3D, un experto scriptado genera 390 episodios de demostracion y pi0.5 aprende la tarea a partir de ellos. Lo relevante ahora es que demuestra que el ajuste con LoRA del backbone Gemma 2B de pi0.5 basta para adaptar una politica VLA preentrenada a una tarea robotica concreta con un coste de entrenamiento bajo (cuatro semillas de 10.000 pasos).

La ficha describe un artefacto de investigacion en simulacion, con licencia Gemma, que no ha sido evaluado en robot fisico y que exige exactamente la misma configuracion de camaras, estado y normalizacion que la escena de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action pi0.5 sobre backbone Gemma 2B mas expertos de accion; ajuste LoRA (rango 16 en Gemma 2B, rango 32 en el experto de accion) |
| Parametros totales | No disponible en la model card (el checkpoint completo pesa 6,3 GB por semilla) |
| Parametros activos | No disponible (no se indica que pi0.5 sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Gemma Terms of Use (modelo derivado de Gemma); codigo openpi bajo Apache-2.0 |
| Formato de pesos | Checkpoint openpi (directorios `params/` y `assets/` con estadisticas de normalizacion); formato de fichero no especificado |

Otros datos del repositorio: 67 ficheros, 25,3 GB; cuatro semillas (`main_seed0` a `main_seed3`), cada una con el paso 9999 completo y sin estado del optimizador; `backup.json` con los SHA-256 de cada fichero. El repo en Hugging Face indica 22,5 GB.

## Arquitectura y entrenamiento

El modelo es un ajuste LoRA de `pi05_base` (openpi), una politica VLA que consume dos camaras y el estado del robot y emite trozos de accion de 10 pasos (*action chunk* de 10). El ajuste aplica LoRA con rango 16 al backbone de lenguaje Gemma 2B y rango 32 al experto de accion, con lote de 32, tasa de aprendizaje maxima de 5e-5 con decaimiento coseno y 10.000 pasos por semilla en cuatro semillas independientes.

Los datos de entrenamiento son 390 episodios exitosos generados por un experto scriptado en la escena MuJoCo (dataset `anatolicvs/r2s-tidybot-tabletop-demos`), con objetos 3D de R2S2R (CC BY 4.0) y el modelo TidyBot del MuJoCo Menagerie (BSD-3-Clause). No se menciona RLHF, DPO ni una fase de alineamiento adicional. La innovacion practica es de flujo de trabajo: cerrar el bucle real2sim2real con un ajuste ligero y reproducible, con el lanzador de Slurm documentado y los resultados de rollout de cada semilla almacenados en `results/`.

## Capacidades

- Generacion de politicas de accion para control robotico: salida de trozos de 10 acciones a partir de observaciones de dos camaras y del estado del robot.
- Tarea especifica de manipulacion en sobremesa: "put the tea tin in the goal area" en la escena TidyBot de MuJoCo.
- Comprension viso-lenguaje: al derivar de pi0.5 sobre PaliGemma/Gemma 2B, hereda la condicion por instruccion en lenguaje natural, aunque solo se ha validado con la instruccion de la tarea.
- Integracion con servidor de politicas openpi (`serve`) para consultar el checkpoint por red en el puerto indicado.
- No dispone de: tool calling, orquestacion de agentes, modo thinking, vision generativa, audio ni capacidades multilingues documentadas.
- No hay informacion de soporte de function calling ni de razonamiento multi-paso.

## Casos de uso

- Investigacion en politicas VLA: usar uno de los cuatro checkpoints como linea base reproducible para estudiar sensibilidad a la semilla, ablaciones de LoRA o estrategias de destilacion sobre una tarea de sobremesa acotada.
- Benchmarking de pipelines real2sim2real: comparar los resultados de `results/pi05_tidybot_main_seed*.json` con otros modelos (pi0, pi0-FAST, pi0.5) para medir el coste de pasar de demostraciones scriptadas a politicas aprendidas.
- Generacion de datos sinteticos de entrenamiento: emplear el experto scriptado y los rollouts del modelo para ampliar el dataset de demostraciones antes de entrenar una politica nueva.
- Pruebas de infraestructura de servicio: validar despliegues de `openpi` (servidor HTTP, gestion de checkpoints de 6,3 GB, normalizacion en `assets/`) antes de escalar a modelos o robots mayores.
- Estudio de simulacion a robot real: usar la politica en el simulador MuJoCo para analizar requisitos de percepcion (dos camaras, layout de estado) que luego habria que replicar en un montaje fisico.
- Docencia y formacion en robotica: el repositorio enlaza una leccion y codigo, de modo que el modelo sirve como ejemplo completo de ajuste LoRA de un VLA con instrucciones paso a paso.
- Comparativa de costes de ajuste: al ser cuatro semillas de LoRA con 10.000 pasos, permite estimar presupuesto de GPU y tiempo de entrenamiento para tareas de manipulacion simples.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El repositorio incluye, no obstante, los ficheros `results/pi05_tidybot_main_seed0.json` a `seed3.json` (31,4-31,6 KB cada uno) con los resultados de rollout de cada semilla sobre estados iniciales reservados, generados con `real2sim2real/policy/rollout.py`. No se reproducen cifras concretas de exito en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia de almacenamiento, cada checkpoint ocupa 6,3 GB en disco y el repositorio completo 25,3 GB (22,5 GB segun Hugging Face).
- GPU recomendadas: no disponible. El entrenamiento se lanzo como trabajo de Slurm (identificador 26318537) con lote de 32, pero no se detalla el hardware.
- Encaje en GPU de consumo: no disponible; el peso del checkpoint (6,3 GB) sugiere que sin cuantizacion haria falta una GPU con mas de 8 GB solo para cargar pesos, pero no hay dato confirmado.
- Opciones de despliegue: servidor de politicas de openpi (`python -m real2sim2real.policy.openpi_r2s serve --config pi05_r2s_tidybot_lora --checkpoint ... --port 8000`). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, dado que la salida es un vector de acciones y no texto.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Datos conocidos | Licencia | Disponibilidad |
|---|---|---|---|---|
| `anatolicvs/pi05-r2s-tidybot-tabletop-lora` | VLA pi0.5 + LoRA, simulacion MuJoCo, tarea de sobremesa | 4 semillas, 10.000 pasos, 390 episodios, checkpoint de 6,3 GB | Gemma Terms of Use | Hugging Face y Kaggle |
| `anatolicvs/pi05-r2s-g1-tabletop-lora` | VLA pi0.5 + LoRA sobre humanoid G1 | No disponible | no disponible | Hugging Face |
| `anatolicvs/openpi-libero-finetunes` | Ajustes de pi0, pi0-FAST y pi0.5 sobre LIBERO | No disponible | no disponible | Hugging Face |
| `pi05_base` (openpi) | Modelo base VLA de Physical Intelligence | No disponible | Gemma Terms of Use | GitHub de openpi |

No hay datos de rendimiento comparativo publicados en la informacion disponible; la comparativa se limita a tipo de modelo, licencia y disponibilidad.

## Limitaciones y advertencias

- Solo simulacion: la politica nunca se ha ejecutado en un robot fisico, segun la propia model card.
- Dependencia estricta del montaje: exige las mismas dos camaras, el mismo layout de estado y las mismas estadisticas de normalizacion que la escena de entrenamiento.
- Tarea unica y muy acotada: "put the tea tin in the goal area" en una escena de sobremesa; no hay evidencia de generalizacion a objetos, posiciones o instrucciones distintas.
- Riesgo de alucinacion de acciones: como politica VLA, puede generar trayectorias no validas en estados fuera de distribucion; los resultados en `results/` solo cubren estados iniciales reservados de la misma escena.
- Restricciones de licencia: los pesos son un modelo derivado de Gemma y estan sujetos a las Gemma Terms of Use, incluida la Seccion 3.2 y la Gemma Prohibited Use Policy; hay que trasladar esas restricciones a cualquiera que reciba los pesos. El codigo openpi es Apache-2.0, los objetos R2S2R son CC BY 4.0 y el modelo TidyBot del Menagerie es BSD-3-Clause, con obligacion de atribucion a InSpatio Team.
- Idiomas y contexto: no hay informacion sobre idiomas soportados ni longitud de contexto; la condicion textual se limita a la instruccion de la tarea.
- Artefacto de investigacion: cero descargas y cero likes en el momento de la consulta; sin garantia de mantenimiento ni de soporte.
- El estado del optimizador no se incluye en el repositorio, por lo que no se puede reanudar el entrenamiento desde estos checkpoints.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anatolicvs/pi05-r2s-tidybot-tabletop-lora
- Mismos ficheros en Kaggle: https://www.kaggle.com/models/aytacozkan/pi05-r2s-tidybot-tabletop-lora
- Codigo y leccion (real2sim2real/policy): https://github.com/anatolicvs/intelligentmachinevision/tree/main/real2sim2real/policy
- Dataset de demostraciones: https://huggingface.co/datasets/anatolicvs/r2s-tidybot-tabletop-demos
- Escena de sobremesa: https://huggingface.co/datasets/anatolicvs/r2s-tabletop-scene
- Objetos 3D R2S2R (InSpatio Team): https://huggingface.co/datasets/inspatio/R2S2R
- openpi (Physical Intelligence): https://github.com/Physical-Intelligence/openpi
- MuJoCo Menagerie: https://github.com/google-deepmind/mujoco_menagerie
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
- Modelo comparable (pi0.5 sobre humanoid G1): https://huggingface.co/anatolicvs/pi05-r2s-g1-tabletop-lora
- Modelos comparables en LIBERO: https://huggingface.co/anatolicvs/openpi-libero-finetunes

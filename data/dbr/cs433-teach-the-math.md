# dbr/cs433-teach-the-math

## Resumen

`dbr/cs433-teach-the-math` es el modelo entregado por el equipo `ghost-summoners` (Anatole Debierre, Grégoire Fischer, Yirong Qian) para el Proyecto 2 del curso EPFL CS-433. Se trata de un modelo de lenguaje de 14 capas entrenado desde cero con el 78 % de un presupuesto de 3·10¹⁸ FLOPs, orientado a matematicas de escuela primaria y Python basico. El repositorio empaqueta los pesos y el tokenizador (`policy/`), un `submission.json`, la ficha de datos y el runner que reconstruye el modelo (`experiment.sh`), siguiendo el formato de entrega del curso.

El modelo no es un lanzamiento de produccion: es un artefacto academico de investigacion con 0 descargas y 0 likes en el momento de la consulta, cuyo interes radica en documentar un pipeline completo de preentrenamiento y ajuste bajo restricciones de computo estrictas. La model card reporta una puntuacion de 49,9 en la suite de validacion del curso, frente a una media de 47,8 de la receta en 3 ejecuciones, y advierte explicitamente de que no debe usarse para ensenar ni para corregir deberes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 14 capas (familia nanochat) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en `policy/model_000419.pt`, formato PyTorch) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pt`), tokenizador incluido en `policy/` |

Tamano del repositorio: 1,1 GB. SHA-256 de `policy/model_000419.pt`: `e3460d92d8ff8a06fb87fba81c0e0fe7b6f393910aac61db78323e35083a22ce`.

## Arquitectura y entrenamiento

Modelo de lenguaje de 14 capas entrenado desde cero dentro del ecosistema `nanochat`, con un presupuesto de computo de 3·10¹⁸ FLOPs del que se consumio el 78 %. El entrenamiento se realizo en dos fases segun el titulo del trabajo ("Teach the Math, Then Teach to the Test"): primero se ensena matematicas y despues se ajusta al formato de evaluacion. El repositorio incluye el codigo, el informe y las notas de experimentos en `github.com/a2br/cs433-llm`.

La model card indica que el resultado reportado corresponde a la mejor de dos ejecuciones que comparten un modelo preentrenado, por lo que la puntuacion es optimista. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto orientada a matematicas de escuela primaria y Python basico.
- Resolucion de problemas aritmeticos y de tipo GSM8K en su variante facil.
- Generacion de codigo Python sencillo (evaluado con `mbpp_easy`).
- Razonamiento matematico expresado en Python (`python_math`).
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Investigacion academica sobre entrenamiento desde cero: el paquete permite reproducir el pipeline completo (`experiment.sh`) y comparar recetas bajo un presupuesto de FLOPs fijo, util para estudiar el efecto de la fase de ajuste al formato de evaluacion.
- Docencia y practicas de ML: sirve como referencia de entrega reproducible en cursos universitarios, con pesos, tokenizador, ficha de datos y manifiesto incluidos.
- Estudio de la brecha entre rendimiento en validacion y fiabilidad: con un 30 % de errores en `python_math` y `arithmetic` y respuestas incorrectas indistinguibles de las correctas, es un caso de estudio sobre calibracion y alucinacion en modelos pequenos.
- Evaluacion de harnesses de benchmark: el formato `submission.json` y el comando `python -m scripts.evaluate --submission submission` permiten probar infraestructura de evaluacion de forma aislada.
- Analisis de escalado con presupuesto de computo: comparar su puntuacion de 49,9 con la media de la receta (47,8) y con la varianza entre ejecuciones aporta datos sobre la reproducibilidad en regimenes de bajo presupuesto.
- Linea base para experimentos de ajuste: al compartir un modelo preentrenado entre dos ejecuciones, permite medir la sensibilidad del ajuste fino a la semilla y a la seleccion de checkpoints.

## Benchmarks y rendimiento

Resultados en la suite de validacion del curso (EPFL CS-433):

| Modelo | Score | mbpp_easy | python_math | arithmetic | gsm8k_easy | Presupuesto |
|---|---|---|---|---|---|---|
| Este modelo | 49,9 | 16,5 % | 70,0 % | 75,0 % | 38,1 % | 78 % |
| Receta (media de 3 ejecuciones) | 47,8 | 14,7 % | 69,5 % | 64,8 % | 42,2 % | 78 % |

Nota del autor: la puntuacion corresponde a la mejor de dos ejecuciones sobre un modelo preentrenado compartido, por lo que es optimista. No se han publicado resultados de MMLU, HumanEval ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con un repositorio de 1,1 GB y 14 capas, el modelo es pequeno y cabe con holgura en GPU de consumo, pero no se publican cifras de memoria.
- GPU recomendadas: no disponibles; por tamano, cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) deberia ser suficiente, aunque no hay confirmacion en la informacion proporcionada.
- Cabe en GPU consumer: si, previsiblemente, dado el tamano del repositorio.
- Opciones de despliegue: el flujo documentado es el runner del curso (`experiment.sh` y `scripts/evaluate.py`). No se documentan vLLM, llama.cpp, Ollama ni TGI, y los pesos estan en formato `.pt`, no en GGUF ni safetensors.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `dbr/cs433-teach-the-math` | no disponible (14 capas) | no disponible | 49,9 en suite CS-433 | MIT | Hugging Face, 0 descargas |
| Receta base CS-433 (media de 3 ejecuciones) | no disponible | no disponible | 47,8 en suite CS-433 | no disponible | Referencia interna del proyecto |
| Modelos nanochat de referencia | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para comparar con alternativas de la misma categoria fuera del propio proyecto.

## Limitaciones y advertencias

- La model card advierte explicitamente: "Do not use the model to teach or to check homework".
- Tasa de error elevada en la suite de validacion: el 86 % de `mbpp_easy`, el 59 % de `gsm8k_easy`, el 30 % de `arithmetic` y el 30 % de `python_math` se responden de forma incorrecta.
- Las respuestas erroneas tienen la misma apariencia de completitud que las correctas, lo que impide detectar fallos por su forma.
- La puntuacion reportada es optimista: proviene de la mejor de dos ejecuciones sobre un modelo preentrenado compartido.
- Sesgos conocidos: no disponibles.
- Limitaciones de contexto e idioma: no disponibles; la model card no documenta ventana de contexto ni idiomas.
- Licencia MIT: permite uso comercial, pero el modelo no esta pensado para produccion.
- No se documentan cuantizaciones ni formatos de despliegue estandar, lo que anade friccion para integrarlo fuera del runner del curso.

## Enlaces

- Hugging Face: https://huggingface.co/dbr/cs433-teach-the-math
- Repositorio de codigo, informe y notas: https://github.com/a2br/cs433-llm

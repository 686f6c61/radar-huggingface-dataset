# kekchpek/R-WGF-Manifolds

## Resumen

R-WGF-Manifolds es una coleccion de checkpoints de modelos generativos de un solo paso (one-step generation) desarrollados por el usuario kekchpek, publicados como material suplementario de la Seccion 5.4 del articulo "One-Step Generation via Riemannian Wasserstein Gradient Flows" (ICLR 2027). A diferencia de los modelos de lenguaje, estos pesos corresponden a generadores que producen directamente angulos, rotaciones y poses rigidas en un unico forward pass, sin necesidad de procesos iterativos de difusion ni de integracion numerica de flujos.

El repositorio contiene seis conjuntos de datos distintos (Proline, RNA, Fisher, Swiss Roll, SE(3)^4 sintetico y ACRONYM) y, para cada uno, tres variantes de metodo (Sinkhorn, MMD y KL) entrenadas con cinco semillas cada una (0-4). Los pesos se distribuyen en formato Safetensors con precision FP32 y el repositorio completo ocupa 1,0 GB.

Su relevancia radica en que demuestra la aplicacion practica de flujos de gradiente de Wasserstein sobre variedades riemannianas para generar objetos geometricos (rotaciones SO(3), angulos de torsion, poses SE(3)) en un solo paso, lo que reduce drasticamente el coste computacional frente a enfoques de difusion o flow matching multi-paso. El caso mas aplicado es ACRONYM, donde el modelo genera una pose de pinza condicionada a un objeto 3D para tareas de grasp generation.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Generador neuronal de un solo paso entrenado con flujos de gradiente de Wasserstein riemannianos (no es un transformer ni un LLM) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no aplica) |
| Tipos de cuantizacion | no disponible; los pesos se publican en FP32 |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | no disponible |
| Formato de pesos | Safetensors (FP32) |
| Tamano del repositorio | 1,0 GB |
| Metodos incluidos | Sinkhorn, MMD, KL (5 semillas por metodo y dataset) |
| Datasets | Proline, RNA, Fisher, Swiss Roll, SE(3)^4 sintetico, ACRONYM |

## Arquitectura y entrenamiento

Los checkpoints implementan generadores de un solo paso basados en flujos de gradiente de Wasserstein sobre variedades riemannianas, segun el articulo de ICLR 2027. El objetivo es aprender una aplicacion directa desde una distribucion base hasta la distribucion objetivo sobre una variedad (toros, SO(3), SE(3)^n) minimizando una divergencia de Wasserstein. Se exploran tres variantes de coste o divergencia: Sinkhorn (transporte optimo regularizado), MMD (Maximum Mean Discrepancy) y KL (divergencia de Kullback-Leibler).

Cada modelo se entrena durante 20.000 pasos, excepto el checkpoint de ACRONYM, que se entrena durante 86.340 pasos. Para cada combinacion de dataset y metodo se publican cinco semillas (0-4), lo que permite evaluar la varianza del entrenamiento. La salida del generador depende del dataset: dos angulos de backbone (Proline), siete angulos de torsion (RNA), una rotacion 3D (Fisher y Swiss Roll), cuatro poses correlacionadas en SE(3)^4, o una pose de pinza condicionada a un objeto 3D (ACRONYM). La innovacion tecnica principal es la generacion en un unico forward pass, evitando la integracion iterativa de ODE/SDE que requieren los modelos de difusion.

## Capacidades

- Generacion de angulos de backbone en un solo paso (dataset Proline, 2 angulos).
- Generacion de siete angulos de torsion para estructuras de RNA.
- Generacion de rotaciones 3D en SO(3) (datasets Fisher y Swiss Roll).
- Generacion de poses rigidas correlacionadas en SE(3)^4.
- Generacion de poses de pinza condicionadas a un objeto 3D (grasp generation, dataset ACRONYM).
- Generacion one-step: un unico forward pass por muestra, sin pasos iterativos.
- No es un modelo de lenguaje: no soporta generacion de texto, codigo, tool calling, agentes ni capacidades multilingues.
- No dispone de modo de razonamiento (thinking) ni capacidades de vision o audio.

## Casos de uso

- Generacion de poses de agarre en robotica: el checkpoint de ACRONYM produce una pose de pinza condicionada a la geometria de un objeto 3D, util para planificacion de manipulacion en entornos simulados o reales con datos de ShapeNetSem.
- Modelado de angulos de torsion en bioinformatica: el checkpoint de RNA genera siete angulos de torsion en un solo paso, aplicable a muestreo conformacional rapido de estructuras de RNA.
- Modelado de angulos de backbone en proteinas: el checkpoint de Proline genera dos angulos de backbone, util para exploracion de espacio conformacional o generacion de estructuras sinteticas.
- Generacion rapida de rotaciones 3D: los checkpoints Fisher y Swiss Roll permiten muestrear rotaciones en SO(3) en un forward pass, aplicable a simulacion, vision por computador o aumento de datos.
- Generacion de poses rigidas correlacionadas: el checkpoint SE(3)^4 sirve para tareas que requieren muestrear configuraciones conjuntas de varios cuerpos rigidos con dependencias entre ellos.
- Investigacion en metodos generativos: los checkpoints permiten reproducir los resultados de la Seccion 5.4 del articulo y comparar las variantes Sinkhorn, MMD y KL con cinco semillas.
- Evaluacion de metodos de transporte optimo: los distintos checkpoints permiten comparar empiricamente el rendimiento de Sinkhorn, MMD y KL sobre variedades riemannianas.

## Benchmarks y rendimiento

El repositorio publica un indice de checkpoints (checkpoints.csv) con el checksum SHA-256 y la puntuacion de test registrada para cada archivo. Las metricas reportadas son MMD para angulos y rotaciones, MMD^2 conjunto sin escalar para la tarea de cuatro poses y Success@20 (%) para ACRONYM. Los valores numericos concretos no estan disponibles en la informacion proporcionada; consultar checkpoints.csv en el repositorio para los resultados por semilla y metodo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio completo ocupa 1,0 GB en FP32, por lo que cada checkpoint individual es pequeno y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM es suficiente; no se requiere A100, H100 ni RTX 4090 para inferencia.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU consumer moderna (el tamano de cada checkpoint es una fraccion de 1,0 GB).
- Opciones de despliegue: inferencia via PyTorch con el codigo del repositorio R-WGF (`python -m manifolds.sample` para los datasets de variedades y `python -m grasp.sample` para ACRONYM). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles; al ser generacion one-step, la latencia esperada es baja, pero no se publican cifras concretas.

## Comparativa con modelos similares

No disponible. No se proporcionan modelos comparables de la misma categoria (generadores one-step sobre variedades riemannianas) en la informacion disponible.

## Limitaciones y advertencias

- No es un modelo de lenguaje ni un modelo multimodal: no debe evaluarse con criterios de LLM (MMLU, HumanEval, etc.).
- Licencia no disponible: no se especifica si se permite uso comercial; conviene contactar con el autor antes de usarlo en produccion.
- Cada checkpoint esta especializado en un dataset concreto; no existe un modelo unico que cubra todas las tareas.
- El checkpoint de ACRONYM requiere preparar por separado los datos de ACRONYM y ShapeNetSem; las mallas y los datos de entrenamiento se distribuyen aparte.
- Los resultados por semilla pueden variar; el repositorio incluye cinco semillas precisamente para caracterizar esa variabilidad.
- Al ser material suplementario de un articulo de investigacion, la madurez de produccion es limitada y la documentacion depende del repositorio R-WGF.
- Riesgo de alucinacion: no aplica en el sentido de LLM, pero las muestras generadas pueden caer fuera de la distribucion objetivo si la generalizacion del generador es limitada.
- Sesgos conocidos: no disponibles.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kekchpek/R-WGF-Manifolds
- Indice de checkpoints: https://huggingface.co/kekchpek/R-WGF-Manifolds/blob/main/checkpoints.csv
- Paper (OpenReview): https://openreview.net/forum?id=OsIiYKQl5s
- PDF del paper: https://openreview.net/pdf?id=OsIiYKQl5s#page=10
- arXiv: https://arxiv.org/abs/2610.04454
- Project page: https://david-cripto.github.io/rwgf-project-page/
- ACRONYM (NVlabs): https://github.com/NVlabs/acronym#using-the-full-acronym-dataset

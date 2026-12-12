# hsu-lab/ldm-pathology-ssda

## Resumen

`hsu-lab/ldm-pathology-ssda` es un modelo de difusion latente (latent diffusion model, LDM) desarrollado por el laboratorio Hsu para generar imagenes sinteticas de histopatologia en el contexto de adaptacion de dominio semi-supervisada. Acompana al articulo "Semi-Supervised Domain Adaptation with Latent Diffusion for Pathology Image Classification" (Zhang et al., arXiv:2601.17228) y su objetivo es mitigar el desajuste de dominio entre cohortes de tejido patologico distintas, generando muestras que preservan la morfologia del dominio fuente pero incorporan la apariencia del dominio objetivo.

El modelo se entrena con imagenes no etiquetadas de ambos dominios y condiciona la generacion en caracteristicas de un modelo fundacional, la identidad de cohorte y el metodo de preparacion del tejido. Las imagenes generadas se combinan con las imagenes etiquetadas del dominio fuente para entrenar un clasificador descendente (downstream). La implementacion del LDM esta adaptada de PathLDM.

Es relevante porque aborda un problema practico y recurrente en patologia computacional: los modelos entrenados en una cohorte (por ejemplo, un hospital o un escaner) pierden rendimiento al aplicarse en otra. El checkpoint publicado (`last.ckpt`, 5,1 GB de repositorio) permite reproducir la generacion de muestras sinteticas y el pipeline de clasificacion descrito en el articulo. No es un modelo de lenguaje: es un modelo generativo de imagenes medicas, por lo que varias filas de la ficha tecnica no aplican y se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion latente (latent diffusion model), adaptada de PathLDM |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen; no procesa texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (generacion de imagenes de histopatologia) |
| Licencia | no disponible |
| Formato de pesos | checkpoint PyTorch (`.ckpt`) |
| Condicionamiento | Caracteristicas de modelo fundacional, identidad de cohorte y metodo de preparacion del tejido |
| Tamano del repositorio | 5,1 GB |
| Checkpoint publicado | `last.ckpt` (config `feature_cond/uni_and_others_from_scratch_concat.yaml`) |

## Arquitectura y entrenamiento

El modelo es un LDM que opera en el espacio latente de un autoencoder, siguiendo el diseno de PathLDM. La generacion se condiciona de forma concatenada sobre tres senales: caracteristicas extraidas por un modelo fundacional de patologia (referido como "uni" en el nombre de la configuracion), la identidad de la cohorte y el metodo de preparacion del tejido. Esta combinacion es la que permite sintetizar imagenes con la morfologia del dominio fuente y la apariencia del dominio objetivo.

El entrenamiento es semi-supervisado a nivel de dominio: utiliza imagenes no etiquetadas tanto del dominio fuente como del objetivo para ajustar el generador. Las imagenes sinteticas resultantes se combinan con las imagenes etiquetadas del dominio fuente para entrenar el clasificador descendente. El repositorio de GitHub documenta el entrenamiento del autoencoder y del modelo de difusion, el calculo de estadisticas FID y los experimentos de clasificacion. No se especifican en la informacion disponible el numero de imagenes de entrenamiento, la resolucion nativa ni la composicion exacta del dataset.

## Capacidades

- Generacion de imagenes sinteticas de histopatologia condicionadas por cohorte y metodo de preparacion del tejido.
- Transferencia de apariencia entre dominios preservando la morfologia del tejido fuente.
- Aumento de datos para clasificacion downstream en escenarios de adaptacion de dominio semi-supervisada.
- Condicionamiento sobre caracteristicas de un modelo fundacional de patologia.
- Muestreo controlado mediante parametro de escala (`--scale`) y tamano de lote en el script `sample_images_lmdb.py`.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: no es un modelo de lenguaje.
- No dispone de capacidades multilingues, vision general, audio ni modo de razonamiento textual.

## Casos de uso

- Adaptacion de clasificadores entre cohortes: entrenar un clasificador en una cohorte fuente y usar las imagenes sinteticas generadas para acercarlo a la distribucion de una cohorte objetivo, reduciendo la caida de rendimiento por cambio de dominio.
- Armonizacion entre centros hospitalarios: generar muestras que imiten la apariencia de un escaner o protocolo de tincion distinto para aumentar la robustez del modelo ante variaciones de preparacion del tejido.
- Aumento de datos en clases minoritarias: sintetizar imagenes de clases poco representadas en el dominio objetivo combinando el condicionamiento de cohorte con la morfologia fuente.
- Investigacion en adaptacion de dominio: reproducir los experimentos del articulo y comparar estrategias de condicionamiento (caracteristicas fundacionales, cohorte, preparacion) sobre el mismo checkpoint.
- Preentrenamiento y validacion de pipelines de patologia computacional: usar las muestras sinteticas como conjunto de validacion controlado antes de desplegar un clasificador en un nuevo centro.
- Evaluacion de sensibilidad a la tincion: generar variantes sinteticas con distintos metodos de preparacion para medir cuanto afecta este factor al clasificador.
- Docencia y prototipado: disponer de imagenes sinteticas para desarrollar y depurar codigo de clasificacion sin depender de datos clinicos restringidos.

## Benchmarks y rendimiento

Resultados reportados en el conjunto de test de la cohorte objetivo reservada (del articulo y la model card):

| Metrica | Baseline | Con el aumento propuesto |
|---|---:|---:|
| F1 ponderado (weighted F1) | 0,611 | 0,706 |
| F1 macro (macro F1) | 0,641 | 0,716 |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks de lenguaje, ya que no aplican a este modelo. Tampoco se detallan valores FID ni comparaciones con otros metodos de adaptacion de dominio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el checkpoint ocupa aproximadamente 5,1 GB en disco, por lo que la inferencia requiere al menos esa cantidad de memoria mas el overhead del autoencoder y del pipeline de muestreo.
- GPU recomendadas: no especificadas en la informacion disponible; el ejemplo de la model card usa `CUDA_VISIBLE_DEVICES=0` con un unico dispositivo.
- Cabe en GPU de consumo: probablemente si en GPUs con 12-16 GB o mas, dado el tamano del checkpoint, aunque no se confirma en la documentacion.
- Opciones de despliegue: script propio `sample_images_lmdb.py` del repositorio, con entorno conda `environment_olivia.yaml`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles; el ejemplo usa `--batch_size 16`, pero no se reportan tiempos.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ldm-pathology-ssda | LDM condicionado para patologia | no disponible | no aplica | F1 ponderado 0,706 en cohorte objetivo | no disponible | Hugging Face + GitHub |
| PathLDM | LDM para patologia (base de la implementacion) | no disponible | no aplica | no disponible | no disponible | no disponible en la informacion |
| Otros metodos de adaptacion de dominio en patologia | no disponible | no disponible | no aplica | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no admite prompts de texto, tool calling ni tareas de razonamiento general.
- Licencia no declarada: antes de cualquier uso comercial es imprescindible contactar con los autores y verificar los terminos.
- Uso clinico: es una herramienta de investigacion; las imagenes sinteticas no deben emplearse para diagnostico sin validacion exhaustiva y supervision medica.
- Riesgo de artefactos y alucinacion visual: el modelo puede generar estructuras histologicas irreales que sesguen al clasificador descendente si no se filtran.
- Dependencia del modelo fundacional de caracteristicas: el condicionamiento requiere las caracteristicas del modelo "uni", lo que anade una dependencia externa al pipeline.
- Generalizacion limitada: el rendimiento reportado corresponde a una cohorte objetivo concreta; no se garantiza su transferencia a otros tejidos, tinciones o escaneres.
- Sesgos de cohorte: la identidad de cohorte y el metodo de preparacion pueden introducir sesgos sistematicos en las muestras generadas.
- Documentacion incompleta: no se detallan dataset, resolucion, numero de pasos de muestreo ni hiperparametros de entrenamiento en la informacion disponible.
- Repositorio con 0 descargas y 0 likes: ecosistema de validacion practicamente inexistente por el momento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hsu-lab/ldm-pathology-ssda
- Articulo (arXiv): https://arxiv.org/abs/2601.17228
- Codigo y entrenamiento (GitHub): https://github.com/hsu-lab/ldm-pathology-ssda
- PathLDM (implementacion base referenciada): no disponible en la informacion proporcionada

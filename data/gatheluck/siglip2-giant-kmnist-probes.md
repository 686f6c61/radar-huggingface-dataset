# gatheluck/siglip2-giant-kmnist-probes

## Resumen

SigLIP 2 Giant KMNIST probes es un conjunto de dos cabezas de clasificacion (probes) entrenadas sobre el codificador visual congelado de google/siglip2-giant-opt-patch16-384, publicado por el equipo Vision Model Baselines del usuario gatheluck. El objetivo no es ofrecer un modelo generativo, sino servir como referencia reproducible para comparar dos estrategias de adaptacion de un codificador visual de gran tamano a una tarea de clasificacion de imagenes de baja resolucion: linear probing (LP) y attentive probing (AP).

El modelo resuelve un problema metodologico: medir cuanto rendimiento se puede extraer de un backbone congelado sin reentrenarlo. Sobre el split oficial de test de Kuzushiji-MNIST (10.000 imagenes, 10 clases, caracteres japoneses manuscritos en blanco y negro de 28x28), el probe lineal alcanza un 58,15% de top-1 y el probe atencional un 96,57%, una diferencia de casi 38 puntos que ilustra la importancia del diseno del cabezal cuando el dominio de la tarea se aleja del preentrenamiento.

Es relevante ahora porque el ecosistema SigLIP 2 se ha convertido en referencia para vision-lenguaje, y este repositorio aporta artefactos pequenos (solo tensores entrenables, sin pesos del codificador) con verificacion byte a byte y checksums SHA-256, lo que facilita replicar la comparativa de la Figura 5 del proyecto Vision Model Baselines. No es un modelo listo para produccion general, sino un componente de evaluacion y benchmarking.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador visual SigLIP 2 Giant (ViT, patch 16, resolucion 384) congelado + cabeza de clasificacion (lineal o atencional) |
| Parametros totales | No disponible (el repo solo contiene los tensores entrenables de los probes; el codificador se obtiene por separado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision, no de texto; entrada de imagen 224x224) |
| Tipos de cuantizacion | No disponible (pesos en safetensors, sin versiones GGUF/AWQ/GPTQ publicadas) |
| Idiomas soportados | No disponible (tarea de clasificacion de caracteres japoneses kuzushiji; no es un modelo linguistico) |
| Licencia | MIT para los parametros entrenados por el equipo; el dataset KMNIST es CC BY-SA 4.0 |
| Formato de pesos | safetensors (linear-seed-0.safetensors, attentive-seed-0.safetensors) |

## Arquitectura y entrenamiento

El sistema combina un codificador visual SigLIP 2 Giant (variante opt-patch16-384 de Google) que permanece congelado durante todo el entrenamiento, con dos cabezas alternativas. El probe lineal (LP) aplica una capa lineal entrenada sobre la caracteristica MAP pooled de 1.536 dimensiones, previamente normalizada en L2. El probe atencional (AP) proyecta los ultimos tokens de patch a una anchura de 512, aplica un bloque cross-attention/MLP con pre-layer normalization, 32 queries aprendidas y 8 cabezas, promedia las salidas de las queries y pasa el resultado por un clasificador entrenado.

Ambos probes se entrenaron durante 100 epocas con semilla 0 sobre 60.000 imagenes de entrenamiento de Kuzushiji-MNIST y se evaluaron sobre el split oficial de test de 10.000 imagenes con 10 clases. La entrada es de 224x224 con la normalizacion original de SigLIP (media y desviacion tipica de 0,5 por canal RGB). No se reporta uso de RLHF, DPO ni tecnicas de decodificacion especulativa, al tratarse de clasificacion supervisada. La innovacion destacable es la verificacion de exportacion: cada tensor se releyo y comparo byte a byte con el checkpoint de entrenamiento, y se comprobo que checkpoint original y probe recargado producen logits identicos en las 10 clases sobre tres imagenes reales de clases distintas.

## Capacidades

- Clasificacion de imagenes en 10 clases de caracteres kuzushiji japoneses (KMNIST).
- Extraccion de caracteristicas visuales mediante el codificador SigLIP 2 Giant congelado (pooled MAP de 1.536 dimensiones).
- Adaptacion ligera mediante linear probing sobre caracteristicas precalculadas.
- Adaptacion con atencion mediante attentive probing con queries aprendidas.
- Reproducibilidad verificada: checksums SHA-256 y comparacion byte a byte de tensores.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, generacion de texto, vision-lenguaje ni audio.
- No dispone de modo thinking ni capacidades multilingues propiamente dichas.

## Casos de uso

- Benchmark de estrategias de probing: comparar linear frente a attentive probing sobre un backbone congelado para decidir que cabezal conviene en una tarea de vision concreta, usando las cifras de referencia (58,15% frente a 96,57%).
- Investigacion en reconocimiento de caracteres historicos: emplear el probe atencional como linea base para OCR de documentos kuzushiji, dado su 96,57% de top-1 en el split oficial.
- Evaluacion de codificadores visuales: medir la calidad de las representaciones de SigLIP 2 Giant en dominios de baja resolucion y alto contraste, comparando contra otros backbones con el mismo protocolo.
- Reproduccion de resultados academicos: cargar los tensores con el codigo de ejemplo del autor y verificar logits identicos frente al checkpoint archivado, gracias a los checksums incluidos en task_config.json.
- Prototipado de clasificadores con backbone congelado: usar el probe lineal como punto de partida barato (una sola capa sobre 1.536 dimensiones) cuando el presupuesto de computo es minimo.
- Docencia y formacion: ilustrar de forma cuantitativa la diferencia entre un cabezal lineal y uno con atencion sobre caracteristicas congeladas, con artefactos pequenos y faciles de inspeccionar.
- Auditoria de pipelines de evaluacion: validar que la carga de pesos, la normalizacion de imagen y el orden de clases coinciden con los del autor antes de desplegar cualquier sistema derivado.

## Benchmarks y rendimiento

| Probe | Top-1 accuracy | Checkpoint |
|---|---:|---|
| Linear (LP) | 58,15% | weights/linear-seed-0.safetensors |
| Attentive (AP) | 96,57% | weights/attentive-seed-0.safetensors |

Datos sobre el split oficial de test de KMNIST (10.000 imagenes, 10 clases), evaluacion final tras 100 epocas con semilla 0 y codificador congelado. No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ni comparaciones numericas con modelos alternativos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta; el codificador SigLIP 2 Giant (variante giant, patch 16, 384) es un ViT de gran tamano y requiere GPU con memoria amplia, aunque el probe en si anade muy pocos parametros.
- GPU recomendadas: A100, H100 o GPUs de 24 GB o mas para el codificador completo; el probe lineal puede ejecutarse sobre caracteristicas precalculadas en cualquier GPU consumer.
- Cabe en GPU consumer: el probe lineal si se dispone de las caracteristicas pooled ya extraidas; el codificador completo depende de la variante y precision empleada.
- Opciones de despliegue: PyTorch con safetensors y transformers para el codificador; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo generativo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gatheluck/siglip2-giant-kmnist-probes | No disponible (solo cabezas) | Imagen 224x224 | 58,15% LP / 96,57% AP en KMNIST | MIT | Hugging Face |
| google/siglip2-giant-opt-patch16-384 | No disponible en la informacion | Imagen 384 (adaptada a 224 aqui) | No disponible | No disponible en la informacion | Hugging Face |
| Otros probes SigLIP 2 del mismo autor | No disponible | Imagen 224x224 | No disponible | MIT | No disponible en la informacion |

No se dispone de datos numericos de modelos comparables en la informacion proporcionada para establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- El repositorio solo contiene los tensores entrenables de los probes; no incluye el codificador base ni las imagenes del dataset, que deben obtenerse de sus proveedores.
- El rendimiento esta medido exclusivamente en KMNIST; no hay evidencia de generalizacion a otras tareas o dominios.
- El probe lineal (58,15%) es claramente inferior al atencional (96,57%); usar el lineal en produccion sin validar seria arriesgado.
- La evaluacion se realizo con una unica semilla (0) y 100 epocas; no se reporta varianza entre semillas.
- Riesgo de sobreajuste al split oficial si se reutiliza el mismo test para seleccion de hiperparametros.
- El dataset KMNIST se distribuye bajo CC BY-SA 4.0, lo que impone obligaciones de atribucion y compartir igual sobre obras derivadas del dataset, independientemente de la licencia MIT de los pesos.
- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni agentes, y no debe presentarse como tal.
- No hay informacion sobre sesgos, calibracion ni comportamiento fuera de distribucion.
- La fecha de creacion del repositorio (2026-12-03) y el tamano de repo de 0,0 GB deben verificarse antes de integrarlo en pipelines automatizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gatheluck/siglip2-giant-kmnist-probes
- Codificador base: https://huggingface.co/google/siglip2-giant-opt-patch16-384
- Revision fija del codificador: https://huggingface.co/google/siglip2-giant-opt-patch16-384/tree/1c8015dd461630ba471a9e1a382c80dbb8d3a0a0
- Proyecto Vision Model Baselines (Figura 5): https://gatheluck.github.io/VisionModelBaselines/#figure-five
- Dataset Kuzushiji-MNIST: https://github.com/rois-codh/kmnist#license
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- DOI del dataset original: https://doi.org/10.20676/00000341

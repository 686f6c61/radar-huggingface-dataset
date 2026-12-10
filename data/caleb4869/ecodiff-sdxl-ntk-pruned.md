# Caleb4869/EcoDiff-SDXL-NTK-pruned

## Resumen

EcoDiff-SDXL-NTK-pruned es un checkpoint experimental de poda (pruning) del UNet de Stable Diffusion XL, publicado por el usuario Caleb4869 en Hugging Face. El modelo aplica una poda estructurada del 20 % guiada por el teorema del kernel neuronal (NTK) sobre el UNet de SDXL, con el objetivo de reducir el coste computacional de la inferencia manteniendo la calidad de generacion lo mas cerca posible del modelo original. El repositorio incluye el UNet podado serializado como pickle (`pruned_model_20.pkl`) y las mascaras aprendidas por capa (`lambda/epoch_0_step_10_{attn,ff}.pt`).

La relevancia de este artefacto es acotada: no se trata de un modelo base independiente, sino de un experimento de compresion sobre SDXL que requiere el resto de componentes del pipeline (VAE, text encoders, scheduler) para funcionar. La model card reporta metricas FID y CLIP en Flickr y COCO, con una advertencia explicita del propio autor sobre la alta varianza entre semillas de entrenamiento.

No hay informacion sobre licencia, idiomas, pipeline declarado ni parametros totales en los metadatos disponibles. El tamano del repositorio es de 4,2 GB, coherente con un UNet de SDXL en precision de 16 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UNet de difusion (componente de Stable Diffusion XL), podado al 20 % |
| Parametros totales | no disponible (el UNet de SDXL sin podar ronda 2,6 mil millones; el valor podado no se declara) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de difusion de texto a imagen, no autoregresivo) |
| Tipos de cuantizacion | no disponible (el checkpoint se distribuye como pickle, sin variantes GGUF/FP8 declaradas) |
| Idiomas soportados | no disponible (depende de los text encoders del pipeline SDXL, no incluidos) |
| Licencia | no disponible |
| Formato de pesos | pickle (`.pkl`) y tensores PyTorch (`.pt`) para las mascaras |
| Tamano del repositorio | 4,2 GB |
| Pipeline declarado | no disponible |

## Arquitectura y entrenamiento

El modelo es un UNet de difusion correspondiente a Stable Diffusion XL al que se le ha aplicado una poda del 20 % de los canales o pesos, guiada por una proyeccion NTK de dimension 8. Segun la model card, el proceso de aprendizaje de mascaras uso enmascaramiento sigmoideo, con los siguientes hiperparametros: `eps` 0,5, 100 muestras, `beta` 0,5, `ntk_beta` 0,1, learning rate 0,3 para atencion y 0,15 para feed-forward, batch size 4, `init_lambda` 5, semilla 2 y checkpoint en la epoca 0, paso 10. Las mascaras resultantes se guardan por separado en `lambda/epoch_0_step_10_{attn,ff}.pt`, lo que permite inspeccionar que conexiones se conservaron.

No se especifica el dataset de calibracion ni el numero de pasos de entrenamiento mas alla del checkpoint citado. Tampoco se documenta si hubo ajuste fino posterior a la poda ni si se aplico destilacion. La innovacion tecnica declarada es el uso de NTK para guiar la seleccion de pesos a podar, una tecnica que en la literatura de compresion busca preservar la dinamica de entrenamiento del modelo original. La ausencia de detalles sobre el pipeline completo (VAE, text encoders) impide reconstruir el modelo de forma autonoma a partir de este repositorio.

## Capacidades

- Generacion de imagenes texto a imagen condicionada por prompt, una vez integrado en un pipeline SDXL completo.
- Poda del 20 % del UNet, con la intencion de reducir coste de inferencia frente al SDXL original.
- Reutilizacion de las mascaras aprendidas para auditar o reproducir el proceso de poda.
- No se declaran capacidades de tool calling, agentes, vision, audio ni razonamiento multi-paso.
- Soporte multilingue: no disponible (depende de los text encoders de SDXL, no incluidos en el repositorio).
- No se documenta modo thinking ni capacidades especiales adicionales.

## Casos de uso

- Investigacion en compresion de modelos generativos: el checkpoint y las mascaras permiten estudiar el efecto de la poda NTK sobre la calidad de generacion, comparando FID y CLIP frente a SDXL sin podar.
- Despliegue con restricciones de VRAM: al reducir el UNet un 20 %, puede encajar en GPUs con menos memoria que las requeridas por SDXL completo, siempre que se anada el resto del pipeline.
- Prototipado rapido de pipelines de imagen: util para equipos que ya tienen SDXL y quieren probar una variante mas ligera sin cambiar de arquitectura.
- Reproduccion de experimentos: las mascaras guardadas permiten reaplicar la poda sobre otros checkpoints de SDXL y comparar resultados.
- Evaluacion de robustez frente a semillas: la propia model card advierte de la varianza (FID 30-104 en Flickr), lo que lo convierte en un caso de estudio sobre estabilidad de metodos de poda.
- Benchmarking interno de tecnicas de compresion: sirve como linea base para comparar con otras estrategias de pruning o cuantizacion sobre SDXL.

## Benchmarks y rendimiento

| Modelo | Flickr FID | Flickr CLIP×100 | COCO FID | COCO CLIP×100 |
|---|---|---|---|---|
| SDXL sin podar | no disponible | 39,39 | 23,78 | 36,60 |
| Este checkpoint (20 % poda) | 30,26 | 38,70 | 27,43 | 35,86 |

El autor advierte de que los resultados varian sustancialmente entre semillas de entrenamiento (FID en Flickr entre 30 y 104 con semillas 1-4 y ajustes identicos), por lo que las cifras deben interpretarse con cautela. No se aportan resultados de MMLU, HumanEval ni GSM8K, que no aplican a un modelo de difusion.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; al ser un UNet de SDXL podado un 20 %, se espera un consumo inferior al de SDXL completo, pero el pipeline requiere ademas VAE y text encoders.
- GPU recomendadas: no disponible; por tamano del repositorio (4,2 GB) podria caber en GPUs consumer de 8-12 GB si se usa precision reducida, aunque no se confirma.
- Cabe en GPU consumer: probable pero no confirmado por el autor.
- Opciones de despliegue: al distribuirse como pickle, requiere cargar con PyTorch y reconstruir el pipeline SDXL manualmente; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI (no aplicables a difusion en la mayoria de casos).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Poda | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EcoDiff-SDXL-NTK-pruned | no disponible (UNet SDXL podado 20 %) | no aplica | 20 % NTK | no disponible | Hugging Face, 0 descargas |
| Stable Diffusion XL (base) | ~2,6 mil M en UNet | no aplica | ninguna | CreativeML Open RAIL++-M (segun SDXL) | ampliamente disponible |
| Otras variantes podadas de SDXL | no disponible | no aplica | variable | variable | no disponible |

No se dispone de informacion suficiente para comparar con alternativas concretas de poda de SDXL; la comparativa con SDXL base se limita a los datos de la propia model card.

## Limitaciones y advertencias

- Alta varianza entre semillas: el propio autor reporta FID en Flickr entre 30 y 104 con ajustes identicos, lo que cuestiona la reproducibilidad.
- Formato pickle: cargar `.pkl` con PyTorch implica riesgos de seguridad si el origen no es de confianza; se recomienda auditar antes de deserializar.
- Licencia no declarada: no se puede asumir uso comercial; ademas, al derivar de SDXL, podrian aplicar las restricciones de la licencia original.
- Pipeline incompleto: el repositorio solo contiene el UNet podado y las mascaras; sin VAE, text encoders ni scheduler no genera imagenes por si solo.
- Sin documentacion de sesgos: no se detallan sesgos conocidos del modelo ni del dataset de calibracion.
- Riesgo de alucinacion visual: como todo modelo de difusion, puede generar contenido incoherente o no solicitado, agravado por la poda.
- Sin soporte declarado de cuantizacion ni formatos alternativos (GGUF, ONNX), lo que limita el despliegue en entornos no PyTorch.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Caleb4869/EcoDiff-SDXL-NTK-pruned
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.

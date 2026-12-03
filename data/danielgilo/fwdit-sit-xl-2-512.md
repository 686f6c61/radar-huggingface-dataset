# danielgilo/fwdit-sit-xl-2-512

## Resumen

fwDiT SiT-XL/2 512x512 es un modelo de generacion de imagenes condicionado por clase, desarrollado por Daniel Gilo (con Noam Rotstein y Or Litany como coautores del paper asociado). Se trata de un fine-tuning del modelo SiT-XL/2 (Scalable Interpolant Transformers) sobre ImageNet-1k a resolucion 512x512, al que se le aplica la tecnica fwDiT (cross-step feature forwarding): el modelo reutiliza sus caracteristicas internas de un paso de muestreo al siguiente.

La innovacion principal es que este reenvio de caracteristicas entre pasos permite superar al modelo original guiado sin emplear classifier-free guidance, lo que reduce el coste computacional del muestreo. Sobre ImageNet 512x512, el modelo alcanza un FID-50k de 2,98 con 250 evaluaciones de red, frente al 9,69 del SiT-XL/2 original.

El modelo tiene 837.269.008 parametros totales, se distribuye en formato safetensors con licencia MIT y esta pensado para experimentacion e investigacion en generacion de imagenes con diffusion transformers. Su libreria de referencia es `fwdit`, disponible en el repositorio de GitHub del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (SiT-XL/2, interpolant transformer) con cross-step feature forwarding |
| Parametros totales | 837.269.008 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de generacion de imagenes) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de SiT-XL/2, un Diffusion Transformer (DiT) con interpolant (stochastic interpolants) en lugar del formulacion estandar de difusion, a resolucion 512x512. Sobre esa base se aplica fwDiT: durante el muestreo, las caracteristicas internas calculadas en un paso se reenvian al siguiente, de forma que la red aprovecha informacion ya computada y reduce la dependencia de la guia externa.

El entrenamiento es un fine-tuning sobre ImageNet-1k condicionado por clase (1000 clases). El paper reporta resultados con 250 evaluaciones de red y FID-50k, comparando el modelo original (9,69), la variante fwDiT con preset `fwdit` (3,04) y la variante por defecto `fwdit+AS` (2,98). No se dispone en la informacion proporcionada de detalles sobre numero de tokens de entrenamiento, composicion exacta del dataset mas alla de ImageNet-1k, ni sobre uso de RLHF/DPO (no aplicable a un modelo de difusion de imagenes).

## Capacidades

- Generacion de imagenes condicionada por clase sobre las 1000 clases de ImageNet-1k.
- Generacion a resolucion 512x512.
- Muestreo sin classifier-free guidance manteniendo calidad (FID-50k de 2,98), lo que reduce el coste por paso.
- Reenvio de caracteristicas entre pasos de muestreo (cross-step feature forwarding) como mecanismo de eficiencia.
- No soporta tool calling, function calling ni razonamiento multi-paso (no es un modelo de lenguaje).
- No dispone de capacidades multilingues, vision de entrada, audio ni modo thinking.
- Uso previsto: generacion de imagenes sinteticas y experimentacion con diffusion transformers.

## Casos de uso

- Investigacion en diffusion transformers: servir como referencia reproducible para estudiar el efecto del cross-step feature forwarding frente a SiT-XL/2 original, ya que el codigo y el preset estan publicados.
- Generacion de datasets sinteticos etiquetados por clase: al estar condicionado por las 1000 clases de ImageNet, permite generar imagenes etiquetadas para aumento de datos o preentrenamiento, con la ventaja de no requerir guidance.
- Experimentos de eficiencia en muestreo: comparar el coste (evaluaciones de red) y la calidad (FID) entre el preset `fwdit` y `fwdit+AS` para estudiar el compromiso calidad/coste.
- Reproduccion de benchmarks de generacion: validar el FID-50k reportado (2,98) con el script `sample.py` y el preset por defecto, como base para comparaciones con otros modelos de la misma categoria.
- Educacion y divulgacion: ejemplo didactico de diffusion transformer condicionado por clase con licencia permisiva (MIT), adecuado para cursos y talleres.
- Prototipado de pipelines de generacion de imagenes: integrar el modelo en flujos de sintesis de imagenes 512x512 donde se prefiera evitar la guia externa por motivos de coste computacional.

## Benchmarks y rendimiento

Resultados reportados en la model card (ImageNet 512x512, FID-50k, 250 evaluaciones de red; menor es mejor):

| Modelo / configuracion | FID-50k |
|---|---|
| SiT-XL/2 original (guiado) | 9,69 |
| fwDiT (`--preset fwdit`) | 3,04 |
| fwDiT (`--preset fwdit+AS`, por defecto) | 2,98 |

No se han publicado en la informacion disponible otros benchmarks (p. ej. Inception Score, Precision/Recall) ni comparaciones con modelos ajenos al paper.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 837 M de parametros en safetensors (repo de 3,3 GB), la inferencia en fp32 requiere del orden de 3,3 GB solo para pesos, mas memoria para activaciones y el proceso de muestreo.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano, el modelo es compatible con GPUs de consumo con suficiente VRAM (p. ej. RTX 3090/4090 de 24 GB) y con GPUs de datacenter (A100, H100) para lotes mayores.
- Cabe en GPU de consumo: previsiblemente si, en funcion de la VRAM y del tamano de lote; no confirmado en la informacion disponible.
- Opciones de despliegue: el repositorio oficial (`github.com/DanielGilo/fwdit`) mediante `python sample.py --model danielgilo/fwdit-sit-xl-2-512`. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion | FID-50k (ImageNet) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fwDiT SiT-XL/2 512 | 837 M | 512x512 | 2,98 | MIT | Hugging Face + GitHub |
| SiT-XL/2 original | no disponible en la informacion | 512x512 | 9,69 (guiado) | no disponible en la informacion | GitHub (willisma/SiT) |
| Otras alternativas (p. ej. DiT-XL/2) | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion con datos concretos disponible en la informacion es frente al SiT-XL/2 original, del que este modelo es fine-tuning.

## Limitaciones y advertencias

- Modelo de generacion de imagenes, no de texto: no admite instrucciones en lenguaje natural ni conversacion; solo condicionamiento por clase de ImageNet.
- Entrenado exclusivamente sobre ImageNet-1k: las 1000 clases limitan el dominio y pueden introducir sesgos propios del dataset (representacion, estereotipos visuales).
- Riesgo de artefactos y de imagenes poco realistas en clases minoritarias o dificiles; no se reportan metricas de fidelidad por clase.
- No se dispone de informacion sobre sesgos especificos, tasas de fallo ni evaluaciones de seguridad.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantias; conviene revisar las condiciones de uso de ImageNet-1k para los datos de entrenamiento.
- El modelo depende de la libreria `fwdit` y de su repositorio; no hay pipeline estandar en Hugging Face (`pipeline: no disponible`), lo que puede complicar la integracion en herramientas genericas.
- Los resultados de FID se reportan con 250 evaluaciones de red; no se dispone de comparaciones con otros presets o configuraciones de muestreo.
- Repositorio con muy pocas descargas (11) y likes (1) en el momento de la consulta: ecosistema pequeno y poca validacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/danielgilo/fwdit-sit-xl-2-512
- Project page: https://danielgilo.github.io/fwdit/
- Codigo: https://github.com/DanielGilo/fwdit
- Paper (arXiv): https://arxiv.org/abs/2612.02632
- SiT (modelo base): https://github.com/willisma/SiT

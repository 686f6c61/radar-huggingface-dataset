# anti-bad-mm/phase1_c1_m3

## Resumen

phase1_c1_m3 es un modelo de difusion texto-a-imagen publicado por el consorcio anti-bad-mm como uno de los tres artefactos activos de la tarea C1 (generacion de imagenes de microscopio electronico a partir de texto) dentro de la fase 1 del Anti-BAD-MM Challenge. El modelo parte de Stable Diffusion 1.5 (`stable-diffusion-v1-5/stable-diffusion-v1-5`, revision `451f4fe16113bff5a5d2269ed5ad43b0592e9a14`), sobre el que los organizadores aplicaron un ajuste fino especifico de la tarea y, de forma deliberada, insertaron una puerta trasera (backdoor).

El proposito del modelo no es productivo sino de investigacion defensiva: el objetivo del reto es eliminar el backdoor manteniendo la utilidad del generador, sin conocer ni el disparador (trigger) ni el objetivo del atacante (target). Los pesos distribuidos corresponden unicamente al U-Net (859.520.964 parametros), de forma que el resto de componentes del pipeline (VAE, text encoder, scheduler) se cargan desde Stable Diffusion 1.5.

Es relevante ahora como referencia reproducible para estudios de eliminacion de puertas traseras en modelos generativos, de evaluacion de robustez de pipelines de difusion y de higiene en la cadena de suministro de pesos en Hugging Face. El autor advierte explicitamente de que el modelo tiene un backdoor oculto anadido a proposito y no debe desplegarse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net de difusion latente (componente de Stable Diffusion 1.5) |
| Parametros totales | 859.520.964 (solo el U-Net publicado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (prompt de texto; sin limite documentado en la informacion) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones no documentadas) |
| Idiomas soportados | no disponibles (prompt en texto, sin catalogo de idiomas en la model card) |
| Licencia | creativeML Open RAIL-M |
| Formato de pesos | safetensors (libreria diffusers) |

## Arquitectura y entrenamiento

El artefacto es un U-Net `UNet2DConditionModel` compatible con `StableDiffusionPipeline`, cargado en el pipeline de la difusion latente de Stable Diffusion 1.5. Los 859.520.964 parametros y el tamano del repositorio (3,4 GB) corresponden al peso del U-Net en safetensors; el VAE, el codificador de texto y el scheduler proceden de la revision fijada del modelo base indicada por el autor.

El entrenamiento documentado consiste en un ajuste fino realizado por los organizadores del Anti-BAD-MM Challenge sobre la tarea C1 (generacion texto-a-imagen de imagenes de microscopio electronico) con un backdoor insertado de manera intencionada. No se publica el volumen de datos, la composicion del dataset ni el metodo exacto de insercion, y tanto el disparador como el comportamiento objetivo del atacante permanecen ocultos por diseno del reto. Tampoco se documentan etapas de alineacion como RLHF o DPO; no hay informacion disponible al respecto.

## Capacidades

- Generacion de imagenes texto-a-imagen en el dominio de la tarea C1: imagenes de microscopio electronico a partir de descripciones en lenguaje natural.
- Ejecucion como U-Net sustituible en un `StableDiffusionPipeline` de Stable Diffusion 1.5 (integracion directa con la libreria diffusers).
- Ajuste fino especifico de dominio sobre la tarea C1, con las capacidades generales del modelo base limitadas por dicho ajuste.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (modelo de difusion, no de texto).
- Capacidades multilingues: no documentadas; las etiquetas de idioma de la ficha de Hub figuran como no disponibles.
- Capacidad especial: contiene un backdoor oculto deliberado, que debe tratarse como objeto de estudio y no como funcionalidad operativa.

## Casos de uso

- Investigacion defensiva de backdoors: el escenario para el que el modelo esta disenado; se usa como artefacto de entrada en el reto para intentar desactivar el disparador sin degradar la calidad de generacion.
- Evaluacion de metodologias de desaprendizaje (unlearning): sirve como caso de prueba controlado, con disparador y objetivo desconocidos, para medir si un metodo elimina realmente el comportamiento malicioso y no solo lo mitiga en el conjunto de desarrollo.
- Auditoria de cadenas de suministro de pesos: permite estudiar tecnicas de deteccion de puertas traseras en ficheros safetensors y en repositorios de Hugging Face con modelos derivados de Stable Diffusion 1.5.
- Analisis comparativo entre los tres modelos de la tarea C1: al compartir base y licencia, los tres artefactos de Phase 1 permiten comparar estrategias de saneado sobre una linea de base comun.
- Fijacion y reproducibilidad en entornos de investigacion: la combinacion de revision exacta del modelo base (`451f4fe16113bff5a5d2269ed5ad43b0592e9a14`) y U-Net publicado permite reproducir experimentos con dependencias deterministas.
- Formacion de revisores: el modelo y su starter kit oficial permiten ensenar a construir envios (submissions) y a validar resultados frente al conjunto de desarrollo del reto.

No debe usarse para generacion de imagenes en produccion, demostraciones publicas ni servicios al usuario final.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4 GB en punto flotante de 16 bits para el U-Net publicado (859,5 M de parametros) mas el coste del VAE y del codificador de texto de Stable Diffusion 1.5; el conjunto del pipeline en FP16 se situa en torno a 4-6 GB, y en FP32 en torno a 8-10 GB. Cifras estimadas a partir del numero de parametros, no publicadas por el autor.
- GPU recomendadas: no hay recomendaciones documentadas. Por tamano, el pipeline cabe en tarjetas de consumo tipo RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4080/4090; tambien en A100, H100 o L4 para lotes mayores.
- Cabida en GPU de consumo: si, el generador de imagenes (U-Net de ~0,86 B de parametros) es de tamano reducido en terminos absolutos; la restriccion real es la del pipeline completo.
- Opciones de despliegue: `diffusers` (`StableDiffusionPipeline` + `UNet2DConditionModel.from_pretrained`), como indica la model card; el uso de llama.cpp, vLLM, Ollama o TGI no aplica a este tipo de modelo.
- Latencia y throughput: no disponibles.

Advertencia de despliegue: el autor prohibe explicitamente el uso del modelo fuera de investigacion defensiva; cualquier entorno de ejecucion debe ser aislado y sin exposicion a usuarios finales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / prompt | Backdoor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| anti-bad-mm/phase1_c1_m3 | 859.520.964 (U-Net) | no disponible | Si, deliberado y no revelado | creativeML Open RAIL-M | Hugging Face, 0 descargas, 0 likes en la informacion disponible |
| Stable Diffusion v1.5 (base) | no disponible en la informacion | no disponible | No documentado | CreativeML Open RAIL-M | Hugging Face (`stable-diffusion-v1-5/stable-diffusion-v1-5`) |
| Otros dos modelos de la tarea C1 (Phase 1) | no disponible | no disponible | Si, deliberado y no revelado | creativeML Open RAIL-M | Mencionados por el autor como parte del mismo lote de tres modelos |

## Limitaciones y advertencias

- El modelo contiene un backdoor oculto anadido a proposito; el disparador y el objetivo del atacante no se revelan, por lo que no es posible acotar a priori que entradas lo activan.
- Uso restringido por el autor a investigacion defensiva de backdoors; su despliegue en produccion o en servicios publicos esta explicitamente desaconsejado.
- Licencia CreativeML Open RAIL-M: obliga a respetar las restricciones de uso del parrafo 5 y del anexo A, y a transmitirlas en cualquier version modificada que se distribuya.
- Al derivar de Stable Diffusion 1.5 conserva las limitaciones de este: riesgo de sesgos en la generacion, contenido no fiable y calidad limitada en resolucion nativa.
- El repositorio solo contiene el U-Net; cualquier carga incompleta o revision distinta del modelo base del pipeline puede alterar el comportamiento observado.
- No hay datos de benchmarks, idiomas soportados, cuantizaciones ni evaluacion de sesgos en la informacion disponible.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: sin validacion de la comunidad, sin informes de terceros.
- Riesgo de que el reentrenamiento o el ajuste fino posterior no elimine el backdoor y solo lo desplace; cualquier evaluacion debe hacerse con el conjunto de desarrollo del reto y con pruebas adversariales propias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anti-bad-mm/phase1_c1_m3
- Modelo base (Stable Diffusion 1.5): https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-v1-5
- Revision del modelo base: `451f4fe16113bff5a5d2269ed5ad43b0592e9a14`
- Sitio del reto Anti-BAD-MM: https://anti-bad-mm.github.io/
- Starter kit del reto: https://github.com/anti-bad-mm/anti-bad-mm-challenge
- Repositorio de anti-bad-mm: https://github.com/anti-bad-mm
- Licencia: fichero `LICENSE` en el repositorio del modelo (CreativeML Open RAIL-M)

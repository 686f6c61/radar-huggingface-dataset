# lucid-dl/jit-large-16

## Resumen

JiT-L/16 es un modelo generativo de imagenes de tipo transformer puro que opera directamente sobre parches de pixeles, sin autoencoder ni tokenizador intermedios. Lo desarrollan Tianhong Li y Kaiming He (MIT) en el articulo "Back to Basics: Let Denoising Generative Models Denoise" (arXiv:2511.13720), y esta ficha corresponde al port oficial a la libreria Lucid publicado por lucid-dl. El modelo se entrena de forma condicional a clases de ImageNet-1K a resolucion 256x256 y predice directamente la imagen limpia en lugar de predecir el ruido.

Con 458,9 millones de parametros y 88 GFLOPs por paso, JiT-L/16 alcanza un FID-50K de 2,36 y un Inception Score de 298,5 segun los datos del articulo (tabla 7), usando 50 pasos de Heun con classifier-free guidance de 2,4. Es relevante porque demuestra que un transformer plano sobre pixeles, sin compresion latente, puede igualar o superar a los enfoques de difusion basados en espacio latente, simplificando notablemente el pipeline de generacion.

El checkpoint se distribuye en formato safetensors con licencia MIT, ocupa 1,75 GB y esta pensado para inferencia de generacion de imagenes condicional a clase (aunque el pipeline declarado en el Hub es `unconditional-image-generation`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer plano sobre parches de pixeles (patch size 16), prediccion directa de imagen limpia |
| Parametros totales | 458,9 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de generacion de imagenes, no de texto) |
| Tipos de cuantizacion | No disponible (safetensors en float32/float16 segun checkpoint; no se documentan cuantizaciones) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria `lucid`) |

## Arquitectura y entrenamiento

JiT (Just-in-Time) es un transformer estandar aplicado sobre parches de pixeles de 16x16, sin VAE ni tokenizador. A diferencia de los modelos de difusion clasicos que aprenden a predecir el ruido, JiT predice directamente la imagen limpia a partir de la entrada ruidosa, lo que segun los autores simplifica el objetivo de entrenamiento y evita la dependencia de un autoencoder preentrenado. El modelo se entrena sobre ImageNet-1K a 256x256 de forma condicional a clase.

La generacion utiliza un sampler de Heun con 50 pasos y classifier-free guidance de 2,4 sobre tiempos en el intervalo (0,1, 1), que son los valores por defecto del modelo. El checkpoint portado proviene de `jit-l-16/checkpoint-last.pth` (pesos `model_ema1`, los promediados que usa el sampler oficial); los tensores se renombraron sin modificar sus bytes y una pasada forward contra la red oficial difiere como maximo en 4,1e-6 en CPU con float32. No se documentan en la informacion disponible detalles sobre el numero de tokens de entrenamiento ni sobre el uso de RLHF o DPO (no aplica a un modelo generativo de imagenes).

## Capacidades

- Generacion de imagenes condicional a clase de ImageNet-1K a 256x256 pixeles.
- Generacion no condicional (el pipeline declarado en el Hub es `unconditional-image-generation`, aunque la model card muestra uso con etiquetas de clase).
- Prediccion directa de imagen limpia (denoising en un solo objetivo, sin prediccion de ruido).
- Inferencia con sampler de Heun y classifier-free guidance configurables.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (no es un modelo de lenguaje).
- No dispone de modo thinking, vision de entrada ni audio.

## Casos de uso

- Generacion de imagenes sinteticas para aumento de datos: el modelo puede producir imagenes etiquetadas de las 1000 clases de ImageNet-1K, utiles para entrenar clasificadores o detectores con datos adicionales.
- Investigacion en modelos generativos: sirve como referencia reproducible para estudiar transformers planos sobre pixeles sin autoencoder, comparando FID e Inception Score frente a difusion latente.
- Evaluacion de metricas de generacion: al alcanzar FID-50K de 2,36, es adecuado como baseline para medir mejoras en samplers, guidance o arquitecturas.
- Prototipado de pipelines de difusion: su implementacion en Lucid permite experimentar con pasos de Heun, escalas de guidance y tiempos de ruido sin depender de VAE.
- Educacion y divulgacion: la simplicidad arquitectonica (transformer + parches + prediccion de imagen limpia) lo hace util para explicar generacion por denoising sin la complejidad de un espacio latente.
- Generacion de imagenes de bajo coste computacional: con 88 GFLOPs por paso y 458,9 M de parametros, puede ejecutarse en GPUs de consumo para experimentos a pequena escala.

## Benchmarks y rendimiento

Datos del articulo (tabla 7), no remedidos en el port:

| Metrica | Valor | Configuracion |
|---|---|---|
| FID-50K | 2,36 | 50 pasos Heun, CFG 2,4, t en (0,1, 1) |
| Inception Score | 298,5 | Misma configuracion |
| Parametros | 458,9 M | - |
| GFLOPs | 88 | - |

No se han publicado en la informacion disponible resultados comparativos adicionales (por ejemplo, frente a otros modelos de la misma tabla del articulo).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 458,9 M de parametros en float32 el peso ocupa aproximadamente 1,8 GB, y en float16 alrededor de 0,9 GB, mas activaciones para imagenes de 256x256.
- GPU recomendadas: no se especifican en la informacion disponible; el ejemplo de la model card usa el backend `metal` (Apple Silicon).
- Cabe en GPU de consumo: si, dado el tamano del checkpoint (1,75 GB en disco), es compatible con GPUs consumer con al menos 4-6 GB de VRAM en float16, aunque no se documenta oficialmente.
- Opciones de despliegue: libreria `lucid` (unica documentada); no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a generacion de imagenes).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de modelos comparables (mismos parametros, misma tarea o misma arquitectura) para elaborar una tabla rigurosa. La model card solo referencia el repositorio original LTH14/JiT y el articulo arXiv:2511.13720; no incluye cifras de alternativas como DiT, SiT u otros transformers de difusion.

## Limitaciones y advertencias

- Modelo condicional a las 1000 clases de ImageNet-1K: no genera imagenes a partir de texto ni de otras condiciones fuera de las clases de entrenamiento.
- Resolucion fija de 256x256; no se documenta soporte para otras resoluciones.
- Riesgo de sesgos heredados de ImageNet-1K (sesgos de representacion de clases y personas en el dataset de entrenamiento).
- No es un modelo de lenguaje: no tiene capacidades de texto, codigo, matematicas ni multilingues.
- Licencia MIT, permisiva para uso comercial, pero el modelo se distribuye sin garantias y el articulo no detalla evaluaciones de seguridad o filtrado de contenido.
- El pipeline declarado en el Hub es `unconditional-image-generation`, mientras que la model card muestra uso condicional a clase; conviene verificar la firma real de `generate` en la libreria Lucid antes de integrarlo en produccion.
- El port no ha sido remedido: las cifras de FID e Inception Score provienen del articulo original.
- No se documentan cuantizaciones ni formatos alternativos, lo que limita opciones de despliegue fuera de Lucid.

## Enlaces

- Hugging Face: https://huggingface.co/lucid-dl/jit-large-16
- Articulo: https://arxiv.org/abs/2511.13720
- Repositorio original: https://github.com/LTH14/JiT
- Libreria Lucid: https://github.com/lucid-official/lucid

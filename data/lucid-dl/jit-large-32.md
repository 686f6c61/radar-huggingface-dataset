# lucid-dl/jit-large-32

## Resumen

JiT-L/32 es un modelo de generacion de imagenes de tipo Transformer puro (sin autoencoder ni tokenizador) entrenado sobre ImageNet-1K a 512x512. Lo desarrollan Tianhong Li y Kaiming He (MIT) y esta disponible como port oficial para la libreria Lucid bajo el identificador `lucid-dl/jit-large-32`. Su tesis es "volver a lo basico": un Transformer comun sobre parches de pixeles que predice directamente la imagen limpia, sin espacio latente ni compresion previa.

El modelo tiene 461,5 M de parametros, consume 89 GFLOPs por muestra y reporta un FID-50K de 2,53 y un Inception Score de 299,9 en ImageNet 512x512, cifras del paper original (tabla 8) con 50 pasos Heun y classifier-free guidance de 2,5. Es relevante porque demuestra que un diseño minimalista, sin VAE ni tokenizer, puede competir con los modelos de difusion latente establecidos, y porque el port a Lucid facilita su uso reproducible en Metal, CPU o CUDA.

El checkpoint convertido ocupa 1,76 GB en safetensors, se publica con licencia MIT y la verificacion de equivalencia numerica frente a la red oficial muestra una diferencia maxima de 4,6e-6 en forward float32 sobre CPU. Se trata de generacion condicional por clase (etiquetas de ImageNet), aunque el pipeline etiquetado en Hugging Face figura como `unconditional-image-generation`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer puro sobre parches de pixeles (sin autoencoder ni tokenizer) |
| Parametros totales | 461,5 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de generacion de imagen) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de imagen) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria Lucid) |

Otros datos: 89 GFLOPs por muestra, resolucion de salida 512x512, tamano del repositorio 1,8 GB (checkpoint de 1761,65 MB), condicionamiento por indice de clase de ImageNet-1K.

## Arquitectura y entrenamiento

JiT-L/32 es un Transformer estándar aplicado directamente a parches de pixeles de la imagen, sin encoder/decoder convolucional ni espacio latente. En lugar de predecir ruido, el modelo predice la imagen limpia (objetivo de denoising directo), con condicionamiento por clase. El checkpoint publicado corresponde al average de pesos `model_ema1` del fichero `jit-l-32/checkpoint-last.pth` del release original de LTH14/JiT.

Segun el paper (`arXiv:2511.13720`), el entrenamiento se realiza sobre ImageNet-1K y la evaluacion usa 50 pasos Heun con classifier-free guidance de 2,5 y tiempos en el intervalo (0,1, 1), que son los valores por defecto del modelo. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si hubo etapas de RLHF o DPO (no aplicable en un modelo generativo de imagen). La conversion a Lucid renombra tensores y copia los bytes sin cambios; la verificacion contra la red oficial da una diferencia maxima de 4,6e-6 en float32 sobre CPU.

## Capacidades

- Generacion de imagenes condicionada por clase de ImageNet-1K (1000 clases) a 512x512.
- Muestreo por pasos Heun con classifier-free guidance configurable (por defecto CFG 2,5, 50 pasos, tiempos en (0,1, 1)).
- Generacion por lotes: la API acepta un numero `n` de imagenes y un tensor de etiquetas de la misma longitud (por ejemplo `labels = [207, 360]`, `generate(2, labels=labels)`).
- Salida en tensor en el rango aproximado [-1, 1] con forma (n, 3, 512, 512).
- Ejecucion sobre Metal (Apple Silicon) segun el ejemplo de la model card; el port usa la libreria Lucid sobre distintos backends.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues, al no ser un modelo de lenguaje. No hay informacion sobre capacidades de vision (entrada de imagen) u otras modalidades.

## Casos de uso

- Generacion sintetica de imagenes etiquetadas para entrenar o aumentar datasets de clasificacion: usar las etiquetas de clase de ImageNet-1K con `generate(n, labels=...)` para producir lotes equilibrados por clase a 512x512 y estudiar el efecto de datos sinteticos.
- Evaluacion y comparacion de modelos generativos: servir de referencia con FID-50K de 2,53 en ImageNet 512x512 para medir el impacto de cambios en el sampler (pasos, CFG) o de reentrenamientos propios.
- Investigacion sobre arquitecturas sin espacio latente: como baseline de "Transformer puro sobre pixeles" frente a modelos difusion latente con VAE, para medir coste computacional (89 GFLOPs) y calidad.
- Prototipado rapido en Apple Silicon: el ejemplo oficial usa el backend Metal, lo que permite generar imagenes localmente en portatiles Mac sin GPU dedicada para pruebas de concepto e investigacion.
- Calibracion de samplers y guias: emplear el mapa de tiempos (0,1, 1) y CFG para estudiar el compromiso entre fidelidad (FID) y diversidad (Inception Score) en un modelo con hiperparametros documentados.
- Docencia y demostraciones de difusion y denoising: la simplicidad conceptual del modelo (predecir la imagen limpia sin autoencoder) lo hace adecuado para explicar objetivos de entrenamiento y proceso de muestreo en asignaturas de generacion.
- Verificacion de ports y cuantizaciones futuras: al existir una red de referencia y un margen numerico declarado (4,6e-6 en float32), sirve como patron para validar conversiones, cuantizaciones u optimizaciones de inferencia.

## Benchmarks y rendimiento

Resultados reportados en el paper original (tabla 8), no medidos de nuevo en este repositorio; evaluacion con 50 pasos Heun y classifier-free guidance 2,5 sobre tiempos en (0,1, 1), dataset ImageNet-1K a 512x512:

| Metrica | Valor |
|---|---|
| FID-50K | 2,53 |
| Inception Score | 299,9 |
| Parametros | 461,5 M |
| GFLOPs por muestra | 89 |

No se han proporcionado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- Checkpoint en safetensors de 1761,65 MB; el repositorio completo ocupa 1,8 GB. La inferencia en float32 requiere aproximadamente 1,8 GB solo de pesos, mas activaciones y memoria del sampler.
- Opcion verificada por el autor: backend Metal en Apple Silicon (`to("metal")`) con lotes pequenos.
- GPU recomendadas: no disponible de forma explicita; por volumen de parametros y resolucion 512x512, una GPU consumer con 8-12 GB de VRAM es suficiente para inferencia, y una RTX 4090 o tarjeta de gama profesional acelerara lotes mayores.
- Cabe en GPU consumer: si, dado el tamano del checkpoint; no se detallan requisitos por cuantizacion porque no se publican formatos cuantizados.
- Opciones de despliegue: libreria Lucid (`models.jit_large_32_gen`), ejecucion en Metal/CPU/CUDA segun backend. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, propias de modelos de lenguaje.
- Latencia y throughput: no disponibles. El coste por muestra declarado es de 89 GFLOPs a 50 pasos Heun con CFG 2,5.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de otros modelos comparables (parametros, contexto, FID, licencia) para construir una tabla comparativa fiable. El propio paper sugiere la comparacion con modelos de difusion latente y transformers generativos sobre ImageNet, pero no se incluyen cifras aqui.

| Modelo | Parametros | Resolucion | FID-50K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| JiT-L/32 (`lucid-dl/jit-large-32`) | 461,5 M | 512x512 | 2,53 | MIT | Hugging Face + Lucid |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un modelo de generacion de imagenes condicionado por clase de ImageNet-1K: solo genera las 1000 categorias del dataset y no acepta prompts de texto.
- El pipeline en Hugging Face figura como `unconditional-image-generation`, pero la tag tambien indica `class-conditional` y la API exige etiquetas; conviene revisar la condicion de uso segun la libreria.
- Riesgo de sesgos heredados de ImageNet-1K: distribucion de clases, sesgos de representacion y estereotipos propios del dataset.
- No se documentan mecanismos de seguridad de contenido (filtros, watermarking) ni limitaciones de resolucion distintas de 512x512.
- Las cifras de FID e Inception Score son del paper y no se han reproducido en este repositorio; dependen de los hiperparametros del sampler (50 pasos Heun, CFG 2,5, tiempos en (0,1, 1)).
- No hay informacion sobre cuantizaciones, latencia, throughput ni requisitos de memoria medidos en este repositorio.
- Licencia MIT permite uso comercial y modificacion siempre que se conserve el aviso de copyright; verificar el fichero `LICENSE` del repositorio y la licencia del release original de LTH14/JiT.
- Al no ser un modelo de lenguaje, no ofrece capacidades de texto, codigo, tool calling ni agentes; usarlo fuera de generacion de imagen no esta soportado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lucid-dl/jit-large-32
- Paper: https://arxiv.org/abs/2511.13720
- Repositorio original de JiT (LTH14/JiT): https://github.com/LTH14/JiT
- Libreria Lucid: https://github.com/lucid-official/lucid

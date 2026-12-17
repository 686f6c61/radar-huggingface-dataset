# Magicka-AI/blip-base-rsicd

## Resumen

Magicka-AI/blip-base-rsicd es un modelo de generacion de descripciones (image captioning) para imagenes aereas y de teledeteccion, obtenido mediante fine-tuning de Salesforce BLIP-base (blip-image-captioning-base). Lo desarrolla el equipo Magicka de la UNSW Sydney (COMP9444) y su proposito es producir frases en ingles que describan escenas vistas desde satelite o dron, una tarea en la que los modelos genericos de captioning rinden de forma pobre por la perspectiva cenital y el vocabulario especifico del dominio.

El modelo parte de la arquitectura BLIP (vision encoder ViT + text decoder tipo BERT) con 223.971.644 parametros y se ha ajustado sobre el split oficial del dataset RSICD (8.734 imagenes de entrenamiento, 1.094 de validacion y 1.093 de test). El resultado principal es un salto de CIDEr de 0,1367 en zero-shot a 0,9893 en el test oficial tras el fine-tuning, con BLEU-4 de 0,3437 y METEOR de 0,2907.

Su relevancia practica radica en que ofrece una linea base ligera (0,9 GB de repositorio, inferible en CPU) y reproducible para tareas de teledeteccion, con codigo de entrenamiento y evaluacion publicados, y con una comparativa directa frente a un modelo entrenado desde cero (ResNet18-Transformer) que supera en un 33,0 % de CIDEr en test.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BLIP (vision encoder ViT + text decoder transformer tipo BERT) |
| Parametros totales | 223.971.644 (aprox. 224M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en FP16/safetensors; el autor no documenta cuantizaciones) |
| Idiomas soportados | ingles (en) |
| Licencia | BSD-3-Clause |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning completo de Salesforce BLIP-base: se actualizaron los 224M parametros, tanto el vision encoder como el text decoder, sobre una Tesla T4 en FP16 con semilla 42. El entrenamiento uso AdamW con learning rate de 0,00001 para el vision encoder y 0,00003 para el decoder, weight decay 0,05, 5 % de warm-up y decaimiento coseno; batch size 16 con dos pasos de acumulacion (batch efectivo 32). Como aumento de datos se aplicaron rotaciones de cuarto de vuelta y volteos, y se muestreo una referencia distinta por imagen en cada epoca.

La seleccion de checkpoint se hizo por CIDEr aproximado sobre validacion completa, eligiendo la epoca 3, y la evaluacion final se realizo con un pipeline de scoring compartido (tokenizacion PTB y metricas COCO caption contra cinco referencias por imagen). El dataset RSICD aporta 8.734 imagenes de entrenamiento, 1.094 de validacion y 1.093 de test. El autor advierte de una fuga parcial: 598 imagenes de validacion tienen una referencia que tambien aparece en entrenamiento tras normalizar mayusculas y espacios, por lo que se reporta tambien una "clean validation" de 496 imagenes. No se documenta uso de RLHF ni DPO.

## Capacidades

- Generacion de descripciones en ingles para imagenes aereas y de teledeteccion (escenas de aeropuerto, puerto, campo, edificios, etc.).
- Pipeline `image-to-text` compatible con `transformers` (`BlipForConditionalGeneration` y `BlipProcessor`).
- Decodificacion configurable mediante parametros explicitos (`num_beams`, `min_length`, `max_length`, `repetition_penalty`, `do_sample`).
- Inferencia en CPU y GPU; el autor reporta que funciona en CPU, aunque recomienda pasar los parametros de decodificacion explicitamente porque los valores por defecto del decoder difieren si se omiten.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision generalista fuera de captioning, audio ni modo thinking.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Etiquetado automatico de imagenes satelitales en catalogos: el modelo genera una frase descriptiva por imagen que puede usarse como metadato indexable en un sistema de busqueda de imagenes de teledeteccion, aprovechando su especializacion en vocabulario aereo.
- Generacion de descripciones para datasets de teledeteccion: sirve como linea base reproducible para comparar nuevos modelos de captioning sobre RSICD, con metricas y scripts de evaluacion publicados.
- Monitorizacion de infraestructura: en un pipeline periodico de imagenes de dron o satelite, el modelo produce descripciones que se filtran por palabras clave (puerto, aeropuerto, edificios) para detectar cambios en zonas de interes.
- Anotacion asistida para anotadores humanos: las descripciones generadas se ofrecen como borrador editable, reduciendo el tiempo de etiquetado en proyectos de cartografia.
- Educacion e investigacion: su tamano (224M parametros, 0,9 GB) y su licencia BSD-3-Clause permiten ejecutarlo en portatiles o en CPU para practicas de vision por computador y teledeteccion.
- Prototipado rapido de aplicaciones de accesibilidad: generar texto alternativo en ingles para imagenes aereas en visores o informes, con la advertencia de revisar conteos y relaciones espaciales antes de publicar.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre RSICD (una descripcion por imagen, cinco referencias, tokenizacion PTB, metricas COCO caption):

| Split | BLEU-1 | BLEU-2 | BLEU-3 | BLEU-4 | METEOR | ROUGE-L | CIDEr |
|---|---:|---:|---:|---:|---:|---:|---:|
| Validation | 0,7926 | 0,6858 | 0,5996 | 0,5268 | 0,4181 | 0,7191 | 3,0105 |
| Clean validation | 0,7195 | 0,5824 | 0,4753 | 0,3882 | 0,3485 | 0,5902 | 1,9592 |
| Test | 0,6910 | 0,5243 | 0,4184 | 0,3437 | 0,2907 | 0,5200 | 0,9893 |

Comparativa interna reportada: el CIDEr en test es un 33,0 % superior al del modelo entrenado desde cero (Magicka-AI/rsicd-resnet18-transformer), aunque los sistemas difieren en tamano, arquitectura y decodificacion. El zero-shot BLIP-base obtuvo CIDEr 0,1367 en test. El autor senala que un unico seed de entrenamiento limita las conclusiones sobre variabilidad entre ejecuciones.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por tamano (224M parametros en FP16, aprox. 0,45 GB de pesos) cabe holgadamente en GPUs consumer de 4-8 GB.
- GPU recomendadas: el autor entreno en una Tesla T4; para inferencia son suficientes GPUs consumer como RTX 3060, RTX 4070 o RTX 4090, y tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 2-4 GB de VRAM.
- Opciones de despliegue: `transformers` (libreria oficial del modelo); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y el formato safetensors no es directamente compatible con llama.cpp.
- Latencia y throughput: no disponibles; el autor solo menciona una comprobacion en CPU sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (RSICD test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Magicka-AI/blip-base-rsicd | 224M | no disponible | CIDEr 0,9893; BLEU-4 0,3437 | BSD-3-Clause | Hugging Face, transformers |
| Salesforce/blip-image-captioning-base (zero-shot) | 224M | no disponible | CIDEr 0,1367 en RSICD test | BSD-3-Clause (modelo base) | Hugging Face, transformers |
| Magicka-AI/rsicd-resnet18-transformer (desde cero) | no disponible | no disponible | CIDEr aprox. 0,74 (33 % inferior) | no disponible | Hugging Face |

No se dispone de datos de otros modelos de captioning de teledeteccion en la informacion proporcionada para ampliar la comparativa.

## Limitaciones y advertencias

- Riesgo de alucinacion: el autor recomienda verificar conteos de objetos y relaciones espaciales contra la imagen antes de usar las descripciones en investigacion; en los ejemplos publicados, el modelo fine-tuned no reconoce el aeropuerto en una de las imagenes de test que el zero-shot si identifica.
- Sesgos y fuga de datos: 598 de las 1.094 imagenes de validacion comparten referencia con el entrenamiento tras normalizacion, por lo que las metricas de validacion completa estan infladas; la clean validation (CIDEr 1,9592) es la referencia mas honesta.
- Variabilidad: resultados con un unico seed de entrenamiento; no hay estimacion de varianza entre ejecuciones.
- Idioma: solo ingles; no se documenta soporte multilingue.
- Dominio: especializado en imagenes aereas de RSICD; su rendimiento fuera de ese dominio (fotografia natural, otras resoluciones o sensores) no esta documentado.
- Restricciones de licencia: BSD-3-Clause permite uso comercial con atribucion y sin endoso; debe conservarse el aviso de copyright. El modelo base Salesforce BLIP-base tambien es BSD-3-Clause.
- Caveat de produccion: los parametros de decodificacion deben pasarse explicitamente; en la comprobacion en CPU del autor, el decoder uso valores por defecto distintos al omitirlos, pese a incluir `generation_config.json`.
- Dependencia de version: el autor indica `transformers==5.22.1` para reproducir el ejemplo; otras versiones pueden comportarse de forma distinta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Magicka-AI/blip-base-rsicd
- Modelo base: https://huggingface.co/Salesforce/blip-image-captioning-base
- Modelo comparado (ResNet18-Transformer): https://huggingface.co/Magicka-AI/rsicd-resnet18-transformer
- Coleccion de captioning de teledeteccion: https://huggingface.co/collections/Magicka-AI/remote-sensing-image-captioning
- Codigo de entrenamiento y evaluacion: https://github.com/Weittgenstein/RemoteSensing-Captioning
- Demo local: https://github.com/Weittgenstein/RemoteSensing-Captioning/tree/main/demo
- Ejemplos de captions: https://github.com/Weittgenstein/RemoteSensing-Captioning#example-captions
- Indice de experimentos: https://github.com/Weittgenstein/RemoteSensing-Captioning/blob/main/results/README.md
- Release de pesos: https://github.com/Weittgenstein/RemoteSensing-Captioning/releases/tag/trackb-blip-final-v1.0
- Dataset RSICD: https://github.com/201528014227051/RSICD_optimal
- Paper de RSICD (Lu et al.): https://doi.org/10.1109/TGRS.2017.2776321
- Configuracion de generacion: https://huggingface.co/Magicka-AI/blip-base-rsicd/blob/main/generation_config.json
- Evaluacion: https://huggingface.co/Magicka-AI/blip-base-rsicd/blob/main/evaluation.json
- Metricas de validacion: https://huggingface.co/Magicka-AI/blip-base-rsicd/blob/main/val_metrics.json
- Metricas de test: https://huggingface.co/Magicka-AI/blip-base-rsicd/blob/main/test_metrics.json

# cyttic/exp42-crnn-p3pre-pinkasglyph-f0k12p-llmgen-50k

## Resumen

`exp42-crnn-p3pre-pinkasglyph-f0k12p-llmgen-50k` es un modelo de reconocimiento optico de caracteres (OCR) basado en una red neuronal recurrente convolucional (CRNN) con salida CTC, publicado por el usuario `cyttic` dentro de una serie experimental denominada "Pinkas pilot (exp42)". No es un modelo de lenguaje generativo: su tarea es transcribir lineas de texto manuscrito o impreso —en concreto paginas del dataset Pinkas— a partir de imagenes, produciendo secuencias de caracteres.

El modelo fue entrenado desde cero (pretrain from scratch) con semilla 42 sobre el conjunto sintetico `cyttic/heb-pinkasglyph-f0k12p-llmgen-50k`, en la variante de ejecucion `crnn_f0k12p_p3pre`, con augmentation desactivada en entrenamiento. El autor reporta una evaluacion en 3 paginas de desarrollo (108 lineas, con contraste estirado y decodificacion greedy) de CER 0.5025 y WER 0.9956, lo que sitúa su rendimiento actual en un rango experimental y no en un nivel utilizable en produccion.

Su interes es principalmente como referencia reproducible de investigacion: documenta configuracion de entrenamiento, paginas retenidas, ficheros de resultados y predicciones de desarrollo, y su peso es muy pequeno (5.329.926 parametros), apto para experimentacion rapida en una sola GPU consumer o incluso en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: modelo de vision/OCR, no autoregresivo) |
| Tipos de cuantizacion | no disponible; pesos en safetensors, sin variantes GGUF/Ollama publicadas |
| Idiomas soportados | no disponibles en metadatos; el entrenamiento se realiza sobre el dataset Pinkas |
| Licencia | CC-BY-NC-SA-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN con cabecera CTC: extractor convolucional sobre la imagen de linea seguido de capa recurrente y clasificacion por paso temporal con funcion de perdida Connectionist Temporal Classification. No se dispone de la configuracion exacta de capas, canales, dimension oculta ni resolucion de entrada en la informacion facilitada.

El entrenamiento parte de inicializacion aleatoria (pretrain from scratch), semilla 42, sobre el conjunto sintetico `cyttic/heb-pinkasglyph-f0k12p-llmgen-50k`, con augmentation desactivada. La particion corresponde a "A1 rotation fold 0", con unas paginas retenidas para evaluacion: pinkas:Page 127_1, pinkas:Page 122_2, pinkas:Page 113_2, pinkas:Page 121_1, pinkas:Page 114_2 y pinkas:Page 116_1. No se reporta numero de tokens, epocas, regimen de RLHF/DPO (no aplica a OCR) ni tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Reconocimiento de texto en imagenes de linea (OCR) mediante transcripcion secuencia a secuencia.
- Decodificacion CTG/CTC greedy integrada en el flujo de inferencia.
- Entrenado sobre datos del dataset Pinkas y, segun el autor, sobre un conjunto sintetico generado para la tarea.
- Sin soporte documentado de tool calling, function calling ni agentes.
- Sin modo "thinking" ni etiquetas think.
- Sin capacidades de vision general (VQA, grounding), audio, traduccion ni generacion de texto libre.
- Capacidades multilingues: no disponibles; los metadatos no declaran idiomas y el dataset Pinkas esta ligado a su propio dominio.
- No soporta razonamiento multi-paso ni conversacion multi-turno: es un modelo de vision discriminativo, no un LLM.

## Casos de uso

- Linea base reproducible en investigacion de OCR: sirve para comparar configuraciones del pipeline `crnn_f0k12p_p3pre` frente a variantes posteriores de la serie exp42, dado que el autor publica resultados y predicciones de desarrollo.
- Evaluacion de metodos de aumento de datos y preprocesado (contraste, rotacion): al estar desactivado el augmentation, permite aislar el efecto de cambios en la entrada sobre el CER.
- Prototipado de transcripcion sobre documentos del dominio Pinkas en entornos academicos, con la cautela de que el CER 0.5025 y el WER 0.9956 reportados implican una transcripcion muy degradada.
- Experimentos de cuantizacion y exportacion a formatos ligeros: con 5,33 M de parametros es un banco de pruebas barato para pipelines de conversion a GGUF u ONNX (aunque no se publican esas variantes).
- Docencia y formacion tecnica: ejemplo completo de un proyecto de OCR con particiones documentadas, fichero `results.json` y predicciones TSV para ilustrar evaluacion con CER y WER.
- Deteccion temprana de regresiones en datos sinteticos: las paginas retenidas y el conjunto generativo permiten comprobar si un cambio en el generador de datos afecta al lector.
- Despliegue en CPU para tests unitarios de pipelines de OCR, dado su tamano reducido.
- No es adecuado para atencion al cliente, generacion de codigo, agentes, resumen o traduccion: no dispone de esas capacidades.

## Benchmarks y rendimiento

| Metrica | Valor | Notas |
|---|---|---|
| CER (dev) | 0.5025 | 3 paginas, 108 lineas, contraste estirado, greedy |
| WER (dev) | 0.9956 | Mismo conjunto de desarrollo |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible; no aplican a un modelo de OCR. No se ofrecen comparaciones cuantitativas con otros lectores en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (5,33 M de parametros, ~21 MB solo de pesos) mas el coste de activaciones, cuyo tamano depende de la resolucion de imagen y no se especifica; en la practica cabe con holgura en cualquier GPU con 4-8 GB.
- GPU recomendadas: cualquiera de gama consumer (GTX 1060, RTX 2060, RTX 3050, RTX 4090) y aceleradoras de centro de datos (A100, H100) aunque estas ultimas resultan sobredimensionadas.
- Cabe en GPU consumer: si, en todas las gamas actuales; tambien es viable en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: los pesos estan en safetensors, por lo que la carga se realiza con `safetensors` y el framework de entrenamiento original (no especificado en la informacion disponible). No hay soporte publicado para vLLM, TGI, llama.cpp ni Ollama; el modelo no es un LLM y no utiliza esos runtime en su forma habitual.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la informacion proporcionada. Como referencia estructural, los modelos de la familia CRNN+CTC con orden de magnitud de 5-10 M de parametros son habituales en OCR de lineas (por ejemplo, variantes ligeras de CRNN para reconocimiento de texto); sin embargo, no hay cifras verificables en esta ficha para comparar CER, WER, contexto ni licencia con alternativas concretas. Otros modelos comparables: no disponible.

| Modelo | Parametros | Contexto | CER dev | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-p3pre-pinkasglyph-f0k12p-llmgen-50k | 5.329.926 | no aplica | 0.5025 | CC-BY-NC-SA-4.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Rendimiento pobre en la evaluacion publicada: CER 0.5025 y WER 0.9956 sobre 108 lineas de desarrollo implican que aproximadamente la mitad de los caracteres se transcriben mal; no debe usarse en produccion sin reevaluacion y reentrenamiento.
- Evaluacion muy reducida: solo 3 paginas y 108 lineas, con contraste estirado y decodificacion greedy; la varianza de las metricas es alta y no hay conjunto de test independiente publicado.
- Sesgos de dominio: entrenado solo con datos sinteticos del domino Pinkas; es esperable una degradacion fuerte fuera de ese tipo de documento, de su resolucion y de su tipografia/manuscrito.
- Riesgo de alucinacion: en OCR se manifiesta como sustituciones, inserciones y omisiones de caracteres; con WER cercano a 1 el texto de salida puede ser muy divergente de la fuente.
- Idiomas no declarados en los metadatos: no hay garantia de cobertura linguistica fuera de los datos de entrenamiento.
- Restriccion de licencia: CC-BY-NC-SA-4.0 prohibe el uso comercial y exige atribucion y compartir bajo la misma licencia las obras derivadas; ademas impone condiciones de ShareAlike que pueden afectar a productos derivados.
- Sin datos de infraestructura: no se publican requisitos de preprocesado exactos, resolucion de entrada ni script de inferencia en los metadatos; sera necesario consultar el repositorio del autor.
- Repositorio con tamano reportado de 0.0 GB y 0 descargas, lo que sugiere que los artefactos pueden residir fuera del arbol principal de safetensors o que el repo esta practicamente vacio; conviene verificar los ficheros (`model.safetensors`, `results.json`, `dev_predictions.tsv`, train log) antes de integrarlo.
- Fecha de creacion y actualizacion en 2026-12; es un experimento reciente y sin validacion comunitaria (1 like, 0 descargas).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3pre-pinkasglyph-f0k12p-llmgen-50k
- Conjunto de datos sintetico referenciado: `cyttic/heb-pinkasglyph-f0k12p-llmgen-50k` (enlace no disponible en la informacion proporcionada)
- Dataset Pinkas: Rabaev, Kurar Barakat, El-Sana, "The Pinkas Dataset", Zenodo 2019 (CC-BY-4.0); enlace directo no disponible en la informacion proporcionada
- Paper, blog, repositorio de codigo y demos: no disponibles en la informacion proporcionada

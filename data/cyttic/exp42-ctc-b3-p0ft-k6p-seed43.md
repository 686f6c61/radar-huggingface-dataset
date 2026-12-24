# cyttic/exp42-ctc-b3-p0ft-k6p-seed43

## Resumen

exp42-ctc-b3-p0ft-k6p-seed43 es un checkpoint de reconocimiento de texto manuscrito (lector CTC) desarrollado por el usuario cyttic, correspondiente al piloto "Pinkas" (exp42), run `b3_k6_s43`. Se trata de un finetune del modelo `cyttic/exp39-ctc-human10bi-hhdgeom-llmgen-50k` con semilla 43, entrenado sobre 136 lineas reales del dataset Pinkas repartidas en 6 paginas de adaptacion. El modelo se publica como pesos en formato safetensors con un total de 87.279.756 parametros (entorno a 87 M) y un tamano de repositorio de 0,3 GB.

El problema que aborda es el reconocimiento optico de escritura manuscrita historica, concretamente sobre el corpus Pinkas (registros comunitarios judios historicos). Es relevante dentro de un programa experimental de adaptacion de un lector CTC base a dominios concretos con muy pocos datos etiquetados (136 lineas), lo que lo convierte en una referencia de estudio sobre fine-tuning en regimen de baja supervision mas que en un modelo de proposito general.

El autor reporta en la model card un CER de 0,4124 y un WER de 0,9077 sobre el conjunto de desarrollo (3 paginas, 108 lineas, con contraste estirado y decodificacion greedy). No aporta informacion sobre pipeline, idiomas ni arquitectura detallada mas alla de la naturaleza CTC del lector.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lector de texto manuscrito con salida CTC (detalles internos no disponibles) |
| Parametros totales | 87.279.756 (87,3 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (solo safetensors en el repo) |
| Idiomas soportados | No disponible |
| Licencia | cc-by-nc-sa-4.0 (Creative Commons Attribution-NonCommercial-ShareAlike 4.0) |
| Formato de pesos | safetensors |

Metadatos adicionales del Hub: pipeline no disponible, 0 descargas, 0 likes, creado el 2026-12-01 y actualizado el 2026-12-17, region `us`.

## Arquitectura y entrenamiento

La model card describe el modelo como un "vit CTC reader", es decir, un lector de texto manuscrito con backbone de tipo Vision Transformer y cabeza de conexionismo temporal (CTC) para la decodificacion de secuencias de caracteres. No se especifican dimensiones de parches, numero de capas, resolucion de entrada ni tamano de vocabulario; el unico dato arquitectonico verificable es el recuento total de parametros (87,3 M) extraido de los metadatos del Hub.

El entrenamiento consiste en un finetune del checkpoint `cyttic/exp39-ctc-human10bi-hhdgeom-llmgen-50k` con semilla 43, realizado sobre 136 lineas reales del Pinkas Dataset en 6 paginas de adaptacion. Se trata, por tanto, de un ajuste de dominio en regimen de baja supervision. El autor incluye en el repositorio `results.json`, `dev_predictions.tsv` y un log de entrenamiento, pero no detalla en la model card el numero de tokens, la composicion del dataset, el esquema de aumentos ni si hubo etapas de RLHF o DPO (en un lector CTC no cabe esperar RLHF en el sentido de LLM). La evaluacion declarada usa decodificacion greedy sobre 3 paginas de desarrollo (108 lineas) con contraste estirado.

## Capacidades

- Reconocimiento de texto manuscrito linea a linea mediante decodificacion CTC.
- Salida a nivel de caracter con metrica CER y a nivel de palabra con metrica WER.
- Adaptacion a dominio historico: ajustado sobre lineas reales del dataset Pinkas.
- Normalizacion implicita de contraste documentada por el autor ("contrast-stretched") en el flujo de evaluacion.
- No se documentan capacidades de generacion de texto libre, razonamiento, codigo, matematicas, vision general, audio, tool calling, function calling ni comportamiento agentico.
- No se documenta modo thinking ni etiquetas think.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Digitalizacion de registros comunitarios historicos (Pinkas): el modelo esta ajustado especificamente sobre lineas reales de este corpus, por lo que su uso natural es la transcripcion asistida de paginas escaneadas de estos libros, con revision humana posterior dado el CER reportado del 41 %.
- Investigacion sobre fine-tuning de bajo recurso en OCR manuscrito: sirve como punto de referencia reproducible (semilla 43, 6 paginas, 136 lineas) para medir cuanto mejora un lector CTC base al adaptarse a un dominio concreto.
- Benchmark interno de pipelines de preprocesado: al publicar `dev_predictions.tsv` y `results.json`, permite comparar variantes de normalizacion (por ejemplo, estiramiento de contraste) frente a la salida greedy de referencia.
- Generacion de transcripciones preliminares para indexacion y busqueda: aunque el WER de 0,9077 limita el uso directo, la salida puede alimentar motores de busqueda tolerantes a errores o servir de borrador para etiquetado posterior.
- Anotacion asistida en proyectos de humanidades digitales: el modelo puede proponer hipotesis de transcripcion sobre nuevas paginas del mismo dominio y reducir el esfuerzo de anotadores humanos, siempre con validacion manual.
- Estudio comparativo de checkpoints de una misma familia experimental (runs `b3_k6_s43` frente a otras semillas y configuraciones del autor) para analizar varianza entre semillas y efecto del numero de paginas de adaptacion.
- Filtrado de calidad de escaneos: la magnitud del error por linea puede utilizarse como senal heuristica para detectar paginas mal escaneadas o con contraste deficiente que requieran reprocesado.

## Benchmarks y rendimiento

Los unicos resultados publicados en la informacion disponible son los del conjunto de desarrollo del propio autor:

| Conjunto | Paginas | Lineas | Decodificacion | CER | WER |
|---|---|---|---|---|---|
| Dev (Pinkas, contraste estirado) | 3 | 108 | Greedy | 0,4124 | 0,9077 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, y no hay comparaciones con modelos de la misma categoria en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 0,35 GB solo para pesos (87,3 M x 4 bytes), mas activaciones; en fp16/bf16 alrededor de 0,18 GB de pesos. Con 0,3 GB de repositorio, el modelo cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU moderna con al menos 2-4 GB de VRAM es suficiente; tarjetas como RTX 3060, RTX 4060, RTX 4090, A10, L4, A100 o H100 pueden ejecutarlo sin problema. No se requieren GPU de datacenter.
- Cabe en GPU consumer: si, en practicamente todas las GPU discretas actuales e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: el autor solo distribuye `model.safetensors`, sin pesos GGUF ni integracion declarada con vLLM, llama.cpp, Ollama o TGI. La carga requerira el codigo de inferencia del autor (no incluido en la informacion disponible) o una implementacion propia compatible con la arquitectura ViT + CTC.
- Latencia y throughput estimados: no disponibles. No se aportan mediciones de tiempo por linea ni de lineas por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/exp42-ctc-b3-p0ft-k6p-seed43 | 87,3 M | No disponible | CER 0,4124 / WER 0,9077 en dev Pinkas (108 lineas) | cc-by-nc-sa-4.0 | Hugging Face (0 descargas) |
| cyttic/exp39-ctc-human10bi-hhdgeom-llmgen-50k | No disponible | No disponible | No disponible | No disponible | Hugging Face (checkpoint base citado por el autor) |
| Otros lectores CTC de la misma familia exp42 (otras semillas/configuraciones) | No disponible | No disponible | No disponible | No disponible | No disponible en la informacion proporcionada |

No se dispone de datos suficientes para comparar con modelos de OCR manuscrito ampliamente conocidos (por ejemplo, familias publicas de reconocimiento de escritura historica), ya que la informacion proporcionada no incluye resultados de terceros ni mediciones bajo protocolos comunes.

## Limitaciones y advertencias

- Rendimiento bajo en terminos absolutos: CER de 0,4124 y WER de 0,9077 sobre 108 lineas de desarrollo implican que mas del 40 % de caracteres y cerca del 91 % de palabras se transcriben de forma incorrecta; no es apto para transcripcion automatica sin revision humana.
- Evaluacion muy limitada: solo 3 paginas y 108 lineas de desarrollo, con una unica configuracion de decodificacion (greedy) y preprocesado especifico (contraste estirado); la generalizacion a otras paginas o condiciones de escaneo no esta demostrada.
- Entrenamiento con datos muy escasos (136 lineas, 6 paginas): riesgo alto de sobreajuste al dominio y de sensibilidad a variaciones de estilo, tinta, soporte o resolucion.
- Licencia cc-by-nc-sa-4.0: prohibido el uso comercial y obligacion de compartir bajo la misma licencia las obras derivadas; ademas, el dataset Pinkas se cita como CC-BY-4.0, por lo que hay que respetar ambas condiciones al redistribuir.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al tratarse de un corpus historico concreto, el modelo refleja las caracteristicas graficas de ese material.
- Riesgo de alucinacion en el sentido de sustituciones y omisiones de caracteres: la decodificacion CTC puede producir inserciones, borrados y sustituciones sistematicas, especialmente en palabras poco frecuentes o de grafia irregular.
- Idiomas soportados no declarados; no se puede asumir cobertura multilingue.
- Sin pipeline ni codigo de inferencia publicado en la informacion disponible: la reproducibilidad depende de reconstruir el flujo del autor.
- Checkpoint experimental (0 descargas, 0 likes): no hay evidencia de uso en produccion ni de mantenimiento posterior.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-ctc-b3-p0ft-k6p-seed43
- Checkpoint base citado por el autor: https://huggingface.co/cyttic/exp39-ctc-human10bi-hhdgeom-llmgen-50k
- Dataset citado (Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019, CC-BY-4.0): referencia bibliografica sin URL incluida en la informacion proporcionada.
- Otros enlaces (paper, blog, repositorio de codigo, demo): no disponibles en la informacion proporcionada.

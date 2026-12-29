# cyttic/exp46-vit-pre-hhd

## Resumen

`cyttic/exp46-vit-pre-hhd` es un modelo de Vision Transformer (ViT) con cabeza CTC, desarrollado por el usuario cyttic, orientado al reconocimiento de texto en documentos historicos manuscritos (HWR) sobre el conjunto de datos Pinkas. Se trata de un experimento de preentrenamiento desde cero (run `pre_H`, semilla 42) sobre el conjunto de preentrenamiento `cyttic/hhd-optionb-split`, sin ajuste posterior sobre los datos de evaluacion. El modelo emplea una arquitectura transformer pura con decodificacion greedy CTC y entrenamiento con aumento de datos activado (`exp42_pinkas/pinkas_augment.py`). Es relevante en el contexto de investigacion abierta sobre lectura automatica de registros manuscritos historicos, un dominio de bajo recurso donde los modelos genericos de OCR rinden mal y donde la reproducibilidad de los experimentos es escasa. Los resultados publicados en la model card son modestos (CER 0,5338 y WER 0,9717 en 3 paginas de desarrollo con 108 lineas), lo que lo situa como un punto de partida experimental mas que como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) con cabeza de decodificacion CTC |
| Parametros totales | 88.496.664 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el autor no documenta cuantizaciones) |
| Idiomas soportados | no disponible (el modelo se evalua sobre manuscritos del dominio Pinkas; el idioma de los documentos no se explicita en la informacion disponible) |
| Licencia | MIT |
| Formato de pesos | safetensors (tamano del repo: 0,4 GB) |

## Arquitectura y entrenamiento

El modelo combina un Vision Transformer como codificador de imagen con una cabeza CTC para la transcripcion secuencial de lineas de texto manuscrito. Se ha entrenado desde cero (no se indica inicializacion a partir de un ViT preentrenado en ImageNet u otra fuente) con semilla 42 y sobre el conjunto de preentrenamiento `cyttic/hhd-optionb-split`. El entrenamiento utilizo aumento de datos a nivel de pagina o linea (`pinkas_augment.py`), lo que sugiere transformaciones de imagen como estirado de contraste, recorte o perturbaciones geometricas; la informacion disponible no detalla la composicion exacta del pipeline de aumentos ni el numero de tokens o imagenes vistas.

No se documenta uso de RLHF, DPO ni otros metodos de alineacion, lo cual es coherente con un modelo de vision-reconocimiento y no de lenguaje generativo. Tampoco se especifican detalles de la cabeza CTC (unidades de salida, alfabeto, esquema de fusion de repeticiones) ni innovaciones tecnicas adicionales como atencion lineal o decodificacion especulativa. El preprocesamiento de las paginas de desarrollo incluye estirado de contraste y decodificacion greedy, segun la model card.

## Capacidades

- Reconocimiento de texto manuscrito en imagenes de paginas, mediante decodificacion secuencial con CTC.
- Transcripcion a nivel de linea (el propio autor reporta metricas por lineas: CER 0,5338 y WER 0,9717).
- Procesamiento de paginas con preprocesado de contraste (las paginas de dev se evaluaron con estirado de contraste y decodificacion greedy).
- Aumento de datos durante entrenamiento documentado, orientado a robustez frente a variaciones de imagen.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multicomplementarias.
- No se documentan capacidades de vision general, audio ni generacion de texto libre.
- No se documenta modo de pensamiento ni etiquetas think.

## Casos de uso

- Digitalizacion de registros historicos (Pinkas): el modelo transcribe lineas de manuscritos historicos en imagenes preprocesadas con estirado de contraste; es adecuado como base experimental para pipelines de HWR en dominios de bajo recurso, aunque sus metricas actuales exigen revision humana.
- Investigacion academica sobre HWR: permite reproducir el experimento `exp42` con semilla fija (42) y el conjunto `cyttic/hhd-optionb-split`, sirviendo de linea base para comparar tecnicas de aumento de datos o arquitecturas.
- Extraccion de nombres y secuencias en genealogia: las inscripciones de los Pinkas contienen listas de nombres y pagos; el modelo puede servir para una primera pasada de transcripcion antes de correccion manual.
- Preprocesado de datos para entrenamiento de modelos mayores: como generador de transcripciones preliminares o como fuente de pseudoetiquetas en un bucle de datos para documentos de estructura similar.
- Prototipado de lineas base CTC para ViT: el codigo y pesos pueden reutilizarse como plantilla para proyectos que necesiten montar una cabeza CTC sobre un ViT en tareas de lectura de secuencias.
- Evaluacion comparativa de pipelines de OCR manuscrito: con `results.json` y `dev_predictions.tsv` incluidos en el repo, se puede usar como benchmark interno frente a modelos genericos de OCR o frente a variantes del mismo experimento.

## Benchmarks y rendimiento

Datos publicados en la model card sobre 3 paginas de desarrollo (108 lineas, con estirado de contraste y decodificacion greedy):

| Metrica | Valor |
|---|---|
| CER | 0,5338 |
| WER | 0,9717 |
| Conjunto evaluado | 3 paginas de dev, 108 lineas |
| Metodo de decodificacion | Greedy CTC con preprocesado de contraste |

No se han publicado resultados de benchmarks comparativos con modelos externos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las metricas anteriores son las unicas proporcionadas y corresponden a un conjunto de validacion muy reducido, por lo que no deben interpretarse como representativas.

## Requisitos de hardware

- VRAM estimada para inferencia: con 88,5 millones de parametros en safetensors, la inferencia en precision completa (FP32) requiere aproximadamente 0,35 GB de pesos mas activaciones; en FP16/BF16, alrededor de 0,18 GB mas activaciones. La memoria real dependera de la resolucion de entrada de las paginas, dato no disponible.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente para el modelo en FP16; se puede ejecutar en GPU de datacenter (A100, H100, L4, etc.) sin aprovechamiento economico de su capacidad. Una NVIDIA GeForce RTX 3090, RTX 4090 o incluso una RTX 3060 de 12 GB ofrece margen de sobra.
- Cabe en GPU de consumo: si, en cualquier GPU de consumo actual con 4 GB o mas, y tambien en CPU para uso experimental dado el bajo numero de parametros.
- Opciones de despliegue: el modelo se distribuye en safetensors, por lo que es necesario un script de inferencia a medida con PyTorch o una libreria compatible con ViT. No se documenta integracion con vLLM, llama.cpp, Ollama ni TGI; estas herramientas no son aplicables a un ViT-CTC sin conversiones adicionales.
- Latencia y throughput: no disponible (el autor no reporta tiempos de inferencia).

## Comparativa con modelos similares

No se han encontrado en la informacion disponible modelos comparables publicados por el mismo autor o con el mismo enfoque (ViT-CTC preentrenado desde cero sobre Pinkas) con los que establecer una comparativa numerica. Las opciones habituales de HWR (modelos de la familia TrOCR, Kraken o modelos CRNN-CTC genericos) no aparecen referenciadas en la informacion disponible, por lo que no se compara.

| Modelo | Parametros | Contexto | CER (dev Pinkas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `cyttic/exp46-vit-pre-hhd` | 88,5 M | no disponible | 0,5338 | MIT | Hub, 0 descargas |
| Alternativas HWR | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Metricas muy debiles en el conjunto de dev: CER de 0,5338 y WER de 0,9717 sobre solo 3 paginas (108 lineas). El WER cercano a 1 implica que practicamente ninguna palabra se acierta completa; el modelo no es utilizable sin revision humana significativa.
- Evaluacion sobre una muestra muy pequena (3 paginas), lo que hace que las metricas tengan un intervalo de confianza amplio y no sean extrapolables.
- No se documentan sesgos; el dominio es manuscritos historicos (Pinkas) con distribucion muy especifica, por lo que el modelo no generalizara fuera de ese estilo de escritura sin reentrenamiento.
- Riesgo de alucinacion en el sentido de transcripciones incorrectas: CTC greedy puede producir caracteres repetidos o sustituciones sistematicas; no hay filtro ni modelo de lenguaje de rescoring en el pipeline documentado.
- Idiomas soportados no disponibles: la model card no especifica el idioma de los documentos; un despliegue en otro idioma requeriria verificacion previa.
- Licencia MIT: permite uso comercial y modificacion con atribucion; los datos de entrenamiento derivan de Pinkas (Zenodo 2019, CC-BY-4.0), cuya atribucion debe mantenerse.
- El repo tiene 0 descargas y 0 likes; no hay evidencia de uso en produccion ni mantenimiento continuado.
- Requiere preprocesado especifico (estirado de contraste) para reproducir las metricas reportadas; cambios en el preprocesado pueden degradar el resultado.
- No hay informacion sobre la resolucion de entrada, el alfabeto de salida ni el esquema de tokenizacion, lo que complica la integracion en proyectos existentes.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp46-vit-pre-hhd
- Dataset de preentrenamiento citado: `cyttic/hhd-optionb-split` (https://huggingface.co/datasets/cyttic/hhd-optionb-split)
- The Pinkas Dataset, Rabaev, Kurar Barakat, El-Sana, Zenodo 2019 (CC-BY-4.0): https://zenodo.org/ (referencia bibliografica en la model card; el identificador DOI concreto no esta disponible en la informacion proporcionada)
- Ficheros incluidos en el repo: `model.safetensors`, `results.json`, `dev_predictions.tsv`, train log.

# cyttic/exp46-vit-pinkas-ft-ll-k3p

## Resumen

exp46-vit-pinkas-ft-ll-k3p es un modelo de vision transformer (ViT) especializado en reconocimiento de texto manuscrito historico (lectura CTC) entrenado por el usuario cyttic. Se trata de un ajuste fino (finetune) del checkpoint `cyttic/exp46-vit-pre-k3p-k3p` sobre 83 lineas reales del corpus Pinkas, un conjunto de manuscritos historicos judios publicado en Zenodo por Rabaev, Kurar Barakat y El-Sana (2019, CC-BY-4.0). El modelo pertenece a una serie experimental ("exp46", "exp42") orientada a la lectura automatica de documentos historicos.

El modelo cuenta con 88.496.664 parametros (aproximadamente 88,5 millones) en formato safetensors y un tamano de repositorio de 0,4 GB, lo que lo situa en la categoria de modelos ViT pequenos, aptos para inferencia en GPU de consumo. Su salida es una transcripcion de linea mediante decodificacion CTC codiciosa (greedy), y su evaluacion en el conjunto de desarrollo reporta un CER de 0,2045 y un WER de 0,6288 sobre 3 paginas (108 lineas) con estirado de contraste.

Es relevante en el nicho de humanidades digitales y preservacion documental: los corpus historicos manuscritos carecen de modelos OCR/HTR especializados y abiertos, y este tipo de ajustes finos sobre datasets pequenos (aqui, 83 lineas) ilustra el flujo de trabajo de adaptacion de lectores CTC a dominios muy restringidos con licencia permisiva (MIT).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision transformer (ViT) con decodificacion CTC |
| Parametros totales | 88.496.664 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen a secuencia de texto por linea) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precision original) |
| Idiomas soportados | no disponibles en metadatos; el corpus Pinkas contiene manuscritos historicos en hebreo/idiomas del contexto Pinkas |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de vision transformer (ViT) configurada como lector de lineas de texto con salida CTC (Connectionist Temporal Classification). Es un ajuste fino del checkpoint `cyttic/exp46-vit-pre-k3p-k3p`, realizado con la semilla 42 (run `ft_LL_s42`), sobre 83 lineas reales del corpus Pinkas repartidas en 3 paginas de adaptacion. Durante el entrenamiento se aplico aumento de datos mediante el script `exp42_pinkas/pinkas_augment.py`.

El corpus de entrenamiento es el Pinkas Dataset (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0). No se proporcionan en la informacion disponible el numero total de tokens o imagenes, la composicion completa del dataset, ni si se empleo RLHF, DPO u otras tecnicas de alineacion (no aplicables, por otra parte, a un modelo de lectura OCR/HTR). Tampoco se detallan innovaciones tecnicas adicionales como atencion lineal o decodificacion especulativa. El repositorio incluye, ademas de los pesos, los ficheros `results.json`, `dev_predictions.tsv` y el log de entrenamiento.

## Capacidades

- Reconocimiento optico de escritura manuscrita (HTR) a nivel de linea sobre documentos historicos del tipo Pinkas.
- Transcripcion mediante decodificacion CTC codiciosa (greedy).
- Adaptacion a dominio muy concreto: manuscritos historicos del corpus Pinkas.
- Aumento de datos integrado en el pipeline de entrenamiento (estirado de contraste, entre otras transformaciones segun el script de aumento).
- No se dispone de informacion sobre soporte de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues generales.
- No se dispone de informacion sobre modos especiales (thinking mode, vision multimodal generalista, audio, etc.).

## Casos de uso

- Digitalizacion de libros Pinkas (registros comunitarios judios historicos): el modelo esta ajustado especificamente sobre lineas del Pinkas Dataset, por lo que puede integrarse en pipelines de transcripcion linea a linea para proyectos de archivo y preservacion documental.
- Humanidades digitales e investigacion historica: permite generar transcripciones automaticas preliminares de manuscritos para su posterior revision humana, reduciendo el coste de transcripcion manual de documentos escasamente representados en los modelos OCR/HTR comerciales.
- Construccion de corpus etiquetados: el modelo puede servir como anotador inicial para corpus historicos que despues se corrigen manualmente y se reutilizan en nuevos ajustes finos, como el propio ciclo experimental exp42/exp46.
- Evaluacion comparativa de preprocesado: al documentar CER y WER sobre paginas con estirado de contraste, el modelo sirve como referencia para medir el impacto de tecnicas de preprocesado de imagen (contraste, binarizacion) en la lectura de manuscritos.
- Bases para modelos OCR ligeros en produccion: con 88,5 millones de parametros y 0,4 GB de pesos, puede desplegarse en entornos con recursos limitados (por ejemplo, estaciones de digitalizacion locales) para dar una primera pasada de lectura sin depender de servicios en la nube.
- Investigacion en adaptacion a bajo recurso: con solo 83 lineas de adaptacion, el modelo es un ejemplo reproducible de ajuste fino de lectores CTC ViT sobre datasets muy pequenos con licencia MIT, util para disenar experimentos de transferencia en dominios con pocos datos etiquetados.

## Benchmarks y rendimiento

Los unicos resultados reportados en la informacion disponible son los de desarrollo del modelo (3 paginas, 108 lineas, estirado de contraste, decodificacion greedy):

| Metrica | Valor |
|---|---|
| CER (dev) | 0,2045 |
| WER (dev) | 0,6288 |
| Paginas de evaluacion | 3 |
| Lineas de evaluacion | 108 |
| Decodificacion | Greedy (CTC) |
| Preprocesado | Contraste estirado |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ni comparativas oficiales con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 88,5 millones de parametros en FP32 los pesos ocupan alrededor de 0,35 GB, y en FP16/BF16 alrededor de 0,18 GB, mas el coste de las activaciones de las imagenes de entrada.
- GPU recomendadas: no disponibles; por tamano, cabe con holgura en cualquier GPU consumer (por ejemplo, RTX 3060, RTX 4090) y en aceleradores de datacenter (A100, H100) sin requerimientos especiales.
- Cabe en GPU consumer: si, por el tamano del modelo (aproximadamente 88,5 millones de parametros) y el repositorio de 0,4 GB.
- Opciones de despliegue: no disponibles en la informacion proporcionada; el formato de pesos es safetensors, por lo que seria necesario un framework de inferencia compatible con ViT + CTC. No se indica soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de modelos comparables en la misma categoria (lectores HTR/OCR ViT CTC para manuscritos historicos) con metricas, tamano, contexto, licencia y disponibilidad verificables. Se indica, por tanto, como no disponible.

## Limitaciones y advertencias

- Riesgo de sobreajuste severo: el ajuste se realizo sobre solo 83 lineas reales en 3 paginas de adaptacion, por lo que la generalizacion a otras paginas o estilos manuscritos es incierta.
- Evaluacion muy limitada: las metricas (CER 0,2045, WER 0,6288) proceden de un unico conjunto de desarrollo de 3 paginas con estirado de contraste, no de un test independiente.
- WER elevado (0,6288): la tasa de errores a nivel de palabra implica que la salida requiere revision humana antes de considerarse transcripcion definitiva.
- Dependencia del preprocesado: los resultados reportados asumen estirado de contraste y decodificacion greedy; otros preprocesados pueden degradar el rendimiento.
- Idiomas no declarados en metadatos: no se especifican los idiomas soportados, aunque el corpus Pinkas contiene manuscritos historicos; no debe asumirse soporte multilingue general.
- Sin informacion sobre sesgos: no se publican analisis de sesgos ni evaluacion de robustez frente a ruido, tinta, deterioro o variaciones de escritura.
- Licencia MIT: permisiva para uso comercial y modificacion segun el metadato del Hub; el dataset Pinkas se distribuye bajo CC-BY-4.0, por lo que su reutilizacion debe respetar la atribucion correspondiente.
- Uso en produccion: no recomendado sin validacion en el dominio destino y sin revision humana; el modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, lo que indica un artefacto experimental sin validacion comunitaria.
- No se proporcionan datos sobre cuantizacion ni despliegue en inference engines; no debe asumirse compatibilidad directa con herramientas como vLLM, Ollama o llama.cpp.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp46-vit-pinkas-ft-ll-k3p
- Checkpoint base (según la model card): `cyttic/exp46-vit-pre-k3p-k3p` (no se proporciona URL directa en la informacion disponible; se asumiria https://huggingface.co/cyttic/exp46-vit-pre-k3p-k3p)
- Dataset citado: Rabaev, Kurar Barakat, El-Sana, The Pinkas Dataset, Zenodo 2019 (CC-BY-4.0); no se proporciona URL en la informacion disponible.
- Ficheros en el repo: model.safetensors, results.json, dev_predictions.tsv, log de entrenamiento.

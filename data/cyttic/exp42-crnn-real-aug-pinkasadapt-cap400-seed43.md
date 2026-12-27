# cyttic/exp42-crnn-real-aug-pinkasadapt-cap400-seed43

## Resumen

`cyttic/exp42-crnn-real-aug-pinkasadapt-cap400-seed43` es un modelo OCR basado en una red neuronal convolucional recurrente (CRNN) con decodificacion CTC, desarrollado por el usuario `cyttic` en el marco del "Pinkas pilot" (experimento exp42). Su tarea es el reconocimiento de texto manuscrito en lineas de documentos historical del dataset Pinkas (registros comunitarios judios), un dominio de escritura manuscrita de alta dificultad por la variabilidad de caligrafia y el deterioro de los manuscritos.

El modelo se ha entrenado desde cero (finetune from scratch) sobre 564 lineas reales del dataset Pinkas extraidas de 18 paginas de adaptacion, con aumentos de datos activados en tiempo de entrenamiento. Emplea una semilla fija (seed 43) y una configuracion `k18_cap400`. El repositorio incluye los pesos en formato safetensors, un fichero `results.json`, predicciones de validacion (`dev_predictions.tsv`) y el log de entrenamiento.

Su relevancia actual es acotada pero tecnica: sirve como referencia reproducible para lectores CTC en escritura manuscrita historica, con metricas explicitas en dev (CER 0,1037 y WER 0,3530 sobre 108 lineas de 3 paginas) y licencia MIT permisiva para reutilizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (CNN + RNN) con decodificacion CTC |
| Parametros totales | 5.329.926 (segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de reconocimiento de lineas, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrenado sobre lineas manuscritas del dataset Pinkas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es un lector CRNN con salida CTC, tipica de los sistemas HTR (handwritten text recognition): un extractor de caracteristicas convolucional seguido de una capa recurrente y una cabeza CTC que permite alinear secuencias sin segmentacion a nivel de caracter. El nombre del run (`crnn_real_aug_k18_cap400_s43`) indica una configuracion con `k=18` y un limite (`cap`) de 400, probablemente referido a la longitud maxima de secuencia o al numero de clases del vocabulario, aunque el detalle exacto no se documenta en la model card.

El entrenamiento se hizo desde cero sobre 564 lineas reales procedentes de 18 paginas de adaptacion del dataset Pinkas, con aumentos de datos activados mediante el script `exp42_pinkas/pinkas_augment.py`. No se documentan en la model card detalles sobre el numero de epocas, composicion del dataset, uso de RLHF/DPO (no aplica en OCR) ni innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. La decodificacion evaluada en dev es greedy.

## Capacidades

- Reconocimiento de texto manuscrito (HTR) linea a linea en documentos historicos del dominio Pinkas.
- Decodificacion CTC greedy con calculo de CER y WER sobre conjuntos de desarrollo.
- Entrenamiento con aumentos de datos para robustecer la lectura ante variaciones de caligrafia.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingue mas alla del dominio de entrenamiento.
- No se documentan capacidades de vision general, audio o modo thinking.

## Casos de uso

- Digitalizacion de registros comunitarios historicos: transcribir lineas manuscritas de los libros Pinkas para construir corpus consultables, aprovechando que el modelo se entreno especificamente sobre este dataset y que el CER en dev (0,1037) es razonable para revision asistida.
- Preservacion documental en archivos y bibliotecas: procesar colecciones escaneadas linea a linea y generar transcripciones iniciales que un revisor humano corrige, reduciendo el coste frente a transcripcion manual.
- Investigacion en HTR historico: servir como baseline reproducible (seed fija 43, `results.json` y `dev_predictions.tsv` incluidos) para comparar nuevas arquitecturas o estrategias de aumento de datos.
- Extraccion de entidades en registros manuscritos: encadenar la salida del lector CTC a un NER posterior para localizar nombres, fechas y lugares en las transcripciones.
- Indexado y busqueda full-text de fondos manuscritos: alimentar un motor de busqueda con las transcripciones generadas, haciendo accesible el contenido a investigadores sin leer la caligrafia original.
- Formacion de modelos auxiliares: usar las predicciones y el modelo como punto de partida para adaptacion (fine-tuning) a otros dominios manuscritos con pocas lineas etiquetadas.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| CER | 0,1037 | dev (3 paginas, 108 lineas, contraste estirado, greedy) |
| WER | 0,3530 | dev (3 paginas, 108 lineas, contraste estirado, greedy) |

No se han publicado resultados de benchmarks en la informacion disponible mas alla de CER y WER sobre el conjunto de desarrollo interno.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 5,33 M de parametros en safetensors, el modelo es muy pequeno y cabe holgadamente en cualquier GPU consumer, estimandose del orden de decenas de MB en fp32 (sin contar buffers de imagen de entrada).
- GPU recomendadas: cualquier GPU NVIDIA consumer (RTX 3060 o superior) o incluso inferencia en CPU; no requiere A100 ni H100.
- Cabe en consumer GPU: si, en practicamente cualquier tarjeta actual por el reducido numero de parametros.
- Opciones de despliegue: no se documentan despliegues especificos (vLLM, llama.cpp, Ollama, TGI no aplican de forma directa a un CRNN OCR); el uso natural es via PyTorch y el fichero `model.safetensors`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/exp42-crnn-real-aug-pinkasadapt-cap400-seed43 | 5,33 M | no aplica (OCR) | CER 0,1037 / WER 0,3530 en dev | MIT | Hugging Face |
| Modelos HTR genericos tipo Kraken o Calamari | no disponible | no aplica | no disponible | no disponible | no disponible |
| Modelos de vision-lenguaje multimodales (p. ej. familia Qwen-VL) | no disponible | no disponible | no disponible | no disponible | no disponible |

No disposemos de datos de benchmarks comparables en la informacion proporcionada para establecer una comparacion cuantitativa con alternativas; la tabla anterior solo indica la posicion del modelo dentro de la categoria HTR.

## Limitaciones y advertencias

- Sesgos conocidos: el modelo se entreno con 564 lineas de 18 paginas del dataset Pinkas, por lo que su rendimiento fuera de ese dominio manuscrito es incierto y probablemente pobre.
- Riesgo de alucinacion: en OCR, el equivalente es la sustitucion o insercion de caracteres erroneos; con WER del 35,3 % en dev, las transcripciones requieren revision humana en contextos criticos.
- Limitaciones de contexto o idioma: no hay informacion sobre idiomas soportados; el vocabulario y la caligrafia estan sesgados al dominio de entrenamiento.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial; sin embargo, el dataset fuente Pinkas se distribuye bajo CC-BY-4.0, por lo que conviene atribuir a Rabaev, Kurar Barakat y El-Sana.
- Caveats para produccion: el modelo tiene 0 descargas y 0 likes en el Hub y fue creado en diciembre de 2026, por lo que no hay validacion externa; no se documentan cuantizaciones ni pipelines de despliegue; la metrica de dev es sobre un conjunto muy reducido (108 lineas), lo que limita su representatividad.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-real-aug-pinkasadapt-cap400-seed43
- Dataset Pinkas (Zenodo 2019, Rabaev, Kurar Barakat, El-Sana): no se proporciona URL directa en la model card; referencia: *The Pinkas Dataset*, Zenodo 2019, CC-BY-4.0.
- Script de aumentos: `exp42_pinkas/pinkas_augment.py` (referenciado en la model card, sin URL publica).

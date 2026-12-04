# cyttic/exp42-ctc-b1-pinkasreal-k3p-seed43

## Resumen

exp42-ctc-b1-pinkasreal-k3p-seed43 es un modelo de reconocimiento óptico de caracteres (OCR) especializado en escritura manuscrita hebrea histórica, concretamente en las llamadas *Pinkas* (registros comunitarios judíos de la Edad Moderna). Lo desarrolla el autor identificado como `cyttic` y se publica bajo licencia MIT. Se trata de un modelo CTC (*Connectionist Temporal Classification*) construido sobre un backbone ViT, entrenado desde cero (fine-tuning desde inicialización aleatoria) sobre 83 líneas reales extraídas de 3 páginas del dataset Pinkas.

El modelo resuelve la transcripción de líneas de texto manuscrito a secuencia de caracteres, sin necesidad de segmentación explícita previa, gracias a la alineación implícita que proporciona la función de pérdida CTC. Es relevante en el ámbito de las humanidades digitales y la preservación documental, donde los OCR genéricos fallan sistemáticamente con manuscritos históricos en hebreo. El repositorio ocupa 0,3 GB y contiene los pesos en `safetensors` junto con artefactos de evaluación (predicciones de desarrollo y log de entrenamiento).

Los resultados publicados son modestos: CER de 0,7439 y WER de 1,0597 sobre 108 líneas de 3 páginas de desarrollo con preprocesado de contraste estirado y decodificación greedy. Esto indica que se trata de un experimento piloto más que de un modelo listo para producción, y así debe interpretarse su ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT + cabeza CTC (reconocimiento de lineas de texto manuscrito) |
| Parametros totales | 87.279.756 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision por lineas, no de contexto textual) |
| Tipos de cuantizacion | no disponible (solo pesos safetensors publicados) |
| Idiomas soportados | no disponible en la model card; por el dataset, hebreo historico manuscrito |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue un esquema clasico de OCR de lineas basado en transformer de vision (ViT) como extractor de caracteristicas y una cabeza de clasificacion con perdida CTC para producir la secuencia de caracteres alineada con la imagen de entrada. La decodificacion empleada en la evaluacion publicada es greedy, sin modelo de lenguaje externo ni correccion lexica.

El entrenamiento parte de inicializacion aleatoria (*from scratch*) y utiliza 83 lineas reales del corpus Pinkas correspondientes a 3 paginas de adaptacion, con semilla 43 (run `b1_k3_s43`). No se documentan en la informacion disponible el numero total de tokens de entrenamiento, la composicion completa del dataset, ni si hubo etapas de RLHF o DPO (no aplicables en un modelo CTC de OCR). Tampoco se detallan aumentos de datos, resolucion de entrada ni hiperparametros de optimizacion mas alla de lo citado. La fuente de datos es el *Pinkas Dataset* de Rabaev, Kurar Barakat y El-Sana (Zenodo, 2019), publicado bajo CC-BY-4.0.

## Capacidades

- Reconocimiento de lineas de texto manuscrito hebreo historico (transcripcion de imagen de linea a secuencia de caracteres).
- Alineacion implicita mediante CTC, sin necesidad de segmentar palabras o caracteres de antemano.
- Entrenamiento especifico sobre el dominio Pinkas, lo que le permite modelar trazos y convenciones de escritura de registros comunitarios.
- No se documentan capacidades de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documentan capacidades multilingues; el dominio declarado es el hebreo manuscrito del corpus Pinkas.
- No se documentan modos especiales (thinking, vision general, audio). La vision se limita al reconocimiento de lineas de texto.

## Casos de uso

- Digitalizacion de archivos comunitarios judios: el modelo puede transcribir lineas de registros Pinkas para construir indices buscables, aunque con la calidad actual requerira revision humana posterior dada la tasa de error publicada.
- Investigacion en humanidades digitales: como linea base reproducible para experimentos de OCR sobre manuscritos hebreos historicos, comparando variantes de preprocesado y decodificacion.
- Etiquetado asistido: generar transcripciones preliminares que un paleografo corrija, reduciendo el tiempo de tecleo manual en corpus pequenos.
- Pipeline de preservacion documental: integrar el modelo como primer paso de un flujo (deteccion de lineas, recorte, OCR, correccion) en proyectos de digitalizacion de archivos historicos.
- Experimentacion academica: servir de referencia para estudiar el efecto del numero de lineas de adaptacion, semillas y estiramiento de contraste en el rendimiento de sistemas CTC sobre manuscritos.
- Prototipado de herramientas de busqueda en archivos: indexar terminos frecuentes (nombres, fechas, importes) a partir de transcripciones aproximadas para facilitar la navegacion del corpus.
- Reproducibilidad de experimentos: al incluir `results.json`, `dev_predictions.tsv` y el log de entrenamiento, permite auditar y replicar el experimento piloto.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 3 paginas de desarrollo (108 lineas, contraste estirado, decodificacion greedy):

| Metrica | Valor |
|---|---|
| CER (Character Error Rate) | 0,7439 |
| WER (Word Error Rate) | 1,0597 |
| Lineas de evaluacion | 108 (3 paginas) |
| Lineas de entrenamiento | 83 (3 paginas) |

No se han publicado resultados comparativos con otros modelos en la informacion disponible. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) porque no son aplicables a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: con 87,3 M de parametros, los pesos en fp32 ocupan aproximadamente 0,35 GB; en fp16, unos 0,17 GB. La VRAM real dependera de la resolucion de las imagenes de linea y del tamano de lote.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente para inferencia en fp32 con lotes pequenos; una RTX 3060 o superior cubre el caso con holgura.
- Cabe en GPU de consumo: si, practicamente cualquier GPU consumer moderna (GTX 1650 en adelante) puede ejecutar el modelo.
- Opciones de despliegue: al publicarse solo en safetensors con arquitectura ViT+CTC, el despliegue requiere cargar los pesos con PyTorch y el codigo de inferencia correspondiente; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a modelos generativos de lenguaje).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparativos en la informacion proporcionada. Como referencias cualitativas de la misma categoria (OCR de manuscritos historicos) podrian citarse los sistemas basados en Kraken o Transkribus, pero no se han facilitado sus metricas en este contexto, por lo que la comparacion cuantitativa se marca como no disponible.

| Modelo | Parametros | Contexto | CER publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-ctc-b1-pinkasreal-k3p-seed43 | 87,3 M | no aplica | 0,7439 (dev, 108 lineas) | MIT | Hugging Face |
| Alternativas de OCR historico (Kraken, Transkribus) | no disponible | no aplica | no disponible | varía | no disponible |

## Limitaciones y advertencias

- Rendimiento bajo en la evaluacion publicada: CER de 0,7439 y WER de 1,0597 implican que aproximadamente tres de cada cuatro caracteres se transcriben mal en el conjunto de desarrollo; no es apto para produccion sin revision humana.
- Entrenamiento muy limitado: solo 83 lineas de entrenamiento y 108 de evaluacion, lo que hace los resultados altamente sensibles a la semilla y al preprocesado.
- Dependencia del preprocesado: la evaluacion usa contraste estirado; sin ese tratamiento, el rendimiento puede degradarse de forma no documentada.
- Dominio estrecho: disenado exclusivamente para lineas manuscritas del corpus Pinkas en hebreo historico; no debe esperarse buen comportamiento en otros manuscritos, idiomas o tipografias.
- Riesgo de alucinacion: en modelos CTC la salida esta acotada al vocabulario de caracteres, pero pueden aparecer secuencias plausibles incorrectas; la decodificacion greedy sin modelo de lenguaje agrava este efecto.
- Sesgos: no documentados; el corpus de entrenamiento es pequeno y especifico, por lo que el modelo hereda las particularidades de esas tres paginas.
- Licencia MIT: permite uso comercial y modificacion, pero el dataset fuente (Pinkas Dataset) es CC-BY-4.0, lo que exige atribucion si se redistribuyen datos derivados.
- Sin garantias de soporte ni mantenimiento: repositorio con 0 descargas y 0 likes en el momento de la consulta, creado y actualizado el mismo dia; no hay evidencia de uso en comunidad.
- No dispone de pipeline declarado en Hugging Face, por lo que la integracion con `transformers` no esta garantizada sin codigo propio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-ctc-b1-pinkasreal-k3p-seed43
- Dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): referencia citada en la model card; no se proporciona URL directa en la informacion disponible.
- No se han encontrado en la busqueda web papers, blogs, repositorios ni demos adicionales asociados a este modelo.

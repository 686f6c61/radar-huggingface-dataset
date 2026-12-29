# cyttic/exp45-vit-pinkas-ft-unlab-f0k3p-p3-old-seed43

## Resumen

`exp45-vit-pinkas-ft-unlab-f0k3p-p3-old-seed43` es un modelo de vision tipo Vision Transformer (ViT) entrenado para reconocimiento de texto manuscrito historico (lectura CTC) sobre el dataset Pinkas. Lo desarrolla el usuario `cyttic` y se publica en Hugging Face con licencia MIT. El modelo parte de un checkpoint previo (`cyttic/exp45-vit-pinkas-pre-unlab-f0k3p-p3`) y se afina con 108 lineas reales del corpus Pinkas correspondientes a 3 paginas de adaptacion, con aumentado de datos activo durante el entrenamiento.

El problema que resuelve es la transcripcion automatica de lineas manuscritas del corpus Pinkas (documentos historicos en hebreo, segun el dataset de referencia Rabaev et al., Zenodo 2019). Con 88.496.664 parametros en pesos completos y un repositorio de 0,4 GB, es un modelo de tamano medio adecuado para investigacion en OCR historico. Su relevancia es acotada: se trata de un experimento de ajuste fino con semilla fija (43) y particion concreta de paginas, orientado a validar una configuracion de entrenamiento (aumentado A1, rotacion fold 0) y a medir CER/WER sobre un conjunto de desarrollo de 3 paginas (108 lineas).

La model card reporta CER 0,1659 y WER 0,5446 en decodificacion greedy sobre las paginas de desarrollo. No se documentan arquitectura exacta del backbone, longitud de contexto, idiomas ni cuantizaciones disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) con cabeza CTC para lectura de lineas manuscritas |
| Parametros totales | 88.496.664 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo safetensors en el repositorio) |
| Idiomas soportados | no disponible en metadatos; el corpus Pinkas es manuscrito historico en hebreo segun la referencia del dataset |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ViT con cabeza de reconocimiento CTC, disenado para leer lineas de texto manuscrito a partir de imagenes. La model card indica "vit CTC reader" y que se trata de un ajuste fino desde el checkpoint `cyttic/exp45-vit-pinkas-pre-unlab-f0k3p-p3` con semilla 43. No se detallan en la informacion disponible el numero de capas, dimension oculta, tamano de parche, resolucion de entrada ni el vocabulario de salida del decodificador CTC.

El entrenamiento de ajuste fino utilizo 108 lineas reales de Pinkas repartidas en 3 paginas de adaptacion. Se aplico aumentado de datos en tiempo de entrenamiento mediante `exp42_pinkas/pinkas_augment.py`, con la configuracion "A1 rotation fold 0". Las paginas reservadas (held-out) son `pinkas:Page 127_1`, `pinkas:Page 122_2`, `pinkas:Page 113_2`, `pinkas:Page 121_1`, `pinkas:Page 114_2` y `pinkas:Page 116_1`. El conjunto de desarrollo comprende 3 paginas (108 lineas) con contraste estirado y decodificacion greedy. No se documenta el uso de RLHF, DPO ni otros metodos de alineacion, algo esperable en un modelo de OCR.

## Capacidades

- Reconocimiento de texto manuscrito a nivel de linea mediante decodificacion CTC.
- Lectura de imagenes de documentos historicos del corpus Pinkas.
- Evaluacion cuantitativa mediante CER (Character Error Rate) y WER (Word Error Rate).
- Inferencia en modo greedy sobre imagenes con contraste estirado.
- Ajuste fino adicional sobre nuevas lineas del dominio, dado que el autor publica el script de aumentado y el procedimiento de particion.
- No se documentan capacidades de generacion de texto abierto, razonamiento, codigo, tool calling, agentes ni multimodalidad mas alla de la lectura de imagen a texto.
- No se documentan capacidades multilingues ni modo "thinking"; la etiqueta de razonamiento no aparece en la model card.

## Casos de uso

- Digitalizacion de archivos historicos del corpus Pinkas: el modelo transcribe lineas manuscritas a texto para alimentar un indice buscable, aprovechando que fue afinado especificamente sobre 108 lineas reales de ese corpus.
- Investigacion en OCR historico: reproduce el experimento con semilla 43 y particion fija para comparar CER/WER frente a otros checkpoints de la serie `exp45`.
- Validacion de tecnicas de aumentado: el run permite medir el efecto de la configuracion "A1 rotation fold 0" frente a entrenamientos sin aumentado o con otras particiones.
- Punto de partida para ajuste fino en otros manuscritos: al estar en safetensors y con licencia MIT, se puede reentrenar la cabeza CTC o el backbone completo sobre nuevas lineas anotadas.
- Pipeline de transcripcion asistida por humanos: generar transcripciones borrador y enviar las lineas con mayor error estimado a revision manual, dado el WER reportado de 0,5446.
- Analisis de calidad de escaneo: comparar CER/WER entre paginas con distinto contraste o rotacion para decidir si conviene preprocesar antes de transcribir.
- Reproducibilidad academica: el repositorio incluye `results.json`, `dev_predictions.tsv` y el log de entrenamiento, lo que permite auditar la evaluacion sobre las 3 paginas de desarrollo.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre el conjunto de desarrollo (3 paginas, 108 lineas, contraste estirado, decodificacion greedy):

| Metrica | Valor |
|---|---|
| CER | 0,1659 |
| WER | 0,5446 |

No se han publicado en la informacion disponible resultados comparativos con otros modelos (MMLU, HumanEval, GSM8K u otros) ni una tabla de comparacion frente a alternativas de OCR historico.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 88,5 M de parametros en FP32 los pesos ocupan aproximadamente 0,35 GB, y en FP16/BF16 unos 0,18 GB, a lo que hay que sumar activaciones y memoria de la imagen de entrada (no documentada).
- GPU recomendadas: no disponibles; por tamano, cualquier GPU con al menos 2-4 GB de VRAM deberia ser suficiente, pero el autor no publica mediciones.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano del checkpoint (0,4 GB de repositorio), aunque no hay confirmacion en la informacion disponible.
- Opciones de despliegue: no documentadas. El repositorio solo contiene `model.safetensors`, `results.json`, `dev_predictions.tsv` y el log de entrenamiento; no se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a LLM, no a ViT+CTC).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (ViT+CTC para OCR de manuscritos historicos) ni datos de rendimiento de terceros para establecer una comparacion.

## Limitaciones y advertencias

- El modelo esta ajustado sobre un dominio muy estrecho: 108 lineas reales de Pinkas en 3 paginas de adaptacion. Su generalizacion fuera de ese corpus no esta demostrada.
- El WER reportado (0,5446) indica un nivel alto de errores a nivel de palabra; no es adecuado para transcripcion automatica sin revision humana.
- Las metricas provienen de un conjunto de desarrollo de solo 3 paginas (108 lineas), por lo que la varianza estadistica de CER y WER es alta.
- No se documentan sesgos, pero al tratarse de un modelo entrenado sobre un corpus historico concreto puede heredar las caracteristicas graficas de ese escriba o epoca.
- Riesgo de alucinacion: en un modelo CTC no hay generacion libre, pero si inserciones, sustituciones y omisiones de caracteres; el CER de 0,1659 cuantifica ese error.
- No se dispone de informacion sobre el vocabulario de salida, la resolucion de imagen esperada ni los idiomas cubiertos, lo que dificulta su uso fuera del dominio Pinkas.
- Licencia MIT: permite uso comercial y modificacion con atribucion, pero el dataset Pinkas de origen se distribuye bajo CC-BY-4.0 (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019), por lo que conviene revisar las condiciones de atribucion de los datos de entrenamiento.
- El repositorio muestra 0 descargas y 0 likes en el momento de la consulta, y no tiene pipeline declarado en el Hub; es un artefacto de investigacion mas que un modelo listo para produccion.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp45-vit-pinkas-ft-unlab-f0k3p-p3-old-seed43
- Checkpoint base: `cyttic/exp45-vit-pinkas-pre-unlab-f0k3p-p3` (referenciado en la model card; no se proporciona URL directa en la informacion disponible)
- Dataset de origen: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0) (sin URL directa en la informacion disponible)
- Script de aumentado referenciado: `exp42_pinkas/pinkas_augment.py` (sin URL directa en la informacion disponible)
- Archivos incluidos en el repositorio: `model.safetensors`, `results.json`, `dev_predictions.tsv`, log de entrenamiento

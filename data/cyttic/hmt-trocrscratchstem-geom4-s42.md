# cyttic/hmt-trocrscratchstem-geom4-s42

## Resumen

`cyttic/hmt-trocrscratchstem-geom4-s42` es un modelo de reconocimiento de texto manuscrito (HTR, Handwritten Text Recognition) publicado por el usuario cyttic en Hugging Face. Se trata de un modelo de la familia TrOCR entrenado desde cero ("scratch") sobre un conjunto de datos de escritura manuscrita en hebreo, con cabecera de decodificacion CTC y un esquema de aumentacion de datos denominado "geom4". Forma parte de un estudio de comparacion de aumentaciones ("htr-metrics-transfer") identificado por la semilla 42.

El modelo ocupa aproximadamente 0,1 GB en el repositorio y contiene 24.928.588 parametros de pesos. Su licencia es CC BY-NC-SA 4.0, lo que restringe el uso comercial. Su relevancia es limitada a un nicho muy concreto: investigacion en reconocimiento de escritura manuscrita en hebreo y experimentacion con tecnicas de aumentacion de datos, no como modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TrOCR (encoder-decoder tipo transformer para vision y texto) con decodificacion CTC |
| Parametros totales | 24.928.588 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; el repo contiene pesos en safetensors (se asume fp32) |
| Idiomas soportados | he (hebreo) |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura TrOCR, orientada a reconocimiento de texto en imagenes, pero con decodificacion CTC en lugar de decodificacion autoregresiva clasica. El entrenamiento se realizo desde cero ("scratch") sobre el split de entrenamiento del dataset `cyttic/hhd-optionb-split`, excluyendo los escritores de dev. Se aplico una aumentacion de datos etiquetada como "geom4" y se fijo la semilla 42.

El autor reporta resultados sobre el conjunto de prueba HHD Option-B con decodificacion greedy y sin modelo de lenguaje externo: CER de 0,0652 y WER de 0,2997. Los detalles experimentales se remiten a un fichero `results.json` que no esta reproducido en la model card. No se indican el numero de tokens de entrenamiento, la composicion exacta del dataset, la resolucion de las imagenes ni detalles del preprocesado.

## Capacidades

- Reconocimiento de texto manuscrito en imagenes en hebreo (HTR).
- Decodificacion CTC greedy sin modelo de lenguaje externo.
- Salida de transcripcion a nivel de caracter (CER) y palabra (WER) evaluada en el paper del autor.
- No dispone de capacidades de generacion de texto libre, razonamiento, codigo, matematicas ni tool calling.
- No es multimodal en sentido amplio: solo procesa imagen de texto manuscrito y produce transcripcion.

## Casos de uso

- Digitalizacion de archivos manuscritos en hebreo: el modelo puede transcribir lineas o fragmentos de documentos historicos o administrativos en hebreo, con una tasa de error de caracteres en torno al 6,5 % en el conjunto de prueba reportado.
- Investigacion en aumentacion de datos HTR: sirve como punto de comparacion para medir el efecto de la aumentacion "geom4" frente a otras configuraciones del mismo estudio (misma arquitectura, semilla y dataset).
- Pipeline de evaluacion de modelos TrOCR: util como baseline reproducible (semilla 42) para validar metricas CER/WER frente a otros modelos o checkpoints.
- Prototipado de OCR manuscrito en entornos de investigacion: su tamano reducido (0,1 GB) facilita cargarlo y ejecutar experimentos en una GPU de gama media.
- Analisis de sensibilidad a escritores: al haberse excluido los escritores de dev del entrenamiento, sirve para estudiar generalizacion a escritores no vistos.
- Pruebas de integracion con frameworks de OCR/HTR (por ejemplo, pipelines de vision) para validar formato de entrada y salida de un modelo CTC en hebreo.

## Benchmarks y rendimiento

El unico dato reportado en la model card corresponde al conjunto de prueba HHD Option-B, con decodificacion greedy y sin LM:

| Conjunto | Metrica | Valor |
|---|---|---|
| HHD Option-B (test) | CER | 0,0652 |
| HHD Option-B (test) | WER | 0,2997 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que no aplican a un modelo HTR.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,1-0,5 GB en fp32 (0,1 GB de pesos), segun el batch y la resolucion de imagen de entrada; dato no confirmado por el autor.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; el modelo cabe ampliamente en RTX 3060, RTX 4090, A100 o H100.
- Cabe en GPU de consumo (incluso en GPU integrada o CPU para inferencia por lotes pequenos).
- Opciones de despliegue: al ser un modelo tipo TrOCR con pesos safetensors, es compatible con `transformers`; no se ha confirmado soporte especifico en vLLM, llama.cpp, Ollama o TGI (estos formatos no estan pensados para modelos vision-encoder/CTC).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/hmt-trocrscratchstem-geom4-s42 | 24,9 M | no disponible | CER 0,0652 / WER 0,2997 en HHD Option-B | CC BY-NC-SA 4.0 | Hugging Face |
| TrOCR base (microsoft) | ~334 M | no disponible | no disponible para hebreo | MIT (segun repo microsoft) | Hugging Face |
| Otros checkpoints del estudio `cyttic/hmt-*` | no disponible | no disponible | no disponible | CC BY-NC-SA 4.0 | Hugging Face |

No se dispone de datos comparativos publicados de modelos HTR en hebreo con los que contrastar directamente; la comparativa se limita a la familia TrOCR generica y a variantes del mismo estudio.

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0: prohibido el uso comercial sin autorizacion; ademas, obliga a compartir bajo la misma licencia las obras derivadas.
- El modelo esta especializado exclusivamente en hebreo manuscrito; no debe esperarse buen rendimiento en otros idiomas ni en texto impreso.
- El WER reportado (0,2997) es relativamente alto; el propio autor indica que no se uso modelo de lenguaje, por lo que la salida puede contener errores de palabra frecuentes.
- Sesgos no evaluados: no se reportan analisis de sesgo por escritor, genero, epoca ni tipo de caligrafia.
- Riesgo de alucinacion a nivel de transcripcion: al ser un modelo CTC puede omitir o duplicar caracteres en entradas de baja calidad.
- No se dispone de ficha tecnica completa (contexto, cuantizaciones, composicion del dataset), lo que dificulta su uso en produccion sin validacion previa.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso comunitario ni mantenimiento continuado.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/hmt-trocrscratchstem-geom4-s42
- Dataset referenciado: https://huggingface.co/datasets/cyttic/hhd-optionb-split (mencionado en la model card)
- Resultados experimentales: fichero `results.json` en el repositorio del modelo (no enlazado directamente en la model card)
- Repositorio TrOCR (arquitectura base): https://github.com/microsoft/unilm/tree/master/trocr

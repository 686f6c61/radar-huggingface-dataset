# cyttic/exp42-crnn-p3ft-f1k12p-seed43

## Resumen

`cyttic/exp42-crnn-p3ft-f1k12p-seed43` es un checkpoint de reconocimiento de texto manuscrito (HTR, Handwritten Text Recognition) perteneciente a la serie experimental "exp42" del autor `cyttic`. Se trata de un modelo CRNN (red neuronal convolucional recurrente) con decodificacion CTC orientado a la lectura automatica de lineas manuscritas del corpus Pinkas, un conjunto de manuscritos historicos en escritura hebrea.

El modelo parte de un ajuste fino (finetune) sobre `cyttic/exp42-crnn-p3pre-pinkasglyph-f1k12p-llmgen-50k`, con semilla 43 y entrenado con 374 lineas reales de Pinkas procedentes de 12 paginas adaptadas. El autor reporta sobre el conjunto de desarrollo (3 paginas, 108 lineas, con estiramiento de contraste y decodificacion greedy) un CER de 0,1418 y un WER de 0,4667.

Su relevancia es acotada y de investigacion: no es un LLM generativo, sino un modelo especializado de vision para transcripcion de lineas manuscritas, publicado como artefacto reproducible de un experimento del autor. Los metadatos del Hub indican 5.329.926 parametros en los pesos y publicacion bajo licencia CC-BY-NC-SA-4.0, lo que restringe su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 (segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de lectura por lineas, no basado en atencion) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrenado sobre manuscritos en escritura hebrea del corpus Pinkas) |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue un esquema CRNN clasico para HTR: una pila convolucional extrae caracteristicas espaciales de la imagen de la linea manuscrita, una capa recurrente modela la secuencia resultante y la salida se decodifica con CTC (Connectionist Temporal Classification), lo que permite entrenar sin alineaciones a nivel de caracter. El nombre del checkpoint (`crnn_f1k12p_p3ft_s43`) indica un ajuste fino con 12 ("f1k12p") asociado a la variante P3 y semilla 43.

Segun la model card, el entrenamiento parte de `cyttic/exp42-crnn-p3pre-pinkasglyph-f1k12p-llmgen-50k` y utiliza 374 lineas reales de Pinkas de 12 paginas adaptadas, repartidas con una particion A1 (rotation fold 1). Las paginas reservadas para evaluacion son `pinkas:Page 130_2`, `115_1`, `121_2`, `130_1`, `107_1` y `122_1`. La model card indica explicitamente que la aumentacion de datos en tiempo de entrenamiento esta desactivada ("Train-time augmentation: off"). No se documentan detalles de optimizador, tasa de aprendizaje, numero de epocas ni composicion completa del dataset.

## Capacidades

- Reconocimiento de texto manuscrito linea a linea mediante CNN y CTC, no generacion de texto libre.
- Transcripcion de manuscritos del corpus Pinkas (escritura hebrea historica).
- Evaluacion reproducible: el repo incluye `results.json`, `dev_predictions.tsv` y el registro de entrenamiento.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multimodales (vision, audio o thinking mode).
- No hay informacion sobre capacidades multilingues; el modelo esta entrenado especificamente sobre el corpus Pinkas.
- No disponible: tamaño de vocabulario, juego de caracteres y criterios de normalizacion.

## Casos de uso

- Transcripcion asistida de manuscritos historicos en hebrea: dado un recorte de linea procedente de una pagina del corpus Pinkas, el CRNN predice la secuencia de caracteres mediante CTC, sirviendo como base para revision humana.
- Digitalizacion de archivos historicos: integrable en un pipeline de segmentacion de lineas y posterior OCR/HTR para fondos documentales regionales, con la salvedad de la licencia no comercial.
- Experimentos de investigacion en HTR: el checkpoint y el log de entrenamiento permiten reproducir el efecto de la particion A1 y de la semilla 43 frente a otras semillas o variantes de la serie exp42.
- Comparativas entre tecnicas de adaptacion: al derivar de `exp42-crnn-p3pre-pinkasglyph-f1k12p-llmgen-50k`, permite medir la contribucion del ajuste fino con 374 lineas reales sobre datos generados.
- Evaluacion de robustez por paginas: las paginas reservadas permiten analizar el comportamiento del modelo en documentos concretos con estirado de contraste y decodificacion greedy.
- Docencia y formacion en OCR/HTR: ejemplo compacto (5,3 millones de parametros) de arquitectura CRNN con CTC y de metodologia experimental reproducible.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (conjunto de desarrollo de 3 paginas, 108 lineas, imagen con estirado de contraste y decodificacion greedy):

| Metrica | Valor |
|---|---|
| CER (Character Error Rate) | 0,1418 |
| WER (Word Error Rate) | 0,4667 |

No se han publicado resultados comparativos frente a otros modelos en la informacion disponible.

## Requisitos de hardware

- Con aproximadamente 5,3 millones de parametros, el modelo es muy pequeno y cabe sin problema en cualquier GPU de consumo; la VRAM real dependera de la implementacion, la longitud de la imagen de entrada y el tamaño del lote (no disponible).
- GPU recomendadas: no disponible; para inferencia puntual es suficiente una GPU de gama media o incluso CPU.
- Despliegue: no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI; al ser un modelo CRNN de vision, no es aplicable el formato GGUF de LLM.
- Latencia y throughput estimados: no disponible.
- Nota: los metadatos indican un tamaño del repositorio de 0,0 GB, lo que sugiere pesos de muy pocos megabytes.

## Comparativa con modelos similares

No se dispone de informacion en la busqueda proporcionada sobre modelos comparables de la misma serie o categoria (CRNN para HTR en Pinkas). El unico modelo relacionado documentado es el checkpoint base del que deriva este ajuste:

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `cyttic/exp42-crnn-p3ft-f1k12p-seed43` | 5.329.926 | no disponible | CER 0,1418 / WER 0,4667 en dev del autor | cc-by-nc-sa-4.0 | Hugging Face |
| `cyttic/exp42-crnn-p3pre-pinkasglyph-f1k12p-llmgen-50k` | no disponible | no disponible | no disponible | no disponible | Hugging Face (modelo base) |

## Limitaciones y advertencias

- Alcance muy restringido: entrenado con solo 374 lineas reales de 12 paginas adaptadas; la generalizacion a otras fuentes o estilos caligraficos no esta demostrada.
- WER de 0,4667 en dev: casi la mitad de las palabras presentan errores, lo que exige revision humana en cualquier uso documental.
- El CER y el WER publicados corresponden a un conjunto de desarrollo muy pequeno (3 paginas, 108 lineas) evaluado con estirado de contraste y decodificacion greedy, por lo que las cifras pueden sobreestimar o subestimar el rendimiento en otras condiciones.
- Licencia CC-BY-NC-SA-4.0: prohibido el uso comercial y con obligacion de compartir bajo la misma licencia; adicionalmente, el corpus Pinkas se distribuye bajo CC-BY-4.0, por lo que deben respetarse ambas condiciones.
- Sesgos conocidos: no disponibles. El dominio lingüistico (escritura hebrea historica) y el corpus de origen implican sesgos de estilo, soporte y epoca.
- Riesgo de alucinacion textual: inherente a la decodificacion CTC sobre manuscritos degradados; no se documentan medidas de confianza.
- No es un modelo conversacional ni apto para generacion de texto libre; no dispone de tool calling ni de ventana de contexto en el sentido de un LLM.
- En la informacion disponible no se detallan el preprocesado exacto de imagen ni el juego de caracteres de salida, necesarios para reproducir el pipeline.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3ft-f1k12p-seed43
- Modelo base (finetune): https://huggingface.co/cyttic/exp42-crnn-p3pre-pinkasglyph-f1k12p-llmgen-50k
- Corpus de referencia: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0)

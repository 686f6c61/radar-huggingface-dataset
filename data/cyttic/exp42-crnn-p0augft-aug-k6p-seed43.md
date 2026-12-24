# cyttic/exp42-crnn-p0augft-aug-k6p-seed43

## Resumen

exp42-crnn-p0augft-aug-k6p-seed43 es un modelo de reconocimiento de texto manuscrito (HTR/OCR de linea completa) desarrollado por el usuario cyttic dentro de una serie experimental denominada exp42. Se trata de una red neuronal recurrente convolucional (CRNN) con decodificacion CTC, ajustada finamente (finetune) sobre el checkpoint `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k` con semilla 43 y entrenada con 136 lineas reales del dataset Pinkas, un corpus de registros manuscritos historicos.

El modelo resuelve la transcripcion de lineas de texto manuscrito, un problema clasico de vision por computador aplicada a documentos historicos. Su relevancia es acotada: se trata de un experimento de ajuste fino de un pipeline especifico, no de un modelo de proposito general, y no cuenta con descargas ni likes en el Hub. El pipeline no esta declarado en la ficha de Hugging Face y los idiomas no estan especificados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional + recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 (5,33 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision, no de texto autoregresivo) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | CC-BY-NC-SA 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura CRNN, el esquema habitual para reconocimiento de texto en imagen: un extractor convolucional que procesa la imagen de la linea y una capa recurrente que modela la secuencia de caracteres, entrenada con perdida CTC. Se trata de un ajuste fino del checkpoint `exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k`, con semilla 43, sobre 136 lineas reales de Pinkas correspondientes a 6 paginas de adaptacion.

Durante el entrenamiento se aplico aumento de datos mediante el script `exp42_pinkas/pinkas_augment.py`. El conjunto de datos Pinkas proviene de Rabaev, Kurar Barakat y El-Sana, *The Pinkas Dataset* (Zenodo, 2019, licencia CC-BY-4.0). No se documenta el numero total de tokens de caracteres ni detalles sobre fases de RLHF o DPO, que no aplican a un modelo CTC de reconocimiento de texto.

## Capacidades

- Reconocimiento de texto manuscrito a nivel de linea (transcripcion de imagenes de lineas a cadenas de caracteres).
- Decodificacion greedy sobre las salidas del modelo.
- Ajuste especifico sobre dominio historico Pinkas (registros manuscritos).
- No soporta tool calling ni function calling.
- No dispone de modo de razonamiento, agentes ni capacidades multimodales mas alla de la entrada de imagen.
- Capacidades multilingues no documentadas.

## Casos de uso

- Digitalizacion de registros historicos: el modelo esta ajustado especificamente sobre lineas reales del dataset Pinkas, por lo que es adecuado para transcribir lineas de manuscritos con las caracteristicas de ese corpus (3 paginas de desarrollo con estirado de contraste).
- PILOTO de pruebas de aumento de datos en HTR: sirve como referencia para evaluar el efecto de la aumentacion de datos (script `pinkas_augment.py`) sobre la tasa de error de caracteres y palabras.
- Comparativa de semillas en experimentos de finetune: con semilla 43 y un dataset pequeno (136 lineas), el modelo es util como uno de los puntos de una bateria de experimentos de robustez.
- Transcripcion asistida con revision humana: con CER 0,1586 y WER 0,5075 en desarrollo, puede emplearse como primer paso de transcripcion que un revisor humano corrige posteriormente.
- Investigacion academica en reconocimiento de escritura historica: vinculado al dataset Pinkas (cc-by-4.0), sirve de base para reproducir y comparar resultados de HTR sobre el mismo benchmark.
- Generacion de predicciones de desarrollo para analisis de errores: el repo incluye `dev_predictions.tsv`, lo que permite examinar errores de reconocimiento caracter a caracter y palabra a palabra.

## Benchmarks y rendimiento

Resultados publicados por el autor en el conjunto de desarrollo (3 paginas, 108 lineas, estirado de contraste, decodificacion greedy):

| Metrica | Valor |
|---|---|
| CER (Character Error Rate) | 0,1586 |
| WER (Word Error Rate) | 0,5075 |
| Lineas de evaluacion | 108 |
| Paginas de evaluacion | 3 |

No se han publicado resultados comparativos frente a otros modelos en la informacion disponible.

## Requisitos de hardware

- Con 5,33 millones de parametros, el modelo es muy ligero: el peso en safetensors ocupa del orden de decenas de megabytes (tamano de repo reportado como 0.0 GB en el Hub, es decir, por debajo de la resolucion de redondeo de la plataforma).
- Puede ejecutarse en CPU sin GPU, y cabe con holgura en cualquier GPU consumer (por ejemplo, RTX 3050, RTX 4060 o superiores).
- No se documentan opciones de despliegue concretas (vLLM, llama.cpp, Ollama o TGI no aplican a un CRNN CTC; el despliegue seria mediante PyTorch o un runtime de inferencia estandar).
- Latencia y throughput no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-p0augft-aug-k6p-seed43 | 5,33 M | No aplica (vision) | CER 0,1586 / WER 0,5075 (dev, 3 paginas) | CC-BY-NC-SA 4.0 | Hugging Face (repo `cyttic/exp42-crnn-p0augft-aug-k6p-seed43`) |
| exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k | No disponible | No aplica (vision) | No disponible | No disponible | Hugging Face (checkpoint base citado) |
| Alternativas HTR publicas (p. ej. TrOCR, Kraken) | No disponible | No aplica (vision) | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a la disponibilidad y a los metadatos descritos.

## Limitaciones y advertencias

- La licencia CC-BY-NC-SA 4.0 prohibe el uso comercial y exige compartir las obras derivadas bajo la misma licencia.
- El ajuste se realizo con solo 136 lineas reales (6 paginas), por lo que la generalizacion fuera del dominio Pinkas es incierta.
- Los errores en desarrollo son elevados: WER de 0,5075 implica que aproximadamente la mitad de las palabras presentan algun error, lo que limita su uso directo en produccion sin revision humana.
- La ficha no documenta los idiomas soportados ni la composicion exacta del vocabulario de caracteres.
- No se declara el pipeline en el Hub, lo que complica la integracion automatica con herramientas estandar.
- No hay informacion sobre sesgos, alucinacion (no aplica en sentido generativo pero si pueden aparecer transcripciones erroneas) ni requisitos de preprocesado mas alla del estirado de contraste usado en la evaluacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p0augft-aug-k6p-seed43
- Checkpoint base citado: `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k` (ruta relativa en el Hub, no se proporciona URL completa)
- Dataset de origen: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019 (no se proporciona URL en la informacion disponible)

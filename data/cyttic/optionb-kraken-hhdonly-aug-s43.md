# cyttic/optionb-kraken-hhdonly-aug-s43

## Resumen

`cyttic/optionb-kraken-hhdonly-aug-s43` es un modelo de reconocimiento de lineas manuscritas (line recognizer) entrenado con Kraken 7.3 mediante el comando `ketos train`, usando la red VGSL por defecto, tamano de lote 16 y aumento de datos (`--augment`). Lo desarrolla el usuario `cyttic` como linea base para un "review item #12" sobre el conjunto de datos dividido en HHD Option-B (`cyttic/hhd-optionb-split`).

El entrenamiento parte de cero (from scratch) sobre 3.872 lineas de entrenamiento, con parada temprana sobre 949 lineas de desarrollo (20 % de los escritores del conjunto de entrenamiento, semilla 42) y una evaluacion unica sobre 955 lineas de test disjuntas tanto por escritor como por parrafo. El resultado publicado es un CER de 0,0735 y un WER de 0,3063 (medidos con jiwer sobre texto crudo).

Es relevante porque documenta un punto de referencia reproducible de OCR/HTR sobre un split concreto, con protocolo de separacion por escritor y parrafo, y porque proporciona las condiciones exactas de entrenamiento (semilla 43, hiperparametros y red) para comparar variantes posteriores del modelo o del dataset.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red VGSL por defecto de Kraken 7.3 (line recognizer) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | no disponible (entrenado con Kraken 7.3; el repositorio ocupa 0,0 GB) |

## Arquitectura y entrenamiento

El modelo es un reconocedor de lineas de Kraken 7.3 orientado a texto manuscrito (HTR), construido con la red VGSL por defecto que emplea `ketos train`. Se entreno desde cero, sin pesos preentrenados indicados, con tamano de lote 16 y aumento de datos activado. La combinacion de arquitectura convolucional-recurrente de Kraken (VGSL) con aumentos de imagen es la habitual en reconocimiento de escritura a mano cuando el volumen de lineas etiquetadas es limitado.

Los datos provienen del split `cyttic/hhd-optionb-split`: 3.872 lineas de entrenamiento, 949 lineas de desarrollo para parada temprana (20 % de los escritores de entrenamiento, semilla 42) y 955 lineas de test con separacion por escritor y por parrafo. La ejecucion se identifico como `kraken_aug_s43`, con semilla 43. No se especifica en la model card el numero de tokens ni la composicion detallada del dataset, ni si hubo etapas de RLHF o ajuste fino posterior.

## Capacidades

- Reconocimiento óptico de lineas manuscritas: transcribe imagenes de lineas de texto a cadenas de caracteres (salida del reconocedor Kraken).
- Segmentacion y reconocimiento de texto dentro del flujo habitual de Kraken (`ketos` / `kraken`).
- Metricas reportadas de evaluacion: CER (tasa de error de caracteres) y WER (tasa de error de palabras).
- Salida en texto crudo, evaluada con `jiwer`.
- Capacidades multilingues: no disponibles en la model card; el conjunto HHD suele estar orientado a un idioma concreto, pero no se especifica.
- Sin soporte documentado de tool calling, agentes, modo thinking ni capacidades multimodales distintas de la imagen de entrada.

## Casos de uso

- Linea base de evaluacion en investigacion HTR: comparar variantes del modelo o del preprocesado sobre el split HHD Option-B con las mismas condiciones (CER y WER en el test de 955 lineas).
- Reproduccion de experimentos: la model card detalla semilla (43), lote (16), red VGSL por defecto, `--augment` y la particion exacta, lo que facilita reproducir el entrenamiento con `ketos train`.
- Validacion de pipelines de digitizacion de manuscritos: integrar el reconocedor en un flujo Kraken con segmentacion previa de lineas para procesar colecciones de documentos historicos.
- Estudio de separacion por escritor: el test esta disenado con separacion de escritor y parrafo, por lo que sirve para medir generalizacion a escritores no vistos.
- Prototipado de OCR/HTR para archivos pequenos: el volumen desplegable es reducido (repo de 0,0 GB, sin pesos observados en la informacion), adecuado para entornos de investigacion.
- Comparativa con modelos de la serie "optionb-kraken": como referencia para medir el efecto de cambios en datos, aumento o hiperparametros en el mismo split.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| CER (jiwer, texto crudo) | 0,0735 | 955 lineas de test (disjuntas por escritor y parrafo) |
| WER (jiwer, texto crudo) | 0,3063 | 955 lineas de test (disjuntas por escritor y parrafo) |

No se han publicado otros resultados de benchmarks en la informacion disponible ni comparativas con modelos similares.

## Requisitos de hardware

- VRAM estimada: no disponible (el numero de parametros no se publica; los modelos de Kraken de reconocimiento de lineas suelen ejecutarse en CPU y GPUs modestas, pero no hay dato especifico).
- GPU recomendadas: no disponible; no se especifica GPU de entrenamiento ni de inferencia.
- ¿Cabe en GPU de consumo? Probable en tarjetas de consumo, no confirmado por el autor.
- Opciones de despliegue: Kraken 7.3 (`ketos` / `kraken`) es el runtime indicado; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un reconocedor HTR de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `cyttic/optionb-kraken-hhdonly-aug-s43` | no disponible | no disponible | CER 0,0735 / WER 0,3063 (test HHD Option-B) | cc-by-nc-sa-4.0 | Hugging Face (0 descargas) |
| `cyttic/hhd-optionb-split` (conjunto de datos) | dataset | no disponible | no disponible | no disponible | Hugging Face |
| Otras variantes "optionb-kraken" del mismo autor | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de modelos comparables de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia `cc-by-nc-sa-4.0`: **no permite uso comercial**; ademas exige compartir bajo la misma licencia y reconocimiento. Revisar implicaciones antes de usar en produccion.
- No es un modelo de lenguaje: es un reconocedor HTR de lineas; no hace generacion de texto libre, razonamiento ni tool calling.
- Numero de parametros, arquitectura exacta, idioma y formato de pesos no estan documentados en la model card.
- WER relativamente alto (0,3063) frente a CER (0,0735): indican errores frecuentes a nivel de palabra pese a una tasa de caracteres inferior al 10 %; adecuado como linea base, no como sistema de produccion.
- Sin informacion sobre sesgos, dominio de escritura o tipo de documento del conjunto HHD: la generalizacion a otros corpora no esta evaluada.
- Repositorio de 0,0 GB en la informacion disponible: los pesos pueden no estar subidos o no ser accesibles; verificar antes de intentar cargarlos.
- El "review item #12" al que se refiere la card no esta definido en la documentacion; su contexto no puede verificarse.
- Creado y actualizado en diciembre de 2026, con 0 descargas y 0 likes: proyecto en fase temprana y sin validacion de la comunidad.

## Enlaces

- Repositorio en Hugging Face (modelo): https://huggingface.co/cyttic/optionb-kraken-hhdonly-aug-s43
- Conjunto de datos del autor citado en la card: https://huggingface.co/cyttic/hhd-optionb-split

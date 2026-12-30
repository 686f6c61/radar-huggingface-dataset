# cyttic/exp45-vit-pinkas-ft-f0k3p-p3-old

## Resumen

exp45-vit-pinkas-ft-f0k3p-p3-old es un modelo de vision para reconocimiento de texto manuscrito histórico (OCR/HTR) desarrollado por el usuario cyttic, especializado en la lectura de páginas del conjunto de datos Pinkas, un corpus de manuscritos hebreos históricos publicados en Zenodo. Se trata de un modelo ViT (Vision Transformer) configurado como lector CTC, es decir, un encoder visual acoplado a una cabeza de decodificación Connectionist Temporal Classification que transcribe secuencias de texto sin necesidad de segmentación previa por caracteres.

El modelo parte del checkpoint preentrenado `cyttic/exp45-vit-pinkas-pre-f0k3p-p3` y se ha afinado con 108 líneas reales de 3 páginas de adaptación del corpus Pinkas, con aumento de datos activado y semilla 42. Su interés radica en que documenta un experimento reproducible (run `ft_f0k3p_P3_old_s42`) sobre lectura de escritura manuscrita histórica, un dominio con escasez crónica de datos etiquetados, y publica métricas de desarrollo además de las predicciones y el log de entrenamiento.

Cuenta con 88.496.664 parámetros en pesos safetensors, ocupa 0,4 GB en el repositorio y se distribuye bajo licencia MIT. No se dispone de información sobre idiomas soportados en los metadatos del Hub, ni de pipeline declarado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) como encoder visual con cabeza de decodificacion CTC |
| Parametros totales | 88.496.664 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se listan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible en metadatos del Hub; el corpus de entrenamiento es de manuscritos hebreos historicos (Pinkas) |
| Licencia | MIT |
| Formato de pesos | safetensors (mas resultados y predicciones en el repositorio) |

## Arquitectura y entrenamiento

El modelo sigue un esquema de reconocimiento de texto en imagen sin segmentacion: un backbone ViT codifica la imagen de la linea o pagina y produce una secuencia de representaciones que una cabeza CTC decodifica en caracteres, alineando automaticamente imagen y transcripcion. El checkpoint es un fine-tuning del modelo `cyttic/exp45-vit-pinkas-pre-f0k3p-p3`, entrenado con semilla 42 durante 108 lineas reales de 3 paginas del corpus Pinkas, correspondientes a la particion de adaptacion de la carpeta `exp42_pinkas`.

El entrenamiento utilizo aumento de datos segun el script `exp42_pinkas/pinkas_augment.py`, con la variante A1 de rotacion (fold 0). Las paginas retenidas como held-out fueron pinkas:Page 127_1, pinkas:Page 122_2, pinkas:Page 113_2, pinkas:Page 121_1, pinkas:Page 114_2 y pinkas:Page 116_1. El conjunto de desarrollo, de 3 paginas y 108 lineas, se evaluo con estiramiento de contraste y decodificacion greedy. No se informa del numero de tokens de texto de entrenamiento ni de si hubo RLHF o DPO, algo que ademas no aplica a un modelo de reconocimiento de texto.

## Capacidades

- Reconocimiento de texto manuscrito (HTR) sobre imagenes de paginas y lineas del corpus Pinkas, mediante decodificacion CTC.
- Transcripcion a nivel de linea sin deteccion previa de caracteres ni segmentacion explicita.
- Decodificacion greedy de secuencias CTC.
- Robustez parcial a variaciones de captura mediante aumento de datos (rotacion, entre otros).
- Evaluacion reproducible: el repositorio incluye `predictions` de desarrollo (`dev_predictions.tsv`) y log de entrenamiento.
- No hay informacion sobre capacidades de generacion de texto libre, razonamiento, codigo, matemeticas, vision general, audio, tool calling ni agentes: el modelo es un lector de texto en imagen.

## Casos de uso

- Digitalizacion de registros manuscritos historicos: el modelo transcribe lineas de paginas del corpus Pinkas, lo que permite convertir fondos archivisticos en texto indexable y buscable.
- Investigacion en humanidades digitales: sirve como linea base reproducible (semilla, run y paginas held-out documentadas) para medir mejoras en HTR sobre manuscritos hebreos.
- Punto de partida para fine-tuning en dominio: al estar afinado sobre un subconjunto pequeno (108 lineas), puede actuar como inicializacion para adaptar el lector a otras colecciones con pocas lineas etiquetadas.
- Experimentos de comparacion de aumento de datos: la configuracion A1 de rotacion fold 0 permite evaluar el efecto de augmentaciones concretas sobre el CER frente a runs alternativos.
- Extension a pipeline de archivo: combinado con un detector de lineas, se puede integrar en un flujo de transcripcion por lotes de paginas escaneadas.
- Analisis de calidad de modelos HTR: las metricas de desarrollo y las predicciones por linea publicadas permiten inspeccionar errores concretos (sustituciones, omisiones) y comparar con otros lectores ViT+CTC.

## Benchmarks y rendimiento

| Conjunto | Paginas | Lineas | CER | WER | Decodificacion |
|---|---|---|---|---|---|
| Dev (3 paginas, estiramiento de contraste) | 3 | 108 | 0,3091 | 0,8122 | Greedy |

No se han publicado otros resultados de benchmarks en la informacion disponible. Las cifras corresponden al modelo del autor tal como se reportan en la model card y deben tratarse como provisionales dado el reducido tamano del conjunto de evaluacion.

## Requisitos de hardware

- Inferencia en GPU: con 88,5 M de parametros (unos 0,35 GB en fp32), la carga en memoria es baja y cabe en practicamente cualquier GPU.
- GPU consumer: cabe sin problema en tarjetas de 4-8 GB de VRAM o inferiores, como GTX 1650, RTX 3050 o superiores; tambien puede ejecutarse en CPU para transcripcion por lotes con latencia mayor.
- GPU de datacenter: A100, H100 o L40 no son necesarias para inferencia; solo tendrian sentido para reentrenar o para procesar grandes volumenes en paralelo.
- Despliegue: no se documentan servidores especificos; al ser un ViT con safetensors, se puede servir con infraestructura estandar de PyTorch o Hugging Face Transformers. No hay informacion de soporte en vLLM, llama.cpp ni Ollama, que no son el camino habitual para modelos ViT+CTC.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER/WER dev | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp45-vit-pinkas-ft-f0k3p-p3-old | 88,5 M | no disponible | 0,3091 / 0,8122 | MIT | Hugging Face |
| cyttic/exp45-vit-pinkas-pre-f0k3p-p3 | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Modelos HTR genericos de manuscritos hebreos | no disponible | no disponible | no disponible | no disponible | no disponible |

El unico comparable directamente documentado es el checkpoint preentrenado del que deriva, `cyttic/exp45-vit-pinkas-pre-f0k3p-p3`; no se dispone de datos de benchmarks publicos comparables para otros lectores de la misma tarea en la informacion disponible.

## Limitaciones y advertencias

- Entrenamiento sobre un conjunto muy pequeno (108 lineas de 3 paginas), por lo que la generalizacion a otras paginas del corpus o a otras colecciones es incierta.
- Las metricas de desarrollo (CER 0,3091, WER 0,8122) indican un rendimiento bajo en transcripcion: un CER superior al 30 % implica errores frecuentes, y un WER por encima de 0,8 limita el uso directo en produccion.
- No se declara idioma en el Hub; el alcance linguistico real es el de los manuscritos del corpus Pinkas (texto escriturado en el dominio).
- Riesgo de alucinacion en el sentido de transcripciones plausibles pero incorrectas por la decodificacion CTC sobre lineas dificiles; se recomienda revision humana.
- No hay informacion sobre sesgos, cobertura por tipo de escritura o condiciones de captura mas alla de las paginas documentadas.
- Licencia MIT permite uso comercial y modificacion, pero no se acompanan garantias; los datos de origen (Pinkas Dataset, Zenodo 2019) se distribuyen bajo CC-BY-4.0 y deben atribuirse.
- El nombre del modelo pertenece a un experimento (`exp45`, run `ft_f0k3p_P3_old_s42`) sin publicacion de paper ni evaluacion externa conocida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp45-vit-pinkas-ft-f0k3p-p3-old
- Checkpoint base: https://huggingface.co/cyttic/exp45-vit-pinkas-pre-f0k3p-p3
- Pinkas Dataset (Rabaev, Kurar Barakat, El-Sana, Zenodo, 2019, CC-BY-4.0): no se proporciona URL directa en la informacion disponible
- Script de aumento de datos referenciado: `exp42_pinkas/pinkas_augment.py` (sin URL en la informacion disponible)
- Log de entrenamiento, `results.json` y `dev_predictions.tsv`: incluidos en el repositorio del modelo

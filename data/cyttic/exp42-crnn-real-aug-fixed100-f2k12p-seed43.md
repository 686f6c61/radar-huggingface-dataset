# cyttic/exp42-crnn-real-aug-fixed100-f2k12p-seed43

## Resumen

`exp42-crnn-real-aug-fixed100-f2k12p-seed43` es un modelo CRNN (red neuronal convolucional-recurrente) con CTC para reconocimiento de texto manuscrito (OCR/HTR), entrenado por el usuario `cyttic` dentro del denominado piloto Pinkas (experimento 42, run `crnn_f2k12p_real_aug_fixed100_s43`). El modelo se ha entrenado desde cero con la semilla 43 sobre 326 lineas reales del corpus Pinkas correspondientes a 12 paginas adaptadas, e incorpora aumento de datos en tiempo de entrenamiento mediante `exp42_pinkas/pinkas_augment.py`.

La relevancia es acotada y de investigación: se trata de un artefacto de experimentación que evalúa el efecto del aumento de datos real con un plan de entrenamiento fijo de 100 epocas, sin seleccion de hiperparametros guiada por el conjunto de desarrollo. Su tamaño es muy reducido (5.329.926 parametros) y esta pensado para ser reproducido y comparado con otras variantes del mismo piloto más que para uso general en producción.

El autor reporta sobre 3 paginas de desarrollo (108 lineas, con estirado de contraste y decodificacion greedy) un CER de 0,1517 y un WER de 0,4799. La licencia es MIT, por lo que el artefacto es reutilizable con atribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN con cabeza CTC (reconocimiento de lineas de texto manuscrito) |
| Parametros totales | 5.329.926 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; entrada de imagen a nivel de linea) |
| Tipos de cuantizacion | No disponible (solo pesos safetensors en precision de entrenamiento) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN: extractor de caracteristicas convolucional seguido de capas recurrentes y una cabeza CTC para transcribir secuencias de lineas de texto manuscrito sin segmentacion previa a nivel de caracter. El modelo tiene 5.329.926 parametros y se ha entrenado desde cero.

El entrenamiento utilizo 326 lineas reales del corpus Pinkas (Rabaev, Kurar Barakat y El-Sana, *The Pinkas Dataset*, Zenodo 2019, CC-BY-4.0) procedentes de 12 paginas adaptadas. Se aplico aumento de datos en tiempo de entrenamiento (`exp42_pinkas/pinkas_augment.py`, con rotacion A1 y fold 2). Las paginas reservadas para evaluacion fueron `pinkas:Page 112_2`, `pinkas:Page 127_2`, `pinkas:Page 131_1`, `pinkas:Page 116_2`, `pinkas:Page 105_2` y `pinkas:Page 113_1`. El plan de entrenamiento se fijo a 100 epocas sin seleccion de modelo basada en el conjunto de desarrollo: se conservo el modelo final. No se menciona uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Recocimiento de lineas de texto manuscrito mediante CTC (transcripcion secuencial sin alineacion explicita).
- Robustez frente a pequenas variaciones geometricas gracias al aumento de datos de entrenamiento (rotacion A1, fold 2).
- Evaluacion reproducible con decodificacion greedy y preprocesado de estirado de contraste en desarrollo.
- No dispone de generacion de texto libre, razonamiento, codigo, matematicas, vision general ni audio.
- No hay soporte documentado de tool calling, function calling, agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles (no se especifica el alfabeto ni el idioma de transcripcion).

## Casos de uso

- Transcripcion de lineas manuscritas de archivo historico: el modelo recibe una imagen de linea y devuelve una secuencia de caracteres mediante CTC, adecuado para digitalizacion de manuscritos con vocabulario cerrado o documentos homogeneos como los del corpus Pinkas.
- Banco de pruebas de aumento de datos: permite comparar frente a otras variantes del mismo piloto (semillas y configuraciones distintas) con 326 lineas reales y 12 paginas, util para medir de forma controlada el efecto de la rotacion A1 y el fold 2.
- Integracion previa a un corrector ortografico o lexicon: el CER de 0,1517 en desarrollo deja errores de caracter que un postprocesado con modelo de lenguaje puede reducir, siendo el modelo un componente de bajo coste en un pipeline de HTR.
- Prototipado academico de HTR con presupuesto minimo de GPU: con ~5,3 millones de parametros cabe en cualquier GPU consumer y permite iterar en portatil.
- Linia base para experimentos de destilado o comparacion de arquitecturas CRNN frente a CTC con atencion en el mismo corpus.
- Evaluacion de robustez a condiciones de captura: la combinacion de aumento de datos y preprocesado con estirado de contraste permite estudiar su efecto sobre CER y WER en paginas no vistas.

## Benchmarks y rendimiento

El unico resultado publicado en la informacion disponible es el del conjunto de desarrollo (3 paginas, 108 lineas, estirado de contraste, decodificacion greedy):

| Metrica | Valor | Conjunto |
|---|---|---|
| CER | 0,1517 | Dev (3 paginas, 108 lineas) |
| WER | 0,4799 | Dev (3 paginas, 108 lineas) |

No hay resultados comparativos con otros modelos publicados en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: muy baja; con 5.329.926 parametros, los pesos en fp32 ocupan aproximadamente 21 MB y en fp16 unos 11 MB, mas el coste de activaciones de la CRNN, que depende de la resolucion de la imagen de linea.
- GPU recomendadas: ninguna en particular; funciona en cualquier GPU consumer (RTX 3060, RTX 4070, RTX 4090) y en CPU para inferencia por lotes pequenos.
- Cabe con holgura en cualquier GPU consumer y en equipos sin GPU dedicada.
- Opciones de despliegue: al cargarse en safetensors, puede servirse con PyTorch o librerias compatibles con Hugging Face `transformers` si la configuracion de arquitectura esta expuesta; no se documenta exportacion a GGUF ni soporte en vLLM, Ollama o TGI.
- Latencia y throughput: no disponibles (no se publican mediciones).

## Comparativa con modelos similares

No hay modelos comparables documentados en la informacion proporcionada; dado el caracter de experimento interno del piloto Pinkas, la comparacion natural es con las otras ejecuciones del mismo repositorio `cyttic/exp42-*`, para las que no se dispone de datos en este contexto.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-real-aug-fixed100-f2k12p-seed43 | 5.329.926 | No disponible | CER 0,1517 / WER 0,4799 en dev | MIT | Hub de Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Conjunto de entrenamiento muy pequeno (326 lineas, 12 paginas) y 3 paginas de desarrollo: el modelo no esta demostrado fuera del dominio Pinkas y es probable un sobreajuste al estilo de escritura y al preprocesado empleado.
- WER de 0,4799 en desarrollo indica que casi la mitad de las palabras presentan algun error; no es fiable para transcripcion sin revision humana.
- CER de 0,1517 asume estirado de contraste y decodificacion greedy; otros preprocesados pueden degradar el resultado.
- No se especifican sesgos ni cobertura linguistica; los idiomas soportados figuran como no disponibles.
- La licencia MIT aplica al artefacto, pero el corpus Pinkas subyacente es CC-BY-4.0 y requiere atribucion si se redistribuye o deriva.
- Ausencia de seleccion de modelo por desarrollo (plan fijo de 100 epocas) implica que no hay garantia de que sea el mejor checkpoint de la ejecucion.
- No hay documentacion de la configuracion de arquitectura ni del vocabulario en la informacion disponible; habra que consultar `results.json`, `dev_predictions.tsv` y el log de entrenamiento del repositorio.
- El repositorio figura con un tamano de 0.0 GB y 0 descargas, por lo que su mantenimiento y soporte no estan garantizados.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-real-aug-fixed100-f2k12p-seed43
- Corpus Pinkas (Zenodo 2019, Rabaev, Kurar Barakat, El-Sana): referencia citada en la model card; no se proporciona URL directa en la informacion disponible.
- Archivos en el repositorio: `model.safetensors`, `results.json`, `dev_predictions.tsv`, log de entrenamiento.

# cyttic/optionb-kraken-hhdonly-s42

## Resumen

optionb-kraken-hhdonly-s42 es un modelo de reconocimiento de lineas de texto manuscrito (line recognizer) construido sobre Kraken 7.3, el motor de transcripcion de documentos historicos basado en redes neuronales. Lo desarrolla el usuario cyttic y se ha entrenado desde cero con el comando `ketos train` sobre la red VGSL por defecto que incorpora Kraken, con un tamano de lote de 16. No es un modelo de lenguaje generativo: es un modelo OCR/HTR especializado en transcribir lineas de manuscritos, pensado para su uso dentro del ecosistema Ketos/Kraken.

El modelo se ha entrenado sobre la particion HHD Option-B (`cyttic/hhd-optionb-split`), con 3.872 lineas de entrenamiento y parada temprana sobre 949 lineas de desarrollo (20 por ciento de los escritores del conjunto de entrenamiento, semilla 42). El mejor checkpoint se evaluo una unica vez sobre 955 lineas de test disjuntas en escritores y parrafos, obteniendo un CER de 0,0794 y un WER de 0,3304 (jiwer, texto en crudo). El autor lo presenta explicitamente como linea base (baseline) para el item de revision #12.

Por su naturaleza, la relevancia de este modelo es acotada y experimental: sirve como referencia reproducible para comparar variantes de entrenamiento sobre la misma particion de datos, no como un modelo de proposito general. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamano de 0.0 GB, lo que sugiere que los pesos no estan publicados o que el repositorio solo contiene metadatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red VGSL por defecto de Kraken (reconocimiento de lineas, CNN + capas recurrentes segun la definicion VGSL estandar de Ketos) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de lineas, no de secuencias largas) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | no disponible (Kraken usa pesos en formato propio de Ketos; el repo figura con 0.0 GB) |

## Arquitectura y entrenamiento

El modelo emplea la red VGSL por defecto que Ketos genera cuando no se especifica una definicion personalizada: una arquitectura de reconocimiento de lineas de texto que combina capas convolucionales para la extraccion de caracteristicas visuales con capas recurrentes y una capa de salida CTC para la decodificacion de la secuencia de caracteres. El entrenamiento se realizo con `ketos train` de Kraken 7.3, con tamano de lote de 16 y semilla 42, partiendo de cero (sin inicializacion desde un modelo preentrenado).

Los datos de entrenamiento proceden de la particion HHD Option-B: 3.872 lineas de entrenamiento, 949 lineas de desarrollo para parada temprana (20 por ciento de los escritores del conjunto de entrenamiento) y 955 lineas de test disjuntas tanto en escritores como en parrafos, lo que reduce el riesgo de fuga de informacion entre particiones. No se documenta el numero total de tokens ni la composicion detallada del dataset mas alla de esa particion. No se menciona uso de RLHF, DPO ni tecnicas de alineacion, algo esperable en un modelo HTR.

## Capacidades

- Reconocimiento de texto manuscrito a nivel de linea (HTR), orientado a documentos historicos.
- Transcripcion de lineas individuales de imagen a cadena de caracteres mediante decodificacion CTC.
- Integracion con el ecosistema Kraken/Ketos para segmentacion y transcripcion de documentos completos.
- Entrenamiento reproducible: particion, semilla y comando documentados, lo que permite replicar o comparar variantes.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingues: no documentadas; dependen del alfabeto y los datos de la particion HHD.
- No dispone de modo thinking, vision general, audio ni generacion de texto libre.

## Casos de uso

- Linea base para experimentos de HTR: el modelo sirve como referencia fija (CER 0,0794, WER 0,3304) contra la que medir variantes de arquitectura, aumentos de datos o hiperparametros sobre la misma particion HHD Option-B.
- Transcripcion de manuscritos historicos: dentro de un pipeline Kraken, se puede usar para convertir lineas segmentadas de documentos en texto, siempre que el dominio coincida con el de los datos de entrenamiento.
- Validacion de particiones de datos: al estar entrenado sobre una particion con test disjunto en escritores y parrafos, es util para comprobar el comportamiento de modelos ante escritores no vistos.
- Reproducibilidad de experimentos: la semilla, el comando y la particion documentados permiten repetir el entrenamiento y auditar resultados en entornos de investigacion.
- Prototipado de digitalizacion de archivos: para equipos que evaluan Kraken como motor HTR, este checkpoint permite una prueba rapida antes de invertir en un modelo entrenado con corpus mayor.
- Comparacion de metricas CER/WER: util para calibrar herramientas de evaluacion (jiwer sobre texto en crudo) y fijar umbrales de calidad en proyectos de transcripcion.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| CER | 0,0794 | 955 lineas de test (disjuntas en escritor y parrafo) |
| WER | 0,3304 | 955 lineas de test (jiwer, texto en crudo) |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al no publicarse el numero de parametros ni el tamano de los pesos (repo de 0.0 GB), no se puede estimar.
- GPU recomendadas: no disponible. Para modelos HTR de Kraken de tamano tipico, una GPU consumer es suficiente, pero no hay datos concretos de este checkpoint.
- Compatibilidad con GPU consumer: no confirmada por falta de datos de pesos.
- Opciones de despliegue: Kraken/Ketos (motor nativo); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Datos de entrenamiento | CER | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| optionb-kraken-hhdonly-s42 | HTR Kraken VGSL | 3.872 lineas HHD Option-B | 0,0794 | MIT | Repo Hugging Face (0 descargas) |
| Modelos Kraken preentrenados oficiales | HTR Kraken | Corpus historicos amplios | no disponible | segun modelo | Publicos en el ecosistema Kraken |
| Alternativas HTR (p. ej. TrOCR, Calamari) | HTR generico | Corpus diversos | no disponible | variable | Publicas |

No se dispone de datos comparativos verificables en la informacion proporcionada para establecer una comparacion cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Modelo de dominio muy restringido: entrenado solo con 3.872 lineas de una particion concreta; su generalizacion a otros corpus, escritores o idiomas no esta demostrada.
- WER elevado (0,3304) frente al CER (0,0794): los errores a nivel de palabra son frecuentes, lo que limita su uso directo en transcripcion sin revision humana.
- Riesgo de sobreajuste a los escritores y estilo de la particion HHD Option-B.
- Idiomas soportados no documentados; no se puede asumir cobertura multilingue.
- Pesos no verificables: el repositorio figura con 0.0 GB y 0 descargas, por lo que la disponibilidad real del checkpoint debe comprobarse antes de usarlo en produccion.
- Licencia MIT: permite uso comercial y modificacion, pero sin garantias del autor.
- Sin datos de sesgos, robustez ante ruido, imagenes degradadas o variaciones de resolucion.
- No apto para tareas de generacion de texto, razonamiento, codigo o agentes.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/optionb-kraken-hhdonly-s42
- Particion de datos: https://huggingface.co/cyttic/hhd-optionb-split
- Kraken (motor HTR): https://github.com/mittagessen/kraken
- Ketos (entrenamiento Kraken): incluido en el repositorio de Kraken

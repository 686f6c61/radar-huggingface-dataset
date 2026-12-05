# cyttic/optionb-crnn-lc-hhdonly-aug-n2000-s42

## Resumen

optionb-crnn-lc-hhdonly-aug-n2000-s42 es un modelo de reconocimiento óptico de escritura manuscrita (HTR, *handwritten text recognition*) desarrollado por el usuario cyttic. Se trata de una red neuronal convolucional recurrente (CRNN) con capa CTC para la lectura de líneas de texto manuscrito, entrenada desde cero sobre el conjunto de datos HHD (Heidelberger Historische Handschriften) en su partición Option-B. El modelo emplea una arquitectura de 5 bloques convolucionales seguidos de una BiLSTM de 3 capas, al estilo de PyLaia, y cuenta con 5.329.926 parámetros totales.

El modelo forma parte de un experimento de curva de aprendizaje (*learning curve*): se ha entrenado únicamente con 2000 líneas de texto procedentes de 177 escritores, seleccionadas mediante subconjuntos anidados de escritores con semilla 42. La relevancia de esta ficha radica en que documenta el rendimiento de un sistema HTR en régimen de datos limitados, con métricas de error explícitas sobre un conjunto de test fijo de 955 líneas.

Los resultados reportados son un CER (*Character Error Rate*) de 0.0805 y un WER (*Word Error Rate*) de 0.3462, obtenidos con decodificación greedy sobre entrada con contraste estirado. El modelo se distribuye con licencia MIT y pesos en formato safetensors, junto con artefactos auxiliares como `results.json`, `test_predictions.tsv` y los registros de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN con CTC: 5 bloques convolucionales + BiLSTM de 3 capas (estilo PyLaia) |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de lectura de lineas, no de contexto variable) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrenado sobre escritura manuscrita del corpus HHD) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Tamano del repositorio | 0.0 GB |
| Dataset de entrenamiento | cyttic/hhd-optionb-split (2000 lineas, 177 escritores) |
| Epoca optima | 55 (sobre 20 % de escritores de dev fijos) |
| Semilla | 42 |

## Arquitectura y entrenamiento

La arquitectura es una CRNN clasica para HTR: cinco bloques convolucionales que extraen caracteristicas visuales de la imagen de la linea manuscrita, seguidos de una BiLSTM de tres capas que modela la secuencia temporal de las activaciones, y una capa de salida con funcion de perdida CTC. Este diseno, inspirado en PyLaia, permite alinear secuencias de caracteres sin segmentacion previa a nivel de caracter, lo que es adecuado para escritura manuscrita continua.

El entrenamiento se realizo desde cero sobre la particion Option-B del corpus HHD (`cyttic/hhd-optionb-split`), en la ejecucion denominada `lc_hhdonly_n2000_s42`. Se utilizaron 2000 lineas de entrenamiento procedentes de 177 escritores, seleccionadas mediante subconjuntos anidados de escritores con `SUBSET_SEED 42`. El conjunto de desarrollo se fijo con un 20 % de escritores, y la mejor epoca fue la 55, sin fase 2 de entrenamiento. Se aplico aumento de datos en tiempo de entrenamiento mediante el script `exp42_pinkas/pinkas_augment.py`. No se menciona el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Reconocimiento de texto manuscrito a nivel de linea completa mediante CTC.
- Transcripcion de secuencias de caracteres sin segmentacion previa.
- Manejo de variabilidad de escritores gracias al entrenamiento sobre 177 escritores distintos.
- Aumento de datos durante el entrenamiento (no aplicable en inferencia).
- Decodificacion greedy en inferencia.
- No se documentan capacidades de tool calling, agentes, vision general, audio ni modo de razonamiento extendido.
- Capacidades multilingues: no disponibles; el corpus HHD es de escritura historica alemana, pero la model card no declara idiomas soportados.

## Casos de uso

- Digitalizacion de archivos historicos: el modelo puede transcribir lineas de manuscritos historicos del corpus HHD, lo que resulta adecuado para proyectos de preservacion documental que requieran transcripcion automatica con un CER en torno al 8 %.
- Investigacion en HTR con datos limitados: sirve como punto de referencia para estudiar curvas de aprendizaje en reconocimiento de escritura, ya que documenta el rendimiento con solo 2000 lineas de entrenamiento y metricas de test fijas.
- Preprocesado para pipelines de OCR/HTR: puede integrarse como etapa de lectura de lineas en un sistema mayor que segmente paginas y luego transcriba cada linea.
- Evaluacion comparativa de aumentos de datos: al incluir el script de aumento `pinkas_augment.py`, permite reproducir y comparar el efecto del aumento sobre el CER y el WER.
- Prototipado de transcripcion asistida: util para generar transcripciones iniciales que luego revise un humanista, dado el WER del 34.6 % que aconseja supervision humana.
- Docencia y experimentacion: modelo pequeno (5.3 M de parametros) que cabe en hardware modesto y permite reproducir el entrenamiento y la evaluacion con fines formativos.

## Benchmarks y rendimiento

| Metrica | Valor | Condiciones |
|---|---|---|
| CER | 0.0805 | Test de 955 lineas, decodificacion greedy, entrada con contraste estirado |
| WER | 0.3462 | Test de 955 lineas, decodificacion greedy, entrada con contraste estirado |
| Mejor epoca | 55 | Sobre 20 % de escritores de dev fijos |

No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 5.329.926 parametros, el modelo en precision completa ocupa aproximadamente 21 MB en pesos, por lo que la VRAM vendra dominada por las activaciones de la BiLSTM y el tamano de lote.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM; no se especifican modelos concretos en la informacion disponible.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU consumer moderna (GTX 1060 o superior), aunque no se confirma en la model card.
- Opciones de despliegue: no se documentan en la informacion disponible; al ser un modelo CRNN+CTC de PyLaia, requeriria un runtime compatible con dicha arquitectura, no con transformers estandar.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER/WER | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| optionb-crnn-lc-hhdonly-aug-n2000-s42 | 5.329.926 | no disponible | CER 0.0805 / WER 0.3462 | MIT | Hugging Face |
| Alternativas HTR comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- Entrenado con solo 2000 lineas y 177 escritores, lo que limita la generalizacion a escritores y estilos no vistos.
- El WER del 34.62 % es elevado para transcripcion automatica sin supervision; se recomienda revision humana en produccion.
- El CER del 8.05 % implica errores de caracter que pueden acumularse en documentos largos.
- El modelo esta especializado en lectura de lineas manuscritas del corpus HHD; no es un modelo de lenguaje general y no soporta generacion de texto libre.
- No se declaran idiomas soportados ni sesgos conocidos en la informacion disponible.
- Riesgo de alucinacion: no aplica en el sentido de generacion libre, pero el decodificador CTC puede producir caracteres espurios en lineas ruidosas.
- Licencia MIT: permite uso comercial, pero se recomienda verificar las condiciones del corpus HHD subyacente.
- La arquitectura PyLaia requiere un runtime especifico; no es directamente compatible con pipelines de transformers estandar.
- No se documentan requisitos de preprocesado mas alla del estiramiento de contraste de la entrada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/optionb-crnn-lc-hhdonly-aug-n2000-s42
- Dataset de particion: https://huggingface.co/datasets/cyttic/hhd-optionb-split
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.

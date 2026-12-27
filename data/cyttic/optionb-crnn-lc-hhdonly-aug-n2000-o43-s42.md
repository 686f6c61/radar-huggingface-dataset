# cyttic/optionb-crnn-lc-hhdonly-aug-n2000-o43-s42

## Resumen

`optionb-crnn-lc-hhdonly-aug-n2000-o43-s42` es un modelo de reconocimiento optico de escritura manuscrita (HTR, *handwritten text recognition*) publicado por el usuario `cyttic` en Hugging Face. Se trata de una red neuronal recurrente convolucional (CRNN) con cabecera CTC, disenada para leer lineas de texto manuscrito completas y transcribirlas a caracteres, siguiendo el esquema clasico de PyLaia.

El modelo pertenece a una curva de aprendizaje (*learning curve*) sobre el conjunto de datos HHD en su particion "Option-B" (`cyttic/hhd-optionb-split`), entrenada desde cero con 2.000 lineas de entrenamiento procedentes de 174 escritores y una validacion fija del 20 % de escritores. El checkpoint corresponde al mejor epoch (119) medido sobre el conjunto de desarrollo, sin fase 2 de ajuste.

Su relevancia es metodologica mas que de producto: documenta el rendimiento alcanzable con una red CRNN+CTC cuando solo se dispone de 2.000 lineas etiquetadas, sirviendo como punto de referencia reproducible (semilla 42, subconjunto de escritores con semilla 43) para estudios de escalado de datos en HTR. El rendimiento reportado en test es de CER 0,0775 y WER 0,3310 sobre 955 lineas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN con cabecera CTC (5 bloques convolucionales + BiLSTM de 3 capas, estilo PyLaia) |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de reconocimiento de linea; no aplica ventana de contexto de texto) |
| Tipos de cuantizacion | no disponible (solo se publican pesos en safetensors) |
| Idiomas soportados | no disponibles; el entrenamiento se realiza sobre lineas del corpus HHD |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es una CRNN clasica: cinco bloques convolucionales que extraen caracteristicas de la imagen de la linea de texto, seguidos por una red recurrente bidireccional con tres capas BiLSTM que modelan la secuencia y una salida lineal con decodificacion CTC (greedy). La implementacion sigue la convencion de PyLaia, por lo que los pesos y el flujo de inferencia son compatibles con el ecosistema habitual de transcripcion de lineas manuscritas.

El entrenamiento se realizo desde cero sobre la particion HHD Option-B, empleando 2.000 lineas de 174 escritores seleccionados mediante subconjuntos anidados de escritores (SUBSET_SEED 43). Se aplico aumento de datos en tiempo de entrenamiento (script `exp42_pinkas/pinkas_augment.py`), y el modelo se selecciono por su rendimiento en los escritores fijos de desarrollo (20 %), alcanzando su mejor epoch en la 119. No se realizo una segunda fase de reentrenamiento. En inferencia de test se aplico estirado de contraste (*contrast-stretched input*) sobre las imagenes y decodificacion greedy.

## Capacidades

- Reconocimiento optico de escritura manuscrita a nivel de linea (transcripcion de imagen a secuencia de caracteres).
- Modelado de secuencias con BiLSTM bidireccional, adecuado para trazos cursivos y con dependencias a largo plazo dentro de una linea.
- Decodificacion CTC greedy integrada en la salida del modelo.
- Robustez parcial a variabilidad de escritura gracias al aumento de datos aplicado en entrenamiento (solo en la variante entrenada con aumento).
- No soporta tool calling, function calling ni comportamiento de agente.
- No dispone de capacidades multilingues documentadas ni de modo de razonamiento explicito.

## Casos de uso

- Digitalizacion de archivos historicos manuscritos: transcribir lineas segmentadas de documentos HHD a texto plano, evaluando la calidad (CER ~7,8 %) antes de pasar a una fase de post-proceso.
- Estudio de curvas de aprendizaje en HTR: servir como punto de referencia reproducible con 2.000 lineas etiquetadas para medir el impacto de anadir datos en futuras iteraciones.
- Prototipado de pipelines de indexacion documental: generar transcripciones preliminares para busqueda aproximada, aceptando un WER de ~33 % como coste de entrada en escenarios de bajo etiquetado.
- Investigacion comparativa de arquitecturas CRNN+CTC frente a modelos transformers de HTR, con licencia MIT que facilita la reutilizacion en experimentos academicos.
- Formacion y docencia: ejemplo autocontenido (pesos + `results.json` + logs) para ilustrar el entrenamiento de un lector de lineas PyLaia desde cero.
- Base para ajuste fino en dominios especificos: iniciar el entrenamiento desde estos pesos con un pequeno conjunto de lineas etiquetadas de una coleccion concreta (por ejemplo, correspondencia o registros administrativos).

## Benchmarks y rendimiento

Los unicos resultados publicados en la informacion disponible corresponden al conjunto de test del propio autor (955 lineas, decodificacion greedy, entrada con estirado de contraste):

| Metrica | Valor | Conjunto |
|---|---|---|
| CER | 0,0775 | Test HHD Option-B (955 lineas) |
| WER | 0,3310 | Test HHD Option-B (955 lineas) |
| Mejor epoch | 119 | Dev (20 % escritores fijos) |

No se han publicado resultados comparativos con MMLU, HumanEval, GSM8K ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de ~5,3 M de parametros, la inferencia en precision completa ocupa del orden de decenas de MB de pesos, con picos adicionales por activaciones segun el tamano de la imagen de linea.
- GPU recomendadas: cualquier GPU con al menos unos cientos de MB libres; funciona en GPUs de consumo (GTX/RTX de gama media y baja) y en CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna, y tambien en CPU para cargas por lotes moderadas.
- Opciones de despliegue: inferencia directa con PyTorch; integracion con la libreria PyLaia; exportacion a ONNX u otros formatos no documentada en la informacion disponible.
- Latencia y throughput estimados: no disponibles; dependen del preprocesado de imagen, del tamano del lote y del hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento HTR | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `cyttic/optionb-crnn-lc-hhdonly-aug-n2000-o43-s42` | 5.329.926 | No aplica (linea) | CER 0,0775; WER 0,3310 | MIT | Hugging Face |
| Alternativas CRNN+CTC estilo PyLaia | no disponible | No aplica | no disponible | no disponible | no disponible |
| Modelos transformers de HTR (p. ej. TrOCR) | no disponible en esta informacion | No aplica | no disponible | no disponible | no disponible |

No se dispone de datos de modelos comparables en la informacion proporcionada; la comparativa queda como referencia estructural para ampliar en futuras revisiones.

## Limitaciones y advertencias

- El modelo solo transcribe lineas; no detecta regiones, no segmenta parrafos ni maneja paginas completas.
- Entrenado con solo 2.000 lineas de 174 escritores: la generalizacion a escritores, estilos y colecciones muy distintos es limitada, como refleja el WER de ~33 %.
- Riesgo de alucinacion en CTC: puede emitir caracteres espurios en trazos ambiguos o ruido de escaneo.
- La mejora por estirado de contraste es especifica del preprocesado de inferencia reportado; aplicarla de forma incorrecta degrada la transcripcion.
- No se documenta el idioma del corpus HHD ni el juego de caracteres de la salida; verificar antes de usar en textos con diacriticos, ligaduras o alfabetos no latinos.
- Licencia MIT: permite uso comercial y modificacion, pero conviene revisar las condiciones del corpus original HHD para la distribucion de datos derivados.
- Sin version cuantizada publicada, por lo que no se han medido degradaciones por cuantizacion.
- El repositorio se muestra con tamano 0.0 GB en metadatos y 0 descargas; comprobar que los ficheros (`model.safetensors`, `results.json`, `test_predictions.tsv`, logs) estan realmente accesibles.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/optionb-crnn-lc-hhdonly-aug-n2000-o43-s42
- Particion de datos referenciada: https://huggingface.co/cyttic/hhd-optionb-split (citada en la model card; existencia no verificada)
- Script de aumento de datos: `exp42_pinkas/pinkas_augment.py` (referenciado en la model card, sin URL publica)
- Papers, blogs, demos o repositorios adicionales: no disponibles

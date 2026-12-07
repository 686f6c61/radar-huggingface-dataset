# cyttic/optionb-kraken-hhdonly-aug-s44

## Resumen

optionb-kraken-hhdonly-aug-s44 es un modelo de reconocimiento de lineas de texto manuscrito (HTR, handwritten text recognition) entrenado con Kraken 7.3 mediante el comando `ketos train` sobre la red VGSL por defecto. Lo desarrolla el usuario cyttic y se distribuye con licencia MIT. No es un modelo de lenguaje: es un reconocedor de lineas de escritura, es decir, un modelo vision-secuencia que recibe la imagen de una linea de texto manuscrito y emite la transcripcion correspondiente.

El modelo se ha entrenado desde cero sobre el split HHD Option-B (`cyttic/hhd-optionb-split`), con 3.872 lineas de entrenamiento y parada temprana sobre 949 lineas de desarrollo (20% de los escritores del conjunto de entrenamiento, semilla 42). El mejor modelo se evaluo una unica vez sobre 955 lineas de test disjuntas tanto en escritores como en parrafos, obteniendo un CER de 0,0748 y un WER de 0,3174 medidos con jiwer sobre texto crudo.

Su relevancia es acotada y experimental: se trata de un checkpoint de referencia para la revision item #12, con cero descargas y cero likes en el momento de la consulta, y un repositorio de 0,0 GB. Resulta util como linea base reproducible de HTR sobre el corpus HHD y como ejemplo de configuracion de entrenamiento con aumento de datos en Kraken, no como modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red VGSL por defecto de Kraken 7.3 (reconocedor de lineas imagen-a-secuencia) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entrada de altura fija por linea de imagen) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible en la model card |
| Licencia | MIT |
| Formato de pesos | no disponible (checkpoint de Kraken, formato nativo de `ketos`) |

## Arquitectura y entrenamiento

El modelo emplea la red VGSL por defecto que genera `ketos train` en Kraken 7.3, una arquitectura convolucional-recurrente orientada a reconocimiento de lineas de texto manuscrito: la imagen de la linea se procesa con capas convolucionales y se decodifica en una secuencia de caracteres. El entrenamiento se realizo desde cero, sin inicializacion desde pesos preentrenados, con tamano de lote 16 y aumento de datos activado mediante la opcion `--augment`.

El conjunto de entrenamiento es el split HHD Option-B (`cyttic/hhd-optionb-split`), con 3.872 lineas de train. La parada temprana se aplico sobre 949 lineas de desarrollo, definidas como el 20% de los escritores del conjunto de entrenamiento con semilla 42. La evaluacion final se hizo una sola vez sobre 955 lineas de test disjuntas en escritores y en parrafos, lo que reduce el riesgo de fuga de informacion entre particiones. La ejecucion se identifica como `kraken_aug_s44` con semilla 44. No se documentan en la model card el numero de tokens, la composicion detallada del dataset ni el uso de RLHF o DPO, que en este tipo de modelos no aplican.

## Capacidades

- Reconocimiento de lineas de texto manuscrito: transcribe la imagen de una linea a texto plano.
- Entrenamiento especifico sobre el corpus HHD Option-B, con particiones disjuntas por escritor y parrafo.
- Aumento de datos durante el entrenamiento, orientado a mejorar la robustez frente a variaciones de escritura.
- Integracion con el ecosistema Kraken 7.3 para segmentacion y reconocimiento de documentos historicos.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- Capacidades multilingues: no documentadas; el modelo depende del alfabeto y del corpus de entrenamiento.
- No dispone de modo thinking, vision general, audio ni otras modalidades fuera de la imagen de linea.

## Casos de uso

- Linea base de HTR en investigacion: sirve como referencia reproducible (CER 0,0748, WER 0,3174) para comparar nuevas configuraciones de entrenamiento sobre el split HHD Option-B en la revision item #12.
- Transcripcion de documentos historicos manuscritos: integrado en un pipeline de Kraken, el modelo convierte imagenes de lineas segmentadas en texto para su posterior indexacion o analisis.
- Evaluacion de aumento de datos: al haberse entrenado con `--augment`, permite medir el efecto del aumento frente a checkpoints sin aumento sobre el mismo split.
- Reproduccion de experimentos: la configuracion documentada (batch 16, semilla 44, parada temprana sobre el 20% de escritores) facilita repetir el entrenamiento y verificar resultados.
- Prototipado de digitalizacion de archivos: util para probar la viabilidad de un flujo de reconocimiento antes de invertir en un modelo entrenado con un corpus mayor.
- Analisis de robustez por escritor: las particiones disjuntas por escritor permiten estudiar el comportamiento del modelo ante escritores no vistos.
- Docencia y formacion: ejemplo practico de entrenamiento de un reconocedor VGSL con Kraken y evaluacion con jiwer.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Herramienta |
|---|---|---|---|
| CER | 0,0748 | 955 lineas de test (disjuntas por escritor y parrafo) | jiwer, texto crudo |
| WER | 0,3174 | 955 lineas de test (disjuntas por escritor y parrafo) | jiwer, texto crudo |

No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser un reconocedor de lineas de imagen, la huella es muy inferior a la de un modelo de lenguaje del mismo nombre, pero no se documenta cifra alguna.
- GPU recomendadas: no disponibles en la model card.
- Compatibilidad con GPU de consumo: no documentada; Kraken puede ejecutarse en CPU, aunque no se especifican tiempos.
- Opciones de despliegue: Kraken 7.3 (`ketos`/`kraken`), con el checkpoint en formato nativo; no se mencionan exportaciones a vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | CER/WER publicados | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| optionb-kraken-hhdonly-aug-s44 | HTR Kraken VGSL | no disponible | no aplica | CER 0,0748 / WER 0,3174 | MIT | Hugging Face |
| Otros checkpoints de Kraken sobre HHD | HTR Kraken | no disponible | no aplica | no disponible | variable | no disponible |
| Modelos HTR genericos (p. ej. TrOCR) | Vision-encoder-decoder | no disponible en esta ficha | no aplica | no disponible | variable | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas concretas; los modelos citados se incluyen solo como categorias y sus cifras no estan verificadas en esta ficha.

## Limitaciones y advertencias

- Entrenado exclusivamente sobre el split HHD Option-B; el rendimiento fuera de ese dominio (otras manos, idiomas o estilos) no esta documentado y previsiblemente sera peor.
- El WER de 0,3174 es notablemente superior al CER de 0,0748, lo que indica errores frecuentes a nivel de palabra completa que pueden afectar a busquedas por terminos exactos.
- El modelo se evaluo una sola vez sobre el test; no hay validacion cruzada ni intervalos de confianza publicados.
- Riesgo de alucinacion en el sentido de transcripciones plausibles pero incorrectas, especialmente en lineas con ruido, tachaduras o escritura atipica.
- Idiomas y alfabetos soportados no documentados; no debe asumirse cobertura multilingue.
- Licencia MIT: permite uso comercial y modificacion, pero el autor no ofrece garantias ni soporte; conviene verificar la licencia del corpus HHD subyacente antes de un uso en produccion.
- Repositorio de 0,0 GB y sin descargas ni likes: la disponibilidad de los pesos no esta confirmada por metricas de uso y debe comprobarse antes de integrarlo.
- No apto para tareas de generacion de texto, razonamiento, codigo ni agentes; su unico cometido es la transcripcion de lineas de imagen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/optionb-kraken-hhdonly-aug-s44
- Split de datos HHD Option-B: https://huggingface.co/cyttic/hhd-optionb-split
- Kraken (herramienta de HTR): https://kraken.re
- Repositorio de Kraken: https://github.com/mittagessen/kraken
- jiwer (metrica CER/WER): https://github.com/jitsi/jiwer

# iphands/radio-lex-nano-lora

## Resumen

radio-lex-nano-lora es un modelo de reconocimiento automático del habla (ASR) para llamadas de radio bidireccional en ingles, desarrollado por el usuario iphands y pensado para repetidores GMRS. Se trata de un ajuste fino mediante LoRA de Cohere Transcribe 2 Nano (456 millones de pesos), con la LoRA ya fusionada en los pesos, por lo que se distribuye como un modelo completo que no requiere PEFT.

El modelo aborda un problema concreto: la transcripcion de audio de radio real, con ruido, desvanecimientos y canales poco activos, donde los modelos ASR genericos pierden precision y, sobre todo, fallan al capturar indicativos (callsigns). Segun la evaluacion del autor, reduce la tasa de error de palabras del modelo base del 18,2 % al 11,6 % en el conjunto de pruebas y pasa de 28 a 43 indicativos correctos de 49 posibles.

Su relevancia practica esta en el coste de ejecucion: al partir de un modelo de 456 millones de pesos, puede ejecutarse en CPU con el motor cling-eng (Rust puro, sin Python ni PyTorch), con un rendimiento declarado de 36 veces tiempo real en un Xeon de 10 nucleos de 2013. La licencia Apache 2.0 y el formato safetensors lo hacen sencillo de integrar tanto en transformades como en pipelines propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo encoder-decoder para voz-a-texto (clase AutoModelForSpeechSeq2Seq de transformers), base Cohere Transcribe 2 Nano con LoRA fusionada |
| Parametros totales | 456 millones (pesos del modelo base; el recuento del repo no esta verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible como tokens de texto; el audio se trocea automaticamente a partir de 35 segundos |
| Tipos de cuantizacion | no disponible (pesos en safetensors; ejecutable en CPU mediante cling-eng) |
| Idiomas soportados | ingles (en); otros idiomas no probados |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamano del repo: 0,9 GB) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del checkpoint CohereLabs/cohere-transcribe-2.0-nano, un modelo de voz-a-texto de 456 millones de pesos. El ajuste se realizo con LoRA de rango 32 durante tres rondas, con una tasa de aprendizaje de 1e-4. En cada ronda se corrompio deliberadamente la mitad de los clips con ruido de fondo anadido, desvanecimiento de senal y cortes breves, para forzar al modelo a ser robusto ante condiciones degradadas. La LoRA se fusiono en los pesos finales, de modo que el checkpoint se carga sin adaptadores.

Los datos de entrenamiento consisten en 652 horas de llamadas de radio, con transcripciones generadas por un modelo mayor, radio-lex-lora, y no corregidas directamente por personas. Esto implica que el modelo hereda los errores de su transcriptor de referencia. Solo se usaron llamadas claras. Los audios y las transcripciones no se han publicado.

## Capacidades

- Transcripcion de voz a texto en ingles para audio de radio bidireccional (GMRS).
- Robustez entrenada frente a ruido, desvanecimiento y cortes breves.
- Recuperacion de indicativos y lexico especifico de radio: 43 de 49 indicativos detectados en el conjunto de prueba del autor.
- Generacion de marcas de tiempo por palabra (timestamps) y puntuaciones de confianza en la salida JSON del motor cling-eng. El autor indica que no ha medido su calidad.
- Procesamiento de audio de mas de 35 segundos mediante troceado automatico en transformades.
- Procesamiento por lotes en transformades y en cling-eng (pasando varios ficheros a la vez).
- Ejecucion en CPU sin Python ni PyTorch mediante cling-eng (Rust puro).
- No dispone de tool calling, modo de razonamiento, vision ni audio generativo: es exclusivamente ASR.

## Casos de uso

- Transcripcion de archivo de repetidores GMRS: volcar grabaciones de llamadas a texto para registro o busqueda posterior. El modelo esta entrenado con 652 horas de llamadas del mismo tipo de red y tolera ruido, desvanecimiento y cortes breves.
- Monitorizacion de canales con poco trafico: en el conjunto de prueba, los canales silenciosos bajaban del 18,3 % de error del modelo base al 5,8 %, lo que lo hace util para canales poco activos donde la senal es debil.
- Deteccion y extraccion de indicativos: la salida puede usarse para inventariar que indicativos aparecen en un dia de trafico; el autor recomienda verificar siempre los indicativos antes de darlos por buenos.
- Despliegue en hardware modesto: con cling-eng corre en CPU a 36 veces tiempo real sobre un Xeon de 10 nucleos de 2013, lo que permite transcodificar flotas enteras de grabaciones en un servidor sin GPU.
- Generacion de transcripciones anotadas temporalmente: la salida JSON con tiempo por palabra y confianza sirve para alinear audios con subtitulos o para auditar pasajes de baja confianza.
- Alimentar pipelines de analisis de trafico de radio: las transcripciones pueden agregarse en una base de datos para estudiar patrones de uso, incidencias o activaciones, siempre como etapa semantica de bajo coste.

## Benchmarks y rendimiento

Los datos provienen de la evaluacion del autor sobre 102 llamadas corregidas a mano y no usadas en entrenamiento (45 ordinarias, 35 dificiles, 15 de canales silenciosos y 7 restantes). La metrica es la tasa de error de palabras (WER), donde no cuentan mayusculas ni puntuacion.

| Modelo | Todas | Ordinarias | Dificiles | Canales silenciosos | Indicativos hallados (de 49) | Indicativos erroneos |
|---|---|---|---|---|---|---|
| Cohere Transcribe 2, stock | 8,5 % | 5,6 % | 12,4 % | 8,2 % | 36 | 7 |
| Cohere Transcribe 2 Nano, stock | 18,2 % | 10,4 % | 30,1 % | 18,3 % | 28 | 8 |
| radio-lex-lora | 9,2 % | 4,5 % | 17,1 % | 5,8 % | 43 | 11 |
| radio-lex-nano | 12,3 % | 5,1 % | 25,0 % | 8,2 % | 44 | 6 |
| **radio-lex-nano-lora** | 11,6 % | 5,5 % | 23,1 % | 5,8 % | 43 | 7 |

Lectura de los resultados:

- Frente al Nano base: alrededor de un tercio menos de errores de palabra (11,6 % frente a 18,2 %) y 43 indicativos encontrados frente a 28.
- Frente al modelo mayor radio-lex-lora: cercano en llamadas ordinarias, claramente por detras en las dificiles. Segun el autor, los modelos Nano corrieron unas 4 veces mas rapido que el de 2B.
- Limitacion del conjunto: las llamadas proceden de los mismos repetidores que las de entrenamiento, por lo que cabe esperar resultados peores en otros sistemas de radio.

Rendimiento de inferencia declarado: 36 veces tiempo real en CPU (cling-eng, Xeon de 10 nucleos de 2013). No hay datos de throughput en GPU.

## Requisitos de hardware

- VRAM estimada en inferencia: no disponible de forma oficial. Con 456 millones de pesos en safetensors y un repo de 0,9 GB, el modelo cabe holgadamente en tarjetas de consumo; el calculo exacto depende del formato y la precision elegidos.
- GPU recomendadas: no se especifican. Cualquier GPU moderna con unos pocos GB de memoria libre deberia acomodar el checkpoint; el autor solo documenta la ruta GPU con transformades (`device_map="auto"`), sin recomendar modelos concretos.
- Cabe en GPU de consumo: si, segun el tamano de pesos indicado por el autor (456 millones), aunque no hay resultados medidos publicados.
- Opciones de despliegue:
  - cling-eng (Rust puro, CPU, sin Python ni PyTorch), con salida texto o JSON con timestamps y confianza. Requiere Rust 1.99 o superior, `hf` para la descarga, unos 1 GB de disco y 2 GB de memoria.
  - transformades (`transformers[torch,audio]>=5.27.0`) con `AutoModelForSpeechSeq2Seq` y `AutoProcessor`, en GPU.
- Latencia y throughput: 36 veces tiempo real en CPU con cling-eng (10 nucleos Xeon, 2013). En GPU, no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Rendimiento en el test del autor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| radio-lex-nano-lora | 456 M | troceado a partir de 35 s | WER 11,6 %; 43/49 indicativos | Apache 2.0 | Hugging Face |
| Cohere Transcribe 2 Nano (base) | 456 M | troceado a partir de 35 s | WER 18,2 %; 28/49 indicativos | Apache 2.0 | Hugging Face |
| Cohere Transcribe 2 | no disponible | no disponible | WER 8,5 %; 36/49 indicativos | no disponible | Hugging Face |
| radio-lex-lora | 2B (segun el autor) | no disponible | WER 9,2 %; 43/49 indicativos | no disponible | no disponible |

Resumen comparativo: frente al base gana claramente en dominio radio y en indicativos sin cambiar de tamano; frente al modelo de 2B pierde en llamadas dificiles pero se ejecuta unas 4 veces mas rapido segun el autor. Otros modelos ASR de 2027 no se han incluido por no disponer de datos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Los indicativos deben verificarse antes de confiar en ellos: el modelo puede escribir uno erroneo o inventado (7 indicativos erroneos en 102 llamadas de prueba).
- Al haberse entrenado con llamadas reales, pueden aparecer nombres e indicativos presentes en esas llamadas en la salida del modelo.
- Las llamadas ruidosas y con cortes siguen siendo dificiles: 23,1 % de WER en el subconjunto de llamadas dificiles.
- Entrenado y probado solo en ingles y solo en llamadas de radio; no se han probado otros idiomas.
- Las transcripciones de entrenamiento las genero otro modelo (radio-lex-lora), no personas, por lo que el modelo hereda los errores de ese transcriptor.
- La evaluacion es pequena (102 llamadas) y procede de los mismos repetidores que el entrenamiento: cabe esperar peor rendimiento en otros sistemas de radio.
- No debe usarse en escenarios donde un error pueda causar dano, como despacho de emergencias.
- La calidad de las marcas de tiempo por palabra no se ha medido.
- Los audios y transcripciones de entrenamiento no son publicos, lo que impide reproducir el ajuste.
- Licencia Apache 2.0, igual que el modelo base de Cohere Labs. Es un finetune de la comunidad, no un producto de Cohere.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iphands/radio-lex-nano-lora
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Modelo de referencia mayor: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Motor CPU cling-eng: https://github.com/iphands/cling-eng
- CLI de Hugging Face Hub (`hf`): https://huggingface.co/docs/huggingface_hub/guides/cli

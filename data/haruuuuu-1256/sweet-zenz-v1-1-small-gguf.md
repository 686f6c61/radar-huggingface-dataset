# haruuuuu-1256/sweet-zenz-v1.1-small-gguf

## Resumen

sweet-zenz-v1.1-small es un modelo de lenguaje especializado en conversion kana-kanji (entrada de texto japones), desarrollado por el usuario haruuuuu-1256 como una evolucion del modelo zenz-v3.1-small de Miwa-Keita. Se trata de un transformer tipo GPT-2 de aproximadamente 90,4 millones de parametros, disenado especificamente para su integracion en Zenzai, el motor de conversion de la aplicacion de teclado AzooKey. A diferencia de los LLM generativos de proposito general, este modelo resuelve un problema muy concreto: dada una lectura en katakana y un contexto previo, predecir la representacion ortografica correcta (kanji, hiragana, katakana o alfanumerico) de la entrada.

La relevancia del modelo radica en su enfoque de entrenamiento: combina SFT con datos publicos de licencia explicita (Wikipedia, Wiktionary, RealPersonaChat, documentacion tecnica) y un ciclo de GRPO (Group Relative Policy Optimization) con recompensas basadas en coincidencia exacta y penalizacion de desbordamiento. La version v1.1 anade una segunda fase de GRPO con criterios de notacion, un ajuste de la distribucion previa de lecturas cortas y un reentrenamiento de vocabulario especializado. El resultado es una mejora medible en benchmarks como AJIMEE-Bench (88,0 frente a 87,0 del modelo base) y MinCER (1,64 frente a 1,58), con un enfasis particular en desambiguacion de homofonos y terminologia tecnica.

El modelo se distribuye en formato GGUF cuantizado (Q8_0 y Q5_K_M) para su uso con llama.cpp en el contexto de Zenzai, y esta disponible tambien en safetensors bf16 a traves del repositorio base sweet-zenz-v1.1-small. Su licencia CC BY-SA 4.0 permite uso comercial con atribucion y compartir igual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo GPT-2 (decoder-only) |
| Parametros totales | 90.450.432 (aproximadamente 90M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la model card indica contexto izquierdo de hasta 40 caracteres en el prompt) |
| Tipos de cuantizacion | Q8_0 (recomendada) y Q5_K_M en GGUF; bf16 en safetensors |
| Idiomas soportados | japones (ja) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | GGUF (ggml-model-Q8_0.gguf, ggml-model-Q5_K_M.gguf) y safetensors (bf16 en el repo base) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con arquitectura GPT-2, con aproximadamente 90 millones de parametros. No emplea mezcla de expertos ni mecanismos de atencion lineal; es un modelo denso convencional optimizado para una tarea de prediccion token a token condicionada por contexto. El prompt sigue el formato de zenz-v3: corchete con contexto izquierdo de hasta 40 caracteres, seguido de la lectura en katakana, la salida de conversion y el token de fin de secuencia.

El entrenamiento se desarrollo en cinco fases documentadas. Primero, un SFT con aproximadamente 420.000 pares de conversion construidos a partir de datos publicos con licencia explicita (Wikipedia, Wiktionary, RealPersonaChat, documentacion de MDN, Python, Kubernetes, Hugging Face y Microsoft), mezclados con 155.000 salidas de autodestilacion del modelo original para preservar sus convenciones de notacion. Se desactivo el dropout (0,1 en la configuracion original de zenz-v3.x) porque incrementaba drasticamente la perdida sobre las salidas propias. Segundo, un GRPO de 500 pasos con 8 muestras por prompt, recompensa por coincidencia exacta (con tolerancia a variantes ortograficas y bonus por coincidencia exacta) y penalizacion por salidas sin EOS o UTF-8 invalido, con regularizacion KL (beta=0,1) hacia el modelo original. La version v1.1 anadio un GRPO con criterios de notacion (solo se considera correcta una respuesta en kana si el modelo original produce la misma notacion), un ajuste SFT de la distribucion previa de lecturas cortas de 2 a 4 caracteres basado en frecuencias de Wikipedia, RealPersonaChat y Wiktionary, y un reentrenamiento de vocabulario especializado. Las lecturas de entrada se anotaron con SudachiPy y SudachiDict (full, 2026-10-15).

## Capacidades

- Conversion kana-kanji: transforma lecturas en katakana a la representacion ortografica correcta (kanji, hiragana, katakana o alfanumerico) condicionada por un contexto izquierdo de hasta 40 caracteres.
- Desambiguacion de homofonos: distingue usos como 務める/勤める, 伯父/叔父 y 開放/解放 segun el contexto.
- Terminologia tecnica especializada: cubre vocabulario de VRChat, modificacion de avatares, LLM locales e IA, asi como terminos alfanumericos como RTX 5090 o Q4_K_M.
- Lenguaje coloquial de internet: reconoce expresiones como それな o w, y nombres propios con mezcla de caracteres latinos y digitos.
- Ajuste de frecuencia en lecturas cortas: para lecturas sin contexto, prioriza la notacion mas frecuente en corpus reales (por ejemplo, うつ se resuelve como 打つ en lugar de 鬱).
- Manejo de numeros y unidades: aprende conversiones como 75メートル a 75m.
- No soporta tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento explicito; su alcance es exclusivamente la conversion de entrada japonesa.

## Casos de uso

- Integracion en teclados IME japoneses: el modelo se usa dentro de Zenzai (AzooKey) para convertir lecturas kana en texto kanji mientras el usuario escribe, aprovechando el contexto de la frase para elegir la notacion correcta. Su tamano de 90M permite ejecucion local en dispositivos de gama media.
- Desambiguacion de homofonos en entornos profesionales: en la redaccion de documentos legales o academicos, el modelo elige entre variantes como 開放/解放 o 伯父/叔父 segun el contexto previo, reduciendo correcciones manuales.
- Procesamiento de terminologia tecnica en foros y documentacion: al convertir entradas sobre LLM locales o hardware, reconoce terminos como Q4_K_M o RTX 5090 y los mantiene en su notacion alfanumerica original en lugar de transliterarlos a kana.
- Normalizacion de texto para pipelines de NLP: el modelo puede usarse como paso de conversion de lecturas a notacion estandar antes de tareas posteriores de analisis morfologico o busqueda, gracias a su capacidad de manejar numeros y unidades (75メートル a 75m).
- Soporte a la accesibilidad en entrada de texto: usuarios que escriben exclusivamente en kana pueden obtener la representacion kanji adecuada sin conocer la ortografia exacta, con un modelo ligero que cabe en CPU.
- Filtrado y correccion en sistemas de chat japoneses: para moderacion o preprocesado de mensajes con jerga de internet (それな, w), el modelo mantiene la notacion coloquial sin convertirla erroneamente a kanji formales.
- Investigacion en conversion de entrada de bajo recurso: sirve como punto de partida para experimentos de ajuste fino en dominios especificos (medico, juridico) gracias a su licencia CC BY-SA 4.0 y a su reducido coste computacional.

## Benchmarks y rendimiento

Resultados de la model card, con decodificacion greedy y tolerancia a variantes ortograficas (excepto donde se indica coincidencia exacta). La columna en negrita corresponde al mejor valor entre los tres modelos sin cuantizar.

| Evaluacion | zenz-v3.1-small | sweet-zenz-v1 | sweet-zenz-v1.1 | v1.1 Q8_0 | v1.1 Q5_K_M |
|---|---|---|---|---|---|
| AJIMEE-Bench (200 preguntas, acc@1 exacta) | 87,0 | 86,5 | **88,0** | 88,0 | 86,0 |
| AJIMEE-Bench MinCER (menor es mejor) | **1,58** | 1,89 | 1,64 | 1,59 | 2,22 |
| Coincidencia de frecuencia en lecturas cortas (sin contexto, no vistas) | 77,9 | 76,2 | **82,9** | 83,1 | 82,5 |
| Homofonos cotidianos (40 frases, autor) | 82,5 | 85,0 | **87,5** | 87,5 | 87,5 |
| JWTD homofonos (1.000 preguntas) | 61,3 | **64,8** | 63,2 | 62,8 | 62,5 |
| JWTD homofonos, texto largo (300 preguntas) | 52,0 | 56,0 | **57,0** | 57,0 | 56,0 |
| zenz-v2.5-dataset parte Wikipedia (2.000 casos) | **84,5** | 84,5 | 83,8 | 83,5 | 83,7 |
| Terminologia LLM local (46 frases, autor) | 84,8 | 82,6 | **87,0** | 89,1 | 89,1 |
| Terminologia VRChat (105 frases, autor) | 84,8 | **93,3** | 85,7 | 85,7 | 84,8 |
| Terminologia VRChat (coincidencia exacta) | 44,8 | 52,4 | **54,3** | 53,3 | 57,1 |
| Jerga de internet (40 frases, autor) | 92,5 | **95,0** | 92,5 | 92,5 | 92,5 |
| Alfanumerico (30 frases, autor, exacta) | 50,0 | **56,7** | **56,7** | 56,7 | 56,7 |
| Wikipedia subcultura | 82,4 | **84,6** | 81,4 | 80,2 | 80,6 |
| Wikipedia articulos nuevos (2024 en adelante) | 76,6 | **78,6** | 77,0 | 76,4 | 75,2 |
| Documentacion tecnica (MDN / Python docs) | 90,2 | **92,2** | 90,8 | 90,8 | 90,2 |
| Nombres propios | 64,6 | **65,4** | 64,4 | 64,0 | 64,2 |
| Wiktionary | 81,6 | **84,0** | 83,8 | 84,0 | 84,2 |

## Requisitos de hardware

- VRAM estimada para inferencia: con 90M parametros, el modelo ocupa aproximadamente 90 MB en Q8_0 y 60 MB en Q5_K_M. En bf16, alrededor de 180 MB. La huella total en memoria, incluyendo el contexto de llama.cpp, se mantiene por debajo de 500 MB en la mayoria de configuraciones.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente; el modelo esta pensado para ejecucion en CPU dentro de Zenzai. Para despliegues de alto rendimiento, una RTX 4090 o A100 no aportan ventaja significativa frente a CPU por el reducido tamano.
- Cabe en cualquier GPU consumer, incluida una GTX 1050 o una iGPU moderna, y en Raspberry Pi 4/5 con llama.cpp.
- Opciones de despliegue: llama.cpp (obligatorio para los GGUF de este repositorio, ya que el pre-tokenizer gpt2-small-japanese-char no es compatible con el llama.cpp upstream; se requiere la variante de Zenzai). El repositorio base en safetensors es compatible con Transformers.
- Latencia y throughput: no disponibles en la informacion proporcionada. Por el tamano del modelo, se espera inferencia en el orden de milisegundos por token en CPU moderna, pero no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | AJIMEE-Bench (acc@1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sweet-zenz-v1.1-small | 90M | contexto izquierdo de 40 caracteres | 88,0 | CC BY-SA 4.0 | GGUF y safetensors |
| zenz-v3.1-small (base) | 90M | contexto izquierdo de 40 caracteres | 87,0 | no disponible en la informacion | safetensors y GGUF |
| sweet-zenz-v1-small | 90M | contexto izquierdo de 40 caracteres | 86,5 | CC BY-SA 4.0 | GGUF y safetensors |
| sweet-zenz-v1.2-small | 90M | contexto izquierdo de 40 caracteres | no disponible | CC BY-SA 4.0 | GGUF y safetensors |
| sweet-zenz-v1-xsmall | 22,5M | contexto izquierdo de 40 caracteres | no disponible | CC BY-SA 4.0 | GGUF y safetensors |

## Limitaciones y advertencias

- Especializacion estrecha: el modelo solo realiza conversion kana-kanji; no es un LLM generativo y no debe usarse para tareas de texto abierto, codigo, matematicas o razonamiento.
- Contexto limitado: el condicionamiento se restringe a 40 caracteres de contexto izquierdo, lo que puede ser insuficiente para desambiguaciones que dependen de frases mas largas.
- Regresion en subcultura y VRChat: la version v1.1 empeora frente a v1 en terminos de subcultura (81,4 frente a 84,6) y VRChat con tolerancia (85,7 frente a 93,3); para estos dominios, v1 puede ser preferible.
- Dependencia de llama.cpp modificado: los GGUF usan el pre-tokenizer gpt2-small-japanese-char y no se abren con el llama.cpp upstream; es necesario el fork de Zenzai.
- Riesgo de alucinacion ortografica: como modelo discriminativo-generativo, puede producir notaciones inexistentes o poco frecuentes en lecturas ambiguas; la evaluacion con MinCER de 1,64 en v1.1 (frente a 1,58 del base) indica un ligero empeoramiento en este aspecto.
- Licencia CC BY-SA 4.0: permite uso comercial, pero obliga a atribucion y a compartir las obras derivadas bajo la misma licencia, lo que puede ser incompatible con productos propietarios que no quieran liberar sus ajustes.
- Idioma unico: solo japones; no hay soporte multilingue.
- Sin datos de sesgo: la model card no documenta evaluaciones de sesgo; los corpus de entrenamiento (Wikipedia, Wiktionary) pueden introducir sesgos de representacion.
- Fecha de creacion futura: el repositorio figura creado el 2026-11-28, lo que puede indicar una fecha de publicacion planificada o un error de metadatos; conviene verificar la disponibilidad real.

## Enlaces

- Repositorio GGUF: https://huggingface.co/haruuuuu-1256/sweet-zenz-v1.1-small-gguf
- Repositorio base (safetensors): https://huggingface.co/haruuuuu-1256/sweet-zenz-v1.1-small
- Modelo original zenz-v3.1-small: https://huggingface.co/Miwa-Keita/zenz-v3.1-small
- Zenzai (AzooKeyKanaKanjiConverter): https://github.com/azooKey/AzooKeyKanaKanjiConverter
- Dataset zenz-v2.5-dataset: https://huggingface.co/datasets/Miwa-Keita/zenz-v2.5-dataset
- RealPersonaChat: https://github.com/nu-dialogue/real-persona-chat
- SudachiDict: https://github.com/WorksApplications/SudachiDict
- hololive-dictionary: https://github.com/heppokofrontend/hololive-dictionary
- Dataset de errores de entrada de Wikipedia japonesa v2: https://nlp.ist.i.kyoto-u.ac.jp/?日本語Wikipedia入力誤りデータセット
- sweet-zenz-v1.2-small: https://huggingface.co/haruuuuu-1256/sweet-zenz-v1.2-small
- sweet-zenz-v1.2-small-gguf: https://huggingface.co/haruuuuu-1256/sweet-zenz-v1.2-small-gguf
- sweet-zenz-v1-small: https://huggingface.co/haruuuuu-1256/sweet-zenz-v1-small
- sweet-zenz-v1-small-gguf: https://huggingface.co/haruuuuu-1256/sweet-zenz-v1-small-gguf
- sweet-zenz-v1-xsmall: https://huggingface.co/haruuuuu-1256/sweet-zenz-v1-xsmall
- sweet-zenz-v1-xsmall-gguf: https://huggingface.co/haruuuuu-1256/sweet-zenz-v1-xsmall-gguf

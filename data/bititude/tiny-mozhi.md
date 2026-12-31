# bititude/tiny-mozhi

## Resumen

Tiny Mozhi es una version cuantizada del modelo de sintesis de voz Mozhi-TTS (desarrollado originalmente por nuhmanpk) orientada a la generacion de audio en malabar y manglish (malabar escrito con alfabeto latino) de forma totalmente offline, en CPU o en la GPU de chips Apple silicon. El autor de esta version es bititude, y el modelo base es nuhmanpk/mozhi-tts-v1. El problema que resuelve es la huella de memoria: el modelo original almacena 326 MB de pesos en fp32 (164 MB en la version lite fp16), mientras que Tiny Mozhi comprime los mismos pesos a 74 MB en 8 bits (opcion por defecto) o 42 MB en 4 bits, con un vocabulario de nueve voces y control de emociones.

La publicacion es relevante porque acerca un TTS multilingue de nueve voces a dispositivos sin GPU, sin conexion y sin dependencias pesadas: el paquete pip instala unicamente NumPy, ONNX Runtime, huggingface_hub e indic-numtowords, sin PyTorch ni claves de API. Segun el autor, en frases cotidianas la calidad es indistinguible del original (un reconocedor de voz mide un 2,0 % de errores de caracter en las tres versiones), aunque en frases muy cortas la variante de 4 bits puede perder algo de claridad.

El modelo se distribuye en dos formatos, ONNX (por defecto, para cualquier CPU) y MLX (para GPU de Apple silicon), cada uno en variantes de 8 bits, mixta y 4 bits. El repo ocupa 0,3 GB e incluye pesos, muestras de audio y un wheel de Python.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de text-to-speech derivado de nuhmanpk/mozhi-tts-v1) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (74 MB), mixta 8/4 bits (62 MB), 4 bits (42 MB) |
| Idiomas soportados | malabar (ml) y manglish (malabar en alfabeto latino) |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | ONNX y MLX (8 bits, mixto y 4 bits); el modelo original aporta fp32 (326 MB) y fp16 lite (164 MB) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base (tipo de red, capas, mecanismo de atencion ni numero de parametros). Si se concreta que Tiny Mozhi no es un modelo entrenado desde cero, sino una cuantizacion de los pesos de nuhmanpk/mozhi-tts-v1 (relacion `quantized` en los metadatos), con tres niveles de precision: 8 bits (74 MB, 4,4 veces menor que el fp32 original), mixto 8/4 bits (62 MB, 5,2 veces menor) y 4 bits (42 MB, 7,8 veces menor).

Los conjuntos de datos asociados al proyecto son nuhmanpk/mozhi-malayalam-speech y ai4bharat/Rasa, que probablemente constituyen el corpus de entrenamiento del modelo base; no se informa del numero de horas, tokens, hablantes ni de si hubo fases de ajuste fino o alineacion. Como innovacion practica, el modelo expone un control de emociones mediante etiquetas en el texto (por ejemplo `[happy]`, `[pause]`, `[neutral]`), soporta streaming por frases y genera variacion natural en sonidos aspirados mediante ruido aleatorio, de modo que dos inferencias no son identicas muestra a muestra.

## Capacidades

- Sintesis de voz (text-to-speech) en malabar y manglish, con entrada en alfabeto malabar o transliterada al latin.
- Nueve voces identificadas (entre ellas Thara, Arjun, Nila, Veena, Kili y Vishnu; el resto no aparece en la informacion disponible).
- Control de emociones y pausas mediante etiquetas insertadas en el texto (`[happy]`, `[pause]`, `[neutral]`).
- Ejecucion totalmente offline en CPU (ONNX) o en la GPU de Apple silicon (MLX), sin conexion a red tras la primera descarga.
- Streaming por frases para reproduccion en directo de textos largos.
- Conversion de numeros a palabras en indic (dependencia indic-numtowords, orientada a la lectura natural de cifras).
- Interfaz de linea de comandos (`tiny-mozhi "texto" -o salida.wav --voice Thara --emotion happy`) y API de Python (`tiny_mozhi.load()`, `tts(...)`, `tiny_mozhi.save(...)`).
- No es un modelo de texto generativo: no ofrece razonamiento, codigo, tool calling ni agentes.

## Casos de uso

- Lectores de pantalla en malabar para aplicaciones de escritorio o moviles: con 42-74 MB de pesos el modelo cabe junto al resto de la aplicacion y funciona sin red, lo que permite leer notificaciones o articulos en dispositivos modestos.
- Asistentes de voz embebidos en Raspberry Pi o mini-PC sin GPU: el backend ONNX se ejecuta en cualquier CPU y alcanza 5 veces tiempo real en un Apple M3, por lo que en hardware de bajo consumo sigue siendo viable para respuestas habladas cortas.
- Aplicaciones de accesibilidad para personas con discapacidad visual en Kerala o comunidades malabaroparlantes: la entrada manglish reduce la barrera de escritura para usuarios que tecleen en alfabeto latin y las nueve voces permiten personalizar la lectura.
- Generacion de avisos y locuciones de emergencia o transporte publico: el streaming por frases y las etiquetas de pausa y emocion permiten construir anuncios con entonacion controlada sin depender de servicios en la nube.
- Prototipado rapido de interfaces conversacionales en local: el paquete pip con NumPy y ONNX Runtime evita instalar PyTorch, lo que acelera pasos de integracion continua y entornos de desarrollo ligeros.
- Doblaje y preproduccion de contenido en malabar: para borradores de guion o maquetas de video, la variante de 8 bits ofrece una fidelidad equivalente al modelo original (2,0 % de errores de caracter medidos por un reconocedor) a coste de almacenamiento mucho menor.
- Aplicaciones educativas offline en escuelas con conectividad limitada: el modelo puede preinstalarse una sola vez y usarse sin red, con control de emociones para narrar cuentos o material didactico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (WER/MOS, MMLU, HumanEval u otros) en la informacion disponible. El unico dato de evaluacion proporcionado por el autor es la tasa de errores de caracter de un reconocedor de voz sobre frases cotidianas, junto con medidas de velocidad y tamano:

| Metrica | Full (fp32) | 8 bits | Mixto 8/4 | 4 bits |
|---|---|---|---|---|
| Tamano de pesos | 326 MB | 74 MB | 62 MB | 42 MB |
| Reduccion frente a full | 1x | 4,4x | 5,2x | 7,8x |
| Errores de caracter (reconocedor, frases cotidianas) | 2,0 % | 2,0 % | no disponible | no disponible (el autor advierte menor claridad en frases muy cortas) |
| Velocidad ONNX en Apple M3 | no disponible | 5x tiempo real | no disponible | no disponible |
| Velocidad MLX en Apple M3 | no disponible | 16x tiempo real | no disponible | no disponible |

## Requisitos de hardware

- Memoria: el modelo completo pesa 74 MB (8 bits), 62 MB (mixto) o 42 MB (4 bits), por lo que la VRAM o RAM necesaria para los pesos es inferior a 100 MB; el consumo adicional de ONNX Runtime o MLX es moderado y no se especifica.
- CPU: cualquier procesador con ONNX Runtime; segun el autor, 5 veces tiempo real en un Apple M3.
- GPU: exclusivamente Apple silicon mediante MLX (16 veces tiempo real en un Apple M3 segun el autor). No se menciona soporte CUDA ni de GPU NVIDIA, AMD o Intel.
- Cabe en cualquier hardware consumer: telefonos, Raspberry Pi, portatiles sin GPU y Mac con chip de la serie M.
- Despliegue: paquete wheel `tiny_mozhi` via pip (requiere Python 3.9 o superior), backend ONNX Runtime para CPU y MLX para Apple silicon; tambien existe una demo en Hugging Face Spaces.
- Latencia y throughput: solo se publican los factores de tiempo real indicados (5x en ONNX y 16x en MLX sobre M3, para la variante de 8 bits); no hay cifras de latencia de arranque ni de throughput en otros equipos.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Idiomas | Formatos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tiny Mozhi (este modelo) | no disponible; 74 MB (8 bits) / 42 MB (4 bits) | malabar y manglish | ONNX, MLX | cc-by-sa-4.0 | Hugging Face y Space demo |
| nuhmanpk/mozhi-tts-v1 (base) | 326 MB fp32; 164 MB lite fp16 | malabar y manglish | no disponible | no disponible | Hugging Face |
| ai4bharat/Rasa | no disponible | no disponible | no disponible | no disponible | dataset en Hugging Face (no es un modelo comparable) |

No se dispone en la informacion proporcionada de otros modelos TTS de malabar comparables con cifras de parametros, contexto o rendimiento.

## Limitaciones y advertencias

- La informacion disponible no documenta sesgos de generacion (por ejemplo, sesgos de genero o de acento entre las nueve voces).
- Como todo TTS, el modelo puede pronunciar de forma incorrecta nombres propios, siglas o cifras fuera de lo esperado; el autor no reporta tasas de error para esos casos.
- En frases muy cortas (por ejemplo, respuestas de una sola palabra) la variante de 4 bits puede ser menos clara que la de 8 bits.
- La generacion incorpora ruido aleatorio para sonidos aspirados, por lo que la salida no es determinista ni reproducible muestra a muestra.
- Solo cubre malabar y manglish; no hay soporte declarado de otros idiomas.
- La licencia es cc-by-sa-4.0: permite uso comercial, pero exige reconocimiento, mantiene la misma licencia en obras derivadas y es una licencia copyleft, lo que puede resultar restrictivo para productos propietarios que integren el modelo o sus derivados.
- El modelo depende de ONNX Runtime (o MLX en Apple silicon) y de indic-numtowords; no hay inferencia con PyTorch declarada.
- No se especifican requisitos de hardware de GPU dedicada: no hay soporte documentado para CUDA.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y lleva la marca `inference: false`, por lo que la inferencia en el Hub no esta habilitada; la demo funciona a traves del Space, no del endpoint del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bititude/tiny-mozhi
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/bititude/tiny-mozhi
- Modelo base: https://huggingface.co/nuhmanpk/mozhi-tts-v1
- Dataset nuhmanpk/mozhi-malayalam-speech: https://huggingface.co/datasets/nuhmanpk/mozhi-malayalam-speech
- Dataset ai4bharat/Rasa: https://huggingface.co/datasets/ai4bharat/Rasa
- Paquete instalable: https://huggingface.co/bititude/tiny-mozhi/resolve/main/dist/tiny_mozhi-0.1.1-py3-none-any.whl
- Muestras de audio: https://huggingface.co/bititude/tiny-mozhi/resolve/main/samples/thara.wav

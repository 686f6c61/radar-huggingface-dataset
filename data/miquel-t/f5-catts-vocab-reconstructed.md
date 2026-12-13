# miquel-t/F5-CaTTS-vocab-reconstructed

## Resumen

F5-CaTTS-vocab-reconstructed es un artefacto auxiliar publicado por el usuario miquel-t que reconstruye el fichero `vocab.txt` del tokenizador de caracteres (126 simbolos) utilizado por BSC-LT/F5-CaTTS, un modelo de sintesis de voz (text-to-speech) en catalan desarrollado por el Barcelona Supercomputing Center. El repositorio original no incluye dicho vocabulario, lo que provoca que los checkpoints liberados (`Base_v1` y `Small`) generen habla ininteligible al no poder mapear correctamente los simbolos de entrada.

El problema que resuelve es, por tanto, puramente de ingenieria de inferencia: sin el fichero de vocabulario correcto, el modelo F5-TTS no puede tokenizar el texto catalan de forma coherente con el entrenamiento. Esta reconstruccion permite ejecutar los pesos publicados con la CLI `f5-tts_infer-cli` o la API Python de F5-TTS y obtener voz catalana inteligible mientras el BSC no publique el fichero oficial.

No se trata de un modelo nuevo ni de un fine-tuning: es un fichero de configuracion derivado del modelo base BSC-LT/F5-CaTTS, que a su vez se apoya en la arquitectura F5-TTS (text-to-speech no autorregresiva basada en flow matching). La relevancia es acotada pero practica para quien quiera evaluar o desplegar F5-CaTTS en catalan sin esperar a la publicacion oficial del vocabulario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | F5-TTS (text-to-speech no autorregresiva, flow matching); el repositorio contiene un `vocab.txt` para el tokenizador `char` de 126 simbolos |
| Parametros totales | no disponible (depende del checkpoint del modelo base: `Base_v1` o `Small`) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | catalan (ca) |
| Licencia | openrail |
| Formato de pesos | no aplica a este repositorio (contiene `vocab.txt`); los pesos del modelo base son checkpoints `.pt` (`model_390000.pt` para `Base_v1`) |

## Arquitectura y entrenamiento

Este repositorio no entrena ningun modelo: aporta el fichero `vocab.txt` que define el mapeo indice-simbolo del tokenizador de caracteres de F5-CaTTS. Segun la model card, el vocabulario original tiene 126 posiciones y se reconstruyo combinando busqueda sobre habla generada con puntuacion de Whisper, medida de la longitud de pausa inducida por cada simbolo, sondeo de vocales y orden Unicode.

Las posiciones identificadas son: indice 0 para el espacio; 1-8 y 19 para signos de puntuacion basicos (`! " ' ( ) , - .` y `?`); 20-45 para `A`-`Z`; 46-71 para `a`-`z`; 77-88 para `À Á Ç È É Í Ï Ñ Ò Ó Ú Ü`; y 89-110 para un conjunto de vocales acentuadas y `ç` en minuscula. Las posiciones 9-18, 72-76 y 111-125 no se identificaron y se rellenaron con caracteres de uso privado (`U+E000+indice`) para que nunca se activen; probablemente corresponden a digitos, `· « » ¡ ¿`, comillas tipograficas y guiones.

## Capacidades

- Sintesis de voz (text-to-speech) en catalan a partir de audio de referencia y su transcripcion (zero-shot voice cloning segun el flujo de F5-TTS).
- Generacion de habla a partir de texto escrito con letras, mayusculas, acentos, `ç` y puntuacion basica.
- No incorpora generacion de texto, razonamiento, codigo, vision ni tool calling: es exclusivamente un artefacto de tokenizacion para un modelo TTS.
- No soporta agentes ni razonamiento multi-paso.
- Capacidad multilingue limitada al catalan en el modelo base.

## Casos de uso

- Evaluacion de F5-CaTTS en catalan: permite ejecutar los checkpoints `Base_v1` y `Small` con `f5-tts_infer-cli` y obtener habla inteligible para comparar calidad entre ambos sin esperar al vocabulario oficial.
- Prototipado de asistentes de voz en catalan: integrable en una API Python (`F5TTS(model="F5TTS_v1_Base", ckpt_file=..., vocab_file="vocab.txt")`) para generar respuestas habladas en demos y pruebas de concepto.
- Generacion de audiolibros o locuciones en catalan: el modelo acepta parrafos completos y, segun la model card, generar el parrafo entero suena mejor que oracion por oracion.
- Doblaje y clonacion de voz con audio de referencia: el flujo de F5-TTS permite condicionar la sintesis con un `ref_audio` y su `ref_text`.
- Investigacion en TTS de bajos recursos: sirve como base reproducible para estudiar el impacto del vocabulario en la calidad del habla catalana.
- Pruebas de regresion en pipelines de TTS: util para validar que los checkpoints del BSC funcionan correctamente antes de la publicacion del vocabulario oficial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; depende del checkpoint del modelo base (`Base_v1` o `Small`).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: CLI `f5-tts_infer-cli` y API Python de la libreria `f5-tts`; no se documentan otras opciones (vLLM, llama.cpp, Ollama, TGI) para este artefacto.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Idioma | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| F5-CaTTS-vocab-reconstructed (este) | Vocabulario para TTS F5 | Catalan | no disponible | openrail | Hugging Face |
| BSC-LT/F5-CaTTS | Modelo TTS F5 | Catalan | no disponible | no disponible en la informacion | Hugging Face (sin `vocab.txt`) |
| F5-TTS (modelo base de la arquitectura) | TTS F5 | Multilingue | no disponible | no disponible en la informacion | Repositorio F5-TTS |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Es una reconstruccion no oficial y temporal: cuando el BSC publique su `vocab.txt`, debe usarse el oficial.
- Las posiciones 9-18, 72-76 y 111-125 no estan identificadas y se sustituyen por caracteres de uso privado; cualquier simbolo que caiga en esas posiciones no se generara correctamente.
- Los digitos no estan soportados de forma fiable: hay que escribir los numeros como palabras (`cinc`, no `5`).
- Los dos puntos y el punto y coma deben sustituirse por comas; el punto medio de `l·l` puede eliminarse (`col·legi` → `collegi`).
- Con `speed` inferior a 1.0 el modelo tiende a repetir las ultimas palabras; los fragmentos muy cortos pueden romperse o repetirse.
- Riesgo de alucinacion o artefactos de habla inherente al modelo TTS subyacente; no evaluado en la informacion disponible.
- Sesgos del modelo base no documentados en la informacion proporcionada.
- Licencia openrail: conviene revisar sus condiciones antes de un uso comercial en produccion.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay validacion comunitaria documentada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/miquel-t/F5-CaTTS-vocab-reconstructed
- Modelo base: https://huggingface.co/BSC-LT/F5-CaTTS
- Discusion sobre el `vocab.txt` ausente: https://huggingface.co/BSC-LT/F5-CaTTS/discussions/1

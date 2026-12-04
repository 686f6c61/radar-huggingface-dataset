# batteryphil/tiny-voca-arabic-v2.1-prime

## Resumen

tiny-voca-arabic-v2.1-prime es una version comprimida y optimizada para CPU del modelo de sintesis de voz tiny-voca-arabic-v2.1, desarrollado originalmente por oddadmix sobre la arquitectura Tiny-Voca de Muhammed Nazeem. Esta variante, publicada por batteryphil, aplica cuantizacion PRIME-Quant (4 y 2 bits) y cuantizacion dinamica INT8 sobre los pesos ONNX originales, reduciendo el checkpoint desde 21,37 MB en FP32 hasta 1,72 MB en la configuracion P2, lo que permite su despliegue en dispositivos embebidos y moviles sin GPU.

El modelo genera audio mono a 24 kHz en arabe estandar moderno (fusha) con ocho voces predefinidas distribuidas en cuatro estilos (asistente, noticias, narracion y promocion comercial). Incluye expansion automatica de numeros y diacritizacion del texto de entrada mediante el diacritizador CATT de Abjad AI, lo que facilita la sintesis correcta de texto arabe sin vocalizar.

Su relevancia actual reside en la combinacion de tamano minimo, licencia Apache-2.0 y ejecucion en CPU en uno o dos segundos, lo que lo convierte en una opcion practica para sintesis de voz offline en aplicaciones de accesibilidad, asistentes locales o sistemas con recursos muy limitados y requisitos de privacidad estrictos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tiny-Voca (arquitectura de sintesis de voz de n4ze3m), exportada a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de contexto textual) |
| Tipos de cuantizacion | FP32 (21,37 MB), INT8 dinamico (8,11 MB), PRIME-Quant P4 4-bit (2,76 MB), PRIME-Quant P2 2-bit (1,72 MB) |
| Idiomas soportados | Arabe (ar), arabe estandar moderno (fusha) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (model.onnx, model_int8.onnx) y checkpoints PyTorch PRIME-Quant (.pt) |

## Arquitectura y entrenamiento

La arquitectura base es Tiny-Voca, un modelo de sintesis de voz de diseno ligero creado por Muhammed Nazeem (n4ze3m) y adaptado al arabe por oddadmix en la version v2.1. Esta variante prime no reentrena el modelo: parte de los pesos originales publicados bajo Apache-2.0 y aplica dos tecnicas de compresion. Por un lado, una exportacion ONNX con cuantizacion dinamica INT8 que reduce el checkpoint a 8,11 MB manteniendo una relacion senal-ruido (SNR) de 24,1 dB respecto al original FP32. Por otro, PRIME-Quant, un esquema de cuantizacion desarrollado por el propio autor (batteryphil), que produce checkpoints de 4 bits (P4, 2,76 MB, SNR 22,48 dB) y 2 bits (P2, 1,72 MB, SNR 9,90 dB).

El pipeline incorpora un diacritizador externo (CATT, de Abjad AI) que vocaliza el texto arabe antes de la sintesis, y un lector automatico de numeros que expande cifras a su forma hablada. La generacion de audio es nativa a 24 kHz en mono. No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del corpus, ni sobre si se aplicaron tecnicas de RLHF o ajuste fino con preferencias humanas en el modelo base.

## Capacidades

- Sintesis de voz en arabe estandar moderno (fusha) a 24 kHz mono.
- Ocho voces predefinidas: cuatro estilos (asistente, noticias, narracion, promocion) con variante masculina y femenina en cada uno.
- Control de velocidad mediante multiplicador (`--speed`) y de tono mediante desplazamiento en log F0 (`--pitch`).
- Expansion automatica de numeros en el texto de entrada.
- Diacritizacion automatica del texto arabe no vocalizado mediante CATT.
- Ejecucion en CPU sin GPU, CUDA ni PyTorch (solo onnxruntime, numpy y soundfile para la ruta INT8).
- API Python de una linea (`text_to_speech`) y CLI con opciones de voz, precision, velocidad, tono y ruta de salida.
- No soporta tool calling, agentes, vision, audio de entrada ni razonamiento multi-paso; es exclusivamente un modelo TTS.

## Casos de uso

- Asistentes de voz offline en arabe: el modelo puede sintetizar respuestas conversacionales con las voces de estilo asistente (a000, am6) en dispositivos sin GPU, manteniendo la privacidad al no requerir conexion a servicios en la nube.
- Lectura de noticias y boletines automatizados: las voces nf2 y nm2 ofrecen una locucion formal adecuada para generar resumenes de actualidad o alertas informativas en formato audio.
- Accesibilidad para personas con discapacidad visual: integracion en lectores de pantalla o aplicaciones de lectura de documentos en arabe, con latencia de uno a dos segundos por frase en CPU convencional.
- Narracion de audiolibros y contenido educativo: las voces sf1 y sm3, con estilo expresivo, permiten generar narraciones de cuentos o material didactico sin infraestructura de GPU.
- Anuncios y promociones publicitarias: las voces pf4 y pm2 aportan una lectura energetica para spots de audio generados dinamicamente a partir de texto.
- Sistemas embebidos y dispositivos IoT: la variante PRIME-Quant P4 (2,76 MB) cabe en microcontroladores con memoria limitada y permite interacciones habladas locales en terminales de punto de venta, electrodomesticos o paneles informativos.
- Prototipado rapido de interfaces de voz: la API Python y el CLI permiten integrar sintesis en arabe en demos y pruebas de concepto con una instalacion de tres paquetes y sin dependencias de CUDA.

## Benchmarks y rendimiento

El autor publica una tabla de compresion con relacion senal-ruido (SNR) respecto al checkpoint FP32 de referencia:

| Formato | Fichero | Tamano | SNR | Compresion | Hardware objetivo |
|---|---|---|---|---|---|
| FP32 baseline | model.onnx | 21,37 MB | referencia | 1,0x | CPU estandar / GPU |
| ONNX INT8 | model_int8.onnx | 8,11 MB | 24,1 dB | 2,6x | CPU rapida |
| PRIME-Quant P4 | tiny-voca-arabic-v2.1-p4_0.pt | 2,76 MB | 22,48 dB | 6,3x | Edge / movil |
| PRIME-Quant P2 | tiny-voca-arabic-v2.1-p2_0.pt | 1,72 MB | 9,90 dB | 10,1x | Embedded extremo |

No se han publicado resultados de benchmarks de calidad de sintesis (MOS, WER, MCD) en la informacion disponible.

## Requisitos de hardware

- VRAM: no requiere GPU; la inferencia se ejecuta en CPU con onnxruntime.
- Memoria RAM estimada: inferior a 1 GB para cualquiera de las variantes, dado el tamano de los checkpoints (entre 1,72 MB y 21,37 MB).
- GPU recomendadas: no aplica; el modelo esta disenado para CPU. Cualquier GPU moderna puede ejecutarlo pero no aporta ventaja significativa por el tamano reducido.
- Cabe en cualquier GPU de consumo e incluso en dispositivos sin GPU dedicada; la variante P4 esta pensada para moviles y edge, y la P2 para embedded extremo.
- Opciones de despliegue: onnxruntime (ruta principal documentada), CLI `infer.py`, API Python `text_to_speech`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo TTS de este tipo.
- Latencia estimada: aproximadamente 1-2 segundos por frase en CPU, segun el autor. No se publica throughput ni latencia por caracter.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tiny-voca-arabic-v2.1-prime | 1,72-21,37 MB (segun cuantizacion) | no aplica | Arabe | Apache-2.0 | Hugging Face, ONNX + PyTorch |
| tiny-voca-arabic-v2.1 (original) | 21,37 MB FP32 | no aplica | Arabe | Apache-2.0 | Hugging Face |
| Tiny-Voca (base de n4ze3m) | no disponible | no aplica | Multiples (segun variante) | no disponible en la informacion | GitHub / Hugging Face |

No se dispone de datos de rendimiento comparativo (MOS, WER) entre estas variantes en la informacion proporcionada, por lo que la comparacion se limita a tamano, licencia y formato.

## Limitaciones y advertencias

- Solo soporta arabe estandar moderno; no se documenta soporte para dialectos regionales ni para otros idiomas.
- La variante P2 (2 bits) presenta una SNR de 9,90 dB, muy inferior a la del resto (22-24 dB), lo que sugiere una degradacion audible de la calidad; no es recomendable para produccion salvo en escenarios embedded muy restrictivos.
- Riesgo de errores de pronunciacion en texto no vocalizado si el diacritizador CATT falla o el texto contiene terminologia especializada, nombres propios o codigo mixto.
- No se han publicado evaluaciones de sesgos (genero, dialecto, origen regional) ni estudios de MOS con hablantes nativos.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base y el diacritizador CATT tienen sus propias condiciones que conviene verificar antes de redistribuir.
- El modelo tiene 34 descargas y 0 likes en el momento de la ficha, por lo que carece de validacion comunitaria amplia; conviene probarlo en el dominio concreto antes de adoptarlo.
- No se documentan limites de longitud de texto por inferencia; textos muy largos pueden requerir segmentacion manual.

## Enlaces

- Hugging Face: https://huggingface.co/batteryphil/tiny-voca-arabic-v2.1-prime
- Modelo original: https://huggingface.co/oddadmix/tiny-voca-arabic-v2.1
- Arquitectura Tiny-Voca (GitHub): https://github.com/n4ze3m/tiny-voca
- Diacritizador CATT (Abjad AI): https://github.com/abjadai/catt

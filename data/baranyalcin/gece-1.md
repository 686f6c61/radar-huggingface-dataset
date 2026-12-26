# baranyalcin/Gece-1

## Resumen

Gece-1 es un modelo text-to-speech en turco desarrollado por el usuario de Hugging Face baranyalcin, disenado para sintetizar voz femenina de un solo hablante a 48 kHz en formato mono. Su propuesta principal es la eficiencia: con 9,8 millones de parametros y un paquete ONNX de 40 MB, puede ejecutarse completamente en local sobre una CPU de portatil a aproximadamente 5 veces la velocidad en tiempo real con dos hilos.

El modelo combina una arquitectura de flow-matching con un decodificador de estilo HiFi-GAN y se publica en ONNX y safetensors, lo que facilita su integracion en aplicaciones de escritorio, asistentes offline y herramientas de accesibilidad sin depender de servicios en la nube. La licencia CC BY 4.0 permite uso comercial con atribucion.

Su relevancia actual radica en que cubre un nicho poco poblado: TTS neuronal en turco de muy bajo coste computacional. Frente a alternativas bajo 50 millones de parametros, se situa dentro del grupo con menor tasa de error de palabra (2,71 % de WER en Freya-TR-Eval), aunque con margen de mejora en naturalidad percibida (2,99 de UTMOS).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de flow-matching con decodificador estilo HiFi-GAN |
| Parametros totales | 9,8 M (6,8 M en el modelo acustico y 3,0 M en el decodificador) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX y safetensors; no se documentan variantes cuantizadas) |
| Idiomas soportados | Turco (tr) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX y safetensors (acoustic.safetensors y decoder.safetensors, cada uno con su .json de configuracion) |

Otras especificaciones relevantes:

| Parametro | Valor |
|---|---|
| Tarea | Text-to-speech |
| Frecuencia de muestreo | 48 kHz, mono |
| Voz | Un solo hablante, femenina |
| Tamano del paquete ONNX | 40 MB |
| Tamano del repositorio | 0,1 GB |
| Velocidad | Aproximadamente 5x tiempo real en CPU de portatil con 2 hilos |

## Arquitectura y entrenamiento

Gece-1 emplea un modelo acustico basado en flow-matching transformer, una formulacion generativa que modela la distribucion del audio condicionada por el texto mediante un campo vectorial aprendido, en lugar de la regresion directa usada en los TTS autoregresivos clasicos. El modelo acustico cuenta con 6,8 millones de parametros. La salida se convierte en forma de onda mediante un decodificador de 3,0 millones de parametros de estilo HiFi-GAN, que actua como vocoder neural.

El decodificador no es original: los pesos proceden de Okur, el modelo TTS de Ahmet Hakan Besel, y se reutilizan sin cambios bajo la misma licencia CC BY 4.0. La model card no indica el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplico RLHF o DPO; todos esos datos quedan como no disponibles. Tampoco se documentan tecnicas de decodificacion especulativa ni atencion lineal.

## Capacidades

- Sintesis de voz en turco a partir de texto, con salida de audio mono a 48 kHz.
- Voz unica femenina, sin soporte de clonacion ni de cambio de hablante.
- Inferencia completamente offline sobre CPU, sin requisito de GPU.
- Interfaz de linea de comandos (paquete `gece` instalable via pip) y API de Python documentada en el repositorio de GitHub.
- Distribucion en ONNX, lo que permite ejecucion con runtimes estandar como ONNX Runtime.
- Pesos en safetensors para integracion en PyTorch.
- No se documenta soporte de tool calling, agentes, vision, audio de entrada ni modo de razonamiento.

## Casos de uso

- Asistentes de voz offline en escritorio: el modelo puede generar respuestas habladas en turco sin conexion, con 40 MB de huella en disco y ejecucion a 5x tiempo real en CPU, lo que permite integrarlo en aplicaciones Electron, Qt o Tauri sin enviar texto a servidores externos.
- Herramientas de accesibilidad: lectura en voz alta de noticias, documentos o interfaces para usuarios con discapacidad visual, aprovechando la salida a 48 kHz para una reproduccion mas clara en altavoces y auriculares.
- Prototipado rapido de productos de voz: el pipeline de una linea (`gece "texto" -o salida.wav`) permite validar guiones de voz, demos de asistentes o pruebas de experiencia de usuario en horas en lugar de contratar grabaciones.
- Sistemas de informacion publica en turco: anuncios en transporte, avisos de turnos en clinicas o mensajes de megafonia en entornos sin conectividad, donde el modelo por CPU y el bajo consumo de memoria lo hacen viable en hardware modesto.
- Generacion de audio para contenido educativo y audiolibros de bajo presupuesto: al ser licencia CC BY 4.0 con atribucion, se puede usar en materiales publicados comercialmente.
- Investigacion en TTS de bajos recursos: el modelo sirve como linea base reproducible para experimentar con flow-matching, vocoders ligeros y evaluacion en turco sobre Freya-TR-Eval.
- Integracion en pruebas automatizadas de sistemas de voz: generar transcripciones sinteticas en turco para testear pipelines de ASR o sistemas de respuesta de voz interactiva.

## Benchmarks y rendimiento

Evaluacion sobre Freya-TR-Eval (495 frases en turco, tres tomas por frase):

| Metrica | Gece-1 |
|---|---|
| Word error rate (WER) | 2,71 % |
| Character error rate (CER) | 0,60 % |
| Frases sin error de palabra | 83,8 % |
| Naturalidad (UTMOS, sobre 5) | 2,99 |

Comparativa con modelos abiertos de menos de 50 millones de parametros, ejecutada con los mismos scripts (faster-whisper large-v3 sobre audio limitado a 8 kHz y UTMOS22 sobre audio de banda completa):

| Modelo | Parametros | WER % (menor es mejor) | UTMOS (mayor es mejor) |
|---|---|---|---|
| Antalia-2 Mini | 7,6 M | 1,09 | 3,18 |
| Gece-1 | 9,8 M | 2,71 | 2,99 |
| Piper (dfki) | 16 M | 3,41 | 3,71 |
| Coqui GlowTTS | 28 M | 10,93 | 3,09 |
| Meta MMS-TTS | 36 M | 6,38 | 3,79 |

La model card advierte de que UTMOS fue entrenado en ingles y debe interpretarse como una guia aproximada para audio en turco.

## Requisitos de hardware

- VRAM: no requiere GPU. El modelo esta pensado para inferencia en CPU; el paquete ONNX ocupa 40 MB.
- GPU recomendadas: no se documentan requisitos de GPU; el modelo puede ejecutarse en cualquier CPU x86 o ARM moderna.
- GPUs de consumo: irrelevante, ya que no necesita acelerador grafico. En una CPU de portatil con 2 hilos alcanza aproximadamente 5x tiempo real.
- Opciones de despliegue: el modelo se publica en ONNX (ejecutable con ONNX Runtime) y en safetensors para PyTorch; la via oficial es el paquete pip `gece` o el repositorio de GitHub. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo TTS.
- Latencia y throughput: la unica cifra publicada es la velocidad de aproximadamente 5x tiempo real en CPU de portatil con 2 hilos; no se detalla la latencia de primera palabra ni el throughput en otros hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Idioma | WER (%) | UTMOS | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Antalia-2 Mini | 7,6 M | Turco (segun la comparativa de la model card) | 1,09 | 3,18 | no disponible | no disponible |
| Gece-1 | 9,8 M | Turco | 2,71 | 2,99 | CC BY 4.0 | ONNX y safetensors en Hugging Face |
| Piper (dfki) | 16 M | Turco (segun la comparativa) | 3,41 | 3,71 | no disponible en esta ficha | no disponible |
| Coqui GlowTTS | 28 M | Turco (segun la comparativa) | 10,93 | 3,09 | no disponible en esta ficha | no disponible |
| Meta MMS-TTS | 36 M | Turco (segun la comparativa) | 6,38 | 3,79 | no disponible en esta ficha | no disponible |

Los datos de esta tabla provienen de la reevaluacion de PatientDesk (freya-tr-eval-rerun) citada por el autor. Gece-1 ofrece la huella ONNX mas pequena del grupo junto con Antalia-2 Mini, pero pierde en WER y UTMOS frente a Antalia-2 Mini y en naturalidad frente a Piper y MMS-TTS.

## Limitaciones y advertencias

- Un solo hablante y un solo idioma: no admite clonacion de voz, cambio de hablante ni sintesis en otros idiomas distintos del turco.
- Naturalidad limitada: con 2,99 de UTMOS, la propia model card senala la naturalidad como la principal area de mejora para futuras versiones.
- Entradas cortas: las frases completas funcionan mejor; los textos muy cortos pueden resultar menos claros.
- Riesgo de errores de pronunciacion en nombres propios, siglas y extranjerismos, no cuantificado en la informacion disponible.
- No hay datos publicados sobre sesgos, composicion del dataset de entrenamiento ni comportamiento en dominios especializados (medico, juridico, tecnico).
- Licencia CC BY 4.0: permite uso comercial y modificaciones, pero exige atribucion adecuada. El decodificador procede de Okur (Ahmet Hakan Besel) y tambien se distribuye bajo CC BY 4.0, por lo que la atribucion debe incluir esa dependencia.
- Uso responsable: el autor pide indicar a los oyentes que la voz es sintetica y prohibe su uso para suplantar personas, enganar o cometer fraude. El modelo es una voz sintetica concreta, por lo que no esta pensado para imitar a individuos reales.
- El modelo se distribuye "tal cual", sin garantia.
- Metrica de naturalidad: UTMOS esta entrenado en ingles y solo debe leerse como indicador orientativo en turco.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/baranyalcin/Gece-1
- Repositorio de GitHub: https://github.com/baranylcn/gece-tts
- Dataset de evaluacion Freya-TR-Eval: https://huggingface.co/datasets/freyavoice/freya-tr-eval
- Reevaluacion PatientDesk: https://huggingface.co/datasets/PatientdeskAI/freya-tr-eval-rerun
- Modelo Okur (origen del decodificador): https://huggingface.co/ahakan/okur-tts
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/

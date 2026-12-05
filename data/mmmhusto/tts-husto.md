# mmmhusto/TTS-husto

## Resumen

Regulus es un sistema de texto a voz (TTS) desarrollado por el usuario mmmhusto, distribuido en el repositorio `mmmhusto/TTS-husto` de Hugging Face. Resuelve el problema de la sintesis de voz offline y on-device para eslovaco e ingles, sin necesidad de claves de API, sin tarifas por caracter y sin enviar audio fuera del dispositivo. La relevancia actual reside en que combina un frontend linguistico completo para eslovaco (numeros, fechas, horas, dinero, porcentajes con flexiones de caso correctas, asimilacion de sonoridad, nombres extranjeros) con un modelo acustico pequeno de 42 M de parametros y un vocoder de 14 M, exportado a ONNX para ejecucion en CPU de servidor, portatil y navegador mediante onnxruntime-web (WebGPU o WebAssembly).

El modelo se organiza en una linea unica con etiquetas de version: `v5.1` para eslovaco (voz `sk_a`, masculina) y `v2.1` para ingles (voces `en_hifi_92_clean`, femenina de estudio, y `en_dt_0`, masculina conversacional). La arquitectura acustica emplea flow-matching, segun las etiquetas del repositorio, y el paquete eslovaco solo requiere `numpy`, `onnxruntime` y `soundfile`. El modelo declara una tasa de error de caracteres de aproximadamente 1,3 % en frases no vistas para eslovaco y un modo rapido en CPU unas 9 veces mas rapido que tiempo real para ingles.

Con 41.829.514 parametros totales y un repositorio de 2,0 GB, Regulus se posiciona como una alternativa ligera y abierta (CC BY-SA 4.0) frente a sistemas TTS comerciales o modelos de mayor tamano, priorizando el despliegue local y la privacidad del audio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo acustico + vocoder con flow-matching (segun etiquetas del repositorio); exportado a ONNX |
| Parametros totales | 41.829.514 (42 M acustico + 14 M vocoder, segun model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa por frases, con streaming oracion a oracion) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | eslovaco (sk), ingles (en) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | ONNX, safetensors |
| Frecuencia de muestreo | 24 kHz, mono (eslovaco) |
| Vocoder | Vocos (modo rapido) y BigVGAN (calidad superior en ingles) |
| Libreria | onnx |

## Arquitectura y entrenamiento

La model card describe un modelo acustico de 42 M de parametros junto con un vocoder de 14 M, exportados a ONNX. La etiqueta `flow-matching` indica que el modelo acustico emplea un esquema de generacion basado en flow matching, habitual en TTS modernos por su capacidad de generar mel-espectrogramas de forma estable con pocos pasos de decodificacion. Para ingles existe un modo rapido con decodificador de 2 pasos y vocoder Vocos, mientras que la maxima calidad se obtiene con BigVGAN de NVIDIA. El modelo eslovaco se ejecuta con `onnxruntime` en servidor o portatil y con `onnxruntime-web` en navegador (WebGPU o WebAssembly).

Los datos de entrenamiento citados en las etiquetas incluyen los conjuntos `streams-sro/trepal`, `vsisik/voice-dataset-lili`, `google/fleurs`, `sarulab-speech/commonvoice22_sidon`, `MikhailT/hifi-tts` y `eustlb/dailytalk`. No se especifica en la informacion disponible el numero total de tokens, la composicion exacta del dataset ni si hubo etapas de RLHF o DPO. La innovacion tecnica destacable es el frontend linguistico eslovaco completo (lectura de numeros, fechas, horas, dinero y porcentajes con flexiones correctas, asimilacion de sonoridad entre palabras, enfasis, preguntas y pausas, y aproximadamente 360 nombres extranjeros pronunciados como lo haria un hablante eslovaco) y el streaming por frases que permite iniciar la reproduccion mientras se genera el resto del texto.

## Capacidades

- Sintesis de voz en eslovaco con frontend linguistico completo: numeros, fechas, horas, dinero y porcentajes con terminaciones de caso correctas.
- Manejo de abreviaturas, asimilacion de sonoridad entre palabras, enfasis, entonacion de preguntas y pausas en eslovaco.
- Pronunciacion de aproximadamente 360 nombres extranjeros adaptada a la fonetica eslovaca.
- Sintesis de voz en ingles con dos voces: `en_hifi_92_clean` (femenina, estilo audiolibro de estudio) y `en_dt_0` (masculina, conversacional).
- Escritura expandida de numeros, dinero y unidades en ingles.
- Modo rapido en CPU para ingles, aproximadamente 9 veces mas rapido que tiempo real.
- Streaming oracion a oracion: permite reproducir la primera frase mientras se genera el resto.
- Ejecucion on-device: servidor, portatil y navegador mediante onnxruntime-web (WebGPU o WebAssembly).
- Salida de audio a 24 kHz mono en formato float32 (eslovaco).
- Soporte de clonacion de voz y adicion de voces propias a partir de 5 minutos de habla (documentado para la version inglesa v2.1).
- No se documenta soporte de tool calling, agentes, vision ni audio de entrada.

## Casos de uso

- Lectura por voz de noticias y articulos en eslovaco: el frontend convierte correctamente cifras, fechas y cantidades monetarias ("Dňa 3. mája o 14:30 prišlo 250 ľudí", "12,50 €"), lo que evita errores tipicos de TTS genericos en textos periodisticos.
- Asistentes de voz integrados en aplicaciones eslovacas: el modelo se ejecuta con `onnxruntime` en CPU sin dependencias de red, por lo que puede incorporarse a apps de escritorio o moviles que requieran privacidad total del audio.
- Audiolibros y narracion larga: el streaming por frases permite iniciar la reproduccion de inmediato y mantener una latencia percibida baja en textos extensos, con voz `sk_a` o las voces inglesas de estilo audiolibro.
- Accesibilidad web: integracion mediante onnxruntime-web en el navegador para leer contenido de paginas a usuarios con discapacidad visual, sin enviar texto ni audio a servidores externos.
- Aprendizaje de idiomas: generacion de frases en eslovaco e ingles con pronunciacion controlada de numeros y nombres propios, util para materiales de practica y dictados.
- Sistemas de anuncios y senalizacion: lectura de horarios, precios y avisos ("Vlak odchádza o 7:45 z druhej koľaje") en estaciones, comercios o aeropuertos con hardware modesto.
- Prototipado rapido de interfaces conversacionales: el paquete eslovaco solo requiere `numpy`, `onnxruntime` y `soundfile`, lo que reduce el tiempo de integracion en demos y pruebas de concepto.
- Generacion de voces personalizadas en ingles: la version v2.1 documenta la clonacion y la adicion de una voz propia a partir de 5 minutos de habla, aplicable a contenido de marca o narracion corporativa.

## Benchmarks y rendimiento

La model card reporta una tasa de error de caracteres de aproximadamente 1,3 % en frases no vistas para eslovaco, y un modo rapido en CPU unas 9 veces mas rapido que tiempo real para ingles. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que se trata de un modelo TTS y no de un modelo de lenguaje.

| Metrica | Valor | Fuente |
|---|---|---|
| CER en eslovaco (frases no vistas) | ~1,3 % | model card |
| Velocidad modo rapido CPU (ingles) | ~9x tiempo real | model card |
| Frecuencia de muestreo | 24 kHz mono | model card |

## Requisitos de hardware

- Inferencia en CPU: el modelo eslovaco funciona con `onnxruntime` en CPU de servidor o portatil; el paquete de navegador `web/` ocupa aproximadamente 110 MB.
- VRAM estimada: no disponible de forma explicita; al ser un modelo de 42 M + 14 M de parametros, la huella es muy reducida y cabe en cualquier GPU de consumo, aunque la model card enfatiza la ejecucion en CPU.
- GPU recomendadas: no se especifican modelos concretos; el despliegue documentado prioriza CPU y navegador (WebGPU/WebAssembly).
- Cabe en GPU de consumo: si, por el reducido numero de parametros, aunque no se detallan requisitos de VRAM.
- Opciones de despliegue: `onnxruntime` (Python), `onnxruntime-web` (navegador, WebGPU o WebAssembly), PyTorch para el paquete ingles `tts_english`.
- Vocoders: Vocos (modo rapido) y BigVGAN (calidad superior, requiere clonar el repositorio de NVIDIA).
- Latencia y throughput: modo rapido en CPU aproximadamente 9x tiempo real en ingles; streaming por frases para reducir latencia percibida. No se detallan cifras de throughput para eslovaco.
- Espacio en disco: repositorio de 2,0 GB; paquete eslovaco de navegador ~110 MB; ambos idiomas juntos ~0,5 GB de archivos.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Licencia | Despliegue | Notas |
|---|---|---|---|---|---|
| Regulus (este modelo) | 42 M acustico + 14 M vocoder | sk, en | CC BY-SA 4.0 | ONNX, onnxruntime-web, CPU y navegador | Frontend eslovaco completo, streaming por frases |
| Piper TTS | no disponible | multiples | MIT (segun proyecto) | ONNX, CPU | TTS ligero on-device; no se dispone de comparacion directa en la informacion |
| Coqui TTS (XTTS) | no disponible | multiples | MPL 2.0 (segun proyecto) | PyTorch | Clonacion de voz; mayor huella de recursos |
| Kokoro TTS | no disponible | en y otros | Apache 2.0 (segun proyecto) | ONNX | TTS ligero; no se dispone de comparacion directa en la informacion |

No se dispone de datos de benchmarks comparativos directos entre Regulus y estas alternativas en la informacion proporcionada; la comparativa se limita a caracteristicas generales.

## Limitaciones y advertencias

- Solo cubre dos idiomas (eslovaco e ingles); no hay soporte documentado para castellano ni otros idiomas.
- La licencia CC BY-SA 4.0 exige atribucion y compartir las obras derivadas bajo la misma licencia, lo que puede condicionar el uso comercial propietario.
- El modelo eslovaco esta optimizado para una unica voz (`sk_a`, masculina); la variedad de voces es limitada en comparacion con sistemas comerciales.
- La clonacion de voz y la adicion de voces propias solo se documentan para la version inglesa v2.1, no para eslovaco.
- Riesgo de errores de pronunciacion en palabras fuera del vocabulario cubierto (aunque se manejan ~360 nombres extranjeros, el resto puede fallar).
- No se documentan sesgos especificos ni evaluaciones de robustez frente a texto adversario o dominios muy especializados.
- El rendimiento en frases no vistas se mide con CER (~1,3 %), pero no se detallan metricas de naturalidad subjetiva (MOS) ni comparaciones formales.
- La ejecucion en navegador depende de WebGPU o WebAssembly, con rendimiento variable segun el dispositivo del usuario.
- No se especifican requisitos de VRAM ni latencia para eslovaco, lo que dificulta planificar despliegues de produccion a gran escala.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mmmhusto/TTS-husto
- Demo en navegador (ingles y eslovaco): https://huggingface.co/spaces/mmmhusto/TTS-English-demo
- Version inglesa v2.1: https://huggingface.co/mmmhusto/Regulus/tree/v2.1
- Repositorio BigVGAN (NVIDIA): https://github.com/NVIDIA/BigVGAN
- onnxruntime-web: https://onnxruntime.ai/docs/tutorials/web/
- Dataset streams-sro/trepal: https://huggingface.co/datasets/streams-sro/trepal
- Dataset vsisik/voice-dataset-lili: https://huggingface.co/datasets/vsisik/voice-dataset-lili
- Dataset google/fleurs: https://huggingface.co/datasets/google/fleurs
- Dataset sarulab-speech/commonvoice22_sidon: https://huggingface.co/datasets/sarulab-speech/commonvoice22_sidon
- Dataset MikhailT/hifi-tts: https://huggingface.co/datasets/MikhailT/hifi-tts
- Dataset eustlb/dailytalk: https://huggingface.co/datasets/eustlb/dailytalk

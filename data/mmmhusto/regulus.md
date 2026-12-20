# mmmhusto/Regulus

## Resumen

Regulus es un sistema de síntesis de voz (text-to-speech) de código abierto desarrollado por el usuario mmmhusto, orientado a eslovaco e inglés y diseñado para ejecutarse íntegramente en hardware propio sin depender de APIs externas. El modelo combina un modelo acústico de unos 42 millones de parámetros con un vocoder de aproximadamente 14 millones, exportados a ONNX para su uso con `onnxruntime` en servidor o portátil y con `onnxruntime-web` en navegador (WebGPU o WebAssembly).

Su principal valor diferencial es el tratamiento del eslovaco: incluye un frontend de texto completo que resuelve números, fechas, horas, importes y porcentajes con las terminaciones de caso correctas, además de abreviaturas, asimilación de sonoridad entre palabras, énfasis, preguntas y pausas, con una tasa de error de caracteres de aproximadamente el 1,3 % en frases no vistas. Para inglés ofrece dos voces (una femenina de estilo audiolibro y otra masculina conversacional) y un modo rápido en CPU aproximadamente 9 veces más rápido que el tiempo real.

El modelo se publica bajo licencia CC BY-SA 4.0, con pesos abiertos y código abierto, y soporta streaming frase a frase para iniciar la reproducción mientras se genera el resto del texto. Es relevante ahora porque demuestra que un TTS de calidad razonable puede ejecutarse offline en el dispositivo, sin coste por carácter y sin enviar audio a terceros, lo que facilita su integración en aplicaciones de escritorio, móviles y web.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo acústico + vocoder, con flow-matching en el decodificador (según etiquetas de la model card) |
| Parametros totales | 41.829.514 (metadatos del Hub); la model card indica ~42 M en el modelo acústico y ~14 M en el vocoder |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (síntesis por frase, sin ventana de contexto declarada) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Eslovaco (sk) e inglés (en) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | ONNX y safetensors |

## Arquitectura y entrenamiento

Regulus se compone de un modelo acústico de aproximadamente 42 millones de parámetros y un vocoder de unos 14 millones, ambos exportados a ONNX. La model card menciona explícitamente el uso de flow-matching en el pipeline de generación, y ofrece dos opciones de vocoder para inglés: Vocos (modo rápido en CPU, con decodificador de 2 pasos) y BigVGAN (mayor calidad). El sistema está diseñado para streaming frase a frase, de modo que la reproducción puede comenzar mientras se sigue generando el resto del texto.

Los datos de entrenamiento citados en las etiquetas del repositorio incluyen los conjuntos `streams-sro/trepal`, `vsisik/voice-dataset-lili`, `google/fleurs`, `sarulab-speech/commonvoice22_sidon`, `MikhailT/hifi-tts` y `eustlb/dailytalk`. No se detalla en la información disponible el número total de horas de audio, la composición exacta del dataset ni si se aplicaron técnicas de ajuste como RLHF o DPO. La model card sí describe un frontend de texto específico para eslovaco que gestiona números, fechas, horas, dinero, porcentajes, abreviaturas, asimilación de sonoridad, énfasis, preguntas y pausas, además de unos 360 nombres extranjeros con pronunciación adaptada al eslovaco.

## Capacidades

- Síntesis de voz en eslovaco con frontend de texto completo: números, fechas, horas, importes, porcentajes, abreviaturas, asimilación de sonoridad, énfasis, preguntas y pausas.
- Pronunciación adaptada de aproximadamente 360 nombres extranjeros en eslovaco (por ejemplo, Biden, Washington, Musk).
- Síntesis de voz en inglés con dos voces: `en_hifi_92_clean` (femenina, estilo audiolibro) y `en_dt_0` (masculina, conversacional).
- Modo rápido en CPU para inglés, aproximadamente 9 veces más rápido que el tiempo real, con decodificador de 2 pasos y vocoder Vocos.
- Streaming frase a frase: genera un fragmento por frase para iniciar la reproducción antes de completar el texto.
- Ejecución en dispositivo con `onnxruntime` (servidor o portátil) y en navegador con `onnxruntime-web` (WebGPU o WebAssembly).
- Salida de audio a 24 kHz, mono, en array float32 de NumPy.
- Soporte de despliegue offline sin claves de API ni coste por carácter.

## Casos de uso

- Lectura de noticias y artículos en eslovaco: el frontend de texto resuelve fechas, horas e importes con las terminaciones de caso correctas, por lo que el modelo puede leer titulares y cuerpos de noticia sin preprocesado manual intensivo.
- Asistentes de voz en aplicaciones de escritorio: al ejecutarse con `onnxruntime` en CPU y sin conexión, puede integrarse en herramientas locales que necesitan respuestas habladas sin enviar texto ni audio a servicios externos.
- Audiolibros y contenido narrativo en inglés: la voz `en_hifi_92_clean` está orientada a lectura de historias y el streaming frase a frase permite empezar la reproducción mientras se genera el resto del capítulo.
- Atención al cliente o avisos automatizados en eslovaco: el modelo lee correctamente números de pedido, fechas de entrega y precios, lo que reduce errores de pronunciación en mensajes generados dinámicamente.
- Accesibilidad web: al funcionar con `onnxruntime-web` en WebGPU o WebAssembly, puede ofrecer lectura en voz alta de contenido dentro del navegador sin backend adicional.
- Sistemas de navegación o anuncios de transporte: la lectura correcta de horas y números en eslovaco (por ejemplo, "Vlak odchádza o 7:45 z druhej koľaje") encaja con anuncios de andén y horarios.
- Generación de contenido educativo en inglés: el modo rápido en CPU permite producir locuciones de material didáctico en lotes sin GPU dedicada.

## Benchmarks y rendimiento

La model card reporta una tasa de error de caracteres de aproximadamente el 1,3 % en frases no vistas para eslovaco, y un modo rápido en CPU aproximadamente 9 veces más rápido que el tiempo real para inglés. No se han publicado resultados de benchmarks estandarizados (como MMLU, HumanEval o GSM8K, que no aplican a un modelo TTS) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 2,0 GB y el paquete web de eslovaco unos 110 MB, lo que sugiere que la inferencia en CPU es viable sin GPU dedicada.
- GPU recomendadas: no se especifican; el modelo está pensado para CPU con `onnxruntime` y para navegador con WebGPU o WebAssembly.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU de consumo moderna, aunque no se detallan modelos concretos.
- Opciones de despliegue: `onnxruntime` (servidor o portátil), `onnxruntime-web` (navegador), paquetes `tts_slovak` (ONNX) y `tts_english` (PyTorch con vocoder Vocos o BigVGAN).
- Latencia y throughput estimados: en inglés, modo rápido en CPU aproximadamente 9 veces más rápido que el tiempo real; no se dan cifras para eslovaco.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Regulus | ~42 M (acústico) + ~14 M (vocoder) | No disponible | sk, en | CC BY-SA 4.0 | Hugging Face, ONNX y safetensors |
| Piper | No disponible | No disponible | Múltiples | MIT (según proyecto) | Hugging Face y GitHub |
| Coqui XTTS v2 | No disponible | No disponible | Múltiples | Coqui Public Model License | Hugging Face |
| Kokoro | No disponible | No disponible | Inglés y otros | Apache 2.0 | Hugging Face |

No se dispone de datos comparativos de rendimiento entre estos modelos en la información proporcionada; la comparativa se limita a parámetros, idiomas, licencia y disponibilidad cuando estos datos aparecen en la información disponible.

## Limitaciones y advertencias

- Solo soporta eslovaco e inglés; no hay soporte declarado para otras lenguas.
- La licencia CC BY-SA 4.0 exige compartir bajo la misma licencia las obras derivadas y puede ser restrictiva para productos comerciales cerrados; conviene revisar las obligaciones de atribución y compartición.
- El frontend de texto eslovaco está optimizado para reglas concretas (números, fechas, nombres extranjeros); casos no cubiertos podrían pronunciarse de forma incorrecta.
- No se detallan sesgos conocidos ni tasas de alucinación, aunque en TTS el riesgo se traduce en pronunciaciones erróneas o entonación inadecuada en texto ambiguo.
- El modo rápido en inglés usa un decodificador de 2 pasos y Vocos, lo que puede reducir la calidad frente a BigVGAN.
- El paquete de inglés requiere PyTorch y `g2p_en`, mientras que el de eslovaco usa ONNX; mezclar ambos en una aplicación implica gestionar dos stacks.
- No se especifican requisitos mínimos de hardware ni latencias para eslovaco, lo que dificulta dimensionar despliegues en producción.

## Enlaces

- Hugging Face: https://huggingface.co/mmmhusto/Regulus
- Demo en navegador: https://huggingface.co/spaces/mmmhusto/TTS-English-demo
- Muestras de audio en eslovaco: https://huggingface.co/mmmhusto/Regulus/resolve/main/samples/sk_a_spravy.wav
- Muestras de audio en inglés (v2.1): https://huggingface.co/mmmhusto/Regulus/resolve/v2.1/samples/story_92.wav
- Repositorio de BigVGAN mencionado en la model card: https://github.com (ruta incompleta en la información disponible)

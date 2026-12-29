# mmmhusto/Regulus

## Resumen

Regulus es un sistema de síntesis de voz (text-to-speech) multimodal y multilingüe publicado por el usuario mmmhusto en Hugging Face. El modelo convierte texto en audio en ocho idiomas —eslovaco, inglés, checo, polaco, alemán, español, italiano y ruso— y está diseñado para ejecutarse íntegramente en local, sin clave de API ni envío de datos a la nube. La versión 6.0, publicada el 28 de diciembre de 2026, añade seis nuevos idiomas (checo, polaco, alemán, español, italiano y ruso) a partir de un único modelo con una voz por idioma.

El sistema se compone de dos piezas: un modelo acústico de 42 millones de parámetros y un vocodificador de 18 millones, ambos exportados a ONNX para su uso con `onnxruntime` en servidor o portátil, y con `onnxruntime-web` en el navegador mediante WebGPU o WebAssembly. El modelo acústico emplea una arquitectura de flow matching. El paquete en eslovaco solo requiere las dependencias `numpy`, `onnxruntime` y `soundfile`, lo que reduce la barrera de despliegue.

Su relevancia actual radica en combinar una calidad medida —alrededor del 1,3 % de tasa de error de caracteres en eslovaco y cerca del 1 % en los seis idiomas nuevos— con un tamaño reducido (2,4 GB en el repositorio) que le permite funcionar en CPU convencional y en el navegador sin conexión. Incluye además un frontend de texto completo para eslovaco, con normalización de números, fechas, horas, monedas y porcentajes, asimilación de sonoridad entre palabras y pronunciación de nombres extranjeros (Biden, Musk), y permite clonación de voz en inglés a partir de 10 a 30 segundos de audio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Acústica con flow matching; vocodificador neuronal (Regulus 5 en v5.2) |
| Parametros totales | 41.829.514 (modelo acústico + vocodificador; metadatos Hub) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Eslovaco, inglés, checo, polaco, alemán, español, italiano, ruso |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | ONNX, safetensors |
| Pipeline | Text-to-speech |
| Librería | onnxruntime, onnxruntime-web |
| Tamaño del repositorio | 2,4 GB |
| Descargas / likes | 550 descargas, 2 likes |

## Arquitectura y entrenamiento

Regulus se organiza en dos componentes separados: un modelo acústico de 42 millones de parámetros basado en flow matching, que genera la representación acústica intermedia a partir del texto, y un vocodificador de 18 millones de parámetros que reconstruye la señal de audio. La versión 5.2 introdujo "Regulus 5", un vocodificador aproximadamente 13 veces más rápido que BigVGAN en CPU, publicado además de forma independiente para su uso con otros modelos TTS. Todo el conjunto está exportado a ONNX, con soporte para ejecución en CPU mediante `onnxruntime` y en navegador con `onnxruntime-web` (WebGPU o WebAssembly), lo que permite la inferencia completamente offline y local.

No se detallan en la información disponible ni el número exacto de tokens de entrenamiento, ni la composición del dataset, ni la existencia de procesos de RLHF o DPO. El modelo card lista los datasets utilizados: `streams-sro/trepal`, `vsisik/voice-dataset-lili`, `google/fleurs`, `sarulab-speech/commonvoice22_sidon`, `MikhailT/hifi-tts`, `eustlb/dailytalk` y `PHBJT/cml-tts-filtered`. La innovación técnica más visible es el frontend de texto completo para eslovaco, que gestiona números, fechas, horas, monedas, porcentajes, abreviaturas, asimilación de sonoridad entre palabras, acentuación, interrogaciones y pausas, además de la pronunciación de unos 360 nombres extranjeros. También destaca el streaming de audio frase a frase, que permite reproducir mientras se genera el resto del texto.

## Capacidades

- Síntesis de voz (text-to-speech) en ocho idiomas: eslovaco, inglés, checo, polaco, alemán, español, italiano y ruso.
- Frontend de texto completo en eslovaco: lectura de números, fechas, horas, importes, porcentajes y abreviaturas con las terminaciones de caso correctas.
- Normalización de números, fechas, horas, monedas y abreviaturas en los seis idiomas añadidos en la v6.0.
- Pronunciación de nombres extranjeros en eslovaco (uns 360 nombres, como Biden, Washington o Musk).
- Dos voces estables en inglés (una femenina tipo audiolibro y otra masculina conversacional).
- Clonación de voz en inglés a partir de 10 a 30 segundos de audio (v2.2).
- Modo rápido de CPU en inglés, aproximadamente 9 veces más rápido que el tiempo real.
- Streaming de audio frase a frase.
- Ejecución offline en CPU, en GPU o en navegador (WebGPU/WebAssembly) con `onnxruntime`.
- Pronunciación con acento de España en español.

## Casos de uso

- Lectura accesible de documentos en local: el modelo convierte artículos, avisos o libros en audio sin conexión, lo que es adecuado para entornos sin internet o con requisitos de privacidad.
- Atención al cliente telefónica o por voz: al ser offline y ejecutarse en CPU, puede desplegarse en el servidor de la propia organización sin coste por carácter ni fuga de datos, y leer correctamente números y fechas en los ocho idiomas.
- Generación de audiolibros y podcasts: las voces estables en inglés y el modo rápido de CPU permiten producir horas de audio en tiempo razonable, con streaming frase a frase para preescucha.
- Integración en aplicaciones web del navegador: mediante `onnxruntime-web` con WebGPU o WebAssembly, la síntesis se realiza en el dispositivo del usuario, de modo que el audio no sale del navegador.
- Clonación de voz consentida en proyectos creativos: en inglés, con 10 a 30 segundos de audio del propietario, se pueden generar voces personalizadas para doblaje o audiolibros.
- Localización de contenido multilingüe: un mismo texto puede sintetizarse en eslovaco, checo, polaco, alemán, español, italiano o ruso con lecturas correctas de cifras y abreviaturas, útil para versiones de audio de noticias o avisos.
- Sistemas de avisos y mensajería en kioscos o dispositivos嵌入式: al ser un modelo de 42 M de parámetros, funciona en CPU y no requiere GPU, por lo que resulta viable en mini-PC o Raspberry Pi con los archivos descargados previamente.
- Accesibilidad en aplicaciones nativas: la dependencia mínima (`numpy`, `onnxruntime`, `soundfile` en el paquete eslovaco) simplifica la integración en aplicaciones de escritorio o móviles que necesiten lectura de texto.

## Benchmarks y rendimiento

La información disponible no incluye resultados de benchmarks estandarizados (MMLU, HumanEval, etc., no aplican a TTS). Los datos de calidad que sí se aportan son:

| Métrica | Valor |
|---|---|
| Tasa de error de caracteres (eslovaco, frases no vistas) | ~1,3 % |
| Tasa de error de caracteres (checo, polaco, alemán, español, italiano, ruso) | ~1 % |
| Velocidad del modo rápido en CPU (inglés) | ~9x tiempo real |
| Velocidad del vocodificador Regulus 5 frente a BigVGAN en CPU | ~13x |
| Tamaño del modelo acústico | 42 M parámetros |
| Tamaño del vocodificador | 18 M parámetros |

## Requisitos de hardware

- VRAM estimada: no disponible explícitamente; al ser un modelo de ~42 M parámetros en ONNX y ejecutarse en CPU, la inferencia no requiere GPU dedicada.
- GPU recomendadas: no ha especificaciones; la ejecución en navegador admite WebGPU, y en servidor puede usarse CPU con `onnxruntime`.
- Cabe en GPU de consumo: sí, n.d. especificaciones concretas de modelos por no disponerse de datos; el flujo principal está pensado para CPU.
- Opciones de despliegue: `onnxruntime` en servidor o portátil, `onnxruntime-web` en navegador (WebGPU o WebAssembly). No se mencionan vLLM, llama.cpp, Ollama ni TGI, ya que no son aplicables a un modelo TTS ONNX.
- Latencia y throughput: el modo rápido de CPU en inglés es aproximadamente 9 veces más rápido que el tiempo real; el vocodificador Regulus 5 es unas 13 veces más rápido que BigVGAN en CPU. No hay cifras de latencia por frase.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparativos con otros modelos en la información proporcionada. A modo orientativo, los modelos de TTS comparables por tamaño y orientación offline serían Piper TTS y Coqui XTTS-v2, pero no hay valores de comparación de parámetros, contexto o rendimiento disponibles en la documentación suministrada.

| Modelo | Tipo | Licencia | Ejecución offline | Idiomas | Datos comparables |
|---|---|---|---|---|---|
| Regulus | TTS ONNX (flow matching + vocoder) | CC BY-SA 4.0 | Sí (CPU y navegador) | 8 | No disponible |
| Otros comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos; la calidad y naturalidad pueden variar según el idioma y la voz, con una única voz por cada uno de los seis idiomas nuevos.
- Riesgo de alucinación: no aplica en el sentido de texto generado, pero sí puede haber errores de pronunciación o de normalización de entidades raras no incluidas en el frontend.
- Limitaciones de idioma: la cobertura del frontend es más elaborada en eslovaco; en los demás idiomas la normalización se limita a números, fechas, horas, importes y abreviaturas. El español usa pronunciación de España.
- Clonación de voz: requiere 10 a 30 segundos de audio y el consentimiento del propietario de la voz; debe usarse con responsabilidad.
- Licencia: CC BY-SA 4.0, que exige atribución y compartir las obras derivadas bajo la misma licencia; las obras derivadas deberán distribuirse bajo CC BY-SA 4.0, lo que puede ser restrictivo para uso comercial propietario.
- Dependencias: el paquete eslovaco exige solo `numpy`, `onnxruntime` y `soundfile`, pero la ejecución en navegador depende de `onnxruntime-web` y WebGPU o WebAssembly.
- No se dispone de datos sobre longitud de contexto, cuantizaciones disponibles ni rendimiento medido en hardware concreto.

## Enlaces

- Hugging Face: https://huggingface.co/mmmhusto/Regulus
- Demo en navegador: https://huggingface.co/spaces/mmmhusto/TTS-English-demo
- Vocodificador Regulus 5 independiente: https://huggingface.co/mmmhusto/Regulus-Vocoder

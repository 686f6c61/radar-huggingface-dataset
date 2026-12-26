# mmmhusto/TTS-husto

## Resumen

TTS-husto es un modelo de síntesis de voz (text-to-speech) publicado por el usuario mmmhusto en Hugging Face. Según la model card, corresponde a la línea de modelos "Regulus", orientada a generar voz natural en eslovaco e inglés directamente en el dispositivo del usuario, sin claves de API ni envío de audio a servidores externos. El modelo está exportado a ONNX y puede ejecutarse con `onnxruntime` en CPU de servidor o portátil y con `onnxruntime-web` en el navegador (WebGPU o WebAssembly).

La arquitectura combina un modelo acústico de aproximadamente 42 M de parámetros con un vocoder de unos 18 M de parámetros, sumando los 41,8 M de parámetros de pesos completos que reflejan los metadatos del Hub. Incluye un frontend de texto específico para eslovaco que resuelve números, fechas, horas, moneda, porcentajes, abreviaturas, asimilación de sonoridad, acentos y nombres extranjeros, con una tasa de error de caracteres reportada de aproximadamente el 1,3 % en frases no vistas. El modelo usa flow matching y soporta streaming frase a frase.

Su relevancia actual radica en que ofrece pesos abiertos (CC BY-SA 4.0) y código abierto para un caso de uso poco cubierto: TTS de calidad para eslovaco y despliegue 100 % local tanto en servidor como en navegador. El repositorio ocupa 2,1 GB y acumula 488 descargas y 3 "likes" en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo acustico de flow matching + vocoder (Regulus 5 por defecto; alternativa BigVGAN); exportado a ONNX |
| Parametros totales | 41.829.514 segun metadatos del Hub (aprox. 42 M acustico + 18 M vocoder segun la model card) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (TTS con streaming frase a frase) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Eslovaco (sk) e ingles (en) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | ONNX y safetensors |

## Arquitectura y entrenamiento

El modelo sigue un esquema de dos etapas: un modelo acustico de unos 42 M de parámetros basado en flow matching y un vocoder de unos 18 M de parámetros. La model card indica que el vocoder por defecto es "Regulus 5", aproximadamente 13 veces más rápido que BigVGAN en CPU con calidad sonora medida casi equivalente, mientras que la versión 5.1 permite seleccionar BigVGAN mediante el parámetro `vocoder="bigvgan"`. Para inglés se menciona además un modo rápido en CPU (decoder de 2 pasos + Vocos) aproximadamente 9 veces más rápido que tiempo real.

Los datos de entrenamiento citados en las etiquetas del Hub incluyen los conjuntos `streams-sro/trepal`, `vsisik/voice-dataset-lili`, `google/fleurs`, `sarulab-speech/commonvoice22_sidon`, `MikhailT/hifi-tts` y `eustlb/dailytalk`. La model card no detalla el número de tokens, la composición exacta del dataset ni si se empleó RLHF o DPO. Sí describe un frontend de texto para eslovaco que gestiona números, fechas, horas, moneda, porcentajes, abreviaturas, asimilación de sonoridad entre palabras, acento, preguntas y pausas, además de unos 360 nombres extranjeros pronunciados según la convención eslovaca. Para inglés se documenta clonación de voz a partir de 10 a 30 segundos de habla en la versión v2.2.

## Capacidades

- Generación de voz en eslovaco con frontend textual completo: números, fechas, horas, moneda, porcentajes, abreviaturas, unidades y nombres extranjeros.
- Generación de voz en inglés con dos voces predefinidas (`en_hifi_92_clean`, mujer de estilo audiolibro, y `en_dt_0`, hombre conversacional).
- Clonación de voz en inglés a partir de 10 a 30 segundos de audio (v2.2), sujeta al consentimiento del propietario de la voz.
- Streaming frase a frase: permite iniciar la reproducción mientras se sigue generando el resto del texto.
- Ejecución en CPU con `onnxruntime` y en navegador con `onnxruntime-web` (WebGPU o WebAssembly).
- Modo rápido en CPU para inglés (decoder de 2 pasos + Vocos), aproximadamente 9 veces más rápido que tiempo real.
- Selección de vocoder: Regulus 5 (por defecto, más rápido) o BigVGAN (v5.1).
- Salida de audio a 24 kHz, mono, en array `float32` de NumPy.
- No se documentan capacidades de tool calling, agentes, visión ni razonamiento multi-paso: es un modelo exclusivamente de TTS.

## Casos de uso

- Lectura de noticias y artículos en eslovaco: el frontend textual convierte correctamente cifras, fechas, horas y moneda ("Dňa 3. mája o 14:30 prišlo 250 ľudí"), lo que permite integrar el modelo en un lector de contenidos sin preprocesado manual.
- Asistentes de voz embebidos en navegador: gracias a `onnxruntime-web` con WebGPU o WebAssembly, la síntesis ocurre en el dispositivo del usuario sin enviar texto ni audio a servidores, útil para aplicaciones de privacidad.
- Audiolibros y narración de ficción: el streaming frase a frase permite empezar la reproducción antes de terminar la síntesis, y las voces de estilo audiolibro (`en_hifi_92_clean`) encajan con narración larga.
- Sistemas de megafonía y avisos en transporte o comercio: el modelo corre en CPU con `onnxruntime` y dependencias mínimas (`numpy`, `onnxruntime`, `soundfile`), lo que simplifica el despliegue en dispositivos de bajo consumo.
- Accesibilidad y lectura de pantalla: la conversión fiable de números, porcentajes y unidades a texto hablado reduce errores de pronunciación en lectores de pantalla para usuarios con discapacidad visual.
- Generación de voz personalizada en inglés: la clonación con 10 a 30 segundos de audio permite crear voces de marca o voces personales con consentimiento, para vídeos, pódcast o formación.
- Prototipado y demos interactivas: el modelo se puede probar directamente en el Space del autor, lo que facilita evaluar calidad de voz antes de integrarlo en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card sí reporta métricas propias:

| Metrica | Valor |
|---|---|
| Tasa de error de caracteres en eslovaco (frases no vistas) | ~1,3 % |
| Velocidad del vocoder Regulus 5 frente a BigVGAN en CPU | ~13x mas rapido, con calidad sonora medida casi equivalente |
| Velocidad del modo rapido en ingles en CPU | ~9x mas rapido que tiempo real |
| Frecuencia de muestreo de salida | 24 kHz, mono |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al tratarse de un modelo de ~42 M de parámetros acústicos más un vocoder de ~18 M, la huella de memoria es reducida y el modelo está pensado para ejecutarse en CPU.
- GPU recomendadas: no se especifican; el diseño prioriza CPU (`onnxruntime`) y navegador (`onnxruntime-web` con WebGPU o WebAssembly).
- Cabe en GPU de consumo: sí, por tamaño de parámetros, aunque la model card no detalla GPUs concretas compatibles.
- Opciones de despliegue: `onnxruntime` (Python), `onnxruntime-web` (navegador), paquetes `tts_slovak` (ONNX) y `tts_english` (PyTorch) del autor; para eslovaco se indica que basta con `numpy`, `onnxruntime` y `soundfile`.
- Latencia y throughput: el modo rápido de inglés en CPU es aproximadamente 9 veces más rápido que tiempo real; el vocoder Regulus 5 acelera la síntesis global aproximadamente 2 veces respecto a BigVGAN. No se detallan latencias absolutas ni throughput en GPU.
- Tamaño en disco: repositorio de 2,1 GB; la descarga mínima para eslovaco (`web/`) es de unos 150 MB, y el uso conjunto de inglés y eslovaco ronda los 0,5 GB de archivos.

## Comparativa con modelos similares

No se dispone de datos suficientes en la información proporcionada para comparar con modelos de TTS comparables en eslovaco y despliegue ONNX. Se indica "no disponible".

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TTS-husto (Regulus) | 41,8 M (metadatos Hub) | no disponible | sk, en | CC BY-SA 4.0 | Hugging Face, ONNX |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia CC BY-SA 4.0: permite uso comercial, pero exige atribución y compartir obras derivadas bajo la misma licencia; hay que revisar las implicaciones para productos propietarios.
- La clonación de voz (v2.2, inglés) requiere el consentimiento del propietario de la voz; el uso indebido puede vulnerar derechos de imagen y voz.
- El modelo solo cubre eslovaco e inglés; no se documenta soporte para otros idiomas.
- La model card no detalla sesgos conocidos ni tasas de alucinación (el riesgo de alucinación es bajo en un TTS, pero el frontend textual puede pronunciar de forma incorrecta números o nombres no contemplados).
- La tasa de error de caracteres del ~1,3 % corresponde a eslovaco en frases no vistas; no se aportan métricas equivalentes para inglés.
- No se documentan cuantizaciones ni formatos ligeros alternativos, lo que limita optimizaciones de despliegue más allá de ONNX.
- El repositorio contiene múltiples revisiones y etiquetas (main, v5.1, v5.2, v2.1, v2.2); es necesario seleccionar la revisión correcta según el idioma para evitar mezclar pesos de versiones distintas.
- El despliegue en inglés depende de `tts_english` (PyTorch), mientras que eslovaco usa `tts_slovak` (ONNX); la coexistencia de ambos paquetes añade complejidad operativa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mmmhusto/TTS-husto
- Demo en navegador (Space del autor): https://huggingface.co/spaces/mmmhusto/TTS-English-demo
- Muestras de audio en eslovaco: https://huggingface.co/mmmhusto/Regulus/resolve/main/samples/sk_a_comparison.wav
- Muestras de audio en inglés (v2.1): https://huggingface.co/mmmhusto/Regulus/resolve/v2.1/samples/story_92.wav
- Paper, blog o repositorio adicionales: no disponible en la informacion proporcionada.

# mmmhusto/Regulus

## Resumen

Regulus es un sistema de síntesis de voz (text-to-speech) open source desarrollado por el usuario mmmhusto, orientado específicamente al eslovaco y al inglés. El modelo combina un modelo acústico de 42 millones de parámetros con un vocoder de 18 millones de parámetros, exportados a ONNX para su ejecución tanto en servidores como en navegador mediante `onnxruntime` y `onnxruntime-web`.

Su principal valor diferencial es el frontend de texto completo para el eslovaco, que gestiona números, fechas, horas, moneda, porcentajes, abreviaturas, asimilación de sonoridad entre palabras, acentos y pausas, con una tasa de error de caracteres declarada del 1,3 % en frases no vistas. Para el inglés ofrece dos voces (femenina de estilo audiolibro y masculina conversacional) y clonación de voz a partir de 10 a 30 segundos de audio.

La relevancia del modelo radica en que se ejecuta íntegramente en el dispositivo, sin claves de API ni costes por carácter, con un tamaño total de repositorio de 2,1 GB y un modo rápido en CPU aproximadamente 9 veces más veloz que el tiempo real. El peso total de parámetros completos reportado por los metadatos del Hub es de 41.829.514.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo acústico flow-matching + vocoder (Regulus 5 / BigVGAN según versión); exportado a ONNX |
| Parametros totales | 41.829.514 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos exportados a ONNX; el repositorio se distribuye en formato ONNX y safetensors) |
| Idiomas soportados | Eslovaco (sk), inglés (en) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | ONNX y safetensors |

## Arquitectura y entrenamiento

Regulus emplea un modelo acústico basado en flow-matching de aproximadamente 42 millones de parámetros, acompañado de un vocoder de aproximadamente 18 millones de parámetros. La versión 5 del vocoder es la opción por defecto en eslovaco y se declara unas 13 veces más rápida que BigVGAN en CPU con calidad de sonido medida casi equivalente; la etiqueta `vocoder="bigvgan"` permite reproducir el vocoder de la versión v5.1. El modelo se exporta a ONNX para ejecutarse con `onnxruntime` en CPU y `onnxruntime-web` en navegador (WebGPU o WebAssembly).

El entrenamiento se ha realizado sobre un conjunto de datasets públicos listados en la model card: streams-sro/trepal, vsisik/voice-dataset-lili, google/fleurs, sarulab-speech/commonvoice22_sidon, MikhailT/hifi-tts y eustlb/dailytalk. El autor no detalla el volumen total de tokens ni si se aplicaron técnicas de RLHF o DPO; estos datos figuran como no disponibles. Las innovaciones técnicas destacadas incluyen el frontend de texto completo para eslovaco (gestión de casos gramaticales en números, fechas, horas, importes y porcentajes; abreviaturas; asimilación de sonoridad; acentuación; interrogación y pausas; y unos 360 nombres extranjeros), la síntesis por frases con streaming, y la clonación de voz para inglés a partir de 10 a 30 segundos de audio (v2.2).

## Capacidades

- Síntesis de voz en eslovaco con frontend completo de texto (números, fechas, horas, moneda, porcentajes, abreviaturas, nombres propios extranjeros).
- Síntesis de voz en inglés con dos voces predefinidas: `en_hifi_92_clean` (femenina, estilo audiolibro de estudio) y `en_dt_0` (masculina, conversacional).
- Clonación de voz en inglés a partir de 10 a 30 segundos de habla (versión v2.2).
- Streaming por frases: generación y reproducción incremental de textos largos.
- Modo rápido en CPU (decodificador de 2 pasos + Vocos) aproximadamente 9 veces más rápido que el tiempo real.
- Ejecución local íntegra: en servidor, portátil o navegador (WebGPU/WebAssembly), sin clave de API y sin salida de audio del dispositivo.
- Soporte de etiquetas técnicas y unidades de frecuencia en el frontend eslovaco, así como formas como "3D" y "3D-čko".
- Salida de audio a 24 kHz mono en formato float32 (matriz de NumPy) o guardado a WAV.

## Casos de uso

- Lectura de noticias y contenido informativo en eslovaco: el frontend interpreta correctamente fechas, horas, importes y porcentajes con las terminaciones de caso adecuadas, lo que permite publicar boletines o resúmenes diarios sin revisión manual del texto.
- Audiolibros y narración de contenido largo en inglés: las dos voces predefinidas (femenina de estudio y masculina conversacional) y el streaming por frases permiten empezar a reproducir mientras se genera el resto del texto.
- Accesibilidad web en navegador: la ejecución con `onnxruntime-web` (WebGPU o WebAssembly) permite integrar lectura en voz alta en aplicaciones web sin enviar el texto a servidores externos, lo que es relevante para contenidos sensibles o privados.
- Asistentes de voz embebidos y sistemas on-device: el tamaño (42 M parámetros acústicos + 18 M vocoder) y la ausencia de dependencias de API facilitan el despliegue en portátiles y dispositivos con CPU sin GPU.
- Generación de audio para interfaz y sistemas de atención automatizada en eslovaco: la gestión de nombres extranjeros y etiquetas técnicas reduce errores de pronunciación en anuncios y avisos de servicios públicos o privados.
- Clonación de voz con consentimiento para doblaje o accesibilidad: la versión v2.2 permite crear una voz personalizada a partir de 10 a 30 segundos de habla en inglés, utilizable para leer contenidos propios del hablante.
- Pruebas y prototipado de aplicación de TTS en entornos sin conectividad: la ejecución offline y sin costes por carácter abarata las pruebas de integración y los despliegues en entornos aislados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks comparativos en la información disponible. La model card únicamente declara una tasa aproximada de error de caracteres del 1,3 % en frases no vistas para el eslovaco, y una velocidad en CPU aproximadamente 9 veces superior al tiempo real en modo rápido para el inglés (decodificador de 2 pasos + Vocos) y unas 13 veces más rápida que BigVGAN para el vocoder Regulus 5 en CPU.

| Metrica | Valor | Contexto |
|---|---|---|
| Tasa de error de caracteres (eslovaco) | ~1,3 % | Frases no vistas |
| Velocidad en CPU (inglés, modo rápido) | ~9x tiempo real | Decodificador de 2 pasos + Vocos |
| Velocidad del vocoder Regulus 5 frente a BigVGAN | ~13x más rápido en CPU | Calidad de sonido medida casi equivalente |

## Requisitos de hardware

- VRAM estimada: el modelo acústico y el vocoder suman aproximadamente 60 millones de parámetros; en ONNX el paquete eslovaco (`web/`) ocupa unos 150 MB y el repositorio completo 2,1 GB. No se publica una cifra de VRAM concreta; por tamaño, la inferencia es viable en CPU sin GPU.
- GPU recomendadas: no se especifican; el despliegue declarado es en CPU de servidor o portátil y en navegador con WebGPU o WebAssembly. No hay recomendaciones publicadas de GPU dedicadas como A100, H100 o RTX 4090.
- Compatibilidad con GPU de consumo: el modelo está diseñado para ejecutarse en CPU y en navegador; no se publican requisitos ni pruebas sobre GPU de consumo concretas.
- Opciones de despliegue: `onnxruntime` en servidor o portátil con Python (paquete `tts_slovak` para eslovaco; `tts_english` en PyTorch para inglés) y `onnxruntime-web` en navegador con WebGPU o WebAssembly.
- Latencia y throughput: en inglés, el modo rápido en CPU se declara aproximadamente 9 veces más rápido que el tiempo real; el vocoder Regulus 5 se declara unas 13 veces más rápido que BigVGAN en CPU (modelo completo unas 2 veces más rápido). Para eslovaco no se publican cifras de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Despliegue |
|---|---|---|---|---|---|
| Regulus | 41.829.514 (acústico 42 M + vocoder 18 M) | No disponible | Eslovaco, inglés | CC BY-SA 4.0 | ONNX (CPU, navegador), PyTorch en inglés |
| Coqui TTS (XTTS v2) | No disponible en la información | No disponible | Multilingüe | Coqui Public Model License | PyTorch |
| Piper TTS | No disponible en la información | No disponible | Multilingüe | MIT (según modelo) | ONNX (CPU) |

Los datos de los modelos comparativos no están incluidos en la información proporcionada; la tabla solo recoge lo que figura en la model card de Regulus y en los metadatos del Hub. Se recomienda verificar las cifras de los modelos alternativos en sus respectivas fichas antes de tomar decisiones.

## Limitaciones y advertencias

- Idioma limitado: solo eslovaco e inglés; no se declara soporte de otros idiomas.
- El frontend de texto completo (números, fechas, moneda, abreviaturas) está orientado al eslovaco; la model card no asegura el mismo nivel de cobertura en inglés.
- La clonación de voz en inglés exige el consentimiento del propietario de la voz según la model card.
- Licencia CC BY-SA 4.0: permite uso comercial, pero obliga a atribuir y a compartir bajo la misma licencia las obras derivadas, lo que puede condicionar la distribución de productos derivados.
- Riesgo de alucinación en el texto hablado: al tratarse de un sistema TTS, el riesgo se concentra en la pronunciación de nombres propios no recogidos, abreviaturas y símbolos técnicos no cubiertos por el frontend.
- No se publican datos sobre sesgos fonéticos, de género o de acento en las voces disponibles.
- No se publican benchmarks de inteligibilidad ni MOS objetivos, solo la tasa de error de caracteres declarada para eslovaco (1,3 %).
- El repositorio convive varias versiones (main/v5.2 para eslovaco, v2.2 para inglés) con paquetes distintos (`tts_slovak` en ONNX, `tts_english` en PyTorch), lo que añade complejidad de integración y coexistencia de dependencias.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mmmhusto/Regulus
- Demo en navegador: https://huggingface.co/spaces/mmmhusto/TTS-English-demo
- Versión v2.1 (inglés): https://huggingface.co/mmmhusto/Regulus/tree/v2.1
- Muestras de audio en eslovaco (v5.1/main): https://huggingface.co/mmmhusto/Regulus/resolve/main/samples/
- Datasets citados por el autor: streams-sro/trepal, vsisik/voice-dataset-lili, google/fleurs, sarulab-speech/commonvoice22_sidon, MikhailT/hifi-tts, eustlb/dailytalk

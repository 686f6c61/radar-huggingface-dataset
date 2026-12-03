# hon9kon9ize/JyutVoice

## Resumen

JyutVoice es un sistema de síntesis de voz (text-to-speech) especializado en cantonés con inserciones de palabras en inglés dentro de la misma frase, desarrollado por hon9kon9ize. El modelo resuelve un problema concreto y poco cubierto: la mayoría de TTS multilingües tratan el cantonés como una variante menor del chino mandarín, mientras que JyutVoice está diseñado desde cero para la fonología del cantonés de Hong Kong, incluyendo tonos, jyutping y code-switching con inglés.

Técnicamente no es un transformer generativo completo, sino un modelo acústico compacto de aproximadamente 13 M de parámetros que sustituye el modelo de lenguaje autorregresivo de CosyVoice2. Predice directamente las características de habla que consume el decodificador de flujo congelado de CosyVoice2, que junto con el vocoder HiFT renderiza audio a 24 kHz. El sistema completo (modelo acústico, decodificador de flujo, vocoder y modelo de hablante) suma unos 112 M de parámetros.

Es relevante ahora por su enfoque de despliegue en el borde: los tres grafos ONNX del modelo acústico (6,9 M + 2,4 M + 3,6 M de parámetros) permiten inferencia solo en CPU con un factor de tiempo real de 0,55-0,76 en frases cortas, lo que lo hace viable en hardware sin GPU. La licencia es estrictamente de investigación, lo que limita su uso comercial sin contacto previo con el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo acústico no autorregresivo (text encoder + flow-matching duration sampler + ProsodyCFM) sobre decodificador de flujo y vocoder HiFT de CosyVoice2 congelados |
| Parametros totales | ~112 M en el sistema completo; ~13 M en el modelo acústico (6,9 M text encoder + 2,4 M duration sampler + 3,6 M prosody sampler) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de contexto textual) |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX y safetensors sin cuantización declarada) |
| Idiomas soportados | cantonés (yue) e inglés (en), con code-switching dentro de la misma frase |
| Licencia | jyutvoice-research-only (uso exclusivamente de investigación; uso comercial requiere contacto con el autor) |
| Formato de pesos | ONNX (modelo acústico y exportaciones opcionales), safetensors (decodificador de flujo y vocoder), ONNX (CAM++ speaker model) |

## Arquitectura y entrenamiento

JyutVoice se aparta del diseño autorregresivo de CosyVoice2: en lugar de que un modelo de lenguaje genere tokens de habla, un modelo acústico compacto predice las características de habla directamente a partir del texto. El pipeline consta de un front-end textual basado en reglas que normaliza la frase, la segmenta en palabras, la convierte a jyutping y la divide en fonemas con tono, posición en la sílaba y en la palabra, e idioma. Esa información alimenta tres subredes: un text encoder (6,9 M), un muestreador de duración por flow-matching (2,4 M) y un muestreador de prosodia a nivel de trama, ProsodyCFM (3,6 M). La salida son las características que consume el decodificador de flujo de CosyVoice2, que permanece congelado, seguido del vocoder HiFT para renderizar audio a 24 kHz. Un vector de hablante extraído de un clip de referencia corto por el modelo CAM++ permite la clonación zero-shot.

No se dispone de información sobre el volumen de datos de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. La model card tampoco detalla la innovación de entrenamiento más allá de la sustitución del LM autorregresivo por el modelo acústico. Los pesos del decodificador de flujo, el vocoder HiFT y el modelo CAM++ son copias sin modificar de CosyVoice2-0.5B (Apache-2.0), redistribuidas para que una sola descarga permita ejecutar el sistema completo.

## Capacidades

- Síntesis de voz en cantonés con acento de Hong Kong a 24 kHz.
- Code-switching: pronunciación de palabras en inglés insertadas en frases en cantonés.
- Clonación de voz zero-shot a partir de un clip de referencia corto mediante el modelo de hablante CAM++.
- Entrada en jyutping escrito y corrección de pronunciación por palabra mediante `<phoneme alphabet="jyutping">`.
- Control SSML: `<prosody>` para velocidad y volumen, `<say-as>`, `<sub>`, y `<break time="500ms"/>` para insertar silencios de duración exacta.
- Inferencia solo en CPU mediante ONNX Runtime (`--backend onnx`), sin necesidad de GPU.
- No se declaran capacidades de tool calling, agentes, razonamiento multi-paso ni visión; es un modelo exclusivamente TTS.

## Casos de uso

- **Locución de contenido en cantonés para medios digitales:** generación de voz para vídeos, pódcast o audiolibros en cantonés de Hong Kong, con la posibilidad de clonar una voz de referencia concreta y ajustar velocidad y pausas mediante SSML.
- **Sistemas de accesibilidad en dispositivos sin GPU:** lectura de texto en voz alta en aplicaciones de escritorio o embebidas, aprovechando el consumo de 1,5-2 GB de RAM y el factor de tiempo real inferior a 1 en frases de hasta unos 8 segundos.
- **Prototipado de asistentes conversacionales en cantonés:** integración en un pipeline ASR-LLM-TTS donde JyutVoice aporte la salida de voz; su licencia de investigación lo hace adecuado para pruebas de concepto y evaluación interna, no para producción comercial sin acuerdo.
- **Investigación en code-switching y fonética del cantonés:** el front-end basado en reglas con segmentación por palabras y jyutping explícito facilita experimentos controlados sobre pronunciación, tonos y mezcla de idiomas.
- **Generación de material didáctico de cantonés:** creación de audios con pronunciación controlada por jyutping y correcciones por palabra, útil para cursos de idioma que necesitan distinguir lecturas como `taai2` frente a `taai3`.
- **Pruebas de integración en entornos de borde:** despliegue en dispositivos de bajos recursos mediante ONNX Runtime para validar latencia y calidad antes de escalar a hardware mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible (MMLU, HumanEval, GSM8K y similares no aplican a un modelo TTS; la model card no incluye métricas de calidad como MOS, WER ni similitud de hablante). Los únicos datos de rendimiento declarados son operativos:

| Metrica | Valor |
|---|---|
| Factor de tiempo real (frases hasta ~8 s) | 0,55-0,76 |
| Factor de tiempo real (frases de ~20 s) | 0,9-1,25 |
| Hardware de referencia | AMD Ryzen 5 5500, 6 hilos, 10 pasos de decodificación |
| Frecuencia de muestreo de salida | 24 kHz |
| Tamano de archivos del modelo | ~450 MB |

## Requisitos de hardware

- VRAM: no requiere GPU; el sistema está diseñado para CPU.
- RAM estimada: 1,5-2 GB.
- Almacenamiento: ~450 MB de archivos de modelo (repo de 0,8 GB).
- GPU recomendadas: no aplica; opcionalmente puede ejecutarse en GPU vía PyTorch, pero no se documentan requisitos de VRAM.
- Cabe en cualquier equipo de consumo: funciona en CPU de escritorio de 6 núcleos; no se especifican requisitos mínimos para portátiles o dispositivos embebidos.
- Opciones de despliegue: ONNX Runtime (`--backend onnx`), PyTorch para el pipeline completo, scripts de descarga e inferencia del repositorio de GitHub.
- Latencia y throughput: factor de tiempo real de 0,55-0,76 en frases cortas y 0,9-1,25 en frases de ~20 s sobre el hardware de referencia; no se publican cifras de throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| JyutVoice | ~112 M totales (~13 M acústico) | yue, en (code-switching) | Texto + clip de referencia; jyutping y SSML | Research only | Hugging Face, GitHub |
| CosyVoice2-0.5B | ~0,5 B | Multilingüe (incluye chino, inglés, etc.) | Texto + referencia; LM autorregresivo | Apache-2.0 | Hugging Face |
| Modelos TTS cantonés genéricos | no disponible | yue | no disponible | no disponible | no disponible |

La comparación directa con CosyVoice2-0.5B es la más pertinente porque JyutVoice reutiliza su decodificador de flujo y vocoder congelados: JyutVoice reduce el componente generativo de 112 M a ~13 M de parámetros y elimina el LM autorregresivo, a cambio de especializarse exclusivamente en cantonés con inglés y de perder la licencia permisiva. No se dispone de datos de benchmarks que permitan comparar calidad de audio entre ambos.

## Limitaciones y advertencias

- Licencia estrictamente de investigación: cualquier uso comercial requiere contactar con el autor (joseph.cheng@hon9kon9ize.com); no es apta para producción sin acuerdo.
- Cobertura lingüística limitada a cantonés e inglés; no soporta mandarín ni otros idiomas.
- Dependencia del front-end basado en reglas: la calidad de la pronunciación depende de la normalización y segmentación textual, y los errores en palabras compuestas o números pueden propagarse al audio.
- Riesgo de alucinación acústica y artefactos: no se documentan métricas de calidad (MOS, WER) que permitan estimar la fiabilidad en dominios ruidosos o textos atípicos.
- Clonación de voz: la función zero-shot con clip de referencia plantea riesgos de suplantación y requiere consentimiento explícito de la voz clonada; no se detallan salvaguardas.
- Sin datos publicados sobre sesgos de hablante, acento o género en la voz de referencia.
- Modelo en fase de investigación con informe técnico arXiv aún no publicado; la API y los artefactos pueden cambiar.
- Repositorio con 0 descargas en el momento de la consulta, lo que reduce la validación comunitaria disponible.

## Enlaces

- Hugging Face: https://huggingface.co/hon9kon9ize/JyutVoice
- Repositorio de código: https://github.com/hon9kon9ize/JyutVoice
- Página de demos: https://hon9kon9ize.com/JyutVoice/
- CosyVoice2-0.5B (origen de los pesos congelados): https://huggingface.co/FunAudioLLM/CosyVoice2-0.5B
- Repositorio CosyVoice: https://github.com/FunAudioLLM/CosyVoice
- Papers referenciados en los tags: arxiv:2310.17953 y arxiv:2412.10117

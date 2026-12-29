# jiangzhuo9357/parakeet-tdt-0.6b-v3-tstt-q8

## Resumen

`parakeet-tdt-0.6b-v3-tstt-q8` es una conversión cuantizada a int8 del modelo NVIDIA Parakeet TDT 0.6B v3, publicada por jiangzhuo9357. Se trata de un sistema de reconocimiento automático del habla (ASR) con arquitectura FastConformer y decodificador TDT, originalmente diseñado por NVIDIA para transcribir 25 lenguas europeas (el idioma se detecta automáticamente). El modelo usa una ventana de contexto no disponible en la información proporcionada, pero su tamaño compacto (0,6B parámetros) lo sitúa en el rango de modelos ASR de uso en CPU.

El aporte de esta publicación no es el modelo original, sino el formato: los pesos están empaquetados en un único archivo `.tstt` de aproximadamente 646 MB, pensado para ser ejecutado por el motor `tstt` tanto de forma nativa como en WebAssembly, lo que permite hacer inferencia de voz en el navegador sin GPU. La model card cita como caso de uso real el servicio AhaOnAir, que lo emplea en el navegador para lenguas como ruso, ucraniano, eslovaco, checo, rumano, croata, búlgaro y finés.

La licencia es CC BY 4.0, heredada del modelo base de NVIDIA, y exige atribución. El repositorio tiene 0 descargas y 0 likes, y fue creado el 2026-12-29.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer (encoder de 24 capas) con decodificador TDT |
| Parametros totales | ~0,6B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 por canal (pesos de capas lineales y convolucionales); resto en float32 |
| Idiomas soportados | 25 lenguas europeas (detectadas automáticamente por el modelo); no se enumeran todas en la información disponible |
| Licencia | CC BY 4.0 |
| Formato de pesos | `.tstt` (un único archivo, 645.779.144 bytes, SHA-256 `256c88e09d236303e0c757c0bd62872e0d9d977bac828cae49b0ae3ff9ea9a99`) |

## Arquitectura y entrenamiento

El modelo deriva de NVIDIA Parakeet TDT 0.6B v3. La arquitectura combina un encoder FastConformer de 24 capas con un decodificador TDT (Token-and-Duration Transducer), que predice tanto tokens como su duración. Esta variante de transducer permite decodificación no autorregresiva con alineamiento temporal, reduciendo el coste de inferencia frente a otros esquemas.

Esta publicación concreta no reentrena el modelo: únicamente convierte el archivo original `.nemo` (SHA-256 `3cbdc85877e668ca7b82d0d56770eb1fac76691f55d6b97545e8d61ca588d10d`) con el conversor de `tstt` en el commit `25a4f66`, mediante el comando:

```sh
python tools/convert.py parakeet-tdt-0.6b-v3.nemo parakeet-tdt-0.6b-v3.q8.tstt --quant q8 --fold-ln --tdt
```

La cuantización aplica int8 por canal de salida a las capas lineales y convolucionales, dejando el resto en float32; los pesos no se alteran de otra forma. No se detallan en la información disponible los datos de entrenamiento del modelo original (tokens, composición del dataset, RLHF/DPO).

## Capacidades

- Reconocimiento automático del habla (ASR) en 25 lenguas europeas, con detección automática del idioma.
- Decodificación TDT con predicción conjunta de tokens y duración, lo que facilita el alineamiento temporal.
- Inferencia en CPU, tanto nativa como en WebAssembly (navegador), gracias al motor `tstt`.
- Funcionamiento con un único archivo de pesos cuantizado a int8.
- No se documentan capacidades de visión, audio clasificatorio, tool calling, agentes ni razonamiento multi-paso; el alcance es transcripción de voz.

## Casos de uso

- Transcripción en el navegador: integrar el archivo `.tstt` con WebAssembly para dictado o subtítulos en tiempo real sin enviar audio a un servidor. El modelo base está pensado para CPU y el motor `tstt` está orientado a este escenario.
- Subtitulado y transcripción de reuniones en lenguas europeas: el modelo detecta el idioma automáticamente y cubre 25 lenguas europeas, útil para grabaciones multilingües.
- Atención al cliente por voz: transcribir llamadas o mensajes de voz en servidores sin GPU, aprovechando la cuantización int8 y el reducido tamaño (0,6B).
- Accesibilidad: dictado por voz en aplicaciones web (formularios, editores) en las lenguas cubiertas, con procesamiento local en el cliente.
- Análisis de contenido audiovisual offline: transcripción por lotes en entornos con CPU únicamente, donde un modelo 0,6B int8 resulta manejable.
- Aplicaciones de búsqueda sobre audio: generar transcripciones para indexar y buscar dentro de archivos de audio en las lenguas indicadas.
- Prototipado de ASR en entornos sin GPU: usar `tstt` para validar pipelines de reconocimiento de voz antes de pasar a modelos mayores.

## Benchmarks y rendimiento

La model card publica el WER (word error rate, en porcentaje) sobre 100 utterances por lengua del split de test de FLEURS (muestra aleatoria con semilla; texto normalizado: minúsculas y sin puntuación), medido con este archivo en CPU:

| Idioma | WER (%) |
|---|---:|
| Ruso (ru) | 6,25 |
| Ucraniano (uk) | 7,09 |
| Eslovaco (sk) | 9,78 |
| Checo (cs) | 11,68 |
| Rumano (ro) | 13,00 |
| Croata (hr) | 13,97 |
| Búlgaro (bg) | 12,74 |
| Finés (fi) | 15,26 |

Las otras 17 lenguas del modelo no se midieron con este archivo. No hay comparativas publicadas con otros modelos en la información disponible.

## Requisitos de hardware

- Inferencia en CPU: el archivo pesa unos 646 MB y está cuantizado a int8, por lo que puede ejecutarse en CPU sin GPU; la memoria RAM necesaria estimada es del orden de 1 GB o superior (no disponible en la información).
- GPU: no disponible; el motor `tstt` y la conversión están orientados a CPU y WebAssembly.
- Consumer GPU: no aplica en la documentación; el modelo está pensado para CPU.
- Despliegue: motor `tstt` (nativo o WebAssembly); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| parakeet-tdt-0.6b-v3-tstt-q8 | ~0,6B | no disponible | CC BY 4.0 | `.tstt` (int8) | Conversión de NVIDIA Parakeet TDT 0.6B v3 para motor `tstt` en CPU/WASM |
| nvidia/parakeet-tdt-0.6b-v3 | ~0,6B | no disponible | CC BY 4.0 | `.nemo` | Modelo original de NVIDIA, 25 lenguas europeas |
| Otras alternativas ASR | no disponible | no disponible | no disponible | no disponible | No hay datos comparativos en la información proporcionada |

## Limitaciones y advertencias

- Es una conversión, no un modelo reentrenado: cualquier sesgo o limitación del modelo original de NVIDIA se conserva.
- Las 17 lenguas restantes no se han medido con este archivo; solo hay WER publicado para 8 lenguas (ru, uk, sk, cs, ro, hr, bg, fi).
- El WER se midió sobre 100 utterances por lengua con texto normalizado (minúsculas, sin puntuación), lo que puede diferir de condiciones de producción reales.
- Riesgo de errores de transcripción y alucinaciones típico de los modelos ASR, especialmente en audio con ruido, acentos o vocabulario técnico; no hay evaluación publicada de esos escenarios.
- Licencia CC BY 4.0: permite uso comercial, pero exige atribución a NVIDIA y al autor de la conversión. No se ofrece garantía ("No warranty").
- No se documentan restricciones de contexto ni idioma más allá de las 25 lenguas europeas y la detección automática.
- Estado del repositorio: 0 descargas y 0 likes; la madurez y el soporte del proyecto no están validados por la comunidad.
- El motor `tstt` y el formato `.tstt` son específicos de este ecosistema; no funcionan en los runners habituales (vLLM, llama.cpp, etc.).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jiangzhuo9357/parakeet-tdt-0.6b-v3-tstt-q8
- Modelo base de NVIDIA: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Motor tstt: https://github.com/spelabs-ai/tstt
- Aplicación AhaOnAir: https://ahaonair.kizuna.ai
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/

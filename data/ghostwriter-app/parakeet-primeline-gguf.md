# ghostwriter-app/parakeet-primeline-gguf

## Resumen

parakeet-primeline-gguf es la conversión a formato GGUF del modelo de reconocimiento automático del habla (ASR) primeline/parakeet-primeline, un fine-tune en alemán del modelo NVIDIA parakeet-tdt-0.6b-v3. Lo publica la organización ghostwriter-app para su uso con transcribe.cpp, una implementación en C++ de inferencia de modelos de transcripción. El modelo base lo desarrolla primeLine, que partió del checkpoint de NVIDIA y lo ajustó sobre datos en alemán. Resuelve la transcripción de audio en 24 idiomas europeos con puntuación y capitalización automáticas, y añade marcas de tiempo a nivel de token.

La arquitectura es un encoder FastConformer con decoder transducer TDT/RNNT, con 627.052.166 parámetros totales (aproximadamente 0,6 mil millones). El modelo está optimizado para alemán pero conserva la capacidad multilingüe del modelo base original, de modo que transcribe correctamente los otros 23 idiomas de la familia v3 manteniendo la capitalización y puntuación propias de cada lengua. No es un modelo de streaming ni traduce.

La relevancia actual reside en que ofrece transcripción multilingüe de alta calidad en un paquete muy ligero: la cuantización Q4_K_M ocupa 485 MB y mantiene un WER en FLEURS alemán del 5,98%, idéntico al del modelo en F32. Esto permite desplegar ASR de calidad en hardware de consumo, incluidos portátiles y equipos sin GPU dedicada, mediante transcribe.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer (encoder) + TDT/RNNT (decoder transducer) |
| Parametros totales | 627.052.166 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | bg, hr, cs, da, nl, en, et, fi, fr, de, el, hu, it, lv, lt, mt, pl, pt, ro, ru, sk, sl, es, sv, uk (24 idiomas) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo es un sistema ASR de tipo transducer: un encoder FastConformer procesa el audio de entrada (WAV mono a 16 kHz) y un decoder TDT/RNNT genera la secuencia de tokens de texto de forma autorregresiva con decodificación greedy. La salida incluye puntuación, capitalización y, opcionalmente, marcas de tiempo a nivel de token. El vocabulario SentencePiece del modelo base v3 contiene 58 piezas con "ss" frente a solo 4 con "ß", lo que explica que el modelo escriba formas suizas ("grosse", "heisst") en lugar de la eszett alemana.

El entrenamiento parte de NVIDIA parakeet-tdt-0.6b-v3 y aplica un fine-tune en alemán por parte de primeLine. Según la model card, ese ajuste no degradó la capacidad multilingüe del modelo base, que sigue transcribiendo los 24 idiomas de la familia v3 con capitalización y puntuación correctas por idioma. No se detalla en la información disponible el volumen de tokens de entrenamiento ni la composición exacta del dataset, ni si se aplicó RLHF o DPO (no aplica habitualmente en ASR). El modelo no soporta streaming ni traducción, pero sí detección de idioma.

## Capacidades

- Transcripción de voz a texto en 24 idiomas europeos (búlgaro, croata, checo, danés, neerlandés, inglés, estonio, finés, francés, alemán, griego, húngaro, italiano, letón, lituano, maltés, polaco, portugués, rumano, ruso, eslovaco, esloveno, español, sueco y ucraniano).
- Puntuación y capitalización automáticas en la salida, con reglas ortográficas propias de cada idioma.
- Marcas de tiempo a nivel de token (timestamps: token).
- Detección automática de idioma (lang_detect: true).
- Entrada de audio WAV mono a 16 kHz; requiere conversión previa con ffmpeg para otros formatos.
- No soporta streaming (streaming: false).
- No soporta traducción (translate: false).
- No dispone de tool calling ni capacidades de agente: es un modelo puramente ASR.

## Casos de uso

- Transcripción de reuniones y entrevistas en alemán: el modelo produce texto puntuado y capitalizado directamente, con marcas de tiempo por token que permiten alinear la transcripción con el audio y generar subtítulos sincronizados.
- Subtitulado automático multilingüe: al cubrir 24 idiomas con detección de idioma integrada, un mismo pipeline puede transcribir contenido en varias lenguas europeas sin cambiar de modelo, generando subtítulos SRT a partir de las marcas de tiempo.
- Actas y notas de voz en aplicaciones de productividad: con Q4_K_M en 485 MB, el modelo cabe en un portátil o incluso en un dispositivo móvil, permitiendo transcripción local sin enviar audio a la nube.
- Atención al cliente y centros de contacto: transcripción de llamadas grabadas en alemán u otras lenguas europeas para análisis de calidad, búsqueda de texto completo y cumplimiento normativo, con la ventaja de que los datos no salen del entorno local.
- Investigación lingüística y corpus orales: generación de transcripciones de entrevistas o grabaciones de campo en múltiples idiomas europeos con marcas de tiempo, facilitando el análisis y la anotación posterior.
- Accesibilidad: conversión de audio a texto en tiempo casi real (procesamiento por lotes, no streaming) para personas con discapacidad auditiva, con despliegue en hardware modesto.
- Archivado y digitalización de contenido audiovisual: transcripción masiva de archivos de audio o vídeo en 24 idiomas con un modelo ligero que puede ejecutarse en CPU, reduciendo costes frente a soluciones en la nube.

## Benchmarks y rendimiento

Resultados de WER (Word Error Rate) publicados en la model card para el conjunto FLEURS, con cuantización Q8_0 salvo donde se indica:

| Benchmark | Q8_0 | F32 | F16 | Q6_K | Q5_K_M | Q4_K_M |
|---|---|---|---|---|---|---|
| FLEURS de | 5,98% | 6,00% | 6,00% | 5,96% | 5,99% | 5,98% |
| FLEURS en | 4,82% | - | - | - | - | - |
| FLEURS es | 3,85% | - | - | - | - | - |
| FLEURS it | 3,17% | - | - | - | - | - |
| FLEURS fr | 6,35% | - | - | - | - | - |
| FLEURS pt | 5,17% | - | - | - | - | - |
| FLEURS ru | 7,81% | - | - | - | - | - |
| FLEURS nl | 8,49% | - | - | - | - | - |
| FLEURS pl | 8,19% | - | - | - | - | - |
| FLEURS uk | 8,11% | - | - | - | - | - |
| FLEURS sv | 16,42% | - | - | - | - | - |
| FLEURS fi | 13,39% | - | - | - | - | - |
| FLEURS da | 20,52% | - | - | - | - | - |
| FLEURS cs | 15,05% | - | - | - | - | - |
| FLEURS sk | 12,36% | - | - | - | - | - |
| FLEURS hr | 13,68% | - | - | - | - | - |
| FLEURS sl | 51,07% | - | - | - | - | - |
| FLEURS ro | 13,80% | - | - | - | - | - |
| FLEURS hu | 17,52% | - | - | - | - | - |
| FLEURS bg | 16,33% | - | - | - | - | - |
| FLEURS el | 34,76% | - | - | - | - | - |
| FLEURS et | 17,17% | - | - | - | - | - |
| FLEURS lv | 28,83% | - | - | - | - | - |
| FLEURS lt | 23,08% | - | - | - | - | - |
| FLEURS mt | 24,74% | - | - | - | - | - |
| LibriSpeech test-clean | 2,20% | 2,20% | 2,19% | 2,19% | 2,20% | 2,26% |

Nota: las cifras de FLEURS de corresponden a la partición completa (862 enunciados), con decodificación greedy sin LM externa. La diferencia entre cuantizaciones es de solo 0,04 puntos porcentuales en FLEURS de, sin degradación monotónica. El WER en FLEURS de se ve penalizado en aproximadamente 1,05 puntos por la ortografía "ss" frente a "ß"; plegando "ß"→"ss" en ambos lados, el resultado baja a 4,94%.

Rendimiento (RTF, Real-Time Factor) publicado en la model card:

| Plataforma | Backend | RTF |
|---|---|---|
| Apple M4 Max | CPU | 36,73 |
| Apple M4 Max | Metal | 199,38 |
| AMD Ryzen 7 4750U | CPU | 13,63 |
| AMD Ryzen 7 4750U | Vulkan | 24,97 |

## Requisitos de hardware

- VRAM estimada: al ser un modelo de 627 millones de parámetros, los requisitos son muy bajos. Q4_K_M ocupa 485 MB, Q5_K_M 549 MB, Q6_K 610 MB, Q8_0 740 MB, F16 1,26 GB y F32 2,51 GB. La inferencia puede ejecutarse íntegramente en CPU.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de memoria libre es suficiente; se ha validado en Apple M4 Max (Metal) y AMD Ryzen 7 4750U (Vulkan). No requiere A100 ni H100.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (RTX 4090, RTX 3060, etc.) e incluso en iGPU y CPU.
- Opciones de despliegue: transcribe.cpp (librería nativa para la que se publican estos GGUF), con soporte de backends CPU, Metal y Vulkan. No se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI, dado que es un modelo ASR y no un LLM.
- Latencia y throughput: el RTF (Real-Time Factor) es muy superior a 1 en todas las plataformas medidas, lo que indica procesamiento más rápido que tiempo real. En Apple M4 Max con Metal el RTF es 199,38; en Ryzen 7 4750U con Vulkan, 24,97; en CPU, 36,73 (M4 Max) y 13,63 (Ryzen 4750U).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| parakeet-primeline-gguf | 627 M | no disponible | 24 | CC-BY-4.0 | GGUF |
| primeline/parakeet-primeline (base) | 627 M | no disponible | 24 | CC-BY-4.0 | NeMo |
| NVIDIA parakeet-tdt-0.6b-v3 | 627 M | no disponible | 24 | no disponible en la información | NeMo |

El modelo base primeline/parakeet-primeline es el checkpoint NeMo del que se derivan estos GGUF; sobre el mismo manifiesto de FLEURS de, la referencia NeMo obtiene 5,98% de WER, idéntico al de las cuantizaciones GGUF. El modelo original de NVIDIA, parakeet-tdt-0.6b-v3, es el punto de partida de la familia y comparte arquitectura y tamaño. No se dispone de datos de benchmarks de otros modelos ASR comparables en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de streaming: procesa el audio completo por lotes, no en tiempo real continuo.
- No traduce: solo transcribe en el idioma de origen.
- Ortografía alemana: escribe formas suizas con "ss" en lugar de "ß" en casi todos los casos (solo 5 apariciones de "ß" en 862 hipótesis), lo que penaliza el WER frente a referencias que usan "ß". Es una propiedad del tokenizador de la familia v3, no del port.
- Rendimiento desigual entre idiomas: el WER en FLEURS varía desde 3,17% en italiano hasta 51,07% en esloveno, pasando por 34,76% en griego y 28,83% en letón. Los idiomas eslavos meridionales y bálticos tienen un rendimiento notablemente peor.
- Riesgo de alucinación: como todo modelo ASR, puede generar texto incorrecto o inventado en segmentos con ruido, silencios o audio de baja calidad.
- Sesgos: no se documentan sesgos específicos en la información disponible; al ser un fine-tune en alemán, puede tener un sesgo hacia variedades y vocabulario alemán.
- Licencia CC-BY-4.0: permite uso comercial con atribución; es necesario conservar el aviso de licencia y la atribución correspondiente.
- Requiere audio WAV mono a 16 kHz; es necesario convertir otros formatos previamente con ffmpeg.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 2026-12-10, por lo que su adopción es aún muy limitada.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/ghostwriter-app/parakeet-primeline-gguf)
- [Modelo base primeline/parakeet-primeline](https://huggingface.co/primeline/parakeet-primeline)
- [Commit del modelo base (3f1a9bc)](https://huggingface.co/primeline/parakeet-primeline/commit/3f1a9bc)
- [transcribe.cpp (repositorio)](https://github.com/handy-computer/transcribe.cpp)
- [transcribe.cpp commit de validación (856d7c1)](https://github.com/handy-computer/transcribe.cpp/tree/856d7c1)
- [Página del modelo en transcribe.cpp](https://github.com/handy-computer/transcribe.cpp/blob/main/docs/models/parakeet-primeline.md)
- [Licencia CC-BY-4.0](https://huggingface.co/handy-computer/parakeet-primeline-gguf/blob/main/LICENSE)
- [NOTICE](https://huggingface.co/handy-computer/parakeet-primeline-gguf/blob/main/NOTICE)

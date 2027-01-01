# axsapronov/GigaAM-v4-Legal-GGUF

## Resumen

GigaAM-v4-Legal-GGUF es la versión cuantizada en GGUF Q8_0 de GigaAM-v4-Legal, un modelo de reconocimiento automático del habla (ASR) en ruso especializado en el dominio jurídico y judicial. Lo publica el usuario axsapronov como derivado de su propio ajuste fino GigaAM-v4-Legal, que a su vez parte del modelo base ai-sage/GigaAM-v4 de la empresa ai-sage. El artefacto no aporta pesos nuevos: son los mismos pesos del ajuste fino legal, reconvertidos a un formato de 255-263 MB frente a los 958 MB del checkpoint safetensors original, pensado para inferencia local sin PyTorch.

El modelo resuelve la transcripción de audio en ruso con terminología legal, nombres propios y patrones documentales de procedimientos judiciales, un dominio donde los ASR genéricos fallan con frecuencia. Su relevancia ahora es doble: por un lado, reduce el WER en el conjunto de evaluación judicial del 25,48 % al 2,98 % respecto al GigaAM-v4 original; por otro, ofrece un formato GGUF compatible con los runtimes transcribe.cpp/Hex y CrispASR, lo que permite desplegarlo en equipos de escritorio y servidores modestos.

La arquitectura es un modelo RNN-T (encoder acústico congelado más predictor y joiner entrenables) con 239.411.740 parámetros de pesos completos, tokenizer SentencePiece heredado de GigaAM-v4 y dos cabezas de salida (raw y e2e) para puntuación y mayúsculas. Soporta únicamente ruso y se distribuye bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RNN-T (transducer) sobre encoder acústico congelado; dos cabezas de salida (raw y e2e) |
| Parametros totales | 239.411.740 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo ASR; ventana de audio no especificada en la información disponible) |
| Tipos de cuantizacion | GGUF Q8_0 (dos variantes de esquema de nombres: transcribe.cpp/Hex y CrispASR) |
| Idiomas soportados | ruso (ru) |
| Licencia | MIT |
| Formato de pesos | GGUF Q8_0 (255 MB para transcribe.cpp/Hex; 263 MB para CrispASR); el checkpoint original está en safetensors bf16 (958 MB) y existe también una versión ONNX |

## Arquitectura y entrenamiento

El modelo es un transducer RNN-T en el que el encoder acústico permanece congelado (heredado de GigaAM-v4) y se entrena el predictor RNN-T, de 1,58 millones de parámetros. El tokenizer es SentencePiece y se hereda sin cambios del GigaAM-v4 original. La decodificación usa la cabeza e2e para puntuación y capitalización, con normalización de texto en la evaluación. Este repositorio GGUF no modifica ningún hiperparámetro ni componente: es una conversión de pesos (F32 intermedio y posterior cuantización a Q8_0 mediante `transcribe-quantize -q Q8_0` en el caso de transcribe.cpp, y `convert-gigaam-v4-to-gguf.py --head e2e --quant q8_0` en el caso de CrispASR).

El ajuste fino legal se realizó sobre cuatro conjuntos de datos: `kamjke/federal-general-courts-ru` (transcripciones de tribunales federales rusos), `cointegrated/taiga_stripped_rest`, `axsapronov/ru-legal-podcast-asr` (pódcasts jurídicos en ruso) y `irlspbru/RusLawOD`. No se dispone en la información proporcionada del número total de tokens de entrenamiento, de la composición exacta del dataset ni de si se aplicaron técnicas de RLHF o DPO; el autor remite a la model card de la versión safetensors para los detalles de entrenamiento. La equivalencia de la cuantización se verificó con 1000 de 1000 transcripciones idénticas entre el GGUF (transcribe.cpp) y el checkpoint safetensors, y en el caso de CrispASR con una comprobación por muestreo que muestra coincidencia de palabras y puntuación dentro del ruido propio de Q8_0.

## Capacidades

- Transcripción de audio en ruso (ASR) en dominio jurídico y judicial, con énfasis en vocabulario legal, nombres propios y patrones documentales.
- Puntuación y capitalización mediante dos cabezas de salida (raw y e2e), heredadas de GigaAM-v4.
- Reconocimiento de términos jurídicos y nombres propios con precisión medida en los conjuntos de evaluación del autor (92,41 % de precisión en términos y 88,16 % en nombres).
- Eliminación de falsos positivos de escritura latina en transcripciones rusas (0,00 % frente al 7,34 % del modelo base).
- Soporte de dos runtimes GGUF: transcribe.cpp/Hex (esquema de nombres transcribe.cpp) y CrispASR (esquema propio, con backend `--backend gigaam` y servidor con diarización).
- No es un modelo de texto generativo: no ofrece tool calling, function calling, razonamiento multi-paso ni capacidades multimodales más allá del audio de entrada.
- Solo ruso: no hay soporte multilingüe.

## Casos de uso

- Transcripción de audiencias y vistas judiciales: el modelo convierte grabaciones de procedimientos judiciales en ruso en texto puntuado, con un WER del 2,98 % en el conjunto de evaluación de tribunales federales, lo que lo hace apto para actas y expedientes.
- Digitalización de archivos judiciales en audio: grabaciones históricas de vistas o declaraciones pueden transcribirse por lotes en un servidor con transcribe.cpp o CrispASR, aprovechando el tamaño de 255-263 MB y la ausencia de dependencia de PyTorch.
- Pódcasts y materiales de formación jurídica: el ajuste incluye el conjunto `ru-legal-podcast-asr`, por lo que transcribir pódcasts legales en ruso para generar índices o subtítulos resulta un caso directo.
- Asistentes de escritorio para abogados: el GGUF Q8_0 cabe en un equipo de escritorio y se integra con Hex o transcribe.cpp, permitiendo dictado o transcripción local de notas de voz y reuniones con clientes sin enviar audio a la nube.
- Servidores de transcripción con diarización: CrispASR admite servidor con diarización usando la variante `GigaAM-v4-Legal-Q8_0-crispasr.gguf` junto a `--backend gigaam`, útil para separar intervinientes en vistas y reuniones.
- Generación de subtítulos y búsqueda sobre archivos de audio legal: al usar la cabeza e2e con puntuación y mayúsculas, el texto resultante es indexable directamente en buscadores o sistemas de gestión documental.
- Evaluación comparativa de ASR en ruso jurídico: como artefacto reproducible con verificación de equivalencia 1000/1000 frente a safetensors, sirve de referencia para medir el impacto de la cuantización Q8_0 en dominios especializados.

## Benchmarks y rendimiento

Los números proceden del checkpoint safetensors de la model card original y se trasladan al GGUF tras confirmar la equivalencia 1000/1000 de transcripciones (cabeza e2e y normalización de texto). No hay tabla comparativa con otros modelos en la información disponible.

| Metrica | GigaAM-v4 original | GigaAM-v4-Legal | Cambio |
|---|---|---|---|
| Court WER (1734 utt.) | 25,48 % | 2,98 % | mejora: 8,5 veces menos errores |
| TermAcc (237 términos) | 80,59 % | 92,41 % | mejora: +11,82 p.p. |
| NameAcc (895 nombres) | 71,40 % | 88,16 % | mejora: +16,76 p.p. |
| Pattern-acc (53 patrones) | 52,83 % | 100,00 % | mejora: de 53 % a 100 % |
| FalsePos / Latin-bleed (109 frases) | 7,34 % | 0,00 % | mejora: sin sustituciones latinas falsas |
| FLEURS ru WER (775 utt.) | 3,85 % | 5,48 % | regresión |

La única regresión documentada es el WER en FLEURS ru, que empeora 1,63 puntos porcentuales frente al GigaAM-v4 original, coherente con el ajuste fino hacia el dominio legal.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo pesa 255 MB (transcribe.cpp) o 263 MB (CrispASR) en Q8_0; con la sobrecarga de runtime se estima un consumo por debajo de 1 GB de memoria, no disponible como cifra oficial del autor.
- GPU recomendadas: no disponible; al ser un modelo de 239 millones de parámetros en Q8_0, cualquier GPU con al menos 1-2 GB de VRAM es suficiente, incluida una RTX 3060 o superior, aunque no hay recomendaciones explícitas en la información proporcionada.
- Cabe en GPU de consumo y también en CPU: el formato GGUF está diseñado para inferencia local, y el autor lo presenta como opción para escritorio y servidor sin PyTorch.
- Opciones de despliegue: transcribe.cpp (main > v0.5.2 con soporte de v4) y Hex para la variante `GigaAM-v4-Legal-Q8_0-transcribe-cpp.gguf`; CrispASR con `--backend gigaam` y servidor con diarización para la variante `GigaAM-v4-Legal-Q8_0-crispasr.gguf`. También existe versión ONNX para onnxruntime.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la información disponible; la model card solo compara GigaAM-v4-Legal con su modelo base ai-sage/GigaAM-v4 (mismos parámetros e infraestructura, distinto ajuste):

| Modelo | Parametros | Contexto | WER Court | WER FLEURS ru | Licencia | Formato |
|---|---|---|---|---|---|---|
| GigaAM-v4-Legal-GGUF | 239,4 M | no disponible | 2,98 % (heredado del safetensors) | 5,48 % | MIT | GGUF Q8_0 |
| GigaAM-v4-Legal (safetensors) | 239,4 M | no disponible | 2,98 % | 5,48 % | MIT | safetensors bf16 |
| ai-sage/GigaAM-v4 (base) | no disponible | no disponible | 25,48 % | 3,85 % | no disponible en la información | no disponible |

## Limitaciones y advertencias

- Solo ruso: no hay soporte para otros idiomas.
- Regresión en dominio general: el WER en FLEURS ru pasa del 3,85 % al 5,48 %, por lo que el modelo es preferible solo en contextos jurídicos o con fuerte terminología legal.
- Dos archivos GGUF incompatibles entre sí: el de transcribe.cpp/Hex falla en CrispASR y viceversa (Hex rechaza el esquema CrispASR con «no stt.variant»; CrispASR falla al cargar por tensores ausentes). Hay que elegir el archivo según el runtime.
- Riesgo de alucinación en ASR: como todo modelo de transcripción, puede insertar texto inventado en pasajes de silencio, ruido o audio degradado; no hay datos específicos sobre tasas de alucinación en la información disponible.
- Sesgos: no se documentan sesgos en la información proporcionada; al estar entrenado sobre corpus judiciales rusos, puede reflejar terminología y formulismos de ese dominio concreto.
- Licencia MIT: permite uso comercial sin restricciones explícitas adicionales, siempre que se conserve el aviso de copyright y licencia.
- Caveat de producción: los benchmarks vertidos aquí proceden de la model card del checkpoint safetensors y la equivalencia del GGUF se ha verificado con 1000 transcripciones; no hay pruebas de carga ni de latencia en la información disponible.
- El modelo es solo ASR: no es un LLM y no debe esperarse generación de texto, tool calling ni razonamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/axsapronov/GigaAM-v4-Legal-GGUF
- Modelo original safetensors: https://huggingface.co/axsapronov/GigaAM-v4-Legal
- Modelo base: https://huggingface.co/ai-sage/GigaAM-v4
- Versión ONNX: https://huggingface.co/axsapronov/GigaAM-v4-Legal-ONNX
- transcribe.cpp: https://github.com/anomalyco/transcribe.cpp
- CrispASR: https://github.com/CrispStrobe/CrispASR
- Dataset: https://huggingface.co/datasets/kamjke/federal-general-courts-ru
- Dataset: https://huggingface.co/datasets/cointegrated/taiga_stripped_rest
- Dataset: https://huggingface.co/datasets/axsapronov/ru-legal-podcast-asr
- Dataset: https://huggingface.co/datasets/irlspbru/RusLawOD

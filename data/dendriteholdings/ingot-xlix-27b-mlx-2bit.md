# dendriteholdings/Ingot-XLIX-27B-MLX-2bit

## Resumen

Ingot-XLIX-27B-MLX-2bit es un modelo de lenguaje de 27.359.638.768 parámetros (27,36 mil millones) distribuido en formato MLX de 2 bits ternarios, pensado para ejecución en Apple Silicon. Lo publica el usuario dendriteholdings como espejo público del modelo ganador del subred Bittensor "Ingot", una competición en la que los mineros cuantizan un modelo maestro fijo y el validador premia la copia que se mantiene más próxima a él. El modelo deriva de prism-ml/Ternary-Bonsai-2-27B-mlx-2bit, que a su vez es un refinamiento de Qwen3.8-27B, y ha sido reajustado por el minero para acercar sus pesos al maestro.

La relevancia del modelo es doble. Por un lado, demuestra que la cuantización ternaria extrema (2 bits por peso con escala fp16 y sesgo por cada 128 pesos) puede mantener una divergencia KL de solo 0,07775 frente al maestro BF16, un valor inferior al del modelo que ostentaba el título (0,07908). Por otro, ofrece un paquete MLX listo para servir en Mac mediante MTPLX, con velocidades de decodificación de 55,3 tok/s en un Mac Studio M3 Ultra y un drafter especulativo opcional que eleva la cifra a unos 73 tok/s.

El modelo está orientado a generación de texto y conversación, con arquitectura transformer derivada de la familia Qwen3.8, torre de visión heredada de Prism y un layout de pesos propio (`prism_hadamard_qwen35`) que mlx-lm no carga de forma nativa. No se han publicado datos sobre licencia, idiomas soportados ni benchmarks estándar en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3.8-27B, con cuantizacion ternaria y layout `prism_hadamard_qwen35` |
| Parametros totales | 27.359.638.768 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 2 bits ternarios (codigos de 2 bits, escala fp16 y sesgo por cada 128 pesos; 2,25 bits por peso efectivos) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (MLX affine 2-bit); repo de 8,6 GB con `model.safetensors` |
| Modelo base | prism-ml/Ternary-Bonsai-2-27B-mlx-2bit (finetune) |
| Biblioteca | mlx |
| Torre de vision | heredada de Prism (incluida en el paquete) |

## Arquitectura y entrenamiento

La arquitectura es un transformer de la familia Qwen3.8-27B cuyos pesos han sido cuantizados a valores ternarios (2 bits) manteniendo una escala fp16 y un sesgo por cada bloque de 128 pesos. El proceso de conversión a MLX es sin pérdida respecto al GGUF original: cada bloque conserva sus códigos ternarios y su escala, de modo que cada peso decodifica al mismo número que usa el kernel GGUF. El layout `prism_hadamard_qwen35` incluye vectores de signo de Hadamard que forman parte del paquete original de Prism y que la competición no modifica.

El entrenamiento del modelo base (Ternary Bonsai 2 27B) no está documentado en la información disponible. Lo que sí se describe es el proceso de refinamiento: el minero reajustó los pesos no ternarios para acercar las distribuciones de salida del modelo a las del maestro BF16 Qwen3.8-27B, evaluando la divergencia KL por token de respuesta sobre cada dominio y ponderando por la proporción de muestras de cada uno. El resultado es un modelo que, según la model card, supera al rey anterior de la competición en esa misma métrica (0,07775 frente a 0,07908). No se especifican el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y conversación multi-turno, según el pipeline declarado (`text-generation`).
- Razonamiento y respuesta a instrucciones, heredado del linaje Qwen3.8-27B.
- Capacidades de visión: el paquete incluye la torre de visión de Prism, aunque no se detalla su rendimiento.
- Generación de código: la model card menciona explícitamente respuestas de código en las mediciones de velocidad y en el drafter especulativo.
- Decodificación especulativa opcional mediante el drafter DFlash 2 (`dendriteholdings/Ingot-27B-DFlash2-MLX`), que propone varios tokens y el modelo verifica.
- Servicio como API compatible con OpenAI a través de MTPLX.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en Apple Silicon: el paquete MLX está pensado para ejecutarse en Macs con GPU de Apple; con 8,6 GB de pesos cabe en equipos con memoria unificada moderada y se sirve con MTPLX como API compatible con OpenAI.
- Servicio de chat en producción sobre macOS: MTPLX expone el modelo por HTTP con autenticación opcional, lo que permite integrarlo en aplicaciones de conversación con una latencia de decodificación de unos 55 tok/s en un M3 Ultra.
- Generación de código asistida: la model card reporta velocidades específicas para respuestas de código (hasta unos 90 tok/s con el drafter), lo que lo hace adecuado para autocompletado y generación de fragmentos en entornos de desarrollo sobre Mac.
- Evaluación de técnicas de cuantización: al ser un modelo de competición con métrica KL publicada frente al maestro, sirve como referencia para investigar el impacto de la cuantización ternaria en la fidelidad de las distribuciones.
- Despliegue en el subred Bittensor Ingot: el modelo es el espejo público del ganador, por lo que puede usarse para reproducir la evaluación del validador y comparar candidatos.
- Prototipado de asistentes multimodales: la presencia de la torre de visión de Prism permite experimentar con entradas de imagen en local, aunque no se documenta su calidad.
- Aceleración con decodificación especulativa: el drafter DFlash 2 permite subir el throughput en un solo flujo de 59 a unos 73 tok/s, útil para aplicaciones interactivas en Mac.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.). El único dato de calidad es la divergencia KL frente al maestro BF16:

| Metrica | Valor |
|---|---|
| KL(maestro ‖ este modelo), evaluacion ganadora | 0,07775 |
| KL(maestro ‖ rey anterior), misma evaluacion | 0,07908 |

Rendimiento de decodificación (batch 1, Mac Studio M3 Ultra, 80 núcleos GPU, 512 GB):

| Motor | Modo | tok/s |
|---|---|---|
| MTPLX 2.12 (mlx 0.32) servidor | plain | 55,3 |
| mlx-lm 0.31 con kernels ternarios de MTPLX, in-process | plain | 59,9 |
| Drafter DFlash 2 (greedy, un flujo) | especulativo | ~73 (hasta ~90 en código) |
| GGUF gemelo en fork Dendrite llama.cpp, mismo Mac | plain | 56,4 |
| GGUF gemelo en RTX PRO 6000 | plain | 137 |

## Requisitos de hardware

- VRAM/memoria: 8,6 GB de pesos en safetensors MLX de 2 bits; en Apple Silicon se usa memoria unificada, por lo que se necesita al menos ese espacio más el overhead de inferencia y caché KV.
- GPU recomendadas: Apple Silicon con GPU de 40 núcleos o superior; las mediciones se hicieron en un Mac Studio M3 Ultra (80 núcleos GPU, 512 GB).
- Cabe en GPU de consumo: el formato MLX está diseñado para Apple Silicon; en GPU NVIDIA se usaría el gemelo GGUF con el fork de llama.cpp de Dendrite, que reporta 137 tok/s en una RTX PRO 6000.
- Opciones de despliegue: MTPLX (`mtplx serve`) como API compatible con OpenAI; mlx-lm 0.31 con los kernels ternarios de MTPLX; el gemelo GGUF en el fork Dendrite de llama.cpp. mlx-lm estándar no carga el layout `prism_hadamard_qwen35`.
- Latencia y throughput: 55,3 tok/s en servidor MTPLX y 59,9 tok/s in-process en M3 Ultra; con el drafter DFlash 2, unos 73 tok/s en decodificación greedy y hasta unos 90 en respuestas de código.
- Nota: este repo no incluye cabecera MTP, por lo que MTPLX decodifica un token por paso salvo que se use el drafter externo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Ingot-XLIX-27B-MLX-2bit | 27,36 B | no disponible | no disponible | MLX safetensors 2-bit | Ganador de Ingot; KL 0,07775 |
| dendriteholdings/Ingot-XLIX-27B-Q2 (gemelo GGUF) | 27,36 B | no disponible | no disponible | GGUF 2-bit | Mismos pesos; 56,4 tok/s en M3 Ultra, 137 tok/s en RTX PRO 6000 |
| prism-ml/Ternary-Bonsai-2-27B-mlx-2bit (base) | 27 B aprox. | no disponible | no disponible | MLX 2-bit | Modelo de partida de Prism; aporta torre de visión, config y tokenizer |
| prism-ml/Ternary-Bonsai-2-27B-gguf (base) | 27 B aprox. | no disponible | no disponible | GGUF | Version GGUF del modelo de Prism |

No se dispone de datos de benchmarks estándar que permitan comparar el rendimiento en tareas concreto frente a alternativas de la misma categoría.

## Limitaciones y advertencias

- La cuantización ternaria de 2 bits introduce una divergencia medible frente al maestro (KL 0,07775); no es equivalente al modelo BF16 original.
- No se documentan sesgos conocidos, pero al derivar de Qwen3.8-27B hereda los sesgos de su linaje, no evaluados en la información disponible.
- Riesgo de alucinación: no cuantificado en la model card; la compresión extrema puede agravar la pérdida de fidelidad en tareas de conocimiento factual.
- Longitud de contexto e idiomas soportados no disponibles; no se puede garantizar un comportamiento multilingüe ni ventanas largas.
- Licencia no disponible: no se puede confirmar el uso comercial sin consultar al autor y al modelo base.
- El layout `prism_hadamard_qwen35` no es compatible con mlx-lm estándar; requiere MTPLX o los kernels específicos, lo que limita las opciones de despliegue.
- El repo no incluye cabecera MTP; la decodificación especulativa exige descargar el drafter DFlash 2 por separado.
- El modelo es un artefacto de competición con 0 descargas y 0 likes en el momento de la consulta; no hay validación externa de su calidad más allá de la evaluación del validador.
- El uso en producción en GPU NVIDIA requiere el fork de llama.cpp de Dendrite, no el llama.cpp upstream.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dendriteholdings/Ingot-XLIX-27B-MLX-2bit
- Modelo base: https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-mlx-2bit
- Modelo base GGUF: https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf
- Gemelo GGUF del mismo modelo: https://huggingface.co/dendriteholdings/Ingot-XLIX-27B-Q2
- Drafter especulativo DFlash 2: https://huggingface.co/dendriteholdings/Ingot-27B-DFlash2-MLX
- Motor MTPLX: https://github.com/youssofal/mtplx
- Fork de llama.cpp de Dendrite: https://github.com/DendriteLabs/llama.cpp

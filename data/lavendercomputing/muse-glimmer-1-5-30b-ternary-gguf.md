# lavendercomputing/Muse-Glimmer-1.5-30B-Ternary-GGUF

## Resumen
Muse Glimmer 1.5 30B Ternary GGUF es una cuantizacion no oficial, en formato GGUF y solo texto, del modelo Meta Muse Glimmer 1.5 30B. La publica el usuario lavendercomputing y el checkpoint presentado es KD3072, un proceso de cuantizacion ternaria con destilacion end-to-end desde el modelo profesor en precision completa.

El modelo base tiene 27.854.794.240 parametros segun los metadatos del Hub (la ficha se llama "30B", pero el conteo declarado es 27,85 mil millones), y esta cuantizacion comprime el repositorio a 7,0 GB. Las 416 proyecciones del decodificador usan el formato PTQ1_0: pesos ternarios en una base de Hadamard firmada por bloques, con una escala FP16 por cada 128 pesos. El objetivo es ejecutar un modelo de ~28B en GPU de gama alta pero no de datacenter, incluidas V100, con llama.cpp.

Es relevante ahora porque demuestra que Great quantization ternaria con destilacion KL reducido puede ejecutarse en runtime abierto. El problema principal es que no funciona con llama.cpp estandar: requiere el fork de PrismML en un commit concreto y unos parches de soporte de Hadamard, lo que limita su despliegue a entornos dispuestos a compilar.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de decodificador con metadatos de Hadamard en las proyecciones; cuantizacion ternaria PTQ1_0 en 416 proyecciones del decodificador |
| Parametros totales | 27.854.794.240 (metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (la evaluacion se hace con prefijos de 512 tokens; no se declara la ventana de entrenamiento del modelo base) |
| Tipos de cuantizacion | Ternaria PTQ1_0: pesos ternarios en base de Hadamard firmada, bloque 512, semilla de rotacion 1234, una escala FP16 por cada 128 pesos. El resto de tensores conserva los formatos GGUF del contenedor IQ2_M de bartowski |
| Idiomas soportados | no disponible en metadatos. La ficha indica que es solo texto y la destilacion uso corpus en ingles |
| Licencia | Apache 2.0, con USAGE_POLICY.md del modelo base |
| Formato de pesos | GGUF (libro `gguf`, llama.cpp). Archivo de 7.025.880.416 bytes (6,54 GiB) |

## Arquitectura y entrenamiento
La cuantizacion se construye en tres fases. Primero, cuantizacion por bloques: se rotan los pesos del decodificador a una base de Hadamard firmada de tamano 512 y se inicializan trits y escalas de grupo mediante minimos cuadrados alternos, con actualizaciones straight-through para ajustar cada bloque contra las salidas del profesor en precision completa. Segundo, destilacion end-to-end: se congelan los trits y solo se entrenan escalas de grupo y layer norms minimizando la KL directa contra el profesor Glimmer con los mismos prefijos de tokens. KD1024 uso un pool de 1.024 filas durante 192 pasos; KD3072 continuo desde ese checkpoint 256 pasos mas, con cuatro filas de 2.048 tokens por actualizacion y tasas de aprendizaje maximas de 2,5e-4 veces la escala media de cada proyeccion para las escalas y 2,5e-5 para las normas. La continuacion KD3072 arranco desde el paso 64 con momentos Adam nuevos y un ramp de ocho actualizaciones.

Tercero, exportacion y seleccion: las proyecciones del decodificador se empaquetan en PTQ1_0 reutilizando el GGUF IQ2_M de bartowski como contenedor (los tensores no ternarios mantienen su formato), se elige el checkpoint con 16 filas de desarrollo separadas y se evalua sobre el test de WikiText-103. El pool de KD3072 combinaba las 256 filas originales con lotes de 768 y 2.048 filas nuevas procedentes de UltraChat 200k, OpenR1-Math-220k (soluciones verificadas), GitHub Code Clean (ficheros con licencia permisiva) y English C4. El release no incluye proyector de vision ni modelo borrador especulativo; las etiquetas think de la model card no aparecen, por lo que el razonamiento observable depende del modelo base.

## Capacidades
- Generacion de texto conversacional en un solo turno o multi-turno, con el modo `conversational` declarado en el Hub.
- Razonamiento y resolucion de problemas derivados del modelo base Glimmer 1.5 30B, sin evaluacion end-to-end propia.
- Generacion de codigo, ya que los datos de destilacion incluyen GitHub Code Clean con ficheros de licencia permisiva.
- Razonamiento matematico, con OpenR1-Math-220k (soluciones verificadas) en el pool de ajuste.
- Fidelidad de siguiente token medida frente al profesor en precision completa: KL 0,6406 y top-1 69,02% en el test sellado de WikiText-103.
- Funcionamiento sin GPU de datacenter, ejecutado y evaluado en una V100.
- No dispone de vision, audio ni capacidades multimodales: la ficha indica explicitamente que es solo texto.
- Tool calling, agentes y multi-step reasoning: no disponibles por falta de informacion en la model card.

## Casos de uso
- Generacion de texto conversacional en produccion con presupuesto de memoria reducido: un modelo equivalente a ~28B en 6,54 GiB permite atender chat en una unica GPU de 16 GB si se cumplen los requisitos del runtime compilado.
- Prototipado de asistentes en ingles sobre corpus tecnicos, aprovechando el ajuste con UltraChat 200k y C4 para respuestas generales sin necesidad de inferencia en precision completa.
- Completado y asistencia de codigo en entornos con licencias permisivas, dado que los datos de destilacion provienen de GitHub Code Clean.
- Practicas de cuantizacion para investigadores: el repositorio es un caso reproducible de cuantizacion ternaria con Hadamard y destilacion KL, con metadatos de bloque, semilla y tasas de aprendizaje documentados.
- Evaluacion comparativa de fidelidad de siguiente token frente a un profesor en entorno controlado, reutilizando el protocolo de 32 filas, prefijos de 512 tokens y stride 4 sobre WikiText-103.
- Despliegue en entornos aislados sin llama.cpp estandar, siempre que se pueda compilar el fork de PrismML en el commit 38ae4abd3 y aplicar los parches.
- Como ejemplo de referencia de la frontera "tres valores por peso" para decidir si merece la pena el soporte no estandar frente a cuantizaciones mas convencionales.

## Benchmarks y rendimiento
Test sellado de WikiText-103, ejecutado con el GGUF publicado sobre una V100, con 32 filas independientes, prefijos de 512 tokens, stride 4 y 4.096 posiciones evaluadas. KL y top-1 se miden contra el profesor en precision completa sobre prefijos identicos.

| Checkpoint | Forward KL (menor mejor) | Top-1 del profesor (mayor mejor) | Perplejidad (menor mejor) |
| --- | ---: | ---: | ---: |
| Ternario original | 0,7341 | 65,84% | 14,4815 |
| KD1024 | 0,6740 | 68,04% | 13,7336 |
| KD3072 | 0,6406 | 69,02% | 13,3269 |
| Profesor en precision completa | no disponible | no disponible | 7,8215 |

KD3072 redujo la KL en las 32 filas respecto a KD1024. La perplejidad del profesor en precision completa es 7,8215; la cuantizacion seleccionada queda en 13,3269, es decir, 70,4% por encima. No hay resultados de MMLU, HumanEval, GSM8K ni de otras tareas downstream en la informacion disponible, y la propia ficha advierte de que estos numeros miden fidelidad de siguiente token, no exito en codigo o en uso de herramientas.

## Requisitos de hardware
- Tamano de archivo: 6,54 GiB (7.025.880.416 bytes), sin contar runtime ni KV cache.
- VRAM estimada: no disponible como cifra oficial; la evaluacion se realizo en V100 con todos los niveles (`-ngl 99`), por lo que se necesita al menos el tamano del archivo mas la KV cache; la ficha no desglosa el pico.
- GPU recomendadas: V100 (probada); como el runtime requiere CUDA compilado y Hadamard en GPU, tarjetas NVIDIA con soporte CUDA son las recomendadas. No hay datos de A100, H100 ni RTX.
- GPU consumer: no hay pruebas publicadas. Con 6,54 GiB de pesos mas KV cache, las tarjetas con 12 GB o mas deberian ser suficientes en teoria, pero no esta verificado.
- Opciones de despliegue: llama.cpp del fork de PrismML en el commit 38ae4abd3, con `muse-glimmer-hadamard.patch` y, opcionalmente en V100, el parche `volta-fwht-mmvq.patch` (activado con `GGML_CUDA_FWHT_FUSION=1`). llama.cpp estandar no ha sido probado con esta exportacion. No hay soporte declarado para vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento FT | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse Glimmer 1.5 30B Ternary GGUF (KD3072) | 27,85B (pesos originales) | no disponible | PPL 13,33 (WikiText-103) | Apache 2.0 | GGUF, requiere llama.cpp modificado |
| Muse Glimmer 1.5 30B precision completa (`meta-models`) | no disponible | no disponible | PPL 7,8215 (WikiText-103) | no disponible | publicado en Hugging Face |
| Muse Glimmer 1.5 30B GGUF IQ2_M (`bartowski`) | no disponible | no disponible | no disponible | no disponible | GGUF, llama.cpp estandar; usado como contenedor |
| KD1024 | 27,85B (pesos originales) | no disponible | PPL 13,73 (WikiText-103) | Apache 2.0 | checkpoint previo dentro del mismo proceso |

Como alternativa de referencia se puede citar el checkpoint IQ2_M de bartowski: es el contenedor del que se heredan los formatos no ternarios y, en principio, puede ejecutarse en llama.cpp estandar sin parches de Hadamard, algo que esta exportacion no garantiza.

## Limitaciones y advertencias
- No funciona en llama.cpp estandar. Necesita el fork de PrismML en el commit 38ae4abd3 y el parche de Hadamard; sin ello no hay garantia de carga.
- La brecha frente al profesor es notable: la perplejidad pasa de 7,8215 a 13,3269 (+70,4%) y la KL directa es 0,6406.
- Los benchmarks publicados miden fidelidad de siguiente token, no tareas end-to-end como codigo, uso de herramientas o razonamiento multi-paso.
- La cuantizacion es solo texto: no hay vision, audio ni proyector multimodal.
- No se reportan capacidades de tool calling, agentes o modo de razonamiento explicito, ni hay resultados de benchmarks tipo MMLU o HumanEval.
- Los datos de destilacion son principalmente en ingles (UltraChat 200k, OpenR1-Math-220k, GitHub Code Clean y English C4); el soporte multilingue no esta documentado.
- Licencia Apache 2.0, pero el modelo base trae un USAGE_POLICY.md cuyo contenido no esta en la informacion disponible y debe revisarse antes de uso comercial.
- Riesgo de alucinacion heredado del modelo base y agravado por la cuantizacion ternaria; no hay evaluacion de seguridad ni de sesgos en la ficha.
- Es una cuantizacion no oficial: los pesos derivan del modelo original de Meta Superintelligence Labs, no de una publicacion oficial.

## Enlaces
- Hugging Face: https://huggingface.co/lavendercomputing/Muse-Glimmer-1.5-30B-Ternary-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Runtime (fork de llama.cpp): https://github.com/PrismML-Eng/llama.cpp
- Commit evaluado: https://github.com/PrismML-Eng/llama.cpp/commit/38ae4abd37dece6f67bb98e1a7fca0bf1778461d
- Contenedor GGUF IQ2_M: https://huggingface.co/bartowski/Muse-Glimmer-1.5-30B-GGUF
- Dataset UltraChat 200k: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- Dataset OpenR1-Math-220k: https://huggingface.co/datasets/open-r1/OpenR1-Math-220k
- Dataset GitHub Code Clean: https://huggingface.co/datasets/codeparrot/github-code-clean
- Dataset English C4: https://huggingface.co/datasets/allenai/c4

# elephant-kokkiri/kecco-midm2-mini-v1

## Resumen

Kecco Midm-2.0-Mini v1 es un modelo de correccion gramatical automatica (GEC) para coreano como lengua extranjera (L2), desarrollado por el usuario elephant-kokkiri sobre la base de K-intelligence/Midm-2.0-Mini-Instruct. Cuenta con 2.305.517.312 parametros en pesos completos y un tamaño de repositorio de 4,6 GB, y su proposito es corregir errores en particulas, terminaciones verbales y adjetivales, conjugacion, ortografia, espaciado y eleccion lexica mediante ediciones minimas, preservando el significado original y el nivel de habla.

Su relevancia radica en que ofrece una licencia MIT totalmente permisiva para uso comercial mientras que otras alternativas de GEC coreano como sionic-ai/nllb-200-ko-gec-3.3B emplean CC-BY-NC. En el benchmark KoLLA v2 (1.418 frases, 249 sin errores) alcanza un Core F0.5 de 0,6005, frente a 0,4632 del modelo base en modo zero-shot. Publica una variante GGUF cuantizada para llama.cpp y CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Llama, decodificador auto-regresivo) |
| Parametros totales | 2.305.517.312 (2,31B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (Q4_K_M en la variante publicada) |
| Idiomas soportados | Coreano (ko) |
| Licencia | MIT |
| Formato de pesos | safetensors (bf16); GGUF en variante separada |

## Arquitectura y entrenamiento

El modelo es un transformer de tipo Llama auto-regresivo de 2,31B parametros, derivado por ajuste fino del modelo instructivo K-intelligence/Midm-2.0-Mini-Instruct (MIT, copyright de KT Corporation). Los adaptadores LoRA se fusionaron en pesos independientes en formato bf16 almacenados en model.safetensors. Emplea el formato de chat de Llama-3 (cabeceras start_header_id y eot_id) y la model card advierte de no utilizar la cabecera de sistema por defecto de 480 tokens del modelo base.

El entrenamiento consta de dos fases. La primera es un SFT con 57.915 pares sinteticos de coreano L2 (72 % editados y 28 % controles sin errores), construidos mediante votacion de consenso 2-de-3 entre familias de modelos sobre frases limpias de fuentes con licencias abiertas: NIKL Korean Learners' Dictionary (krdict, CC BY-SA 2.0 KR), Tatoeba (CC BY 2.0 FR) y KLUE-DP (CC BY-SA 4.0). La segunda fase es un RPO-DPO equilibrado 50/50 con 8.000 tripletas de preferencias, la mitad orientadas a combatir la sobrecorreccion y la otra mitad a combatir la infracorreccion, con el objetivo de reducir los falsos positivos sin colapsar el recall.

## Capacidades

- Correccion gramatical de coreano escrito por aprendices L2 mediante ediciones minimas.
- Correccion de particulas (조사), terminaciones verbales y adjetivales (어미), conjugacion, ortografia (맞춤법), espaciado (띄어쓰기) y eleccion lexica.
- Preservacion del significado original y del nivel de habla (해요 / 합쇼 / 해).
- Deteccion de correccion innecesaria: si la frase ya es coreano aceptable, la devuelve sin cambios.
- Salida en coreano unicamente, en formato texto plano (sin explicaciones ni etiquetas).
- Generacion de texto autoregresiva con decodificacion greedy recomendada por la model card.
- No dispone de tool calling ni de capacidades multimodales documentadas.

## Casos de uso

- Correccion en produccion para plataformas de aprendizaje de coreano: el modelo recibe la frase del estudiante y devuelve una version corregida con ediciones minimas, sin alterar el nivel de habla ni el significado, lo que permite mostrar el error sin infantilizar al usuario.
- Integracion en paradigmas de texto de apps de intercambio linguistico: al segmentar el parrafo en frases (kiwipiepy o separacion por puntuacion), se corrige cada frase de forma independiente y se presenta la correccion en linea.
- Generacion de material de practica gramatical: al usar el control de 28 % de frases sin errores, el sistema puede distinguir frases correctas de incorrectas y servir de base para ejercicios de deteccion de errores.
- Evaluacion automatica de redacciones en cursos de coreano: el Core F0.5 de 0,6005 y una FPR de 12,05 % en frases sin error permiten comparar la produccion del alumno frente a una referencia corregida.
- Herramientas de escritura asistida en entornos de escritura coreana: el bajo indice de falsos positivos (12,05 %) reduce las sugerencias innecesarias sobre texto ya aceptable, lo que resulta esencial en un corrector interactivo.
- Despliegue en escritorio o CPU: la variante GGUF Q4_K_M ofrece 0,5956 de Core F0.5 en CPU, con apenas 0,0049 de caida respecto a bf16, lo que la hace adecuada para aplicaciones locales sin GPU como Kecco Desktop.
- Investigacion en GEC: la combinacion de datos 100 % sinteticos con etapas SFT + RPO-DPO y licencia MIT sirve como referencia reproducible para experimentos de correccion de errores en otros idiomas.

## Benchmarks y rendimiento

Evaluado en KoLLA v2 (1.418 frases, 249 sin errores) con el scorer oficial MaxMatch de kolla-benchmark (F0.5 con peso doble de la precision sobre el recall):

| Modelo | Parametros | Licencia | Core F0.5 | Precision | Recall | FPR en frases sin error |
|---|---:|---|---:|---:|---:|---:|
| kecco-midm2-mini-v1 (bf16) | 2,31B | MIT | 0,6005 | 0,6684 | 0,4271 | 12,05 % |
| kecco-midm2-mini-v1-gguf (Q4_K_M, CPU) | 2,31B | MIT | 0,5956 | 0,6646 | 0,4207 | 12,85 % |
| kecco-pko-t5-large-v1 (Beam=4) | 780M | MIT | 0,5292 | 0,5926 | 0,3706 | 13,65 % |
| kecco-pko-t5-base-v1 (Beam=4) | 275M | MIT | 0,4917 | 0,5660 | 0,3224 | 12,05 % |
| Midm-2.0-Mini-Instruct (zero-shot) | 2,31B | MIT | 0,4632 | 0,4581 | 0,4850 | 40,96 % |
| Soyoung97/gec_kr (KoBART, Beam=4) | 124M | no disponible | 0,4398 | 0,4664 | 0,3574 | 20,88 % |
| sionic-ai/nllb-200-ko-gec-3.3B (Beam=4) | 3,3B | CC-BY-NC | 0,3480 | 0,4412 | 0,1841 | 19,28 % |

El ajuste fino multiplica por casi 6 veces la precision del modelo base (0,6684 frente a 0,4581) y reduce la tasa de falsos positivos sobre frases correctas de 40,96 % a 12,05 %, a costa de cierto descenso en recall (0,4271 frente a 0,4850).

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 4,6 GB de pesos, mas activaciones y cache KV.
- Elevacion: el repositorio pesa 4,6 GB, coherente con pesos bf16 de 2,31B parametros.
- GPU recomendadas: cualquier GPU con 6-8 GB o mas de VRAM, como RTX 3060 12GB, RTX 4070, RTX 4090, A100 o H100.
- Cabe en GPU de consumidor: si, en cualquiera con al menos 6-8 GB de VRAM en bf16; en cuantizacion Q4_K_M el peso baja aproximadamente a 1,3 GB, por lo que cabe en GPU de 4 GB o directamente en CPU.
- Opciones de despliegue: transformers (ejemplo oficial de la model card), llama.cpp mediante la variante GGUF (elephant-kokkiri/kecco-midm2-mini-v1-gguf), text-generation-inference (etiqueta text-generation-inference en el Hub) y endpoints compatibles.
- Latencia y throughput: no disponibles de forma numerica; la model card solo indica ejecucion Q4_K_M en CPU para la variante GGUF.
- Recomendaciones de inferencia de la model card: decodificacion greedy (do_sample=False), max_new_tokens de al menos 32 ampliable a len(sentence) * 2 + 32, y eos_token_id=[131301, 2].
- Limite practico: el modelo esta optimizado para frases sueltas; los parrafos largos deben segmentarse por frase, lo que multiplica el numero de llamadas por documento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Core F0.5 (KoLLA v2) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| kecco-midm2-mini-v1 | 2,31B | no disponible | 0,6005 | MIT | safetensors y GGUF en Hub |
| kecco-pko-t5-large-v1 | 780M | no disponible | 0,5292 | MIT | Hub |
| Soyoung97/gec_kr | 124M | no disponible | 0,4398 | no disponible | Hub |
| sionic-ai/nllb-200-ko-gec-3.3B | 3,3B | no disponible | 0,3480 | CC-BY-NC | Hub |

Frente a las alternativas, kecco-midm2-mini-v1 lidera el Core F0.5 con mas de 7 puntos sobre kecco-pko-t5-large-v1 y con la segunda mejor tasa de falsos positivos, mientras mantiene una licencia MIT plenamente permisiva que sionic-ai no ofrece (CC-BY-NC restringe el uso comercial).

## Limitaciones y advertencias

- Optimizado para coreano L2 a nivel de frase (TOPIK 1-6 y escritura cotidiana); los textos academicos largos deben dividirse frase por frase, lo que efectos de dependencia entre frases no se corrigen.
- Riesgo de alucinacion y de sobrecorreccion: pese al entrenamiento anti-sobrecorreccion, la tasa de falsos positivos sobre frases correctas es del 12,05 %, de modo que uno de cada ocho textos sin error puede recibir ediciones.
- Recall relativamente bajo (0,4271): el modelo precisa mas que recuerda, por lo que puede dejar pasar errores menos evidentes.
- Solo coreano: no se documenta soporte multimodal ni multilingue.
- Dependencia de una canalizacion en rutas especificas: exige el formato de chat de Llama-3 con cabeceras start_header_id y eot_id, y no usar la cabecera de sistema por defecto de 480 tokens del modelo base; las rutas de chat implicitas pueden degradar la correccion.
- El modelo usa el token eos_token_id=131301 (eot_id) ademas de 2; omitirlo puede causar continuaciones no deseadas.
- No hay datos publicados de longitud de contexto, latencia ni throughput.
- Las fuentes de entrenamiento sintetico tienen licencias CC BY-SA (krdict, KLUE-DP) y CC BY (Tatoeba), mientras que los pesos se publican como MIT; conviene revisar las obligaciones de atribucion si se redistribuye el modelo.
- El footer del modelo base recae en KT Corporation (MIT); se debe conservar el aviso de copyright al redistribuir.
- El modelo cuenta con 0 descargas y 0 likes en el Hub en el momento de redactar la ficha, por lo que no hay validacion independiente de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/elephant-kokkiri/kecco-midm2-mini-v1
- Variante GGUF: https://huggingface.co/elephant-kokkiri/kecco-midm2-mini-v1-gguf
- Modelo base: https://huggingface.co/K-intelligence/Midm-2.0-Mini-Instruct
- Modelo comparable Soyoung97/gec_kr: https://huggingface.co/Soyoung97/gec_kr
- Modelo comparable sionic-ai/nllb-200-ko-gec-3.3B: https://huggingface.co/sionic-ai/nllb-200-ko-gec-3.3B

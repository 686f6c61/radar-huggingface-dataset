# mortenfc/rumble-2-flash-farfield

## Resumen

Rumble-2-Flash Far-Field es un ajuste fino del modelo de reconocimiento automatico del habla (ASR) Reson8/Rumble-2-Flash, publicado por el usuario independiente mortenfc. Su objetivo es mejorar la transcripcion en entornos ruidosos y en conversaciones multiparlante a distancia, un escenario habitual en reuniones, salas grandes o grabaciones con microfonos lejanos. El modelo mantiene la misma arquitectura, tokenizer, opciones de prompt y cabeza CTC de tiempos que el modelo base, por lo que funciona como sustituto directo sin cambios en el codigo de integracion.

El ajuste se realizo mediante autodestilacion: el modelo base actuo como profesor con audio limpio y el modelo ajustado como alumno con el mismo audio contaminado con ruido, reverberacion y voces de fondo. Se entrenaron unicamente el codificador de audio, el proyector y la cabeza CTC, manteniendo intactos el decodificador de texto y los embeddings. El resultado son pesos que son una media 50/50 entre el modelo ajustado y el base, lo que conserva la mayor parte de la mejora y elimina la mayoria de las regresiones.

El modelo tiene 508.631.552 parametros, un tamano de repositorio de 1,4 GB y soporta 45 idiomas. Es relevante ahora porque aborda un problema practico poco cubierto por los modelos ASR genericos: la transcripcion fiable de audio lejano y multiparlante con licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_asr (encoder de audio + proyector + decodificador de texto + cabeza CTC) |
| Parametros totales | 508.631.552 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | 45 idiomas: af, ar, bn, bs, ca, ceb, cs, da, de, el, en, es, eu, fa, fi, fil, fr, hi, hr, hu, id, is, it, ja, ko, lt, lv, mk, ms, mt, nb, nl, pl, pt, ro, ru, sq, sr, sv, th, tr, uk, vi, yue, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura qwen3_asr, compuesta por un codificador de audio, un proyector que alinea las representaciones acusticas con el espacio del decodificador, un decodificador de texto y una cabeza CTC para la prediccion de tiempos de inicio de palabra. En este ajuste fino solo se entrenaron el codificador de audio, el proyector y la cabeza CTC; el decodificador de texto y los embeddings quedaron congelados respecto al modelo base.

El entrenamiento consistio en autodestilacion desde Rumble-2-Flash: el profesor escuchaba audio limpio y el alumno el mismo discurso con ruido, reverberacion y voces de fondo anadidas. Se emparejaron ventanas reales de audio lejano de CHiME-6 y AMI con el audio de microfono cercano de todos los hablantes y la transcripcion humana multiparlante, de modo que el alumno aprendiera a conservar todos los hablantes y no solo el mas fuerte. Se aplico un anclaje L2-SP para mantener los pesos cerca del modelo base. El entrenamiento duro 3000 pasos sobre aproximadamente 790 horas de audio. Los datos de entrenamiento incluyen NST Swedish/Danish/Norwegian (355 h, CC0), FLEURS train (125 h, CC BY 4.0), Common Voice (68 h, CC0), NPSC (57 h, CC0), CoRal (52 h, OpenRAIL-D), VoxPopuli (43 h, CC0), AMI train (40 h, CC BY 4.0), CHiME-6 train (22 h, CC BY 4.0), Emilia-YODAS (18 h, CC BY 4.0), RixVox (9 h, CC BY 4.0) y Multilingual LibriSpeech (4 h, CC BY 4.0). La aumentacion uso MUSAN (partes de dominio publico y CC BY) y respuestas de impulso de OpenSLR.

## Capacidades

- Transcripcion automatica del habla (ASR) en 45 idiomas, incluidos chino, danes, finlandes, portugues, noruego, turco, espanol, ingles, frances, aleman, arabe, hindi, japones y coreano, entre otros.
- Identificacion automatica de idioma: 99,7% de acierto en FLEURS sin indicar el idioma de antemano.
- Transcripcion de audio lejano y multiparlante: disenado para conservar todos los hablantes en ventanas largas con ruido, reverberacion y voces de fondo.
- Salida de tiempos de inicio de palabra mediante cabeza CTC (median shift 0 frames respecto al modelo base).
- Opciones de prompt: `language`, `digits`, `filler` y `verbatim`, con el mismo comportamiento que el modelo base.
- Compatibilidad con vLLM para despliegue en servidor.
- Integracion con transformers mediante `AutoProcessor` y `AutoModelForMultimodalLM`.

## Casos de uso

- Transcripcion de reuniones en salas grandes: el modelo esta entrenado con ventanas reales de AMI y CHiME-6, por lo que mantiene a todos los hablantes en conversaciones multiparlante con microfono lejano, algo critico para actas automaticas.
- Subtitulado de grabaciones de campo o entrevistas con microfono de solapa lejano: la reduccion de WER en NOTSOFAR-1 (30,6 frente a 31,4 del base) y AMI (25,7 frente a 26,7) lo hace adecuado para audio capturado a distancia.
- Atencion al cliente con audio telefónico o de sala: la mejora en FLEURS con ruido y babble (25,35 frente a 27,45) reduce errores en entornos con ruido de fondo, tipico de call centers.
- Generacion de actas y resumenes de reuniones multiparlante: la capacidad de conservar todos los hablantes y la identificacion de idioma automatica facilitan pipelines de diarizacion y resumen posteriores.
- Investigacion en ASR robusto: al ser un ajuste fino con licencia Apache 2.0 y datos de entrenamiento documentados, sirve como base para experimentos de robustez acustica y destilacion.
- Despliegue en produccion con vLLM: el modelo es compatible con `vllm serve`, lo que permite servirlo con throughput alto en infraestructura estandar.
- Transcripcion multilingue de contenido audiovisual: los 45 idiomas soportados y la identificacion automatica de idioma permiten procesar contenido sin metadatos de idioma.

## Benchmarks y rendimiento

Resultados de WER (%) frente al modelo base Rumble-2-Flash, misma decodificacion (greedy, prompt por defecto salvo indicacion). Menor es mejor. Significancia mediante bootstrap emparejado al 95%.

| Conjunto de prueba | Rumble-2-Flash | Este modelo |
|---|---|---|
| FLEURS limpio, media de 24 idiomas | 9,56 | 9,50 (empate) |
| FLEURS con ruido y babble anadidos, media de 24 idiomas | 27,45 | 25,35 (−2,1, significativo) |
| CHiME-6 dev, array lejano, ventanas largas | 37,7 | 37,0 (significativo) |
| NOTSOFAR-1, micro lejano, ventanas largas | 31,4 | 30,6 (significativo) |
| AMI micro lejano unico, ventanas largas | 26,7 | 25,7 (significativo) |
| Murmur sin habla objetivo, palabras inventadas | 281 | 83 |
| Identificacion de idioma en FLEURS, sin idioma dado | 99,2% | 99,7% |

Mayores ganancias en FLEURS con ruido: chino −9,4, danes −7,8, finlandes −5,2, portugues −3,5, noruego −2,8, turco −2,6. El conjunto de entrenamiento de FLEURS estaba incluido en los datos de entrenamiento, por lo que parte de la ganancia en FLEURS con ruido es en dominio. Las puntuaciones de CHiME-6, NOTSOFAR y AMI usan solo sesiones reservadas, y NOTSOFAR nunca se uso en entrenamiento.

Regresiones conocidas:
- NOTSOFAR-1 con microfono cercano: 30,6 frente a 29,2.
- Aleman con ruido y `filler=true`: 22,7 frente a 20,5.
- CHiME-6 con microfono cercano: algunas frases repetidas mas en ventanas largas (6 frente a 4 ventanas).

## Requisitos de hardware

- VRAM estimada para inferencia: con 508,6 M de parametros, en fp16 requiere aproximadamente 1 GB de VRAM para los pesos, mas overhead de activaciones y cache; en fp32 unos 2 GB. Cabe holgadamente en cualquier GPU consumer moderna.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM (RTX 3060, RTX 4060, RTX 4090, A100, H100). Para despliegue en servidor con vLLM se recomienda A100 o H100 por throughput.
- Cabe en GPU consumer: si, en practicamente todas las GPU consumer de los ultimos anos.
- Opciones de despliegue: transformers (`AutoModelForMultimodalLM`), vLLM (`vllm serve mortenfc/rumble-2-flash-farfield`). No se mencionan llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| mortenfc/rumble-2-flash-farfield | 508,6 M | no disponible | 45 | Apache 2.0 | ASR robusto en audio lejano y multiparlante |
| Reson8/Rumble-2-Flash (base) | 508,6 M | no disponible | 45 | Apache 2.0 | ASR general multilingue |
| Qwen/Qwen3-ASR-0.6B (ancestro) | ~0,6 B | no disponible | no disponible | no disponible | ASR multilingue base |

El modelo se posiciona como una variante especializada del base, con mejoras significativas en ruido y audio lejano a costa de regresiones menores en microfono cercano. Frente al ancestro Qwen3-ASR-0.6B, hereda la arquitectura pero anade el ajuste fino para far-field. No se dispone de datos de benchmarks de Qwen3-ASR-0.6B en la informacion proporcionada para una comparacion cuantitativa directa.

## Limitaciones y advertencias

- Regresiones documentadas: peor WER en NOTSOFAR-1 con microfono cercano (30,6 frente a 29,2), en aleman con ruido y `filler=true` (22,7 frente a 20,5) y mas frases repetidas en CHiME-6 con microfono cercano en ventanas largas.
- Parte de la mejora en FLEURS con ruido es en dominio, ya que FLEURS train estaba en los datos de entrenamiento; las ganancias fuera de dominio son mas modestas.
- Riesgo de alucinacion en audio sin habla: aunque mejora mucho respecto al base (83 frente a 281 palabras inventadas en Murmur), sigue generando palabras cuando no hay habla objetivo.
- Sesgos: no se documentan sesgos especificos, pero al entrenar con Common Voice, FLEURS y corpus nordicos, la representacion de acentos y variedades dialectales puede ser desigual entre idiomas.
- Limitaciones de contexto: la longitud de contexto no esta documentada en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial, pero el modelo se declara como ajuste independiente no respaldado por Reson8; conviene revisar la licencia del modelo base y del ancestro Qwen3-ASR-0.6B.
- Es un ajuste fino de un modelo de 508 M de parametros, por lo que su capacidad de razonamiento linguistico y correccion gramatical es inferior a la de modelos ASR de mayor tamano.
- El modelo solo procesa audio; no soporta vision, tool calling ni agentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mortenfc/rumble-2-flash-farfield
- Modelo base: https://huggingface.co/Reson8/Rumble-2-Flash
- Ancestro: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
- CHiME-6 (Barker et al., Interspeech 2018; Watanabe et al., CHiME 2020): no disponible enlace directo en la informacion proporcionada
- AMI Meeting Corpus (Carletta et al., 2005): no disponible enlace directo en la informacion proporcionada
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0

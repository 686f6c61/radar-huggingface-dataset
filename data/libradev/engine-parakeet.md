# libradev/engine-parakeet

## Resumen

Engine Parakeet es un modelo de reconocimiento automatico del habla (ASR) basado en la arquitectura Parakeet TDT 0.6B v3 de NVIDIA, publicado por el usuario libradev. Se trata de un modelo compacto de 627 millones de parametros (0.6B) que transcribe voz en nueve idiomas: ucraniano, ingles, ruso, aleman, espanol, frances, italiano, polaco y portugues. Su proposito principal es servir como motor de voz para Engine, un asistente de voz open source, con el objetivo concreto de mantener las frases en ingles en ingles cuando aparecen dentro de una intervencion en otro idioma.

El modelo se ha construido mediante una fusion de pesos (model merge) de tres modelos: Parakeet TDT 0.6B v3 (base), Parakeet Ultra (Moondream) y un fine-tune en ucraniano de Yuri Ihnatov. Tras la fusion, el resultado se entreno durante 7,5 horas en una unica GPU de portatil con 48 horas de audio de YODAS-Granary en los nueve idiomas, con un 38 % de clips que combinaban habla en dos idiomas. Los pesos publicados son el promedio de los pesos antes y despues de ese entrenamiento.

Es relevante ahora porque ofrece una alternativa ligera (1,3 GB de repositorio, float16) con licencia permisiva CC BY 4.0 y un rendimiento competitivo en FLEURS (WER medio del 4,48 %) que mejora claramente al modelo base (5,12 %) y al fine-tune ucraniano (5,45 %), especialmente en el manejo de frases en ingles inmersas en otro idioma (4,04 % frente al 27,8 % del base).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Parakeet TDT (Token-and-Duration Transducer), transformer con prediccion conjunta de tokens y duraciones; arquitectura y tokenizer heredados de Parakeet TDT 0.6B v3 |
| Parametros totales | 627.057.286 (~0,63B) |
| Parametros activos | No disponible (no es un MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Float16 (pesos publicados); no se especifican otros formatos cuantizados |
| Idiomas soportados | 9: ucraniano (uk), ingles (en), ruso (ru), aleman (de), espanol (es), frances (fr), italiano (it), polaco (pl), portugues (pt) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (pipeline automatic-speech-recognition, libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura es la de Parakeet TDT 0.6B v3: un modelo transformer de reconocimiento del habla de tipo Token-and-Duration Transducer (TDT), que predice conjuntamente los tokens de transcripcion y su duracion, lo que permite una decodificacion más eficiente que los modelos CTC o transducer clasicos. El tokenizer y la estructura son identicos a los del modelo base de NVIDIA.

El entrenamiento se realizo en dos fases sobre los pesos fusionados. Primero se aplico una fusion lineal: base + 1,0 × (Parakeet Ultra − base) + 0,85 × (fine-tune ucraniano − base), donde base es Parakeet TDT 0.6B v3. Despues, el modelo fusionado se entreno durante 7,5 horas en una sola GPU de portatil con 48 horas de audio de YODAS-Granary (dataset con licencia CC BY 3.0), distribuidas en los nueve idiomas y con un 38 % de clips que unian habla en dos idiomas. Los pesos finales son el promedio entre los pesos anteriores y posteriores a ese entrenamiento. No se menciona el uso de RLHF ni de DPO.

## Capacidades

- Transcripcion de voz a texto (ASR) en nueve idiomas: ucraniano, ingles, ruso, aleman, espanol, frances, italiano, polaco y portugues.
- Manejo de habla multilingue con frases en ingles embebidas en otro idioma: preserva las frases en ingles como tal en lugar de transcribirlas en el idioma principal.
- Deteccion implicita de cambios de idioma a nivel de frase, gracias al entrenamiento con clips bilingues de YODAS-Granary.
- Inferencia con `transformers` mediante `ParakeetForTDT` y `AutoProcessor`, con soporte de lotes (`batch_decode`).
- Compatible con los endpoints de Hugging Face (`endpoints_compatible`).
- No se documentan capacidades de vision, audio generativo, tool calling, agentes ni modo de razonamiento (etiquetas think).

## Casos de uso

- Transcripcion de reuniones multilingues: el modelo puede procesar grabaciones donde los participantes alternan entre idiomas (especialmente con frases en ingles intercaladas en conversaciones en espanol o ucraniano), gracias a su entrenamiento especifico con clips bilingues de YODAS-Granary.
- Asistente de voz open source (Engine): es su proposito declarado; el modelo de 0,6B y 1,25 GB en float16 permite desplegar un asistente de voz local en hardware modesto sin depender de la nube.
- Subtitulado de contenido audiovisual europeo: cubre nueve idiomas de Europa del Este y Occidental, con WER de 3,45 % en espanol y 1,82 % en italiano en FLEURS, lo que lo hace adecuado para subtitulos de calidad en esos idiomas.
- Transcripcion local en portatil con GPU consumer: el tamano de 0,6B y los pesos float16 (1,25 GB) permiten inferencia en una GPU de portatil, como demuestra el propio proceso de entrenamiento del autor (7,5 horas en una GPU de portatil).
- Pipeline de notas de voz en aplicaciones moviles o de escritorio: el modelo puede integrarse via `transformers` en un backend ligero para transcribir notas de voz en cualquiera de los nueve idiomas con una sola instancia.
- Atencion al cliente multilingue asincrona: transcripcion de mensajes de voz de usuarios que mezclan ingles y su idioma materno, evitando el problema de que frases en ingles se transcriban erroneamente en el idioma principal (el modelo base tiene un 27,8 % de error en esa tarea, frente al 4,04 % de este modelo).
- Investigacion en ASR multilingue: como punto de partida para experimentos de fusion de pesos y entrenamiento ligero en modelos Parakeet, ya que documenta de forma transparente la receta de merge y fine-tuning.

## Benchmarks y rendimiento

Word error rate (%) en FLEURS, 1.272 clips no vistos en entrenamiento, segun la model card:

| Idioma | Engine Parakeet | Parakeet v3 | Ukrainian fine-tune |
|---|---|---|---|
| Ucraniano | 5,37 | 6,19 | **5,32** |
| Ingles | **4,41** | 5,42 | 4,64 |
| Ruso | **6,51** | **6,51** | 13,49 |
| Polaco | **4,83** | 6,34 | 5,36 |
| Aleman | 4,40 | 4,67 | **4,32** |
| Espanol | **3,45** | 4,22 | 3,48 |
| Frances | **4,92** | 5,25 | 5,74 |
| Italiano | **1,82** | 2,27 | 1,99 |
| Portugues | **4,63** | 5,18 | 4,67 |
| Media | **4,48** | 5,12 | 5,45 |
| Frase en ingles embebida en otro idioma | **4,04** | 27,8 | 9,7 |

Comparacion con Whisper Large V3 Turbo en una muestra menor (30 clips por idioma), con el valor de este modelo primero:

| Idioma | Engine Parakeet | Whisper Large V3 Turbo |
|---|---|---|
| Ucraniano | 5,5 | 7,7 |
| Polaco | 4,7 | 4,8 |
| Ingles | 3,3 | 2,6 |
| Ruso | 7,7 | 5,8 |

El autor advierte que con 30 clips por idioma las diferencias pequenas pueden deberse al azar, y que Whisper es mejor en ingles y ruso en esa muestra. Parakeet Ultra no se midio en los mismos clips; sus autores reportan errores menores en varios idiomas en su propio test de FLEURS.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,25 GB en float16 solo para los pesos (repo de 1,3 GB), más el overhead de activaciones y del processor; se espera un consumo total del orden de 2 GB en float16.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; el propio autor entreno el modelo en una GPU de portatil, lo que indica que el fine-tuning es viable en hardware de consumo.
- Cabe en GPU consumer: si, incluidas GPU de portatil y tarjetas de gama media como RTX 3060 o superiores; no se han publicado requisitos minimos exactos.
- Opciones de despliegue: `transformers` con `ParakeetForTDT` y `AutoProcessor` (metodo oficial documentado); endpoints compatibles de Hugging Face. No se mencionan vLLM, llama.cpp ni Ollama (el modelo es de tipo transducer ASR, no un LLM generativo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | WER medio FLEURS | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Engine Parakeet | 0,63B | 9 | 4,48 % (1.272 clips) | CC BY 4.0 | Hugging Face |
| Parakeet TDT 0.6B v3 (NVIDIA) | 0,6B | 25 | 5,12 % (mismos clips) | CC BY 4.0 | Hugging Face |
| Parakeet TDT 0.6B v3 UK (Ihnatov) | 0,6B | 25 (fine-tune en ucraniano) | 5,45 % (mismos clips) | CC BY 4.0 | Hugging Face |
| Parakeet Ultra (Moondream) | no disponible | no disponible | No medido en los mismos clips; sus autores reportan errores menores en varios idiomas en su propio FLEURS | CC BY 4.0 | Hugging Face |
| Whisper Large V3 Turbo | no disponible en la informacion | no disponible | Comparado solo en 30 clips/idioma: mejor en ingles (2,6 vs 3,3) y ruso (5,8 vs 7,7); peor en ucraniano (7,7 vs 5,5) y polaco (4,8 vs 4,7) | no disponible en la informacion | no disponible en la informacion |

## Limitaciones y advertencias

- Las pruebas son de habla leida (FLEURS); no se midieron conversacion en vivo, ruido ni acentos marcados.
- La prueba de habla mezclada une frases de grabaciones distintas y el modelo se entreno con clips construidos de la misma forma; el habla real que cambia de idioma dentro de una frase obtendra mejoras menores.
- Con voz sintetica el modelo escribio "Розкаже" donde se dijo "Розкажи" (error morfologico en ucraniano).
- Con voz sintetica en ingles con acento eslavico, tanto el modelo base como el fine-tune ucraniano suelen escribir en cirilico; este modelo no se ha probado en ese caso, por lo que se espera el mismo comportamiento.
- El modelo base conoce 25 idiomas; los otros 16 no se entrenaron ni se probaron en esta version.
- Riesgo de confusion de idioma o transliteracion en entradas con acentos fuertes o audio de baja calidad.
- La licencia CC BY 4.0 exige atribucion; los autores de los modelos base (NVIDIA, Moondream, Yuri Ihnatov) no avalan este modelo, aunque sus licencias tambien son CC BY 4.0.
- La comparacion con Whisper Large V3 Turbo se basa en una muestra pequena (30 clips por idioma), insuficiente para conclusiones firmes.
- Al ser un modelo de ASR, no soporta generacion de texto libre, tool calling ni agentes; limitado a transcripcion de audio.

## Enlaces

- [Ficha del modelo en Hugging Face](https://huggingface.co/libradev/engine-parakeet)
- [Parakeet TDT 0.6B v3 (NVIDIA)](https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3)
- [Parakeet Ultra (Moondream)](https://huggingface.co/moondream/parakeet-ultra)
- [Parakeet TDT 0.6B v3 UK (Yuri Ihnatov)](https://huggingface.co/ihnatov-yuri/parakeet-tdt-0.6b-v3-uk)
- [Dataset YODAS-Granary](https://huggingface.co/datasets/espnet/yodas-granary)
- [Repositorio Engine](https://github.com/LiorBraginsky/AgenticEngine)
- [Licencia CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

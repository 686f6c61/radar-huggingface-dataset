# gtmpsky/lang-id-voxlingua107-ecapa-gguf

## Resumen

`gtmpsky/lang-id-voxlingua107-ecapa-gguf` es una conversion a formato GGUF del modelo de identificacion de idioma hablado `speechbrain/lang-id-voxlingua107-ecapa`, un clasificador de audio basado en ECAPA-TDNN entrenado originalmente por SpeechBrain sobre el corpus VoxLingua107. No es un modelo generativo: dada una grabacion de voz, devuelve una lista ordenada de etiquetas de idioma con sus probabilidades, opcionalmente restringida al conjunto de idiomas que indique quien invoca el modelo.

El modelo cubre 107 idiomas y procesa audio de 16 kHz mono, puntuando hasta los primeros 30 segundos de una grabacion. Con aproximadamente 21,2 millones de parametros, es un modelo muy ligero, pensado para ejecutarse en CPU o en portatiles domesticos sin GPU dedicada.

Su relevancia ahora es practica: la cuantizacion a GGUF permite usar el modelo desde `transcribe.cpp` (biblioteca y CLI en C++) con pesos de 27 MB en Q8_0, 45 MB en F16 y 85 MB en F32, lo que simplifica su despliegue embebido y su uso en pipelines de audio como paso previo a la transcripcion o para enrutar audio segun el idioma detectado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ECAPA-TDNN (red neuronal convolucional atencional sobre embeddings de locutor) |
| Parametros totales | 21.244.679 |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica; puntua hasta los primeros 30 s de audio |
| Tipos de cuantizacion | F32, F16, Q8_0 (GGUF) |
| Idiomas soportados | 107 idiomas, entre ellos ab, af, am, ar, as, az, ba, be, bg, bn, bo, br, bs, ca, ceb, cs, cy, da, de, el, en, eo, es, et, eu, fa, fi, fo, fr, gl, gn, gu, gv, ha, haw, hi, hr, ht, hu, hy, ia, id, is, it, iw, ja, jw, ka, kk, km, kn, ko, la, lb, ln, lo, lt, lv, mg, mi, mk, ml, mn, mr, ms, mt, my, ne, nl, nn, no, oc, pa, pl, ps, pt, ro, ru, sa, sco, sd, si, sk, sl, sn, so, sq, sr, su, sv, sw, ta, te, tg, th, tk, tl, tr, tt, uk, ur, uz, vi, war, yi, yo, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base de SpeechBrain) |

## Arquitectura y entrenamiento

El modelo usa la arquitectura ECAPA-TDNN, originalmente disenada para reconocimiento de locutor, adaptada aqui a clasificacion de idioma. Sobre la capa de embeddings se anaden varias capas densas ocultas adicionales y se entrena con perdida de entropia cruzada, lo que segun la model card original mejora la calidad de los embeddings de locucion extraidos y su utilidad en tareas posteriores. La entrada se muestrea a 16 kHz en un solo canal; el codigo de SpeechBrain normaliza automaticamente el audio (remuestreo y conversion a mono) si es necesario.

El modelo base se entrenó sobre VoxLingua107 (dataset descrito en arXiv:2106.04624), un corpus de audio de habla con etiquetas de idioma para 107 categorias. Los detalles finos de composicion del dataset, duracion total en tokens o procesos de RLHF/DPO no aparecen en la informacion disponible y se remiten a la model card original. La contribucion especifica de este repositorio es la conversion a GGUF para `transcribe.cpp`, portada desde el commit `0253049` del modelo original (fijado el 2026-10-05) y validada frente a la referencia de SpeechBrain en el commit `aa4d0f47` de `transcribe.cpp` el 2026-10-08. Se publican pesos cuantizados a Q8_0, F16 y F32 con comprobacion de acuerdo numerico respecto a la referencia.

## Capacidades

- Identificacion de idioma hablado (spoken language identification) sobre 107 etiquetas.
- Clasificacion de audio a partir de WAV de 16 kHz mono; puntua hasta los primeros 30 s de una grabacion.
- Salida ordenada por probabilidad, con opcion de restringir el conjunto de candidatos (por ejemplo, `--allow en,de,fr --top 3`).
- Integracion mediante CLI (`transcribe-cli`) y API en C (`LANGID` role, `include/transcribe/langid.h`).
- Modo streaming: no soportado (`streaming: false`).
- Traduccion: no soportada (`translate: false`).
- Deteccion de idioma sobre texto: no soportada (`lang_detect: false`).
- Marcas de tiempo: no aplica (`timestamps: none`).
- No es un modelo de transcripcion: no emite texto transcrito, solo etiquetas de idioma.
- Capacidades multilingues limitadas al ambito de los 107 idiomas de VoxLingua107.

## Casos de uso

- **Enrutamiento de audio previo a ASR**: ejecutar el modelo sobre los primeros segundos del audio para seleccionar el modelo de transcripcion adecuado o aplicar restricciones de idioma, con un coste minimo (27 MB en Q8_0).
- **Filtrado y clasificacion de grabaciones en repositorios**: etiquetar grandes lotes de audios o archivos de call center por idioma usando la CLI con `--top` y listas `--allow`, para posteriormente aplicar politicas por idioma.
- **Deteccion de idioma en sistemas embebidos o de bajo consumo**: la cuantizacion Q8_0 (27 MB) y el soporte en CPU/Vulkan/Metal permiten integrar la identificacion en dispositivos sin GPU dedicada o en servicios en C++ ligeros.
- **Control de calidad de datos**: detectar grabaciones etiquetadas con un idioma incorrecto o audio no coincidente con el idioma esperado en datasets de voz, usando la probabilidad top-1 como umbral de confianza.
- **Preprocesado de pipelines multilingues**: ante grabaciones de duracion arbitraria, acotar la puntuacion a los primeros 30 s para obtener un idioma proxy y decidir el siguiente paso del pipeline (transcripcion, traduccion o rechazo).
- **Retroalimentacion en interfaces de voz**: verificar que la entrada de voz coincide con el idioma del entorno o del perfil de usuario antes de habilitar una ruta de atencion o un asistente concreto.

## Benchmarks y rendimiento

Precision top-1 en FLEURS multilingue (3.000 utterances, medida en CPU, con `transcribe.cpp` commit `cf62265a`, 2026-10-08). Es precision open-set top-1 sobre las 107 etiquetas, media sobre 15 idiomas de FLEURS, evaluada sobre los primeros 5 s de cada clip sin recorte de silencio:

| Cuantizacion | Tamano | Precision top-1 (FLEURS multilingue) |
|---|---:|---:|
| F32 | 85 MB | 85,23 % |
| F16 | 45 MB | 85,17 % |
| Q8_0 | 27 MB | 86,30 % |

Rendimiento en tiempo real (RTF, factor de tiempo real):

| Plataforma | RTF (cpu) | RTF (acelerado) |
|---|---:|---:|
| Apple M4 Max | 122,91 | 1.319,2 (Metal) |
| AMD Ryzen 7 4750U | 42,16 | 101,7 (Vulkan) |

Valores de RTF tomados de los metadatos `transcribe_cpp` del repositorio (campo `rtf_m4_max` y `rtf_ryzen_4750u`). No se han publicado en la informacion disponible comparativas con otros modelos de identificacion de idioma.

## Requisitos de hardware

- VRAM estimada: practicamente nula; el modelo cabe en CPU y en GPU muy pequenas (pesos de 27 a 85 MB).
- GPU recomendadas: no requiere GPU; funciona en CPU x86/ARM y en GPU domesticas de gama baja con Vulkan o Metal. Modelos de gama alta (A100, H100, RTX 4090) son innecesarios.
- Cabe en cualquier GPU consumer: cualquier tarjeta con soporte Vulkan o Metal puede ejecutarlo, e incluso puede ejecutarse solo en CPU.
- Opciones de despliegue: `transcribe.cpp` (CLI `transcribe-cli` o API C, roles LANGID); no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: RTF medidos de 42,16 en CPU (Ryzen 7 4750U) y 122,91 en CPU (Apple M4 Max); con aceleracion, 101,7 (Vulkan) y 1.319,2 (Metal). Es decir, tiempos de procesamiento muy inferiores al real.
- Requisito de entrada: WAV de 16 kHz mono; si no lo esta, convertir con `ffmpeg -i input.mp3 -ar 16000 -ac 1 output.wav`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| `gtmpsky/lang-id-voxlingua107-ecapa-gguf` (este) | 21,24 M | audio 16 kHz mono, puntua hasta 30 s | Apache-2.0 | GGUF para `transcribe.cpp` |
| `speechbrain/lang-id-voxlingua107-ecapa` (base) | 21,24 M | audio 16 kHz mono, hasta 30 s | Apache-2.0 | Pesos SpeechBrain (safetensors) |
| Otros modelos de identificacion de idioma | no disponible | no disponible | no disponible | no disponible |

La unica comparativa solida en la informacion disponible es la del propio modelo base de SpeechBrain: misma arquitectura, mismo numero de parametros, misma licencia y cobertura de 107 idiomas; la diferencia es el empaquetado GGUF y las cuantizaciones F16 y Q8_0, con los resultados de FLEURS arriba indicados.

## Limitaciones y advertencias

- No es un modelo de transcripcion: solo devuelve etiquetas de idioma, no texto transcrito.
- El modo streaming no esta soportado; la entrada debe ser un fichero o bloque completo de audio WAV de 16 kHz mono.
- Solo se evaluan los primeros 30 s del clip; audio mas largo se trunca a esa ventana, lo que puede sesgar la prediccion si el primer tramo no es representativo.
- La deteccion de idioma sobre texto (`lang_detect`) y la traduccion no estan soportadas.
- La precision top-1 open-set depende del idioma y del segmento evaluado; la media reportada sobre 15 idiomas de FLEURS no garantiza el mismo rendimiento para los 107 idiomas ni para audios con ruido, musica o mezcla de idiomas.
- La licencia Apache-2.0 permite uso comercial, pero conviene revisar los terminos originales de SpeechBrain y las condiciones del dataset VoxLingua107.
- La cuantizacion Q8_0 puede presentar diferencias numericas respecto a F32 en casos limite; el repositorio indica que el acuerdo con la referencia de SpeechBrain se publica en la pagina del modelo de `transcribe.cpp`.
- No se dispone en la informacion proporcionada de estudios de sesgo por acento, sexo o variante dialectal; no obstante, al tratarse de un clasificador entrenado sobre VoxLingua107, cabe esperar sesgos derivados del corpus.
- El repositorio no incluye conversiones a otros formatos (safetensors, ONNX, etc.) ni scripts de conversion propios; el uso se limita al ecosistema `transcribe.cpp`.

## Enlaces

- Repositorio HF: https://huggingface.co/gtmpsky/lang-id-voxlingua107-ecapa-gguf
- Modelo base en HF: https://huggingface.co/speechbrain/lang-id-voxlingua107-ecapa
- Commit del modelo base: https://huggingface.co/speechbrain/lang-id-voxlingua107-ecapa/commit/0253049
- Repositorio `transcribe.cpp`: https://github.com/handy-computer/transcribe.cpp
- Commit de validacion en `transcribe.cpp`: https://github.com/handy-computer/transcribe.cpp/tree/aa4d0f47
- Pagina del modelo en `transcribe.cpp`: https://github.com/handy-computer/transcribe.cpp/blob/main/docs/models/lang-id-voxlingua107-ecapa.md
- Dataset VoxLingua107: https://cs.taltech.ee/staff/tanel.alumae/data/voxlingua107/
- Paper VoxLingua107 (arXiv:2106.04624): https://arxiv.org/abs/2106.04624
- Pesos GGUF (F32, F16, Q8_0) y ficheros LICENSE/NOTICE: https://huggingface.co/handy-computer/lang-id-voxlingua107-ecapa-gguf

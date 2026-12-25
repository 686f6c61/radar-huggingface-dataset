# moranyanuka/phonological-interference-subspaces

## Resumen

`moranyanuka/phonological-interference-subspaces` no es un modelo entrenado de extremo a extremo, sino un paquete de artefactos de interpretabilidad: sondas logísticas por capa y subespacios lineales de idioma por bloque. Se publica junto al artículo "Phonological Interference in Multilingual Speech Models" y se ha ajustado sobre marcos de IPAPack++ en 16 idiomas.

El repositorio cubre cuatro sistemas: el reconocedor fonético POWSM (`espnet/powsm`), PhoneticXeus (`changelinglab/PhoneticXeus`), el codificador de Whisper large-v3 de OpenAI y el adaptador `moranyanuka/cv3-panphon-lora` sobre CosyVoice3. Para cada uno se distribuyen bases de subespacio en formato safetensors (matrices A, B, C, medias, covarianzas) y sondas logísticas por capa con sus ficheros JSON de metadatos.

Su relevancia es metodológica: permite aplicar estimación de idioma por ventana (WLE) para reducir interferencia fonológica en reconocimiento y síntesis multilingüe, y auditar qué información de idioma codifica cada bloque de un modelo de voz. El tamaño del repositorio (1,5 GB) corresponde a los archivos de bases y sondas, no a pesos de un modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: conjunto de subespacios lineales y sondas logísticas ajustados sobre modelos de voz (POWSM, PhoneticXeus, Whisper large-v3 encoder, adaptador cv3-panphon-lora) |
| Parametros totales | No disponible (el repositorio contiene artefactos de interpretabilidad; el modelo base subyacente depende de cada caso) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los artefactos se almacenan en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | 16 idiomas en las bases: inglés, francés, alemán, griego, hindi, húngaro, italiano, georgiano, kinyarwanda, coreano, polaco, español, tailandés, turco, vietnamita y zulú |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (bases y sondas) acompañados de ficheros JSON de metadatos; archivos tar por modelo |

## Arquitectura y entrenamiento

Los artefactos se derivan de las representaciones internas de cuatro modelos de voz. Para cada bloque se calcula la covarianza intra-idioma `Sigma_w` de los estados ocultos, con un ridge de `1e-3 · tr(Σ_w)/D`; a partir de los centroides de los 16 idiomas se obtiene su SVD en el espacio blanqueado, con `V` como direcciones principales, `A = Σ^{1/2}V` y `B = Σ^{-1/2}V`. Las coordenadas de un estado oculto `h` se proyectan como `Bᵀh`, lo que define el subespacio de idioma de cada bloque.

Las sondas son clasificadores logísticos por capa (pesos `W`, sesgo `b`, media y escala) entrenados en dos variantes: `main`, ajustada sobre todos los corpus, y `loco_<corpus>`, que deja un corpus fuera. Las bases se ajustaron sobre marcos de IPAPack++ en los 16 idiomas citados y se publican también variantes `whitened-<subset>` para ablaciones de WLE. Los bloques empleados por WLE son POWSM 6–8, PhoneticXeus 14–18 y Whisper 21–31, con rango 15.

## Capacidades

- Reducción de interferencia fonológica mediante estimación de idioma por ventana (WLE) en transcripción y síntesis multilingüe.
- Clasificación de idioma por capa a través de sondas logísticas entrenadas sobre estados ocultos.
- Proyección de estados ocultos al subespacio de idioma de cada bloque para análisis de representaciones.
- Análisis de code-switching, al estar orientado a interferencia entre idiomas en una misma grabación.
- Ablaciones controladas: bases ajustadas sobre subconjuntos de idiomas y sondas con un corpus excluido (`loco_<corpus>`).
- Integración programática mediante la librería `phonint` (módulos `audio`, `subspace`, `wle` y `phonint.models.xeus`).
- No ofrece generación de texto, visión, tool calling ni capacidades de agente.

## Casos de uso

- Transcripción multilingüe con code-switching: aplicar WLE con la base de POWSM o PhoneticXeus para reducir la interferencia fonológica entre idiomas en una misma grabación, siempre que ambos idiomas estén en la base de 16.
- Auditoría de modelos de voz: usar las sondas por capa para localizar en qué bloques se separa la información de idioma y comparar POWSM, PhoneticXeus y Whisper large-v3.
- Investigación en representaciones: proyectar estados ocultos con `Bᵀh` para medir la geometría de los centroides de idioma en el espacio blanqueado.
- Evaluación de robustez: reproducir las variantes `loco_<corpus>` para medir cómo degrada la clasificación de idioma al excluir un corpus del ajuste.
- Análisis de adaptadores de síntesis: inspeccionar el adaptador `moranyanuka/cv3-panphon-lora` sobre CosyVoice3 con las bases y sondas correspondientes.
- Extensión a nuevos idiomas: ajustar una base nueva que incluya los idiomas objetivo siguiendo la sección "Other languages" del repositorio de código.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para los artefactos: el repositorio ocupa 1,5 GB en disco; las bases y sondas son tensores de dimensión `D × 15` y `16 × D`, por lo que caben en memoria de CPU o GPU de forma holgada.
- VRAM para inferencia: depende del modelo base. POWSM, PhoneticXeus y Whisper large-v3 requieren GPU con memoria suficiente para el modelo completo; no se documentan cifras concretas.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no disponible para los modelos base; los artefactos de subespacios y sondas sí.
- Despliegue: librería `phonint` con backend CUDA (el ejemplo carga `xeus.load("cuda")`); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible: no se han encontrado en la información proporcionada artefactos comparables de subespacios de idioma y sondas por capa para modelos de voz multilingües.

## Limitaciones y advertencias

- WLE solo funciona para los idiomas con los que se ajustó la base; si ninguno de los idiomas de la grabación está en la base, la interferencia se elimina poco o nada.
- Las bases cubren 16 idiomas concretos; para otros hay que ajustar una base nueva con el procedimiento del repositorio de código.
- Los artefactos están ligados a revisiones concretas: `espnet/powsm` en `21ffa41`, `changelinglab/PhoneticXeus` en `8d83dee` y `openai-whisper` en `8609812`; cambios en esos modelos invalidan las sondas y subespacios.
- No se documentan sesgos por idioma, corpus o acento.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación externa publicada.
- La licencia CC-BY-4.0 permite uso comercial con atribución; los modelos base y el adaptador tienen sus propias licencias, que deben revisarse por separado.
- No se documentan resultados de benchmarks ni cifras de rendimiento de la reducción de interferencia.

## Enlaces

- Hugging Face: https://huggingface.co/moranyanuka/phonological-interference-subspaces
- Código: https://github.com/moranyanuka/phonological-interference-code
- Modelo base POWSM: https://huggingface.co/espnet/powsm (revisión `21ffa41`)
- Modelo base PhoneticXeus: https://huggingface.co/changelinglab/PhoneticXeus (revisión `8d83dee`)
- Whisper large-v3: `openai-whisper` (commit `8609812`)
- Adaptador: https://huggingface.co/moranyanuka/cv3-panphon-lora
- Artículo: "Phonological Interference in Multilingual Speech Models" (no se proporciona URL)

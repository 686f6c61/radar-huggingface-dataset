# Lucasgitguy-co/Tag-rep-0.2B

## Resumen

Tag-rep-0.2B es una herramienta de reparación de metadatos de música que se ejecuta íntegramente en el navegador, desarrollada por Lucasgitguy-co. No es un modelo de lenguaje generativo al uso: se trata de un modelo estadístico de secuencias de caracteres con un decodificador JSON restringido, diseñado para reconstruir campos como artista, álbum, título, número de pista, género y año a partir de rutas de archivo, etiquetas parciales o bytes de etiqueta corruptos.

El nombre "0.2B" hace referencia a 201.326.592 ranuras de frecuencia de cuatro bits repartidas en tres tablas específicas por campo, de las cuales 63.643.075 tienen pesos distintos de cero tras el entrenamiento. No hay transformer neuronal ni generación de texto libre. El modelo se distribuye junto con un runtime JavaScript que ofrece ejecución vía WebGPU con fallback a WebAssembly, sin llamadas de red ni dependencias externas.

Su relevancia actual radica en que resuelve un problema muy concreto (la reparación offline de etiquetas musicales mal codificadas) con un tamaño de artefacto de unos 100 MB y una licencia permisiva Apache 2.0, lo que lo hace desplegable en cualquier navegador moderno sin infraestructura de servidor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo estadístico de secuencias de caracteres (n-gramas de 1 a 9 caracteres) con decodificador JSON restringido; sin transformer neuronal |
| Parametros totales | 201.326.592 ranuras de frecuencia de 4 bits (63.643.075 con pesos no nulos) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de n-gramas, no de ventana de atención) |
| Tipos de cuantizacion | Pesos de 4 bits por ranura de frecuencia; modelo compacto embebido de 192 KiB (unigramas y bigramas) |
| Idiomas soportados | Multilingüe (etiqueta declarada); codificaciones tratadas: CP437, Shift-JIS, GBK |
| Licencia | Apache 2.0 |
| Formato de pesos | `.tr4` (formato propietario del runtime TagRep) |

## Arquitectura y entrenamiento

Tag-rep es un modelo estadístico de secuencias de caracteres, no una red neuronal. Dispone de tres tablas específicas por campo (créditos de artista, nombres de lanzamiento y nombres de grabación). Cada campo incluye 65.536 ranuras de unigrama y una tabla con hash para contextos más largos. El entrenamiento contó secuencias de uno a nueve caracteres, y cada peso se almacena como dos valores de log-frecuencia en un byte (cuatro bits por valor). En tiempo de ejecución, los candidatos provienen de mapeos de bytes reversibles y divisiones plausibles de nombres de archivo; el runtime WASM o WebGPU puntúa los candidatos y, a continuación, penalizaciones de script y puntuación, precedencia de campos, sintaxis de ruta y reglas de género/año determinan el registro final.

El entrenamiento se ejecutó localmente en un Apple M4 utilizando los primeros seis millones de registros del snapshot canónico de MusicBrainz del 3 de diciembre de 2026. Solo se emplearon nombres de datos canónicos CC0; no se usaron archivos de música, bibliotecas de usuario ni etiquetas suplementarias de MusicBrainz. El modelo compacto embebido se entrenó sobre las mismas filas. Los hashes exactos de la entrada extraída están en `training.sha256`. La innovación técnica principal es el decodificador JSON restringido combinado con puntuación de candidatos y reglas heurísticas de precedencia, que garantiza salidas estructuradas sin generación libre.

## Capacidades

- Reparación de metadatos musicales: reconstruye artista, álbum, título, albumArtist, pista, disco, género y año a partir de rutas, etiquetas parciales o bytes crudos.
- Decodificación de codificaciones de texto: soporta CP437, Shift-JIS y GBK mediante `TagRep.decode(bytes, codec)`.
- Ejecución dual WebGPU y WebAssembly: `TagRep.repairGPU(input)` usa WebGPU; `TagRep.repair(input)` ejecuta de forma síncrona en WASM.
- Modelo compacto embebido de 192 KiB (unigramas y bigramas) para importaciones pequeñas donde el coste de inicializar GPU supera el de inferencia.
- Procesamiento por lotes síncrono en WASM para importaciones pequeñas.
- Integración con reproductores de navegador mediante atajo de teclado (Alt+Shift+M / Option+Shift+M) para seleccionar los pesos completos.
- Validación de integridad SHA-256 del archivo de pesos.
- Sin llamadas de red, sin dependencias externas y sin acceso de escritura a archivos de audio.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generación de texto libre.

## Casos de uso

- Reparación de bibliotecas musicales locales en el navegador: el usuario carga un archivo `.tr4` y pasa rutas o etiquetas corruptas; el modelo devuelve un registro JSON limpio sin subir datos a ningún servidor, adecuado para bibliotecas personales con privacidad estricta.
- Corrección de codificaciones heredadas: archivos con etiquetas en CP437, Shift-JIS o GBK se reparan indicando el códec conocido a `TagRep.decode`, lo que evita la detección heurística y mejora la precisión en importaciones japonesas o de sistemas DOS.
- Integración en reproductores web: los reproductores listados (8-bit-vinyl-player, ipod, vinyl-shelf, etc.) incorporan el modelo para mostrar metadatos correctos al importar archivos locales, usando WASM para importaciones pequeñas y GPU para lotes grandes.
- Enriquecimiento de metadatos en pipelines de catalogación: herramientas de gestión musical pueden llamar a `TagRep.repair` de forma síncrona para normalizar registros antes de persistirlos en una base de datos.
- Limpieza de nombres de archivo mal formados: el modelo infiere divisiones plausibles de ruta (artista/álbum/pista/título) y aplica reglas de precedencia para producir un registro coherente.
- Procesamiento por lotes en el cliente: con WebGPU, `repairGPU` permite reparar grandes importaciones en el navegador sin coste de servidor, con fallback a WASM si el adaptador GPU falla.
- Aplicaciones de escritorio Electron o WebView: el runtime es un script clásico sin dependencias, por lo que puede embeberse en aplicaciones de escritorio basadas en web.

## Benchmarks y rendimiento

Evaluación sobre las filas 6.100.001–6.200.000 del snapshot. Para cada códec se codificaron los primeros 1.000 títulos de grabación no ASCII elegibles, se interpretaron como Latin-1 y se repararon; también se probó cada contraparte limpia. Recuentos de coincidencia exacta de cadena sobre 1.000 por columna.

| Códec de origen | Full reparado | Full limpio preservado | Compact reparado | Compact limpio preservado |
|---|---:|---:|---:|---:|
| CP437 | 935 | 999 | 919 | 998 |
| Shift-JIS | 942 | 1.000 | 941 | 999 |
| GBK | 968 | 1.000 | 963 | 999 |

## Requisitos de hardware

- Almacenamiento: el kit completo (pesos y JavaScript) ocupa 100.939.973 bytes; el modelo compacto embebido son 192 KiB.
- VRAM: no disponible de forma explícita; la memoria en tiempo de ejecución es superior al tamaño de los pesos, especialmente al copiar pesos a la GPU.
- GPU: cualquier adaptador compatible con WebGPU; el runtime cae a WebAssembly si el adaptador o el dispositivo fallan.
- CPU: ejecución WASM síncrona viable para importaciones pequeñas; no se especifican requisitos mínimos.
- Cabe en cualquier equipo de consumo con navegador moderno con soporte WebGPU o WASM.
- Despliegue: script clásico `tag-rep.js` cargado en el navegador; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables).
- Latencia y throughput: no disponibles; la model card indica que para importaciones pequeñas el coste de inicializar GPU puede superar el de inferencia en WASM.

## Comparativa con modelos similares

No se han identificado en la información proporcionada modelos comparables de la misma categoría (reparación de metadatos musicales con modelo estadístico de n-gramas en navegador). Herramientas como MusicBrainz Picard o beets abordan la reparación de etiquetas, pero son aplicaciones de escritorio con lógica basada en bases de datos y no modelos estadísticos embebidos en navegador; no se dispone de datos de rendimiento comparables en la información disponible.

| Modelo | Parámetros | Contexto | Licencia | Despliegue |
|---|---|---|---|---|
| Tag-rep-0.2B | 201.326.592 ranuras (63.643.075 no nulas) | no aplica | Apache 2.0 | Navegador (WebGPU/WASM) |
| MusicBrainz Picard | no aplica | no aplica | GPL | Escritorio |
| beets | no aplica | no aplica | MIT | CLI/escritorio |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto libre, no razona, no soporta tool calling ni agentes.
- Solo procesa campos de etiqueta; debe pasarse la salida de un lector de ID3, Vorbis, MP4 u otro contenedor, no el flujo de audio completo.
- La reparación puede ser incierta; la model card recomienda conservar el archivo original y revisar las reparaciones dudosas.
- El modelo compacto embebido rinde peor que los pesos completos (por ejemplo, 919 frente a 935 en CP437).
- El entrenamiento usó solo los primeros seis millones de registros del snapshot; el archivo remoto completo no se necesitó ni se verificó, lo que puede limitar la cobertura.
- Solo se usaron nombres de datos canónicos CC0 de MusicBrainz; no se incluyeron etiquetas suplementarias ni archivos de música reales.
- Riesgo de sesgo derivado de la distribución de MusicBrainz, que puede sobrerrepresentar ciertos géneros, regiones o convenciones de nomenclatura.
- La licencia Apache 2.0 permite uso comercial, pero el formato de pesos `.tr4` y el runtime son específicos del proyecto.
- La integración con Spotify cubre solo importaciones locales; el streaming requiere conexión.
- No se declaran idiomas soportados de forma explícita más allá de la etiqueta "multilingual" y los códecs tratados.

## Enlaces

- Hugging Face: https://huggingface.co/Lucasgitguy-co/Tag-rep-0.2B
- Pesos: https://huggingface.co/Lucasgitguy-co/Tag-rep-0.2B/resolve/main/tag-rep.tr4
- Kit offline: https://github.com/Gitguy268/Tag-rep-0.2B/releases/download/v1.0.0/Tag-rep-0.2B.zip
- Código fuente: https://github.com/Gitguy268/Tag-rep-0.2B
- Snapshot MusicBrainz: https://data.metabrainz.org/pub/musicbrainz/canonical_data/musicbrainz-canonical-dump-20261203-080003/
- Datos canónicos CC0: https://musicbrainz.org/doc/Canonical_MusicBrainz_data
- Integración 8-bit-vinyl-player: https://github.com/Gitguy268/8-bit-vinyl-player/tree/feat/tag-rep-0.2b
- Integración 8bit-player: https://github.com/Gitguy268/8bit-player/tree/feat/tag-rep-0.2b
- Integración Vinyl-Player: https://github.com/Gitguy268/Vinyl-Player/tree/feat/tag-rep-0.2b
- Integración ipod: https://github.com/Gitguy268/ipod/tree/feat/tag-rep-0.2b
- Integración realistic-vinyl-player: https://github.com/Gitguy268/realistic-vinyl-player/tree/feat/tag-rep-0.2b
- Integración stem-player: https://github.com/Gitguy268/stem-player/tree/feat/tag-rep-0.2b
- Integración ultra-realistic-cassette-deck: https://github.com/Gitguy268/ultra-realistic-cassette-deck/tree/feat/tag-rep-0.2b
- Integración ultra-realistic-vinyl-player: https://github.com/Gitguy268/ultra-realistic-vinyl-player/tree/feat/tag-rep-0.2b
- Integración vinyl-player-for-spotify: https://github.com/Gitguy268/vinyl-player-for-spotify/tree/feat/tag-rep-0.2b
- Integración vinyl-shelf: https://github.com/Gitguy268/vinyl-shelf/tree/feat/tag-rep-0.2b

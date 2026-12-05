# CommandPrompt/motion-pictures-15.llm

## Resumen

CommandPrompt/motion-pictures-15.llm es un repositorio alojado en Hugging Face que, pese a su identificador y a la etiqueta de librería `ae-llm`, no contiene un modelo de lenguaje en el sentido convencional. La model card lo describe como una pieza de un sistema propio de "motion pictures" 9:16: incluye un vídeo (`film15.mp4`, 67,0 s, 1080x1920, 30/1 fps, con audio), un `manifest.json` con esquema `ae.motion_picture/0.1`, subtítulos en castellano e inglés (`captions.es.vtt`, `captions.en.vtt`) y un registro de recibos (`ledger.jsonl`) con operaciones PROPOSE y SEAL atribuidas a HUMAN://ROOT.

El artefacto se presenta como parte de un "llm-store" y de un espacio denominado æ-space, con visualización a través de un reproductor llamado Plæyr. No se documentan arquitectura de red neuronal, parámetros, contexto, tokenizador ni datos de entrenamiento. El tamaño del repositorio es de 0,0 GB según la información de Hugging Face, lo que resulta coherente con un contenido fundamentalmente audiovisual y de metadatos más que con pesos de un modelo.

Por tanto, esta ficha describe lo que el repositorio declara ser y advierte de que no es evaluable como modelo de lenguaje: no hay pesos, no hay benchmarks, no hay licencia declarada y no hay idiomas soportados más allá de los subtítulos ES/EN del vídeo. Su relevancia actual es la de un experimento de publicación de artefactos multimedia con trazabilidad criptográfica (hashes sha256 y un ledger de recibos), no la de un modelo para desarrolladores o investigadores que necesiten inferencia de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio no contiene pesos de un modelo de lenguaje; es un artefacto multimedia con manifiesto) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible como modelo; el contenido incluye subtítulos en ES y EN |
| Licencia | no disponible |
| Formato de pesos | no disponible; el repositorio contiene `film15.mp4`, `manifest.json`, `captions.es.vtt`, `captions.en.vtt` y `ledger.jsonl` |
| Libreria declarada | ae-llm |
| Tamano del repositorio | 0,0 GB |
| Esquema del manifiesto | ae.motion_picture/0.1 |
| Duracion del video | 67,0 s |
| Resolucion y fps | 1080x1920, 30/1 fps, con audio |
| Hash sha256 de `film15.mp4` | 8f74a06da2528f1addcd22410fadf4afafbd5cee1ac2f302b8e36998fc586780 |

## Arquitectura y entrenamiento

No se describe ninguna arquitectura de red neuronal, ni transformer, ni MoE, ni SSM, ni híbrida. El repositorio no contiene pesos, tokenizador, configuración de modelo ni ficheros de entrenamiento. La única estructura técnica documentada es el manifiesto `manifest.json` con esquema `ae.motion_picture/0.1`, que actúa como descriptor del artefacto audiovisual.

El mecanismo de integridad y trazabilidad sí está detallado: se aporta el sha256 del vídeo, la duración medida con ffprobe y un fichero `ledger.jsonl` con operaciones PROPOSE y SEAL de HUMAN://ROOT, incluida su frase textual, más un RECEIPT generado tras volver a descargar del Hub. La model card indica explícitamente que esta carpeta no es un paquete `.llm` firmado (esa condición la tiene la película 17) y que no se ha medido la reproducción en iPhone ni en navegador. No hay información sobre datos de entrenamiento, número de tokens, composición del dataset ni técnicas de alineación como RLHF o DPO.

## Capacidades

- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas ni visión por parte de un modelo.
- El repositorio entrega un vídeo vertical 9:16 de 67,0 s a 1080x1920 y 30 fps con audio.
- Incluye subtítulos en castellano e inglés en formato WebVTT (`captions.es.vtt`, `captions.en.vtt`).
- Proporciona un manifiesto estructurado (`manifest.json`, esquema `ae.motion_picture/0.1`) para describir el artefacto.
- Ofrece verificación de integridad mediante sha256 del fichero de vídeo.
- Incluye un registro de recibos (`ledger.jsonl`) con operaciones PROPOSE y SEAL y la frase textual de HUMAN://ROOT.
- No se declara soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se declara modo thinking, visión artificial, audio de entrada ni otras capacidades de modelo.

## Casos de uso

- Verificación de integridad de artefactos multimedia: un pipeline puede descargar `film15.mp4` y comprobar que su sha256 coincide con `8f74a06da2528f1addcd22410fadf4afafbd5cee1ac2f302b8e36998fc586780` antes de publicarlo o archivarlo.
- Publicación de vídeo vertical con subtítulos: el par de ficheros `captions.es.vtt` y `captions.en.vtt` permite distribuir la pieza en plataformas 9:16 con accesibilidad en castellano e inglés.
- Reproducción en un visor propio: la URL de Plæyr dentro del æ-space permite incrustar el vídeo apuntando al fichero resuelto del Hub, útil para demos o revisiones internas.
- Auditoría de procedencia: el `ledger.jsonl` con PROPOSE, SEAL y RECEIPT sirve para reconstruir quién autorizó la publicación y cuándo se volvió a descargar el artefacto.
- Catalogación en un "llm-store" experimental: el manifiesto `ae.motion_picture/0.1` puede consumirse desde herramientas que indexen artefactos por esquema y no por pesos de modelo.
- Pruebas de formato de paquete: dado que la model card distingue esta carpeta de un paquete `.llm` firmado, puede usarse como caso de comparación frente a la película 17 para validar herramientas de firma y verificación.
- Medición de metadatos con ffprobe: la duración, resolución y fps declarados permiten comprobar la coherencia entre el manifiesto y el fichero real en tareas de control de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No aplica VRAM para inferencia de un modelo de lenguaje: el repositorio no contiene pesos.
- Para reproducir el vídeo basta con un reproductor capaz de decodificar H.264/MP4 a 1080x1920 y 30 fps; no se especifica el códec exacto en la información disponible.
- No se indican GPU recomendadas (A100, H100, RTX 4090 u otras) porque no hay carga de inferencia de modelo.
- No cabe plantear despliegue con vLLM, llama.cpp, Ollama o TGI: no hay ficheros de pesos ni configuración de modelo.
- Latencia y throughput no disponibles; la model card señala que no se ha medido la reproducción en iPhone ni en navegador.
- El tamaño del repositorio es de 0,0 GB según Hugging Face, por lo que el almacenamiento necesario es mínimo.

## Comparativa con modelos similares

No disponible. No se conocen modelos comparables en la información proporcionada, y el artefacto no es un modelo de lenguaje sino una pieza audiovisual con manifiesto y ledger. La única referencia interna es la "película 17", mencionada en la model card como el paquete `.llm` firmado, de la que no se aportan especificaciones.

## Limitaciones y advertencias

- No es un modelo de lenguaje utilizable: no hay pesos, tokenizador, configuración ni pipeline declarado.
- La licencia no está disponible, por lo que no puede confirmarse el uso comercial del vídeo, los subtítulos ni los metadatos.
- No se declaran idiomas soportados como modelo; solo constan subtítulos ES/EN del vídeo.
- La model card advierte de que no se ha medido la reproducción en iPhone ni en navegador, lo que deja sin verificar la compatibilidad real del visor.
- El repositorio no es un paquete `.llm` firmado; la propia model card lo aclara y remite a la película 17 para ese formato.
- El ledger incluye operaciones atribuidas a HUMAN://ROOT con su frase textual; su validez depende de un esquema no documentado en esta información.
- Riesgo de confusión por el identificador y la etiqueta `ae-llm`: herramientas que esperen un modelo de lenguaje fallarán al cargarlo.
- No hay información sobre sesgos, alucinación ni restricciones de producción porque no hay modelo generativo implicado.
- Creado y actualizado el 2026-12-05 con 0 descargas y 0 likes: sin validación por parte de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/CommandPrompt/motion-pictures-15.llm
- Visor Plæyr dentro del æ-space: https://commandprompt-plaeyr.static.hf.space/?v=https://huggingface.co/CommandPrompt/motion-pictures-15.llm/resolve/main/film15.mp4&ae

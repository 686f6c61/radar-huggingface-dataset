# Helsinki-NLP/marmot-16B-270M

## Resumen

Marmot-16B-270M es un modelo de traducción automática multilingüe desarrollado por el grupo Helsinki-NLP (Universidad de Helsinki), el mismo equipo detrás de la familia OPUS-MT. Se distribuye como un modelo modular de tipo Mammoth en el que los componentes (embeddings de idioma, pilas de capas del encoder y del decoder) se almacenan por separado y se ensamblan bajo demanda según la dirección de traducción solicitada. Cubre 74 idiomas de origen y 81 de destino, con 1286 direcciones entrenadas explícitamente y hasta 4640 direcciones adicionales en modo zero-shot.

La arquitectura es un transformer encoder-decoder clásico de 6 capas en cada lado y dimensión 1024, orientado exclusivamente a traducción. Su interés práctico radica en la modularidad: en lugar de descargar un checkpoint monolítico por par de idiomas, se descargan solo los componentes que intervienen en la dirección elegida, lo que reduce el coste de almacenamiento y permite servir muchas direcciones desde una única carpeta local. El repositorio completo ocupa 33,7 GB, pero el uso típico por dirección es una fracción de ese tamaño.

El modelo se integra con la librería `transformers` y también con el paquete propio `mammoth-nlp`, que ofrece descarga selectiva, servidor HTTP compatible con la API de OPUS-MT y una interfaz web. Es relevante para equipos que necesitan traducción multilingüe de amplia cobertura sin depender de servicios en la nube ni de un checkpoint por par.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder modular (Mammoth), 6 capas encoder + 6 capas decoder, dimensión 1024 |
| Parametros totales | no disponible (el nombre sugiere 16B en el conjunto modular; no confirmado en la información) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | 74 de origen y 81 de destino (afr, ara, aze, bel, ben, bos, bul, cat, ceb, ces, cym, dan, deu, ell, eng, epo, est, eus, fas, fin, fra, gle, glg, hbs, heb, hin, hrv, hun, hye, ind, isl, ita, jav, jpn, kat, kaz, kor, lav, lit, ltz, mal, mar, mkd, mlt, mon, msa, mya, nld, nno, nob, nor, pol, por, ron, rus, slk, slv, spa, sqi, srp, swa, swe, tam, tat, tel, tgl, tha, tur, ukr, urd, uzb, vie, zho) |
| Licencia | no disponible |
| Formato de pesos | safetensors (componentes separados por idioma y por pila de capas) |

## Arquitectura y entrenamiento

El modelo sigue la propuesta Mammoth: un transformer encoder-decoder estándar (6+6 capas, dimensión 1024) cuyos componentes se factorizan en piezas reutilizables. Cada idioma aporta su propio embedding y su propia pila de capas, de modo que una dirección de traducción se construye ensamblando el encoder del idioma de origen y el decoder del idioma de destino. Esto permite cubrir 1286 direcciones entrenadas compartiendo pesos entre pares que comparten componentes, y habilita direcciones zero-shot combinando un encoder y un decoder que nunca se entrenaron juntos.

No se detalla en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO; al tratarse de un modelo de traducción puro, lo habitual en esta familia es entrenamiento supervisado sobre corpus paralelos, pero no se confirma aquí. La innovación destacable es la modularidad de almacenamiento y descarga selectiva: el repositorio contiene cada componente una sola vez aunque muchas direcciones lo compartan, y las herramientas (`mammoth_download`, `model_downloader.py`) permiten traer solo lo necesario para las direcciones de interés, acumulando descargas en la misma carpeta.

## Capacidades

- Traducción automática entre 74 idiomas de origen y 81 de destino.
- 1286 direcciones entrenadas explícitamente mediante `--task <src>-<tgt>`.
- Direcciones zero-shot para cualquier combinación origen-destino no entrenada (4640 adicionales), con calidad variable según el par.
- Selección explícita de pilas de capas (`--encoder`, `--decoder`) para control fino del ensamblado.
- Traducción por frases sueltas (`--sentences`) o por fichero con un segmento por línea (`--input-file`, admite `.gz`).
- Servidor HTTP local compatible con la API de OPUS-MT (`/api/translate`, `/api/tasks`).
- Interfaz web local que lista todas las direcciones e indica cuáles están descargadas y cargadas.
- No se documentan capacidades de tool calling, agentes, visión ni audio; es un modelo especializado en traducción.

## Casos de uso

- Traducción de documentación técnica multilingüe: se puede procesar un fichero con un segmento por línea mediante `mammoth_serve --src in.txt --output out.txt`, aprovechando la cobertura de 74 idiomas de origen para mantener una única tubería de localización.
- Servicio interno de traducción por HTTP: desplegando `mammoth_serve` se expone una API compatible con OPUS-MT en `http://127.0.0.1:8888/api/translate`, lo que permite sustituir un servicio OPUS-MT existente sin cambiar los clientes.
- Traducción bajo demanda en aplicaciones de escritorio: la descarga selectiva por dirección (`mammoth_download --src afr --tgt ara`) permite empaquetar solo los pares necesarios y reducir el tamaño distribuido frente al repositorio completo de 33,7 GB.
- Procesamiento por lotes de corpus paralelos: el modo `--input-file` con soporte de `.gz` facilita traducir grandes volúmenes de texto comprimido en pipelines de datos sin cargar el modelo en memoria más de una vez.
- Cobertura de idiomas de bajos recursos: al compartir componentes entre direcciones, pares como `ceb`, `jav`, `tgl` o `swa` pueden servirse desde la misma instalación que los pares mayoritarios, útil en proyectos de inclusión lingüística.
- Exploración de pares no entrenados: para idiomas sin dirección entrenada se puede recurrir al modo zero-shot (`--src X --tgt Y`) y validar la salida antes de integrarla en producción, dado que la calidad varía.
- Investigación en traducción modular: la posibilidad de fijar explícitamente pilas de encoder y decoder permite experimentar con combinaciones de componentes y analizar el comportamiento del ensamblado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio completo ocupa 33,7 GB, pero el consumo real depende de los componentes ensamblados por dirección, que no se detallan.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; al no conocerse el tamaño efectivo del modelo ensamblado ni las cuantizaciones disponibles, no se puede garantizar que quepa en tarjetas como RTX 4090.
- Opciones de despliegue: `transformers` + PyTorch (código incluido en el repo), paquete `mammoth-nlp` con `mammoth_download` y `mammoth_serve`, servidor HTTP compatible con OPUS-MT e interfaz web local.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| Helsinki-NLP/marmot-16B-270M | no disponible (modular) | no disponible | 74 origen / 81 destino | no disponible | Transformer modular Mammoth, 1286 direcciones |
| Familia OPUS-MT (Helsinki-NLP) | variable por par | no disponible | amplia cobertura por pares | generalmente abierta, varía por modelo | Un checkpoint por dirección, API compatible |
| NLLB-200 (Meta) | 600M a 54B | 512 tokens | 200 idiomas | CC-BY-NC en la mayoría de variantes | Modelo único multilingüe |

La comparación cuantitativa con OPUS-MT y NLLB-200 no está disponible en la información proporcionada; los datos de la fila de NLLB se incluyen como referencia de categoría y deben verificarse en sus respectivas fichas.

## Limitaciones y advertencias

- La calidad de las direcciones zero-shot (pares no entrenados) varía y debe validarse antes de usarse en producción; la propia model card lo advierte.
- Solo se pueden cargar combinaciones de pilas de capas que alguna dirección entrenada haya utilizado; no vale cualquier combinación arbitraria.
- No se especifica la licencia, por lo que no se puede confirmar el uso comercial sin consultar al autor.
- No se documentan sesgos conocidos, riesgo de alucinación ni limitaciones de contexto o idioma más allá de la advertencia sobre zero-shot.
- El repositorio completo pesa 33,7 GB; conviene usar la descarga selectiva para evitar almacenamiento innecesario.
- No se dispone de información sobre cuantizaciones, por lo que el despliegue en hardware limitado requiere evaluación previa.
- Al ser un modelo exclusivamente de traducción, no debe esperarse soporte de tool calling, agentes ni modalidades adicionales.

## Enlaces

- Hugging Face: https://huggingface.co/Helsinki-NLP/marmot-16B-270M
- Repositorio del paquete Mammoth: https://github.com/Helsinki-NLP/mammoth
- Documentación del servidor Mammoth: https://helsinki-nlp.github.io/mammoth/serving.html
- Repositorio OPUS-MT: https://github.com/Helsinki-NLP/Opus-MT

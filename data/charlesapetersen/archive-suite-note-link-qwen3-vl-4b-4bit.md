# charlesapetersen/archive-suite-note-link-qwen3-vl-4b-4bit

## Resumen

El modelo `archive-suite-note-link-qwen3-vl-4b-4bit` es un ajuste fino del modelo multimodal Qwen3-VL-4B-Instruct de Alibaba, publicado por el usuario charlesapetersen. Su proposito es muy concreto: localizar en imagenes de paginas escaneadas a 300 DPI las marcas de referencia de notas al pie y notas finales (digitos y simbolos como `*`, `†`, `‡`), devolviendo coordenadas normalizadas en el rango `[0, 1000]`. Se concibe como detector local de respaldo dentro de la aplicacion Archive Processor (Archive Suite), para recuperar marcas que Apple Vision no detecta.

El ajuste se hizo con LoRA solo sobre el componente de lenguaje (LLM) del modelo base, fusionando 252 tensores y convirtiendo el resultado a cuantizacion afin de 4 bits en formato MLX, con un peso en disco de 3,11 GB. El entrenamiento uso 2.415 tiras de pagina verificadas de 66 obras (1.900 cajas de marca y 799 negativos duros) durante 3 epocas.

Es relevante para quien trabaje en digitalizacion de archivos y patrimonio documental, porque aborda un subproblema muy especifico del analisis de layout (el enlazado de notas) con un modelo pequeno y ejecutable en local, y porque publica una evaluacion bastante detallada sobre conjuntos sellados de libros no vistos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3-VL), vision-lenguaje; ajuste LoRA solo en el LLM |
| Parametros totales | 4.437.815.808 (4,44 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits afin MLX (`q_group_size=64`); pesos en 3,11 GB / 2,895 GiB |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); repositorio de 3,1 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-VL-4B-Instruct (revision `ebb281ec70b05090aa6165b016eac8ec08e71b17`), un transformer multimodal que procesa imagen y texto. El ajuste fino se aplico como LoRA unicamente sobre el LLM, fusionando 252 tensores, y se entreno durante 3 epocas sobre 2.415 tiras de pagina a 300 DPI verificadas, procedentes de 66 obras, con 1.900 cajas de marca y 799 negativos duros. Posteriormente se fusiono y convirtio a cuantizacion afin de 4 bits para MLX.

La salida se expresa en coordenadas normalizadas `[0, 1000]` con la convencion `qwen3_norm1000`, `patch_size=16`, `min_pixels=3136` y `max_pixels=500192`, y con el modo de razonamiento desactivado (`enable_thinking=False`, es decir, sin etiquetas think). El autor declara que no se incluyen imagenes ni texto de las paginas en los pesos, lo que reduce el riesgo de fuga de contenido documental.

## Capacidades

- Localizacion de marcas de referencia de notas al pie y notas finales (digitos y simbolos tipograficos) sobre tiras de pagina a 300 DPI.
- Salida de coordenadas normalizadas en el rango `[0, 1000]` para cada marca detectada.
- Deteccion como respaldo local de marcas no encontradas por Apple Vision.
- Procesamiento imagen-texto conversacional (pipeline `image-text-to-text`).
- Capacidad de discriminacion de negativos duros (paginas sin marcas) entrenada explicitamente.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, audio ni modo de razonamiento activado.

## Casos de uso

- Digitalizacion de fondos bibliograficos antiguos: el modelo localiza marcas de nota al pie en tiras de pagina escaneadas a 300 DPI y devuelve coordenadas que un pipeline posterior usa para enlazar la nota con su definicion.
- Recuperacion de referencias perdidas por OCR o vision: se emplea como detector de respaldo cuando Apple Vision no detecta una marca, reduciendo omisiones en el proceso de enlazado.
- Enlazado de notas finales en libros con aparato critico complejo: las coordenadas normalizadas permiten mapear la marca del cuerpo del texto con la definicion de nota final en otra seccion del volumen.
- Control de calidad en pipelines de digitalizacion: las paginas sin marcas se usan como control para verificar que el modelo no genera falsos positivos (el autor reporta 0/66 falsos positivos en paginas de control).
- Procesamiento local con requisitos de privacidad: al ejecutarse en MLX con 3,11 GB de pesos y un pico de memoria fisica de 5,082 GB, cabe en equipos Apple Silicon y evita enviar imagenes de documentos a servicios externos.
- Investigacion en analisis de layout documental: sirve como punto de partida o referencia para experimentos de deteccion de marcas tipograficas y enlazado de notas con modelos pequenos.
- Archivado de prensa y revistas: la deteccion de simbolos como `*`, `†` y `‡` cubre convenciones habituales en publicaciones periodicas digitalizadas.

## Benchmarks y rendimiento

| Conjunto de evaluacion | Metrica | Resultado |
|---|---|---|
| Validacion en libros no vistos (177 tiras) | F1 de centro | 0,9464 |
| Validacion en libros no vistos (177 tiras) | Recall | 106/116 |
| Validacion en libros no vistos (177 tiras) | Precision | 98,15 % |
| Validacion en libros no vistos (177 tiras) | Falsos positivos en negativos duros | 0/72 |
| Validacion en libros no vistos (177 tiras) | Error mediano | 0,212 x 0,204 pt |
| Diagnostico de 2 libros (MLX 4 bits + teselado Tier B3) | Enlaces exactos | 87/98 (88,8 %) |
| Diagnostico de 2 libros | Centros de cuerpo correctos | 98/98 |
| Diagnostico de 2 libros | Enlaces erroneos | 0/87 |
| Panel sellado de 8 libros (307 referencias, 66 paginas de control, 3.361 paginas) | Localizacion estricta cuerpo-marca | 134/307 (43,6 %) -> 228/307 (74,3 %), +30,6 pp |
| Panel sellado de 8 libros | Subconjunto de 7 libros no tabulares | 210/223 (94,2 %) |
| Panel sellado de 8 libros | Enlaces erroneos anadidos por el VLM | 0/32 |
| Panel sellado de 8 libros | Duplicados | 0 |
| Panel sellado de 8 libros | Falsos positivos en paginas de control | 0/66 |
| Panel sellado de 8 libros | Cobertura agrupada de enlace exacto | 95/307 (30,94 %) |
| Panel sellado de 8 libros | Pico de memoria fisica del proceso | 5,082 GB (4,733 GiB) |

## Requisitos de hardware

- VRAM/memoria unificada: los pesos ocupan 3,11 GB en disco (2,895 GiB); el autor reporta un pico de memoria fisica de 5,082 GB durante la inferencia con teselado.
- Plataforma: el modelo esta publicado en formato MLX, por lo que esta pensado para equipos Apple Silicon (M1/M2/M3/M4 y superiores) con memoria unificada suficiente.
- GPU dedicadas: no se documenta soporte para CUDA en la informacion disponible; el formato MLX no es directamente compatible con A100, H100 ni RTX 4090 sin conversion.
- GPU de consumo: cabe en equipos Apple Silicon de gama consumer con al menos 8 GB de memoria unificada; para otras GPUs de consumo haria falta convertir los pesos a otro formato.
- Despliegue: libreria MLX; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| archive-suite-note-link-qwen3-vl-4b-4bit | 4,44 mil millones | no disponible | Deteccion de marcas de nota al pie/final en imagenes | Apache 2.0 | Hugging Face, formato MLX |
| Qwen/Qwen3-VL-4B-Instruct | 4 mil millones (aprox.) | no disponible | Vision-lenguaje general | Apache 2.0 | Hugging Face |
| Otros detectores de layout documental | no disponible | no disponible | Analisis de layout general | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado en un unico subproblema (localizacion de marcas de nota); no es un modelo de proposito general y su rendimiento fuera de ese dominio no esta evaluado.
- La cobertura agrupada de enlace exacto en el panel sellado fue del 30,94 %, limitada por el analisis posterior de definiciones de nota en `PrintedNoteLinks.swift`, no por el modelo en si.
- El rendimiento cae en libros con contenido tabular: en el subconjunto de 7 libros no tabulares la localizacion alcanza el 94,2 %, frente al 74,3 % global.
- El formato MLX limita el despliegue a entornos Apple; no se documenta compatibilidad con CUDA ni con motores de inferencia habituales como vLLM o TGI.
- No se documentan los idiomas soportados ni sesgos conocidos; al derivar de Qwen3-VL, podria heredar sesgos del modelo base.
- Riesgo de alucinacion no evaluado de forma especifica; el autor reporta 0 enlaces erroneos anadidos en el panel sellado, pero no se cubren otros escenarios.
- El modelo se publica con 0 descargas y 0 likes, por lo que no hay validacion independiente de la comunidad.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3-VL-4B-Instruct.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/charlesapetersen/archive-suite-note-link-qwen3-vl-4b-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Documentacion de metodologia citada por el autor: `ArchiveProcessor/segbench-results/note-link-vlm-localize.md` (repositorio Archive Suite, no se proporciona URL directa)

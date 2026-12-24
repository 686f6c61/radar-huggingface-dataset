# litteraturbanken/fenrir-ocr

## Resumen

Fenrir OCR es un sistema de reconocimiento óptico de caracteres para paginas escaneadas de impresos suecos de los siglos XVII a principios del XX, tanto en tipo fraktur (letra gotica) como en tipo romano. Lo desarrolla Litteraturbanken (el Banco de Literatura Sueco) y se distribuye como un adaptador LoRA sobre el modelo multimodal Swe19centOCR-8B (a su vez ajustado a partir de Qwen3-VL-8B-Instruct de Alibaba Cloud), con el modelo base congelado en cuantizacion de 4 bits y convertido al formato MLX de Apple.

El sistema combina el adaptador con un lector (`read.py`) que observa cada pagina varias veces y fusiona los resultados para reducir errores. Sobre 75 paginas de referencia alcanza un error de caracteres del 1,80 % en fraktur y del 0,26 % en tipo romano, con tiempos de 50-90 segundos por pagina (unos 15 segundos en modo `--fast`) en un Apple M5 Pro. Es relevante porque el OCR de fraktur historico sueco presenta tasas de error notoriamente altas en las herramientas habituales y porque este sistema funciona en local sobre Apple Silicon sin enviar material a servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo vision-lenguaje basado en Qwen3-VL-8B-Instruct (transformer multimodal) con adaptador LoRA de rango 16; inferencia mediante libreria MLX |
| Parametros totales | 8B (modelo base Swe19centOCR-8B; el adaptador anade un conjunto reducido de parametros LoRA de rango 16) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (modelo base congelado en 4 bits, formato MLX); no se documentan otras variantes |
| Idiomas soportados | sueco (sv) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX; el adaptador se distribuye como `adapter.safetensors` y el base en el directorio `base/`; tamano del repositorio 5,8 GB |

## Arquitectura y entrenamiento

El sistema parte de un modelo vision-lenguaje de 8.000 millones de parametros (Qwen3-VL-8B-Instruct, fine-tuneado por J0hanski como Swe19centOCR-8B) congelado en cuantizacion de 4 bits. Sobre el se entrenó un adaptador LoRA de rango 16 aplicado a las proyecciones query y value de todas las capas de lenguaje, al fusionador visual (visual merger) y a los seis ultimos bloques de vision. El entrenamiento se realizó en ocho etapas con un total de 5.491 pasos; la ultima etapa empleó 1.449 paginas de 65 obras, de las cuales 1.401 estan en el conjunto de datos publicado.

Los datos de entrenamiento son transcripciones generadas mayoritariamente por modelos de IA (Claude Opus y Claude Sonnet de Anthropic, y Codex de OpenAI); las lineas en las que los modelos discreparon y no se pudieron dirimir quedaron excluidas. Las primeras etapas usaron el corpus Svensk fraktur 1626-1816 de Språkbanken Text (CC BY 4.0). Ademas del adaptador, el repositorio incluye un lector que procesa cada pagina en varias lecturas y las combina por consenso, estrategia que mejora los resultados frente a una unica lectura.

## Capacidades

- Reconocimiento de texto (imagen a texto) en paginas escaneadas de impresos suecos de 1600 a principios de 1900.
- Manejo conjunto de tipografia fraktur (blackletter) y romana en el mismo modelo.
- Estrategia de lectura multiple con fusion de resultados por pagina para reducir el error de caracteres.
- Salida exclusivamente textual, sin coordenadas ni cajas delimitadoras de palabras o lineas.
- Procesamiento local en equipos con Apple Silicon mediante MLX, sin dependencia de servicios externos.
- Modo rapido (`--fast`) con una lectura por pagina, que reduce el tiempo de procesamiento a costa de mayor tasa de error.
- No consta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni otras modalidades (audio, video).

## Casos de uso

- Digitalizacion masiva de fondos bibliograficos: procesar paginas de libros escaneados del XVII al XX y generar transcripciones alineadas con las imagenes para catalogos de bibliotecas digitales. Es adecuado por su bajo error en ambos tipos tipograficos y su funcionamiento local.
- Investigacion literaria e historica en lengua sueca: obtener texto de ediciones historicas en fraktur para busqueda a texto completo y analisis linguistico sin depender de OCR generico, que en fraktur tiene tasas de error muy superiores.
- Flujos de metadatos de biblioteca: integrar `read.py` en un pipeline que recorre carpetas de imagenes y escribe archivos `.txt` por pagina, apropiado porque el lector ya automatiza el proceso y los checksums (`SHA256SUMS`) permiten verificar la integridad de los pesos.
- Prototipado e investigacion en entrenamiento de adaptadores: el repositorio documenta etapas, pasos y composicion de datos, lo que sirve como referencia reproducible para adaptar un modelo vision-lenguaje cuantizado a dominio historico con LoRA.
- Revision asistida de digitalizaciones: usar el modo `--fast` (unos 15 segundos por pagina en un M5 Pro) como primera pasada sobre lotes grandes y releer con la configuracion completa solo las paginas marcadas por un revisor humano.
- Portales de acceso publico a fondos historicos: servir transcripciones generadas localmente en un entorno institucional con datos que no pueden salir a la nube, dado que el modelo se distribuye bajo Apache 2.0 y no requiere servicios externos.
- Preservacion de la ortografia historica: el sistema respeta mayusculas, puntuacion y guiones y normaliza la s larga (ſ) a s, lo que resulta util cuando se busca un texto legible mas que un facsimil diplomatico.

## Benchmarks y rendimiento

Tasa de error de caracteres (CER) sobre las 75 paginas de referencia del conjunto `fenrir-ocr-data`. Menor es mejor.

| Sistema | Fraktur (25 paginas, 6 libros) | Romano (50 paginas, 20 libros) |
|---|---:|---:|
| Fenrir | 1,80 % | 0,26 % |
| Fenrir, `--fast` | 2,18 % | 0,47 % |
| Kraken svensk-fraktur | 5,00 % | 4,17 % |
| Swe19centOCR-8B (Q4_K_M, una lectura por pagina) | 7,47 % | 0,99 % |

Notas del autor sobre la medicion: ningun libro ni autor del banco de pruebas aparece en los datos de entrenamiento; se compararon muchas versiones de Fenrir en esas paginas, por lo que sus cifras propias son algo optimistas. En otros dos conjuntos de paginas en fraktur el error fue del 2,04 % (10 paginas de 7 libros) y del 1,44 % (10 paginas de 10 libros), con textos de referencia revisados por IA y no publicados. En la metrica, la s larga (ſ) cuenta como s y las secuencias de espacios y saltos de linea cuentan como un solo espacio; se penalizan la ortografia, las mayusculas, la puntuacion y los guiones.

## Requisitos de hardware

- Equipo: Mac con Apple Silicon, aproximadamente 7 GB de memoria libre; no se ha probado en otros Macs.
- VRAM/unified memory estimada: no disponible como cifra exacta; el autor indica unos 7 GB de memoria libre necesarios.
- GPU recomendadas: Apple Silicon (inferencia MLX); no se documenta soporte en GPU NVIDIA u otros aceleradores.
- Cabe en consumer GPU: si, en el sentido de que cabe en memoria unificada de Apple Silicon; no hay datos para GPU de consumo de NVIDIA.
- Opciones de despliegue: MLX mediante el entorno Python del propio repositorio (instalado con `uv`, Python 3.12, `requirements.txt`), ejecutacdo con `read.py`; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 50-90 segundos por pagina en configuracion normal y unos 15 segundos con `--fast`, medidos en un Apple M5 Pro.
- Proceso de descarga e instalacion: `uvx hf download litteraturbanken/fenrir-ocr --local-dir fenrir-ocr`, creacion de entorno virtual con `uv` y ejecucion de `read.py page.jpg` (genera `page.txt`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER fraktur | CER romano | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Fenrir OCR | 8B (base) + adaptador LoRA rango 16 | no disponible | 1,80 % | 0,26 % | Apache 2.0 | Hugging Face, formato MLX |
| Swe19centOCR-8B (Q4_K_M, una lectura) | 8B | no disponible | 7,47 % | 0,99 % | no disponible | Hugging Face |
| Kraken svensk-fraktur | no disponible | no disponible | 5,00 % | 4,17 % | no disponible | Hugging Face (MagnusKolsjo) |
| Qwen3-VL-8B-Instruct | 8B | no disponible | no disponible | no disponible | no disponible | Alibaba Cloud |

Las cifras de Fenrir y de los dos competidores proceden del mismo banco de pruebas de 75 paginas descrito por el autor. Para Qwen3-VL-8B-Instruct no hay mediciones publicadas en esa informacion.

## Limitaciones y advertencias

- Escribe s en lugar de la s larga (ſ), de modo que no conserva la ortografia original en ese aspecto.
- En fraktur de los siglos XVII y XVIII confunde aun la barra (/) con la coma; es el error mas frecuente en el libro del banco de pruebas donde peor resultado obtiene.
- No esta probado en paginas de periodico, tablas ni escritura manuscrita, ni en idiomas distintos del sueco.
- Devuelve solo texto, sin posiciones en la pagina (no hay coordenadas de palabras ni lineas).
- Una pagina en blanco produce un mensaje de error en lugar de un texto vacio.
- Riesgo de alucinacion: como otros modelos de lenguaje, puede escribir texto plausible que no aparece en la pagina; es necesario revisar antes de citar.
- Las transcripciones de entrenamiento fueron generadas mayoritariamente por modelos de IA (Claude Opus, Claude Sonnet, Codex), con posible transmision de errores sistematicos.
- Las cifras de benchmark del propio modelo son algo optimistas, segun el autor, por la comparacion reiterada de versiones sobre las mismas paginas.
- Dependencia de plataforma: la libreria MLX y el requisito de Apple Silicon limitan el despliegue a equipos de Apple.
- Licencia: Apache 2.0, con `LICENSE` y `NOTICE` en el repositorio; conviene revisar las condiciones de los componentes base (Swe19centOCR-8B y Qwen3-VL-8B-Instruct) y del corpus Svensk fraktur 1626-1816 (CC BY 4.0) antes de un uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/litteraturbanken/fenrir-ocr
- Conjunto de datos: https://huggingface.co/datasets/litteraturbanken/fenrir-ocr-data
- Modelo base: https://huggingface.co/J0hanski/Swe19centOCR-8B
- Kraken svensk-fraktur (comparativa): https://huggingface.co/MagnusKolsjo/svensk-fraktur-kraken
- Litteraturbanken: https://litteraturbanken.se
- Corpus Svensk fraktur 1626-1816 (Språkbanken Text, CC BY 4.0): https://doi.org/10.23695/5sme-7437
- Documentacion de uv: https://docs.astral.sh/uv/

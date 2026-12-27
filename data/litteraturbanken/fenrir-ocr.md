# litteraturbanken/fenrir-ocr

## Resumen

Fenrir OCR es un sistema de reconocimiento óptico de caracteres especializado en páginas escaneadas de impresos suecos entre los siglos XVII y principios del XX, tanto en tipografía fraktur (gótica) como en letra romana. Lo desarrolla Litteraturbanken, la biblioteca digital de literatura sueca, y se distribuye como un adaptador LoRA sobre el modelo multimodal Swe19centOCR-8B (a su vez fine-tuning de Qwen3-VL-8B-Instruct de Alibaba Cloud).

El sistema combina el adaptador con un lector que procesa cada página varias veces y fusiona las transcripciones resultantes, lo que reduce de forma notable la tasa de error de caracteres (CER). Según la model card, alcanza un 1,63 % de CER en páginas fraktur y un 0,27 % en páginas en letra romana, frente al 7,47 % y el 0,99 % respectivamente del modelo base en una sola lectura.

Su relevancia radica en que permite digitalizar fondos históricos en tipografía gótica sin depender de servicios en la nube: funciona en local sobre Apple Silicon con unos 7 GB de memoria libre, y el procedimiento de entrenamiento (1.546 páginas, 5.511 pasos, alrededor de 14 USD en una H100) es completamente reproducible con el dataset y los scripts publicados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rango 16) sobre modelo multimodal Qwen3-VL-8B-Instruct (vía Swe19centOCR-8B) |
| Parámetros totales | No disponible (el base es de 8B; el adaptador, de rango 16 sobre proyecciones query/value, fusor visual y 6 bloques de visión) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Base congelado en 4 bits (formato MLX) |
| Idiomas soportados | Sueco (sv) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors en formato MLX (`adapter.safetensors` y directorio `base/` convertido a MLX en 4 bits) |

## Arquitectura y entrenamiento

Fenrir OCR no entrena un modelo desde cero: parte de Swe19centOCR-8B, un modelo visual-lenguaje de 8B parámetros derivado de Qwen3-VL-8B-Instruct, congelado en cuantización de 4 bits, y le añade un adaptador de rango 16 entrenado sobre las proyecciones query y value de todas las capas de lenguaje, el fusionador visual (visual merger) y los seis últimos bloques de visión. El entrenamiento se realizó en una única ejecución de 5.511 pasos sobre 1.546 páginas procedentes de 97 obras, con 89 páginas de validación de otras obras para seleccionar la versión final. Todo ello cuesta unas tres horas en una H100 alquilada y aproximadamente 14 dólares, y el dataset `litteraturbanken/fenrir-ocr-data` y el script de entrenamiento en GitHub permiten reproducir el proceso.

La mayoría de las transcripciones de referencia se generaron con modelos de IA (Claude Opus y Claude Sonnet de Anthropic, y Codex de OpenAI); las líneas en las que estos modelos discrepaban y no se podían dirimir se excluyeron del entrenamiento. La innovación práctica no está solo en el adaptador, sino en el lector (`read.py`): consulta la página varias veces y combina las lecturas, lo que reduce el CER de 7,47 % a 1,63 % en fraktur y de 0,99 % a 0,27 % en roman. Con la opción `--fast` (una sola lectura por página) el CER sube a 1,94 % y 0,51 %.

## Capacidades

- Reconocimiento de texto en imágenes de páginas impresas en tipografía fraktur (gótica) y romana de los siglos XVII a principios del XX.
- Preserva la letra s larga (ſ) cuando aparece en la página, con una tasa de acierto superior al 99,8 % en el benchmark.
- Mantiene ortografía, mayúsculas, puntuación y guiones del original.
- Salida únicamente de texto sin coordenadas ni posiciones sobre la página (no devuelve bounding boxes).
- Modo `--fast` para una sola lectura por página, orientado a velocidad.
- Ejecución local en Mac con Apple Silicon mediante la librería MLX.
- No soporta otros idiomas distintos del sueco, ni periódicos, tablas o manuscritos (no probado).

## Casos de uso

- Digitalización masiva de fondos históricos en Litteraturbanken o bibliotecas nacionales: el modelo transcribe páginas fraktur con un CER de 1,63 %, lo que hace viable procesar corpus completos con revisión humana limitada.
- Recuperación de texto para búsqueda en catálogos antiguos: la salida en texto plano permite indexar obras de los siglos XVII y XVIII que antes solo eran consultables como imágenes. Conviene normalizar la s larga (ſ → s) si se busca con ortografía moderna.
- Investigación lingüística de corpus diacrónicos: la preservación de mayúsculas, puntuación y grafías históricas permite estudios de evolución ortográfica.
- Edición crítica asistida: el flujo lectura múltiple + fusión sirve como primera pasada de transcripción que un filólogo revisa después.
- Integración en pipelines editoriales de una institución cultural mediante el script `read.py`, que convierte cada imagen en un `.txt` en unos 50–90 segundos en un M5 Pro (unos 15 s con `--fast`).
- Prueba de concepto reproducible en entornos docentes: el entrenamiento completo del adaptador se puede repetir en una H100 en unas tres horas por unos 14 dólares.
- Digitalización de archivos con mezcla de fraktur y roman: el modelo distingue ambos tipos en el mismo corpus sin cambiar de modelo (CER de 0,27 % en roman).

## Benchmarks y rendimiento

Tasa de error de caracteres (CER) sobre 75 páginas del benchmark de `fenrir-ocr-data` (menor es mejor). Las páginas del benchmark no pertenecen a ninguna obra ni autor presente en los datos de entrenamiento.

| Modelo | Fraktur (25 págs., 6 libros) | Roman (50 págs., 20 libros) |
|---|---:|---:|
| **Fenrir** | **1,63 %** | **0,27 %** |
| Fenrir `--fast` | 1,94 % | 0,51 % |
| Kraken svensk-fraktur | 5,00 % | 4,17 % |
| Swe19centOCR-8B (Q4_K_M, una lectura) | 7,47 % | 0,99 % |

Cifras adicionales en otras páginas fraktur de obras fuera del entrenamiento: 1,83 % de errores en 10 páginas de 7 libros y 1,36 % en 10 páginas de 10 libros. En esos dos conjuntos las transcripciones de referencia fueron revisadas por IA, no por una persona, y no se publican. Nota metodológica del autor: la versión se eligió con páginas de validación, pero varias versiones anteriores se compararon sobre este mismo benchmark, así que las cifras son algo optimistas. Convenciones: la s larga cuenta como s, las secuencias de espacios y saltos de línea cuentan como un espacio, y cuentan los errores de ortografía, mayúsculas, puntuación y guiones.

## Requisitos de hardware

- Mac con Apple Silicon (necesario, por MLX) y aproximadamente 7 GB de memoria libre.
- Referencia de rendimiento: 50–90 s por página en un M5 Pro; unos 15 s con `--fast`. El autor no ha probado otros Mac.
- Para el entrenamiento del adaptador: una H100 alquilada, unas tres horas, aproximadamente 14 USD.
- El modelo base, Swe19centOCR-8B (8B parámetros) cuantizado en 4 bits, ocupa dentro del repo de 5,8 GB junto con el adaptador.
- Despliegue: instructivo con `uv` y el script `read.py` incluido en el repositorio; no se mencionan vLLM, llama.cpp u Ollama en la información disponible (el formato MLX limita el despliegue a Apple Silicon).
- No se dan cifras de throughput ni latencia para GPU convencionales.

## Comparativa con modelos similares

| Modelo | Base | Idiomas | CER fraktur | CER roman | Licencia | Distribución |
|---|---|---|---|---|---|---|
| Fenrir OCR | Adaptador sobre Swe19centOCR-8B (Qwen3-VL-8B) | Sueco | 1,63 % | 0,27 % | Apache 2.0 | MLX, local en Apple Silicon |
| Swe19centOCR-8B (Q4_K_M) | Qwen3-VL-8B fine-tune | Sueco | 7,47 % | 0,99 % | No disponible en esta ficha | Hugging Face (GGUF) |
| Kraken svensk-fraktur | Kraken OCR | Sueco | 5,00 % | 4,17 % | No disponible en esta ficha | Hugging Face (modelo Kraken) |

## Limitaciones y advertencias

- Escribe la s larga (ſ) cuando la página la tiene; sustitúyala por s si desea ortografía moderna o facilitar la búsqueda.
- En fraktur de los siglos XVII y XVIII confunde todavía la barra inclinada (/) con la coma; es el error más frecuente en el libro del benchmark donde peor rinde.
- No se ha probado en páginas de periódico, tablas ni manuscritos, ni en idiomas distintos del sueco.
- Devuelve solo texto, sin posiciones en la página.
- Una página en blanco produce un mensaje de error en lugar de un texto vacío.
- Como otros modelos de lenguaje, puede inventar texto plausible que no está en la página: revise antes de citar.
- Las cifras del benchmark son algo optimistas (selección de versión con páginas de validación y comparación de varias versiones sobre el mismo conjunto).
- Restricción de plataforma: MLX solo funciona en Apple Silicon; no hay pesos GGUF ni vías de despliegue en GPU NVIDIA documentadas.
- Licencia Apache 2.0; el modelo base derivado de Qwen3-VL-8B-Instruct y los créditos de Språkbanken Text (CC BY 4.0) deben respetarse según el NOTICE incluido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/litteraturbanken/fenrir-ocr
- Dataset de entrenamiento y benchmark: https://huggingface.co/datasets/litteraturbanken/fenrir-ocr-data
- Modelo base: https://huggingface.co/J0hanski/Swe19centOCR-8B
- Kraken svensk-fraktur (comparativa): https://huggingface.co/MagnusKolsjo/svensk-fraktur-kraken
- Repositorio y guía de entrenamiento: https://github.com/Litteraturbanken/lbocr/tree/main/training
- Instrucciones de los lectores de IA: https://github.com/Litteraturbanken/lbocr/blob/main/training/AI_READERS.md
- Litteraturbanken: https://litteraturbanken.se
- Dataset SveПдагnsk fraktur 1626–1816 (Språkbanken Text, CC BY 4.0): https://doi.org/10.23695/5sme-7437

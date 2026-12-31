# luluw/himalaya-ocr-0.96b-GGUF

## Resumen

Himalaya OCR 0.96B GGUF es la conversión a formato GGUF de `himalaya-ai/himalaya-ocr-0.96b`, un modelo de OCR de documentos para nepalí (devanagari) e inglés desarrollado por Himalaya A.I. Labs. Resuelve un problema acotado y poco cubierto: la transcripción de páginas completas (avisos, cartas, formularios, registros) que mezclan texto en nepalí e inglés, incluyendo celdas de tabla y marcas de logotipos o sellos como `[LOGO]`. El modelo base parte de PaddleOCR-VL-1.6, del que conserva el codificador visual y el proyector y sobre el que se reentrena el decodificador de lenguaje con imágenes de documentos nepalíes.

La ficha que nos ocupa son los ficheros cuantizados publicados de forma independiente por el usuario `luluw`, pensados para su uso con llama.cpp y el soporte de PaddleOCR-VL. El paquete incluye una conversión F16, seis cuantizaciones del modelo de lenguaje (de Q8_0 a IQ4_XS), dos versiones del proyector visual (F16 y Q8_0) y la matriz de importancia empleada para generar los K-quants. Es relevante ahora porque permite ejecutar OCR de devanagari en hardware modesto con una licencia permisiva (Apache-2.0), algo poco habitual en esta combinación de idioma y tarea.

El modelo tiene 958.588.736 parámetros (0,96B) según su model card; los metadatos del Hub sobre el fichero GGUF indican 466.654.208 parámetros de pesos completos. El tamaño total del repositorio es de 4,9 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador ERNIE (18 capas, hidden size 1024, vocabulario de 103.424 tokens) con codificador visual tipo SigLIP de 27 capas y proyector MLP |
| Parametros totales | 958.588.736 (0,96B) según model card; 466.654.208 en metadatos de pesos del Hub |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el autor recomienda una ventana de al menos 12288 tokens porque una página consume unos 1250 tokens de prompt |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M (recomendada), Q4_K_S, IQ4_XS |
| Idiomas soportados | Nepalí (devanagari), inglés |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), con fichero separado de proyector visual (mmproj) |

## Arquitectura y entrenamiento

La arquitectura es un modelo visión-lenguaje con pipeline `image-text-to-text`: un codificador visual tipo SigLIP de 27 capas procesa la imagen de la página, un proyector MLP traduce la representación visual al espacio del decodificador y un decodificador ERNIE de 18 capas con hidden size 1024 y vocabulario de 103.424 tokens genera el texto en orden de lectura. El prompt de entrada es `OCR:` y la salida es texto plano con marcas `[LOGO]` para logotipos y sellos.

Según la model card, Himalaya A.I. Labs mantuvo congelados el codificador visual y el proyector del modelo base PaddleOCR-VL-1.6 (Apache-2.0) y reentrenó el decodificador de lenguaje con imágenes de documentos nepalíes procedentes de su pipeline de datos NepaliPixel. No se indican en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset ni si se emplearon técnicas de alineación como RLHF o DPO. La model card menciona también un procedimiento de decodificación consciente de bucles propuesto por los autores originales que, sin modificar los pesos, evita repeticiones en páginas difíciles; llama.cpp no lo implementa.

Las cuantizaciones publicadas en este repositorio se generaron con `llama-imatrix` sobre el modelo de lenguaje en F16 usando un fichero de calibración de 1,3 MB (520 fragmentos de 512 tokens) compuesto por `calibration_datav3.txt` de bartowski y una mezcla de nepali de aproximadamente 1 MB con artículos aleatorios de Wikipedia en nepalí y vocabulario de formularios bancarios, fechas e importes en nepalí e inglés.

## Capacidades

- OCR de páginas completas de documentos (avisos, cartas, formularios, registros) en nepalí y en inglés, devolviendo texto plano en orden de lectura.
- Extracción de contenido de tablas, incluidas celdas y líneas que mezclan nepalí e inglés.
- Marcado de logotipos y sellos como `[LOGO]` en la salida.
- Protocolo específico de tarea: hay que invocar el modelo con el prompt `OCR:` junto a la imagen.
- Servicio compatible con la API de chat de OpenAI mediante `llama-server` con `--jinja`, más endpoint nativo `/completion` con marcador de imagen (`media_marker` en `/props`).
- Capacidad conversacional declarada en metadatos del Hub (`conversational`), aunque la tarea principal es de transcripción.
- No se documentan capacidad de razonamiento general, generación de código, matemáticas, tool calling ni modo de pensamiento.

## Casos de uso

- Digitalización masiva de avisos y cartas administrativas en nepalí: se envía cada página como imagen con el prompt `OCR:` a `llama-server` y se obtiene texto plano en orden de lectura; el modelo está ajustado específicamente sobre documentos oficiales nepalíes.
- Extracción de formularios bancarios: el modelo reconoce campos, fechas e importes en nepalí e inglés, escenario directamente cubierto por el vocabulario de calibración de bancos presente en los datos de cuantización.
- Procesamiento de documentos bilingües nepalí-inglés: útil en administración pública, universidades y ONG que manejan papeleo en devanagari con cabeceras o campos en inglés.
- Tramitación de registros y expedientes internos: la marca `[LOGO]` permite descartar o señalar sellos y firmas estilizadas en un pipeline de post-procesado posterior.
- Extracción de tablas para pasar a CSV: la preservación de celdas de tabla permite un post-proceso sintáctico posterior para estructurar los datos.
- Portabilidad en entornos con GPU limitada o solo CPU: las cuantizaciones de 269 a 475 MiB del modelo de lenguaje más un proyector de 569 MiB permiten despliegue en portátiles o servidores modestos, con un coste de ~1250 tokens de prompt por página y capacidad de una página por petición.
- Despliegue como microservicio compatible OpenAI: integrarlo en un backend ya existente que hable `/v1/chat/completions` sin adaptadores nuevos más allá del endpoint de `llama-server`.

## Benchmarks y rendimiento

La model card no publica cifras numéricas de benchmarks (sin MMLU, HumanEval ni GSM8K). Sí documenta observaciones cualitativas:

- La cuantización IQ4_XS presenta un error mayor en devanagari que las demás.
- El procedimiento de decodificación consciente de bucles se activó en 12 a 17 de 36 páginas reales por modelo durante su evaluación, y entre 1 y 6 páginas por modelo seguían sin terminar limpiamente.
- Q4_K_M es la cuantización recomendada por el autor del repositorio.

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El paquete completo de inferencia (modelo de lenguaje Q4_K_M + proyector Q8_0) ocupa aproximadamente 286 MiB + 569 MiB ≈ 855 MiB, por lo que es viable con menos de 2 GB de VRAM.
- Configuraciones típicas: `-ngl 99` para volcar todas las capas a GPU (RTX 3060 8 GB, RTX 4090, A100, H100) o ejecución parcial/total en CPU en instancias sin GPU.
- Con F16 (892 MiB + proyector F16 de 840 MiB ≈ 1,7 GiB) sigue cabiendo en cualquier GPU de consumo moderna.
- Opciones de despliegue documentadas: `llama-mtmd-cli` y `llama-server` (con `--jinja` y `-c 12288 -np 1`) usando un build de llama.cpp con soporte de PaddleOCR-VL (probado con el commit `b05204927`, según la model card). No se documenta despliegue con vLLM, TGI ni Ollama.
- La cuantización IQ4_XS es la más ligera (269 MiB) pero introduce mayor error en devanagari.
- No se aportan cifras de latencia ni throughput medidas; solo la referencia de ~1250 tokens de prompt por página.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas foco | Formato / cuantización | Licencia | Observaciones |
|---|---|---|---|---|---|
| Himalaya OCR 0.96B (base `himalaya-ai/himalaya-ocr-0.96b`) | 0,96B | Nepalí, inglés | Safetensors / pesos originales (formato exacto no disponible) | Apache-2.0 | Modelo de referencia; esta ficha es su cuantización GGUF |
| PaddleOCR-VL-1.6 (`PaddlePaddle/PaddleOCR-VL-1.6`) | no disponible | Multilingüe (no detallado) | Pesos originales Paddle; GGUF no disponible en esta fuente | Apache-2.0 | Base arquitectónica del modelo; no ajustado al nepalí específicamente |
| No disponible | - | - | - | - | No se dispone de más modelos comparables en la información proporcionada |

## Limitaciones y advertencias

- Los ficheros GGUF fueron producidos de forma independiente por `luluw`; no son publicados por Himalaya A.I. Labs. Los pesos, el entrenamiento y la licencia corresponden a los autores originales.
- La cuantización IQ4_XS tiene mayor tasa de error en devanagari que el resto; no es recomendable para documentos legales o financieros sin verificación humana.
- La decodificación con `temperature=0` y `max_tokens` fijo puede quedar atrapada en bucles de repetición en páginas difíciles; el procedimiento de decodificación consciente de bucles no está implementado en llama.cpp estándar. En la evaluación del autor, 1 a 6 de 36 páginas no terminaron limpiamente por modelo.
- Solo se documentan nepalí e inglés; no hay garantía de calidad en otros idiomas ni en devanagari que use lenguas distintas del nepalí.
- El prompt debe ser exactamente `OCR:` para el modo esperado; usos fuera de esa plantilla no están evaluados.
- Se requiere un build de llama.cpp con soporte de PaddleOCR-VL; la versión exacta probada es el commit `b05204927`.
- Riesgo de alucinación y de errores de transcripción en cifras, fechas e importes no está cuantificado en la información disponible; no se ha publicado una evaluación de fidelidad de caracteres.
- La licencia Apache-2.0 permite uso comercial sin restricciones adicionales conocidas, aunque conviene revisar la licencia del modelo base PaddleOCR-VL-1.6 por si añadiera condiciones adicionales (surge indicada como Apache-2.0 en la model card).
- No se ofrecen cifras de latencia ni throughput; cualquier planificación de producción debe medirse directamente en el hardware objetivo.

## Enlaces

- Repositorio Hugging Face de esta cuantización: https://huggingface.co/luluw/himalaya-ocr-0.96b-GGUF
- Modelo base: https://huggingface.co/himalaya-ai/himalaya-ocr-0.96b
- Modelo base de Paddle: https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.6
- Fichero de calibración de bartowski: https://gist.github.com/bartowski1182/eb213dccb3571f863da82e99418f81e8

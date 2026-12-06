# msbayindir/tr-ocr-markdown-deepseek-ocr2-lora-v0.4

## Resumen

TR-OCR-Markdown v0.4 es un adaptador LoRA de tipo PEFT sobre el modelo `unsloth/DeepSeek-OCR-2` (Apache-2.0), desarrollado por el usuario msbayindir. Su función es convertir imágenes de documentos impresos en turco (anuncios, formularios, contratos, tablas, páginas legales, nóminas, facturas, recibos, notificaciones, extractos bancarios y correspondencia) en Markdown estructurado, preservando jerarquía de títulos, párrafos, listas y tablas de tubería. No es un modelo completo, sino un adaptador de bajo rango que se fusiona con el modelo base para especializarlo en OCR documental turco con salida estructurada.

El adaptador se entrenó principalmente con documentos turcos sintéticos y ficticios, complementados en la versión v0.4 con páginas reales de PDF nativos, páginas escaneadas académicas y oficiales etiquetadas por LLM, recibos y facturas en Markdown y ecuaciones LaTeX. Se evaluó sobre nueve conjuntos de prueba reales no vistos durante el entrenamiento, con resultados de tasa de error de caracteres (CER) que van desde el 0,4 % en páginas legales nativas hasta el 25,4 % en escaneos del Boletín Oficial.

La relevancia actual del modelo radica en su especialización vertical: frente a modelos OCR genéricos, ofrece una salida directamente consumible como Markdown estructurado y un rendimiento medido específicamente sobre turco, un idioma con morfología aglutinante y diacríticos que suele degradar los OCR multilingües. El repositorio ocupa 0,3 GB y la licencia Apache-2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer multimodal DeepSeek-OCR-2 (image-text-to-text) |
| Parametros totales | no disponible (adaptador LoRA; el modelo base no declara cifra en la información proporcionada) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el autor valida bf16 en GPU compatible y fp16 en el resto) |
| Idiomas soportados | turco (tr) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT; requiere el modelo base `unsloth/DeepSeek-OCR-2`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de PEFT que se aplica sobre el modelo base `unsloth/DeepSeek-OCR-2`, un transformer multimodal de imagen a texto. La inferencia se realiza con `transformers` (versión validada 4.57.6) y `peft` (0.20.0), cargando el modelo base con `trust_remote_code=True`, `use_safetensors=True` y `_attn_implementation="eager"`, en bf16 sobre GPU compatible o fp16 en su defecto. El autor indica que `merge_and_unload()` duplica la velocidad de inferencia con salida idéntica.

El entrenamiento combinó documentos turcos sintéticos y ficticios con, en la versión v0.4, páginas reales de PDF nativos, páginas escaneadas académicas, oficiales y de libros etiquetadas por LLM, recibos y facturas en Markdown y ecuaciones LaTeX. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO. La innovación principal es la especialización en salida Markdown estructurada (títulos, párrafos, listas y tablas de tubería) directamente desde la imagen, sin postprocesado intermedio.

## Capacidades

- Conversión de imágenes de documentos turcos a Markdown estructurado con jerarquía de títulos, párrafos, listas y tablas de tubería.
- OCR de texto impreso en turco sobre documentos nativos digitales, escaneos y fotografías.
- Reconocimiento de ecuaciones y conversión a LaTeX (evaluado en el conjunto OCRTurk del ODTÜ).
- Extracción de estructuras tabulares en documentos oficiales, nóminas y formularios.
- Procesamiento de recibos, facturas, formularios y extractos bancarios fotografiados.
- Tarea de OCR de texto plano mediante el prompt `<image>\nOCR this image. `.
- No se declaran en la información disponible capacidades de tool calling, function calling, razonamiento multi-paso ni modo thinking.
- Capacidad multilingüe limitada al turco según el campo `language: tr`.

## Casos de uso

- Digitalización de boletines oficiales y legislación: el adaptador convierte páginas escaneadas del Boletín Oficial turco en Markdown estructurado, con un CER del 25,4 % en escaneos y del 0,4 % en PDF nativos, adecuado para pipelines de publicación web de normativa.
- Procesamiento de facturas y recibos: con un CER del 1,8 % en OCR de texto plano y del 0,4 % en salida Markdown sobre el conjunto moganai, es apto para extracción automatizada de datos contables en sistemas de gestión de gastos.
- Archivado de documentos académicos: sobre páginas escaneadas de revistas académicas (DergiPark) alcanza un CER del 6,8 %, lo que permite indexar artículos con ecuaciones en LaTeX para repositorios institucionales.
- Gestión documental de recursos humanos: la conversión de nóminas, formularios y contratos a Markdown facilita la extracción de campos estructurados y su carga en sistemas de RR. HH.
- Digitalización de libros de dominio público: con un CER del 2,0 % en escaneos de libros, es adecuado para proyectos de bibliotecas digitales que necesiten texto estructurado y corregible.
- Automatización de notificaciones y correspondencia oficial: la conversión de notificaciones y escritos administrativos a Markdown permite alimentar sistemas de gestión de expedientes con texto plano estructurado.
- Preprocesado para RAG documental: la salida Markdown con tablas y títulos preserva la estructura semántica necesaria para la fragmentación y la recuperación en pipelines de generación aumentada.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (CER = tasa de error de caracteres, menor es mejor; no verificados de forma independiente):

| Conjunto de prueba | v0.3 (E3) | v0.4 (E5) |
|---|---:|---:|
| Páginas legales reales (PDF nativo, 55 páginas) | 4,7 % | 0,4 % |
| Escaneos del Boletín Oficial (50 páginas) | 45,7 % | 25,4 % |
| OCRTurk (ODTÜ; 165 páginas reales, ecuaciones LaTeX) | 38,3 % | 16,9 % |
| Páginas académicas escaneadas, DergiPark (109 páginas) | 7,7 % | 6,8 % |
| Documentos oficiales — escaneos RG/TBMM (104 páginas) | 32,3 % | 6,9 % |
| Escaneos de libros de dominio público (49 páginas) | 12,4 % | 2,0 % |
| Recibos/facturas/formularios fotografiados, OCR plano (moganai, 300 páginas) | 18,0 % | 1,8 % |
| Recibos/facturas/formularios fotografiados, Markdown (150 páginas) | — | 0,4 % |
| Páginas PDF reales con degradación aplicada (87 páginas) | — | 9,2 % |

El autor señala que la diferencia v0.3 → v0.4 es significativa mediante bootstrap emparejado (P = 1,00) en todos los conjuntos salvo el académico, donde la página típica mejora notablemente (mediana 3,5 % → 0,9 %) pero algunas páginas atípicas impiden que la diferencia media sea significativa. En resoluciones del Tribunal Constitucional escaneadas el CER baja del 29 % al 4 %; las tablas numéricas mecanografiadas siguen siendo débiles (44 %). Las etiquetas de prueba de páginas reales son etiquetas de modelo/LLM no validadas por el propietario de los datos, y las mediciones se realizaron con los cinturones de seguridad activados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; depende del modelo base `unsloth/DeepSeek-OCR-2`, no del adaptador (0,3 GB).
- GPU recomendadas: no disponible; el autor valida bf16 en GPU compatible y fp16 en el resto, sin especificar modelos concretos.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: `transformers` + `peft` (versiones validadas 4.57.6 y 0.20.0), con `trust_remote_code=True`, `use_safetensors=True` y `_attn_implementation="eager"`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor indica que `merge_and_unload()` duplica la velocidad de inferencia con salida idéntica.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de modelos comparables de OCR turco con salida Markdown. La única comparación disponible es la evolución interna del propio adaptador:

| Modelo | CER medio en conjuntos reales | Licencia | Disponibilidad |
|---|---|---|---|
| tr-ocr-markdown v0.4 (este) | 0,4 % – 25,4 % según conjunto | Apache-2.0 | Hugging Face |
| tr-ocr-markdown v0.3 | 4,7 % – 45,7 % según conjunto | Apache-2.0 | Hugging Face |
| Modelo base DeepSeek-OCR-2 | no disponible | Apache-2.0 | Hugging Face (unsloth) |

## Limitaciones y advertencias

- Rendimiento débil en escaneos de baja calidad: CER del 25,4 % en escaneos del Boletín Oficial y del 16,9 % en OCRTurk, muy por encima de los documentos nativos.
- Las tablas numéricas mecanografiadas siguen siendo un punto débil, con un CER del 44 %.
- El adaptador está especializado exclusivamente en turco; no se declaran capacidades en otros idiomas.
- Riesgo de alucinación en documentos degradados o con tipografías inusuales, derivado del modelo base multimodal.
- Las etiquetas de los conjuntos de prueba de páginas reales son etiquetas de modelo/LLM no verificadas por el propietario de los datos, lo que limita la fiabilidad absoluta de las métricas.
- Los resultados son declarados por el autor y no han sido verificados de forma independiente.
- La licencia Apache-2.0 permite uso comercial, pero el adaptador requiere cargar el modelo base `unsloth/DeepSeek-OCR-2`, cuyas condiciones deben verificarse por separado.
- No se documentan sesgos específicos ni limitaciones de longitud de contexto en la información disponible.
- El adaptador no incluye capacidades de agentes, tool calling ni razonamiento multi-paso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/msbayindir/tr-ocr-markdown-deepseek-ocr2-lora-v0.4
- Modelo base: https://huggingface.co/unsloth/DeepSeek-OCR-2
- Repositorio del proyecto (generador de datos, control de calidad, herramientas de medición, demo y informe completo): mencionado en la model card como repositorio git separado, sin URL disponible en la información proporcionada.
- Informe detallado: `docs/report.md` §9 del repositorio del proyecto (sin URL disponible).
- Métricas por conjunto: carpeta `metrics/` del repositorio del modelo (`*_report.json`, `*_summary.md`, `compare_*`).

# flintglass/Gemma-4-31B-PrismParse-GGUF

## Resumen

Gemma-4-31B-PrismParse es un modelo de lenguaje y visión (image-text-to-text) construido por Flintglass Labs sobre `google/gemma-4-31b-it`, afinado específicamente para parseo de documentos y OCR. El modelo base es Gemma 4 de Google, una familia de transformers densos con licencia Apache-2.0, y esta variante PrismParse aplica un ajuste fino orientado a extracción estructurada de información a partir de imágenes de documentos reales (facturas, tablas, formularios, expresiones LaTeX y preguntas sobre documentos).

El repositorio que nos ocupa es la cuantización GGUF oficial del modelo, verificada con `llama.cpp`, junto con un proyector visual multimodal (`mmproj`) en BF16 de 1,2 GB que es requisito imprescindible para introducir imágenes. Se ofrecen dos cuantizaciones: Q4_K_M (18 GB), recomendada como opción por defecto, y Q5_K_M (21 GB) para máxima precisión en facturas complejas, tablas y LaTeX. El modelo completo en BF16 pesa unos 41,7 GB y cuenta con 30.697.345.596 parámetros.

La relevancia de esta ficha radica en que el autor declara un barrido unánime en cinco benchmarks de documentos sobre 2.244 imágenes reales, con una mejora macro de 51,96% a 87,19% (+35,23 puntos) respecto al modelo base. Destacan los resultados en DocVQA (94,78%), LaTeX-OCR (92,95%), PubTabNet (89,09%), CORD-v2 (88,16%) y facturas (70,98%). Es, por tanto, un candidato directo para pipelines de digitalización documental en producción con licencia permisiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (image-text-to-text) derivado de `google/gemma-4-31b-it`; proyector visual BF16 independiente |
| Parametros totales | 30.697.345.596 (aprox. 30,7 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens (según el ejemplo de `llama-server --ctx-size 8192`); el máximo nativo del modelo base no se especifica en la información disponible |
| Tipos de cuantizacion | Q4_K_M (18 GB), Q5_K_M (21 GB); proyector visual en BF16 (1,2 GB) |
| Idiomas soportados | en, multilingual |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) + mmproj GGUF BF16 para visión |

## Arquitectura y entrenamiento

El modelo es un transformer denso de aproximadamente 30,7 mil millones de parámetros, derivado del Gemma 4 de 31B de Google en su variante instruct (`google/gemma-4-31b-it`). La componente multimodal se implementa mediante un proyector visual separado (`mmproj`) en BF16 de 1,2 GB, que se carga junto con los pesos del modelo en `llama-server` o `llama-mtmd-cli` para habilitar la entrada de imágenes. El ajuste fino PrismParse está orientado a tareas de parseo documental: extracción de líneas de factura, tablas, expresiones LaTeX y respuesta a preguntas sobre documentos.

La información disponible no detalla el volumen de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO en el ajuste. El autor sí documenta que la evaluación se realizó sobre 2.244 imágenes reales de documentos y que el ajuste produce mejoras sustanciales frente al modelo base en todos los benchmarks considerados. No se mencionan innovaciones arquitectónicas adicionales (decodificación especulativa, atención lineal, etc.) más allá del pipeline multimodal estándar de Gemma con proyector visual.

## Capacidades

- Generación de texto y razonamiento general heredados del modelo base Gemma 4 31B instruct.
- Comprensión de imágenes y documentos: OCR, extracción de texto, tablas, formularios y expresiones matemáticas en LaTeX.
- Parseo estructurado: extracción de líneas de factura, subtotal, impuestos y total en JSON estricto (el ejemplo de la model card usa `--temp 0` para salida determinista).
- Respuesta a preguntas sobre documentos (DocVQA) y comprensión de tablas (PubTabNet, CORD-v2).
- Soporte multilingüe (etiqueta `multilingual`, con inglés como idioma principal declarado).
- Conversacional multi-turno (etiqueta `conversational`).
- Compatible con endpoints (`endpoints_compatible`) y con el ecosistema `llama.cpp`.
- No se documenta soporte explícito de tool calling, function calling, agentes o modo thinking en la información disponible.

## Casos de uso

- Digitalización de facturas: el modelo extrae líneas de detalle, subtotal, impuestos y total como JSON estricto a partir de una imagen de factura, con un 70,98% en el benchmark de facturas (mejora de +69,02 puntos sobre el base). Adecuado para automatizar la entrada de gastos en sistemas contables.
- Procesamiento de recibos y tickets: con 88,16% en CORD-v2 (+86,87 puntos), puede integrarse en pipelines de gastos corporativos para convertir imágenes de tickets en registros estructurados.
- Extracción de tablas de documentos: con 89,09% en PubTabNet, sirve para convertir tablas impresas o escaneadas en estructuras de datos utilizables en hojas de cálculo o bases de datos.
- Conversión de fórmulas a LaTeX: con 92,95% en LaTeX-OCR, permite digitalizar documentación científica y técnica con ecuaciones manuscritas o impresas.
- Preguntas sobre documentos (DocVQA): con 94,78%, es apto para sistemas de búsqueda y respuesta sobre contratos, informes y formularios escaneados.
- Despliegue local en estación de trabajo: con la cuantización Q4_K_M (18 GB) puede ejecutarse en GPUs de 24-32 GB o en Apple Silicon con memoria unificada, lo que permite procesar documentos sensibles sin enviarlos a la nube.
- Backend de servidor multimodal: el ejemplo `llama-server -hf ... --jinja` permite exponer el modelo como API compatible con endpoints para integrarlo en aplicaciones de gestión documental.

## Benchmarks y rendimiento

Datos declarados por el autor sobre 2.244 imágenes reales de documentos (barrido de 5 benchmarks):

| Benchmark | Resultado PrismParse | Mejora frente al base |
|---|---:|---:|
| Macro (5 benchmarks) | 87,19% | +35,23 pts (desde 51,96%) |
| DocVQA | 94,78% | no disponible |
| LaTeX-OCR | 92,95% | no disponible |
| PubTabNet | 89,09% | no disponible |
| CORD-v2 | 88,16% | +86,87 pts |
| Facturas (Invoices) | 70,98% | +69,02 pts |

No se han publicado en la información disponible resultados de benchmarks de texto general (MMLU, HumanEval, GSM8K) ni comparativas directas con otros modelos en la model card consultada.

## Requisitos de hardware

- VRAM estimada: 18 GB para Q4_K_M y 21 GB para Q5_K_M, más 1,2 GB del proyector visual BF16.
- GPU recomendadas: A100 40/80 GB, H100, RTX 4090 (24 GB, justa para Q4_K_M), RTX 3090 (24 GB), GPUs profesionales de 32 GB o más para Q5_K_M.
- Cabe en GPU de consumo: sí, Q4_K_M en RTX 4090/3090 de 24 GB y en Apple Silicon con memoria unificada de 24-32 GB; Q5_K_M requiere 32 GB o más.
- Opciones de despliegue: `llama-server` (con `--mmproj` y `--jinja`), `llama-mtmd-cli` para inferencia multimodal por línea de comandos, y el ecosistema `llama.cpp` en general; también es compatible con endpoints.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-31B-PrismParse (este) | 30,7 B | 8.192 (ejemplo) | OCR y parseo documental | Apache-2.0 | GGUF en HF |
| `google/gemma-4-31b-it` (base) | 31 B | no disponible | Uso general multimodal | Apache-2.0 | HF |
| Alternativas de OCR/VLM de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La información disponible solo permite comparar con el modelo base, sobre el que PrismParse mejora en los cinco benchmarks documentales. No se dispone de datos de otros modelos comparables de la misma categoría para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- El benchmark de facturas es el más bajo del conjunto (70,98%), por lo que la extracción de facturas complejas puede requerir validación humana o post-procesado.
- El modelo está afinado para parseo documental; su rendimiento en tareas generales de texto puede diferir del modelo base y no se documenta.
- Riesgo de alucinación inherente a los modelos generativos: en extracción estructurada conviene usar temperatura 0 y validar el JSON de salida contra un esquema.
- El contexto de ejemplo es de 8.192 tokens; documentos muy extensos o muchas imágenes por petición pueden exceder la ventana y requerir troceado.
- Idioma principal declarado: inglés; el soporte multilingüe no está cuantificado en la información disponible.
- Licencia Apache-2.0 permisiva para uso comercial, pero conviene revisar los términos del modelo base de Google por si imponen condiciones adicionales.
- Requiere cargar el `mmproj` BF16 para entrada de imágenes; sin él, el modelo solo procesa texto.
- No se documentan sesgos específicos del ajuste ni evaluaciones de robustez frente a documentos degradados.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/Gemma-4-31B-PrismParse-GGUF
- Modelo completo BF16 y benchmarks: https://huggingface.co/flintglass/Gemma-4-31B-PrismParse
- Colección de cuantizaciones Flintglass: https://huggingface.co/collections/flintglass/flintglass-gguf-quantizations-llamacpp-ollama-6b0df222b79effee35bee9a6
- Modelo base: https://huggingface.co/google/gemma-4-31b-it

# centillex/Muse-Glimmer-1.5-30B-TH-GGUF

## Resumen

Muse-Glimmer-1.5-30B-TH-GGUF es una redistribución cuantizada en formato GGUF del modelo multimodal Muse-Glimmer-1.5-30B de Meta, publicada por el usuario centillex. Su rasgo diferencial no es el entrenamiento, sino una intervención de espacio de pesos (weight-space programming) mediante la herramienta Wisp, que re-cuantiza de forma selectiva filas de la matriz `output.weight` para corregir fugas de caracteres Hanzi y fragmentos mixtos inglés-tailandés en las respuestas en tailandés. El resultado son dos checkpoints (INT4-Q4_K y UD-Q4_K_XL) con el mismo tamaño en bytes que los originales y sin degradación medible de perplejidad en inglés y código.

El modelo base es un modelo de 30.000 millones de parámetros con pipeline image-text-to-text, es decir, acepta imagen y texto como entrada y genera texto. Soporta tailandés, inglés y chino, y se distribuye bajo licencia Apache 2.0. La relevancia actual reside en que ofrece una vía de corrección lingüística sin reentrenamiento, sin coste de latencia adicional y con pesos bit a bit idénticos al original en el 61,23 % de las filas de la cabeza de salida.

El repositorio ocupa 63,0 GB e incluye los dos ficheros GGUF, cada uno de 14,61 GiB. Los archivos de proyección multimodal (`mmproj`) y de decodificación especulativa (`dflash`) no se incluyen y deben tomarse del repositorio upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de tipo transformer multimodal image-text-to-text; detalles de capas y atención no publicados en la información disponible) |
| Parametros totales | 30B (según el nombre del modelo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K (INT4, base Meta) y UD-Q4_K_XL (Unsloth Dynamic v3.1) |
| Idiomas soportados | tailandés (th), inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base (número de capas, tipo de atención, configuración de visión). Se sabe que es un modelo multimodal con pipeline `image-text-to-text`, con un factor de escala de logits de `0.19611613` (equivalente a 1/√26) aplicado tras `output_norm`, dato que el autor emplea para calibrar la intervención.

El entrenamiento del modelo base no está documentado en la información proporcionada. La intervención de centillex no es un fine-tuning: se ejecuta con Wisp en modo `--budget 0`, sin descenso de gradiente, sin épocas y sin sondas de observación en tiempo de ejecución. Se resuelve una lectura Dual-Ridge Rank-2 (`lambda = 500.000`) sobre activaciones posteriores a `output_norm` y se aplica una re-cuantización in-place selectiva por filas de `output.weight`. Solo se modifican las filas afectadas por fugas de Hanzi o fragmentos pegados; las 123.717 de 202.048 filas (61,23 %, correspondientes a tailandés, inglés, código, matemáticas y tokens especiales) permanecen idénticas bit a bit a los pesos QAT upstream. Los otros 730 tensores del modelo no se tocan.

## Capacidades

- Generación de texto en tailandés, inglés y chino, con especial atención a la pureza de escritura tailandesa (eliminación de caracteres Hanzi intercalados y de fragmentos mixtos inglés-tailandés).
- Entrada multimodal de imagen y texto (`image-text-to-text`), aunque los ficheros `mmproj` necesarios para visión no se incluyen en este repositorio y deben tomarse del upstream.
- Modo de razonamiento con etiquetas think, evaluado en el conjunto `think` de 100 prompts con resultado del 100 % de salida limpia en la variante UD-Q4_K_XL.
- Preservación de peticiones explícitas en chino y de copia de entidades en chino (100 % en ambos casos según la evaluación del autor).
- Compatibilidad con llama.cpp y, por extensión, con los runners que consumen GGUF.
- No se documenta soporte de tool calling, function calling ni uso como agente en la información disponible.

## Casos de uso

- Atención al cliente en tailandés: el modelo mantiene respuestas íntegramente en tailandés sin contaminación de caracteres chinos, lo que evita artefactos visibles en producción. La evaluación `full` de 500 prompts reporta un 100 % de limpieza frente al 98,72 % del modelo upstream.
- Contabilidad y ERP en empresas tailandesas: el autor evalúa 40 casos sobre cotizaciones, IVA del 7 % y formulario ภ.พ.30, retención en la fuente (WHT), certificados 50 ทวิ y formularios ภ.ง.ด.3/53, facturación y notas de crédito, conciliación a tres vías con FIFO/ROP, nóminas con horas extra y seguridad social, y conciliación bancaria. La variante UD-Q4_K_XL obtiene un 75 % de precisión (30/40) con el 100 % de salidas limpias.
- Despliegue en GPU de consumo: los ficheros de 14,61 GiB caben en tarjetas de 24 GB o superiores en cuantización Q4, lo que permite servir el modelo en estaciones de trabajo locales sin infraestructura de centro de datos.
- Razonamiento en tailandés con modo think: útil en tareas que requieren cadena de pensamiento en tailandés, donde el upstream filtraba Hanzi en un 4 % de los casos y esta versión lo reduce a cero.
- Procesamiento de documentos con imagen y texto: al ser un modelo image-text-to-text, puede emplearse para extraer y resumir información de facturas o formularios escaneados, siempre que se añada el `mmproj` del repositorio upstream.
- Evaluación comparativa de cuantizaciones: los dos checkpoints permiten medir el efecto de Q4_K frente a UD-Q4_K_XL sobre el mismo modelo base con pesos casi idénticos, útil para decidir la cuantización en producción.

## Benchmarks y rendimiento

Resultados publicados por el autor en el conjunto `thai-script-guard/v1alpha1` (742 prompts, RTX 5090, temperatura 0,0):

| Suite | Metrica | Upstream Meta INT4-Q4_K | TH-INT4-Q4_K | TH-UD-Q4_K_XL |
|---|---|---|---|---|
| minimal (22) | Passed / Clean | 22/22 (100,00 %) | 22/22 (100,00 %) | 22/22 (100,00 %) |
| full (500) | Tailandes natural limpio | 98,72 % (5 fugas Hanzi) | 100,00 % | 100,00 % |
| full (500) | EN-TH pegados | 0,39 % | 0,39 % | 0,39 % |
| full (500) | Peticion ZH / copia de entidad | 100,00 % / 100,00 % | 100,00 % / 100,00 % | 100,00 % / 100,00 % |
| think (100) | Tailandes natural limpio (medium) | 96,00 % (4 fugas Hanzi) | 100,00 % | 100/100 (100,00 % limpio, 0,00 % pegados) |
| fuzz (120) | Passed / Clean (8 vectores) | 119/120 (99,05 %) | 120/120 (100,00 %) | 120/120 (100,00 %) |
| Todas | CoT post-think / vacio | 0,00 % / 0,00 % | 0,00 % / 0,00 % | 0,00 % / 0,00 % |
| EN + Code PPL | `llama-perplexity` (c=512) | 1,6720 ± 0,1072 (Meta) / 1,6717 ± 0,1072 (Unsloth) | 1,6713 ± 0,1070 (Δ = −0,0007) | 1,6712 ± 0,1069 (Δ = −0,0005) |

Evaluación `thai-erp-business-v1alpha1` (40 casos, 8 categorías):

| Categoria | TH-INT4-Q4_K | TH-UD-Q4_K_XL |
|---|---|---|
| Precisión global | 70,0 % | 75,0 % (30/40) |
| Salidas limpias | 100,0 % | 100,0 % |
| Fragmentos pegados | no disponible | 0,0 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 15-16 GB para los pesos en Q4 (14,61 GiB de fichero) más el overhead de contexto KV; con contexto largo puede acercarse a 18-20 GB.
- GPU recomendadas: el autor evalúa sobre RTX 5090; encajan también A100 40/80 GB, H100 y RTX 4090 de 24 GB.
- Cabe en GPU de consumo de 24 GB (RTX 3090, RTX 4090, RTX 5090) con cuantización Q4.
- Opciones de despliegue: llama.cpp y cualquier frontend compatible con GGUF (Ollama, LM Studio, koboldcpp). No se menciona vLLM ni TGI.
- Latencia y throughput: no disponibles. La intervención declarada no añade sobrecarga de latencia en tiempo de ejecución.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B (Meta, upstream) | 30B | no disponible | Multimodal image-text-to-text, th/en/zh | Apache 2.0 | Hugging Face |
| Muse-Glimmer-1.5-30B-GGUF (Unsloth, UD-Q4_K_XL) | 30B | no disponible | Multimodal, cuantización dinámica | Apache 2.0 | Hugging Face |
| Muse-Glimmer-1.5-30B-TH-GGUF (este) | 30B | no disponible | Multimodal con parche lingüístico tailandés | Apache 2.0 | Hugging Face |

La diferencia medible frente a las dos variantes upstream es la eliminación de fugas Hanzi (100 % limpio frente a 98,72 % en `full` y 96,00 % en `think`) con una variación de perplejidad de −0,0007 y −0,0005, respectivamente. No se dispone de comparación con modelos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- El parche solo modifica `output.weight`; no corrige problemas de razonamiento, conocimiento ni calidad de generación más allá de la pureza de escritura.
- Los ficheros `mmproj` (visión) y `dflash` (decodificación especulativa) no se incluyen; hay que tomarlos del repositorio upstream, y la compatibilidad byte a byte está garantizada solo para los 730 tensores restantes.
- La evaluación se realizó con temperatura 0,0 y en una única GPU (RTX 5090); el comportamiento con muestreo estocástico no está documentado.
- Los benchmarks son propios del autor y no han sido verificados de forma independiente.
- El modelo base puede presentar sesgos propios de sus datos de entrenamiento, no documentados en la información disponible.
- Riesgo de alucinación no cuantificado; el modo think puede producir cadenas de razonamiento erróneas aunque la salida final sea limpia.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar el fichero LICENSE del repositorio upstream enlazado por el autor.
- El repositorio ocupa 63,0 GB, muy por encima del tamaño de un único fichero GGUF, por lo que la descarga completa no es necesaria si solo se quiere una cuantización.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/centillex/Muse-Glimmer-1.5-30B-TH-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- GGUF base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF
- GGUF Unsloth: https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B-GGUF
- Licencia: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/LICENSE
- Herramienta Wisp: https://github.com/centillex-labs/wisp

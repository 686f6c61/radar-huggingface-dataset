# flintglass/PrismParse-2B-GGUF

## Resumen

PrismParse-2B es un modelo de visión-lenguaje (VLM) ultracompacto especializado en OCR y parseo estructurado de documentos: tablas de PDF científicos, recibos, facturas y expresiones matemáticas en LaTeX. Lo desarrolla Flintglass Labs bajo licencia Apache 2.0 y se publica en dos variantes (2B y 4B); esta ficha cubre las cuantizaciones GGUF del modelo de 2B, que incluyen el proyector visual `mmproj` necesario para la inferencia multimodal.

El modelo resuelve un problema muy concreto: extraer estructura fiable (HTML de tablas, JSON de facturas y recibos, LaTeX de fórmulas) a partir de imágenes de documentos, con un tamaño que permite ejecución en CPU, Apple Silicon y GPUs de consumo. Según la model card, con aproximadamente 1.880 millones de parámetros supera en su nicho a modelos cuatro veces mayores: declara un 79,58 % de Cell F1 y un 90,98 % de 1-NED en HTML sobre tablas de PDF científicos, un 95,07 % de 1-NED y un 57,04 % de Exact Match en OCR de LaTeX, y un 100 % de JSON válido en recibos y facturas.

La relevancia actual está en el despliegue en el borde (*edge*): el formato GGUF con cuantización Q4_K_M ocupa 1,2 GB y se integra directamente en `llama.cpp`, `llama-server` (API compatible con OpenAI) y Ollama, lo que permite montar un servicio de digitalización documental sin depender de la nube. El modelo base es `flintglass/PrismParse-2B` y la arquitectura declarada en las etiquetas es `qwen3_5`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-language transformer (etiqueta `qwen3_5` en la model card; detalles internos no disponibles) |
| Parámetros totales | 1.881.825.088 (≈1,88 B; la model card indica "2.2B", discrepancia no aclarada) |
| Parámetros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | 8192 tokens en el ejemplo de `llama-server` (máximo oficial no disponible) |
| Tipos de cuantización | Q4_K_M, Q6_K, Q8_0 (GGUF); proyector visual en F16 |
| Idiomas soportados | Inglés y multilingüe (sin listado de idiomas concreto) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |
| Componente visual | `PrismParse-2B-mmproj-F16.gguf` (638 MB), obligatorio para inferencia multimodal |
| Tamaño del repo | 5,5 GB |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de la etiqueta `qwen3_5` y de que se trata de un VLM con proyector visual separado (`mmproj`), el patrón habitual en `llama.cpp` para modelos multimodales: un codificador de imagen cuyas representaciones se proyectan al espacio del modelo de lenguaje. No se especifican el número de capas, las dimensiones ocultas, el mecanismo de atención ni si emplea atención lineal u otras variantes.

Tampoco se publican en la información disponible el volumen de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF, DPO o ajuste supervisado específico para cada tarea. La model card menciona seis *prompts* de tarea definidos (tablas, recibos, facturas, LaTeX y otros), lo que sugiere un ajuste orientado a instrucciones por tarea, pero no se aportan detalles del proceso. No se han publicado innovaciones técnicas destacables (decodificación especulativa, atención lineal, etc.) en la información disponible.

## Capacidades

- OCR de documentos: extracción de texto a partir de imágenes de páginas, tablas y formularios.
- Extracción de tablas a HTML estructurado (`<table><thead>…</thead><tbody>…</tbody></table>`) con métricas declaradas de Cell F1 y 1-NED.
- OCR de expresiones matemáticas a LaTeX, con modo de temperatura 0 recomendado para máxima determinismo.
- Parseo de recibos y facturas a JSON con validación de formato (100 % de JSON válido según la model card).
- Generación de texto conversacional (etiqueta `conversational`) además de las tareas de parseo.
- Soporte multilingüe declarado, aunque el único idioma explícito es el inglés.
- Integración con `llama.cpp`, `llama-server` (API compatible con OpenAI) y Ollama.
- No se documenta soporte de *tool calling*, razonamiento multi-paso ni modo *thinking* en la información disponible.

## Casos de uso

- Digitalización de tablas en artículos científicos: enviar la imagen de una tabla de PDF y obtener HTML limpio listo para insertar en un CMS o en un pipeline de publicación; el modelo declara métricas específicas para este escenario.
- Extracción de datos de facturas: procesar lotes de facturas escaneadas y obtener JSON con campos estructurados, aprovechando la garantía de JSON válido declarada para integrarse en sistemas de contabilidad.
- Automatización de gastos con recibos: un servicio local en CPU o Apple Silicon que convierte fotos de tickets en registros JSON para herramientas de gestión de gastos, sin enviar imágenes a terceros.
- Conversión de fórmulas matemáticas a LaTeX: digitalizar apuntes, libros o exámenes escaneados y generar LaTeX editable para Overleaf o sistemas de composición.
- Procesamiento documental en el borde (*edge*): desplegar el modelo Q4_K_M (1,2 GB) en dispositivos con poca memoria o sin GPU para OCR en tiempo real de documentos capturados por cámara.
- Servicio OCR autoalojado con API compatible con OpenAI: levantar `llama-server` con `--jinja` y exponer un endpoint multimodal interno para que otras aplicaciones envíen imágenes y reciban HTML, JSON o LaTeX.
- Extracción de tablas de informes financieros o técnicos en pipelines ETL: usar el modelo como paso de normalización de tablas escaneadas a HTML antes de parsearlas a CSV o bases de datos.

## Benchmarks y rendimiento

Resultados declarados en la model card (sin detalle de metodología ni del conjunto de evaluación en la información disponible):

| Tarea | Métrica | PrismParse-2B | Comparación declarada |
|---|---|---|---|
| Tablas de PDF científicos | Cell F1 | 79,58 % | supera a `Qwen/Qwen3.5-9B` (4× mayor) |
| Tablas de PDF científicos | HTML 1-NED | 90,98 % | supera a `Qwen/Qwen3.5-9B` |
| OCR de LaTeX (matemáticas) | 1-NED | 95,07 % | no disponible |
| OCR de LaTeX (matemáticas) | Exact Match | 57,04 % | no disponible |
| Recibos y facturas | JSON válido | 100 % | no disponible |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks generales.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: Q4_K_M ≈ 1,2 GB de pesos + 638 MB del proyector visual F16 (≈1,9 GB en total, más overhead de contexto); Q6_K ≈ 1,5 GB + 638 MB; Q8_0 ≈ 1,9 GB + 638 MB.
- Cabe en GPUs de consumo: cualquier GPU con 4 GB o más de VRAM (GTX 1650, RTX 3050, RTX 4060, etc.); también en CPU y Apple Silicon.
- GPU recomendadas para mayor throughput: RTX 4090, A100 o H100, aunque el modelo está optimizado para despliegue ligero y no requiere estas tarjetas.
- Opciones de despliegue: `llama.cpp` (`llama-mtmd-cli`), `llama-server` con API compatible con OpenAI, Ollama y cualquier runtime que cargue GGUF con soporte `mmproj`. No se documenta soporte de vLLM o TGI en la información disponible.
- Latencia y throughput: no disponibles; la model card solo califica Q4_K_M como "ultra-rápido" para edge/CPU/Apple Silicon, sin cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| PrismParse-2B (esta ficha) | ≈1,88 B | 8192 en ejemplo | Apache 2.0 | GGUF + safetensors | Especializado en OCR documental; declara superar a Qwen3.5-9B en tablas y LaTeX |
| `Qwen/Qwen3.5-9B` | 9 B (según la model card) | no disponible | no disponible | no disponible | Referencia de comparación citada por el autor; 4× mayor |
| PrismParse-4B | no disponible | no disponible | Apache 2.0 | no disponible | Variante mayor de la misma familia, referenciada en la model card |

No se dispone de datos suficientes en la información proporcionada para comparar con otras alternativas de OCR/VLM (por ejemplo, modelos tipo Donut, Nougat o VLMs generalistas) en parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- El modelo está especializado en OCR y parseo documental; su rendimiento en tareas generales de razonamiento, código o matemáticas no está documentado y probablemente sea limitado.
- Los benchmarks declarados proceden del propio autor y no se detalla el conjunto de evaluación ni el protocolo, por lo que deben tomarse con cautela hasta una validación independiente.
- Existe una discrepancia entre el recuento real de parámetros (1,88 B) y el "2.2B" de la model card; conviene verificar requisitos de memoria con el dato real.
- El único idioma explícito es el inglés; el soporte "multilingual" no está detallado y puede degradarse en documentos en castellano u otros idiomas.
- Riesgo de alucinación en campos no visibles o de baja calidad de imagen: aunque se declare 100 % de JSON válido, la validez sintáctica no garantiza que los valores extraídos sean correctos.
- Requiere cargar el `mmproj` F16 junto con el GGUF; olvidarlo impide la inferencia multimodal.
- Licencia Apache 2.0 permite uso comercial, pero no se ofrece garantía ni soporte por parte del autor.
- El repositorio tiene muy poca tracción (1 like, ~1.071 descargas) y fue creado en noviembre de 2026; la madurez y el mantenimiento a largo plazo no están contrastados.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/flintglass/PrismParse-2B-GGUF
- Modelo base: https://huggingface.co/flintglass/PrismParse-2B
- Variante 4B: https://huggingface.co/flintglass/PrismParse-4B

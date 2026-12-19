# asogwa001/brand-extractor-smollm2-135m

## Resumen

`brand-extractor-smollm2-135m` es un modelo de lenguaje pequeño (135 millones de parámetros) especializado en una única tarea de extracción de información: identificar la marca a partir del título de un producto de comercio electrónico. Lo desarrolla el usuario de Hugging Face `asogwa001` mediante un ajuste fino completo (full fine-tune) del modelo base `HuggingFaceTB/SmolLM2-135M`.

El modelo resuelve un problema concreto de catálogos de producto: los títulos suelen mezclar marca, variante, formato y categoría sin estructura, y extraer la marca de forma fiable es necesario para normalización de catálogo, deduplicación, análisis de surtido o filtrado de marketplace. La salida es una cadena de texto con la marca, o el literal `NONE` cuando el título no contiene marca identificable.

Su relevancia práctica radica en el tamaño: con 134,5 millones de parámetros y un repositorio de 0,3 GB, puede ejecutarse en CPU o en GPU de gama baja, lo que permite procesar cientos de miles de títulos en pipelines de ingesta sin depender de modelos de gran escala. La ventana de contexto y los tipos de cuantización no están documentados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo Llama (heredada de SmolLM2-135M) |
| Parametros totales | 134.515.008 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en bfloat16 en el repositorio) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tarea | Extraccion de marca en titulos de producto (text-generation con prompt estructurado) |
| Modelo base | HuggingFaceTB/SmolLM2-135M |
| Tamano del repositorio | 0,3 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `SmolLM2-135M`, un transformer decoder-only de la familia Llama con 134,5 millones de parámetros. El autor realizó un ajuste fino completo (todos los pesos, no LoRA ni adaptadores) sobre aproximadamente 341.000 títulos de producto de comercio electrónico del Reino Unido, durante 2 épocas. No se documentan en la información disponible detalles sobre la composición del dataset, el esquema exacto de prompts de entrenamiento, el uso de RLHF/DPO ni hiperparámetros de entrenamiento.

La innovación técnica relevante no está en la arquitectura sino en la formulación de la tarea: el modelo se usa como generador condicionado por un prompt de tres campos (`vendor`, `name`, `breadcrumb`) y devuelve la marca tras el prefijo `brand:`. La decodificación recomendada es greedy (`do_sample=False`) con un máximo de 16 tokens nuevos y parada en el token EOS, lo que hace la inferencia determinista y barata. No se mencionan técnicas como decodificación especulativa, atención lineal ni modos de razonamiento.

## Capacidades

- Extracción de marca a partir de títulos de producto de comercio electrónico, con contexto adicional de vendedor (`vendor`) y ruta de categoría (`breadcrumb`).
- Devolución del literal `NONE` cuando el título no contiene una marca identificable.
- Generación de texto condicionada por prompt estructurado con campos etiquetados.
- Inferencia determinista mediante decodificación greedy.
- Capacidad multilingüe: limitada al inglés según los metadatos del modelo.
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Normalización de catálogo en comercio electrónico: procesar títulos de producto en lote para poblar el campo `brand` de una base de datos de catálogo, usando el prompt de tres campos (`vendor`, `name`, `breadcrumb`) y decodificación greedy para obtener resultados reproducibles.
- Deduplicación de productos entre marketplaces: extraer la marca de títulos procedentes de distintos vendedores para agrupar variantes del mismo producto y detectar listados duplicados.
- Enriquecimiento de datos de surtido y análisis de categoría: etiquetar automáticamente miles de títulos de una categoría (por ejemplo, pasta o despensa) para medir cuota de marca y detectar productos de marca blanca mediante la salida `NONE`.
- Filtrado de listados en pipelines de ingesta: descartar o marcar títulos que no contienen marca antes de enviarlos a un sistema de publicación, reduciendo el trabajo manual de revisión.
- Procesamiento masivo en entornos con recursos limitados: al ser un modelo de 135 millones de parámetros y 0,3 GB, puede ejecutarse en CPU o en una GPU consumer para procesar cientos de miles de títulos sin coste de API.
- Clasificación previa a búsqueda: generar la marca como campo estructurado para construir índices de búsqueda facetada por marca en un motor de búsqueda interno.
- Extracción de marca en datos históricos o legados: reprocesar catálogos antiguos con títulos heterogéneos para completar metadatos ausentes antes de una migración de plataforma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 0,3 GB de pesos más overhead de activaciones y caché KV; en la práctica cabe en menos de 1 GB de memoria.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobrada; también funciona en CPU para lotes grandes con throughput aceptable.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 1-2 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: `transformers` (uso documentado en la model card), `text-generation-inference` (etiqueta `text-generation-inference` presente en los metadatos) y endpoints compatibles; no se documentan instrucciones para llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `asogwa001/brand-extractor-smollm2-135m` | 134,5 M | No disponible | Extraccion de marca en titulos de producto | Apache 2.0 | Hugging Face |
| `HuggingFaceTB/SmolLM2-135M` (modelo base) | 135 M | No disponible en esta ficha | Generacion de texto general | Apache 2.0 | Hugging Face |
| `HuggingFaceTB/SmolLM2-360M` | 360 M | No disponible en esta ficha | Generacion de texto general | Apache 2.0 | Hugging Face |

La comparativa se limita al modelo base y a su variante de mayor tamaño de la misma familia, ya que no se dispone de información sobre otros modelos especializados en extracción de marca. Frente al modelo base, este ajuste fino sustituye la generación general por una tarea acotada con formato de salida fijo; frente a `SmolLM2-360M`, ofrece menor tamaño a costa de una especialización estrecha.

## Limitaciones y advertencias

- Especialización muy estrecha: el modelo está ajustado para extraer marcas de títulos de producto y no debe esperarse un rendimiento fiable en otras tareas de generación de texto.
- Entrenado con títulos de comercio electrónico del Reino Unido: el vocabulario de marcas y la estructura de títulos reflejan ese dominio, por lo que puede fallar con catálogos de otros países o sectores.
- Idioma limitado al inglés según los metadatos; no hay evidencia de soporte para títulos en otros idiomas.
- Riesgo de alucinación: al ser un modelo generativo, puede producir marcas inventadas o parciales en títulos ambiguos; la decodificación greedy reduce la variabilidad pero no elimina el error.
- Salida `NONE` como caso especial: cualquier fallo de formato en la salida (texto adicional tras la marca) debe gestionarse en el pipeline de post-procesado.
- Datos de evaluación ausentes: no hay benchmarks publicados, por lo que la precisión real en producción debe medirse con un conjunto de validación propio antes de desplegar.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base `SmolLM2-135M` y de los datos de entrenamiento, cuya composición no está documentada.
- Sin información sobre sesgos conocidos ni sobre el proceso de filtrado del dataset de 341.000 títulos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/asogwa001/brand-extractor-smollm2-135m
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M

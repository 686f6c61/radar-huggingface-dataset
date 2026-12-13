# G-reen/model-family-detector

## Resumen

G-reen/model-family-detector es un adaptador LoRA de clasificación de texto construido sobre el modelo base unsloth/gemma-3-4b-it. Su propósito es la detección de texto generado por IA y, más concretamente, la atribución de familia de modelo: identificar a qué familia de LLM corresponde un texto dado. El autor es el usuario de Hugging Face G-reen y el repositorio se publicó en octubre de 2026, con la última actualización en noviembre del mismo año.

El modelo se distribuye como un adaptador PEFT (LoRA) en formato safetensors, con un tamaño de repositorio de 0,5 GB, lo que refleja únicamente los pesos del adaptador y no los del modelo base. Emplea una arquitectura de dos cabezas (two-head) sobre Gemma 3 de 4 mil millones de parámetros, orientada a tareas de clasificación de texto en inglés. Está etiquetado como text-classification y su acceso es restringido (gated), requiriendo aceptar las condiciones en Hugging Face.

Su relevancia radica en el nicho de la atribución de autoría de texto generado por IA, un problema creciente en entornos académicos, editoriales y de moderación de contenido, donde no basta con detectar que un texto es sintético, sino que interesa identificar qué familia de modelos lo produjo. La información pública disponible sobre el modelo es muy limitada: no hay resultados de benchmarks, no se detalla la composición del dataset de entrenamiento más allá de los nombres de los conjuntos de datos referenciados, y el modelo no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Gemma 3, con dos cabezas de clasificación (two-head) |
| Parametros totales | No disponible (adaptador LoRA sobre un modelo base de 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Gemma 3 4B, no confirmada en la información) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | gemma-terms-of-use-plus-mixed-dataset-licenses (licencia "other") |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado mediante PEFT sobre el modelo base unsloth/gemma-3-4b-it, una variante de Gemma 3 de 4 mil millones de parámetros ajustada por Unsloth. La innovación declarada es una estructura de dos cabezas (two-head), presumiblemente una para la detección de texto generado por IA y otra para la atribución de la familia de modelo, aunque la información proporcionada no detalla la configuración exacta de dichas cabezas ni la función de pérdida empleada.

En cuanto a los datos de entrenamiento, los tags del repositorio referencian varios conjuntos de datos del propio autor: model-family-step23-train, model-family-step23-test, model-family-step1-train, model-family-step1-test, model-family-gen-prompts y model-family-gen-batch1. Los nombres sugieren un entrenamiento por etapas (step1, step23) con conjuntos de prompts generados y lotes de generación, pero no se especifica el número de tokens, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. No hay información sobre innovaciones adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Clasificación de texto para detección de contenido generado por IA.
- Atribución de familia de modelo: identificación de la familia de LLM que produjo un texto.
- Entrenado específicamente para la tarea de model-attribution y llm-family.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (es un modelo de clasificación, no generativo en su uso previsto).
- Capacidades multilingües: limitadas al inglés según los tags del repositorio.
- Capacidades especiales: estructura de dos cabezas (two-head) para las tareas de detección y atribución.

## Casos de uso

- Moderación de contenido en plataformas: el modelo puede clasificar textos enviados por usuarios para señalar posibles contenidos generados por IA, integrándose en pipelines de revisión previa a la publicación.
- Integridad académica: universidades y editores pueden emplearlo como señal auxiliar para detectar trabajos generados por LLM y, adicionalmente, identificar la familia de modelo empleada, lo que aporta contexto en procesos de revisión.
- Atribución forense de textos: en investigaciones sobre desinformación o suplantación de identidad, la capacidad de atribuir la familia de modelo permite trazar el origen probable del contenido sintético.
- Auditoría de datasets: las organizaciones que compran o recopilan corpus pueden usar el modelo para filtrar textos sintéticos y estimar qué proporción del corpus proviene de cada familia de LLM.
- Análisis de mercado de contenidos: agencias y medios pueden monitorizar qué familias de modelos generan el contenido que circula en su sector, útil para estudios de adopción tecnológica.
- Detección en pipelines de publicación automatizada: integrado como clasificador previo en sistemas de gestión de contenidos que reciben artículos de terceros, para marcar los que requieren verificación humana.
- Investigación sobre detección de IA: sirve como componente base para experimentos académicos sobre atribución de autoría, dado su enfoque específico en familias de modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,5 GB, pero requiere cargar el modelo base Gemma 3 de 4B para la inferencia.
- VRAM estimada para inferencia en precisión completa (bf16): aproximadamente 8-10 GB para el modelo base de 4B más el adaptador.
- VRAM estimada con cuantización de 4 bits: aproximadamente 3-4 GB, aunque no se confirman cuantizaciones publicadas para este adaptador.
- GPU recomendadas: A100, H100 o L40S para despliegues de producción; RTX 4090, RTX 3090 o RTX 4080 para desarrollo y pruebas.
- Cabe en GPU de consumo: sí, en tarjetas con al menos 8 GB de VRAM para el modelo base en bf16, o menos con cuantización.
- Opciones de despliegue: al ser un adaptador PEFT, se puede servir con vLLM, TGI o transformers + PEFT; no se confirma soporte para llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La categoría de detección y atribución de texto generado por IA incluye herramientas como clasificadores basados en RoBERTa o detectores comerciales, pero no se aportan datos que permitan una comparación rigurosa de parámetros, contexto, rendimiento o licencia con este modelo.

## Limitaciones y advertencias

- Acceso restringido (gated): requiere aceptar las condiciones en Hugging Face antes de descargar el modelo.
- Licencia mixta: gemma-terms-of-use-plus-mixed-dataset-licenses, lo que implica restricciones adicionales derivadas de los términos de uso de Gemma y de las licencias de los datasets de entrenamiento; es necesario revisarlas antes de un uso comercial.
- Idiomas: solo inglés, lo que limita su aplicabilidad en castellano u otros idiomas.
- Sin benchmarks publicados: no hay evidencia cuantitativa de precisión, recall o robustez frente a textos adversarios o parafraseados.
- Riesgo de falsos positivos y negativos: como todo clasificador de detección de IA, puede fallar ante textos humanos con estilo similar al sintético o ante textos generados con técnicas de evasión.
- Sesgos desconocidos: no se documenta la composición del dataset de entrenamiento, por lo que no se pueden evaluar sesgos de dominio, género o estilo.
- Modelo de nicho y sin tracción: cero descargas y cero likes en el momento de la consulta, lo que sugiere ausencia de validación por parte de la comunidad.
- Dependencia del modelo base: el rendimiento está condicionado por Gemma 3 4B y por la calidad de los datos de entrenamiento del adaptador, no documentada.
- Uso previsto limitado a clasificación: no debe emplearse como modelo generativo ni como asistente conversacional.

## Enlaces

- Hugging Face: https://huggingface.co/G-reen/model-family-detector
- Modelo base: https://huggingface.co/unsloth/gemma-3-4b-it
- Dataset de entrenamiento step23: https://huggingface.co/datasets/G-reen/model-family-step23-train
- Dataset de test step23: https://huggingface.co/datasets/G-reen/model-family-step23-test
- Dataset de entrenamiento step1: https://huggingface.co/datasets/G-reen/model-family-step1-train
- Dataset de test step1: https://huggingface.co/datasets/G-reen/model-family-step1-test
- Dataset de prompts generados: https://huggingface.co/datasets/G-reen/model-family-gen-prompts
- Dataset de lote de generación: https://huggingface.co/datasets/G-reen/model-family-gen-batch1

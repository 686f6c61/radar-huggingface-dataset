# ekfrnsl33/iroun-math-tutor-v1

## Resumen
iroun-math-tutor-v1 es un ajuste fino de google/gemma-4-12b-it desarrollado por el grupo de investigación docente surcoreano CORE LAB «Irounideul». Está especializado en tutoría de matemáticas para primaria y secundaria (K-12, de 3.º de primaria a 1.º de bachillerato en el sistema coreano) en coreano, con soporte secundario de inglés. Resuelve tres tareas sobre una única arquitectura multimodal de 12B: resolución de problemas, diagnóstico estructurado del error del alumno en JSON y generación de preguntas socráticas que no revelan la respuesta.

La particularidad técnica es el control de modo de razonamiento mediante la bandera enable_thinking del plantilla de chat: con ella activa el modelo resuelve y diagnostica; con ella desactivada produce respuestas breves dirigidas al alumno. Conserva intactos el torre de visión y el proyector multimodal del modelo base, por lo que acepta entrada imagen-texto (enunciados con figuras). Se publica en BF16 (5 shards safetensors, unos 24 GB) y su relevancia actual es que representa un ejemplo de ajuste por RLVR y SFT para un dominio educativo acotado y con requisitos de seguridad pedagógica (no filtrar la solución).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma4UnifiedForConditionalGeneration (modelo multimodal imagen-texto derivado de gemma-4-12b-it) |
| Parametros totales | 11.959.730.224 |
| Parametros activos | No aplica (sin datos de MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (la configuracion de ejemplo usa --max-model-len 8192) |
| Tipos de cuantizacion | BF16 publicado; FP8 soportado segun la model card (16 GB de VRAM); otros formatos no disponibles |
| Idiomas soportados | Coreano (principal), ingles |
| Licencia | Gemma Terms of Use (derivado de google/gemma-4-12b-it) |
| Formato de pesos | safetensors (5 shards, 677 tensores, ~23-24 GB), bfloat16 |

## Arquitectura y entrenamiento
El modelo parte de google/gemma-4-12b-it y mantiene su pila multimodal completa: torre de visión y proyector multimodal sin modificar. Sobre esa base se aplica un linaje de ajuste en varias etapas: primero SFT dual-mode sobre una base limpia junto con RLVR (etapa w5-clean-rlvr); después r02-v6-sft, orientado a alinear el diagnóstico de errores en la solución del alumno y las preguntas socráticas; por último r02-v6.5-figtxt, que añade 2.842 ejemplos de cadena de pensamiento para describir figuras y diagramas sin filtrar la respuesta, junto con SFT de repetición estratificada.

La innovación principal es el doble modo de inferencia controlado por enable_thinking: el modelo aprende a emitir razonamiento interno cuando se activa y a responder de forma concisa y no reveladora cuando se desactiva, de modo que un mismo conjunto de pesos sirve tanto para evaluación interna como para interacción directa con el estudiante. No se especifican en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset ni si se emplearon RLHF o DPO fuera del RLVR mencionado.

## Capacidades
- Generación de texto y razonamiento matemático en coreano para niveles K-12.
- Resolución de problemas paso a paso con verificación de la solución del alumno.
- Diagnóstico estructurado de errores en JSON con campos como verdict (correct, incorrect, insufficient) y first_error_step.
- Tutoría socrática en modo sin razonamiento: preguntas o pistas de 1 o 2 frases que no revelan la respuesta final.
- Comprensión de imágenes y figuras (entrada image-text-to-text) con descripción de figuras sin filtrar la solución.
- Conversación multi-turno con plantilla de chat de estilo ChatML y parámetros de muestreo configurables.
- Capacidad multilingüe limitada: coreano como idioma principal e inglés secundario.
- No se documenta soporte explícito de tool calling ni function calling en la información disponible.

## Casos de uso
- Corrección asistida de deberes en un aula: el docente envía la solución manuscrita (escaneada o transcrita) y obtiene un JSON con veredicto y primer paso erróneo, lo que permite clasificar de forma automática los errores por tipo.
- Generación de pistas durante la práctica autónoma: con enable_thinking desactivado, el alumno recibe preguntas de 1 o 2 frases que le guían sin desvelar el resultado, reduciendo la tentación de copiar la respuesta.
- Evaluación diagnóstica a escala: procesar en lote cientos de respuestas de una prueba y agregar los campos del JSON para identificar los conceptos con mayor tasa de error por curso.
- Definición de planes de refuerzo personalizados: usando el campo first_error_step, un sistema aguas arriba selecciona ejercicios del mismo concepto y vuelve a pasar por el tutor en turnos sucesivos.
- Soporte en plataformas educativas coreanas: integrado como servicio vLLM con API compatible con OpenAI, se conecta a un LMS existente y atiende consultas en coreano con contexto de varias páginas de transcripción.
- Interpretación de enunciados con figuras: el modelo acepta la imagen del diagrama junto al texto y describe la figura sin revelar el resultado, útil para geometría y problemas gráficos.
- Formación de docentes: generar explicaciones de errores típicos y preguntas modelo a partir de soluciones reales, revisadas después por el profesorado antes de su uso en clase.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada en BF16: unos 24 GB para pesos, más memoria para el contexto (con --max-model-len 8192 el consumo sube por encima de los 24 GB).
- La model card indica explícitamente GPU de al menos 24 GB en BF16 y 16 GB en FP8.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 de 24 GB para BF16 con contexto moderado; tarjetas de 16 GB solo con cuantización FP8 u otra equivalente.
- Cabe en GPU de consumo solo en el rango alto: RTX 4090 o RTX 5090 de 24 GB o más, con margen limitado para contexto largo.
- Despliegue: vLLM (recomendado por el autor), transformers con AutoModelForImageTextToText y AutoProcessor. No se mencionan llama.cpp, Ollama ni TGI en la documentación disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| iroun-math-tutor-v1 | 11,96 B | No disponible | Si (torre preservada) | Coreano, ingles | Gemma Terms of Use | Hugging Face (descargas 0, likes 0) |
| google/gemma-4-12b-it | 12 B (base) | No disponible | Si | Multilingue (segun base) | Gemma Terms of Use | Hugging Face, ampliamente usado |
| Alternativas de tutoría matemática ajustadas sobre Gemma | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

No se han identificado en la información disponible otros modelos comparables de la misma categoría (tutor de matemáticas K-12 en coreano con diagnóstico JSON); el único punto de comparación directo es su modelo base, google/gemma-4-12b-it, del que hereda arquitectura, licencia y capacidades multimodales.

## Limitaciones y advertencias
- Orientado a uso docente: la propia model card advierte de que las soluciones y diagnósticos pueden contener errores y deben ser revisados por un profesor antes de entregarlos al alumno.
- Riesgo de alucinación en razonamiento matemático: aunque está entrenado para verificar paso a paso, no hay benchmarks publicados que cuantifiquen su precisión.
- Cobertura de idiomas reducida: coreano como idioma principal e inglés como secundario; el rendimiento en castellano u otros idiomas no está garantizado.
- No se deben introducir datos personales identificativos del alumno; la model card lo señala de forma explícita.
- Licencia Gemma Terms of Use y política de usos prohibidos de Gemma: revisar las condiciones antes de un uso comercial o de redistribución del ajuste.
- Disponibilidad muy baja en el Hub (0 descargas, 0 likes, creado el 24 de diciembre de 2026): no hay evidencia externa de validación ni comunidad de soporte.
- La ventana de contexto oficial no se documenta; los ejemplos usan 8192 tokens y no se debe asumir más sin verificar la configuración del modelo.
- Información de entrenamiento incompleta: sin número de tokens, composición del dataset ni detalle de las fases de RLVR más allá de la nomenclatura de las etapas.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/ekfrnsl33/iroun-math-tutor-v1
- Modelo base: https://huggingface.co/google/gemma-4-12b-it
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms

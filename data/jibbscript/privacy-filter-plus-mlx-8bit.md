# Jibbscript/privacy-filter-plus-mlx-8bit

## Resumen

privacy-filter-plus-mlx-8bit es una compilación cuantizada a 8 bits en formato MLX del modelo Jibbscript/privacy-filter-plus, un detector de información personal identificable (PII) para texto en inglés. El modelo base es un ajuste fino de openai/privacy-filter (Apache-2.0) que conserva sus 8 clases de PII originales y añade cuatro nuevas: edad, género, organización y condición médica. Esta variante está pensada para ejecución local en silicio de Apple (chips de la serie M), de modo que la detección y el redactado de datos personales ocurra antes de que el texto abandone el dispositivo del usuario.

Se trata de un modelo de clasificación de tokens (token-classification) con 49 etiquetas en esquema BIES (O más BIES por 12 clases), empaquetado en un único archivo `weights.safetensors` de aproximadamente 1,58 GB. La cuantización es afín de 8 bits con tamaño de grupo 64, realizada con el conversor MLX de OpenMed. El repositorio ocupa 1,6 GB y se distribuye bajo licencia Apache-2.0.

Su relevancia actual reside en el despliegue de detección de PII totalmente local en hardware de consumo Apple, sin depender de API externas, y en la ampliación de categorías sensibles (salud, género, edad, organización ligada a una persona concreta) que el modelo original no cubre. No obstante, las métricas publicadas por el autor muestran una precisión baja en las clases nuevas, lo que exige revisión humana en flujos donde un fallo de detección tenga consecuencias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder para clasificación de tokens (token-classification); arquitectura interna exacta del checkpoint base no disponible |
| Parametros totales | no disponible (pesos cuantizados de 1,58 GB en int8) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 afín, tamaño de grupo 64 (MLX) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), manifiesto `openmed-mlx.json` |

## Arquitectura y entrenamiento

El modelo es un clasificador de tokens con 49 etiquetas: la etiqueta `O` más 12 clases codificadas en esquema BIES (Begin, Inside, End, Single). Las 8 clases heredadas de openai/privacy-filter corresponden a categorías de PII estándar, y las cuatro nuevas (`age`, `gender`, `organization`, `medical_condition`) ocupan los identificadores 33 a 48 en el orden indicado. Los umbrales de decisión específicos de cada clase nueva están incorporados en el sesgo de la cabeza de clasificación (edad -2, género -3, organización -3, condición médica -2), de modo que basta aplicar un umbral plano de 0,5.

El ajuste fino se entrenó exclusivamente con texto sintético o con licencia comercial: NVIDIA Nemotron-PII (CC-BY-4.0), conjuntos sintéticos de PII de Gretel (Apache-2.0) y documentos generados y anotados por Qwen/Qwen3-30B-A3B-Instruct-2507 (Apache-2.0). No se añadieron datos de personas reales y los conjuntos de evaluación nunca se usaron en entrenamiento. Las clases nuevas se entrenaron con etiquetas plateadas generadas por LLM, lo que explica en parte su menor calidad. La conversión a MLX 8 bits se realizó con el conversor de OpenMed; el autor indica que esta compilación coincide con el checkpoint bf16 en el 92,6 % de los spans (por solapamiento) sobre 60 documentos de desarrollo, perdiendo algunos spans cercanos al umbral en las etiquetas nuevas.

## Capacidades

- Detección y etiquetado de PII en texto en inglés a nivel de token, con 12 clases en total.
- Clases heredadas del modelo base: las 8 categorías de PII de openai/privacy-filter (detalle exacto no disponible en la información proporcionada).
- Clases nuevas: `age` y `gender` de una persona concreta; `organization` solo cuando está ligada a una persona privada específica (empleador, centro educativo, aseguradora, clínica tratante, banco, arrendador); `medical_condition` de una persona concreta (trastorno, lesión, alergia, embarazo, grupo sanguíneo, medicación o procedimiento, incluidas líneas de antecedentes familiares).
- Soporte para redactado: el modelo etiqueta spans que pueden enmascararse o eliminarse antes de enviar el texto fuera del dispositivo.
- No soporta tool calling, function calling, razonamiento multi-paso ni generación de texto: es exclusivamente un detector.
- Capacidad multilingüe: no; solo inglés.
- Ejecución local en Apple silicon mediante el formato MLX y el manifiesto OpenMed MLX.

## Casos de uso

- Redactado previo al envío a chatbots: el modelo se ejecuta en el Mac del usuario y etiqueta nombres, edades, condiciones médicas u organizaciones antes de que el texto pegado se transmita a una API externa, reduciendo la exposición de datos personales.
- Cumplimiento de privacidad en herramientas internas: integrado en un editor o formulario corporativo, marca los campos con PII para que el usuario los revise antes de guardar o compartir el documento.
- Anonimización de registros clínicos en inglés: detecta condiciones médicas, edades y organizaciones (clínica tratante) en notas, aunque la precisión baja de `medical_condition` (~30 %) obliga a revisión manual y a no usarlo como única barrera.
- Saneado de logs y tickets de soporte: procesa texto de incidencias para eliminar datos personales antes de almacenarlo o enviarlo a sistemas de analítica.
- Preprocesado de datasets para entrenamiento: filtra PII en corpus en inglés antes de incorporarlos a pipelines de entrenamiento, con revisión de los falsos negativos en las clases nuevas.
- Prototipado y evaluación local sin GPU: al ejecutarse en MLX sobre Apple silicon, permite a investigadores probar detección de PII en su portátil sin infraestructura dedicada.
- Filtro de segunda capa en aplicaciones de escritorio macOS: combinado con reglas deterministas (expresiones regulares para correos o teléfonos), cubre categorías semánticas que las reglas no capturan.

## Benchmarks y rendimiento

Evaluación RedactPII golden eval v1.0.0, split de test (2.414 documentos), umbral 0,5, según el autor:

| Compilación | Recall core | Precisión | F2 | Documentos limpios marcados |
|---|---|---|---|---|
| openai/privacy-filter MLX 8-bit | 90,6 | 90,0 | 90,4 | 47,2 % |
| privacy-filter-plus MLX 8-bit | 92,5 | 90,8 | 92,2 | 42,2 % |

Recall de las clases nuevas en el mismo split: edad 73,4; género 42,0; organización 37,2; condición médica 31,9 (el modelo base no etiqueta ninguna de estas clases). El autor advierte que parte de la mejora en recall core proviene de las clases nuevas. Sobre documentos reales reservados, la precisión de `medical_condition` es de aproximadamente el 30 % y la de `organization` del 54 %. En kalyan-ks/pii-zero (sin PII), se marca algún falso positivo en el 79,6 % de los documentos, frente al 76,6 % del modelo base.

## Requisitos de hardware

- VRAM/unificada estimada: los pesos ocupan unos 1,58 GB en int8; con overhead de ejecución, se recomienda al menos 3-4 GB de memoria unificada disponible.
- Hardware objetivo: Apple silicon (serie M1, M2, M3, M4 y posteriores) mediante MLX; no está pensado para GPU NVIDIA.
- Cabe en cualquier Mac con Apple silicon con 8 GB o más de memoria unificada, incluidos modelos de gama de entrada.
- Despliegue: runtime MLX con manifiesto `openmed-mlx.json` (formato OpenMed MLX). Los runtimes que esperan `rptools-mlx.json` pueden reescribir el campo `format`. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Clases PII | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| privacy-filter-plus-mlx-8bit | no disponible (1,58 GB int8) | no disponible | 12 | Apache-2.0 | Hugging Face, MLX |
| openai/privacy-filter | no disponible | no disponible | 8 | Apache-2.0 | Hugging Face |
| Jibbscript/privacy-filter-plus (bf16) | no disponible | no disponible | 12 | Apache-2.0 | Hugging Face |

El modelo base y su versión bf16 son las alternativas directas. Frente a openai/privacy-filter, esta compilación añade cuatro clases y mejora el recall core (92,5 frente a 90,6) y la precisión (90,8 frente a 90,0), pero comparte el problema de falsos positivos en documentos limpios (42,2 % frente a 47,2 %). Frente al checkpoint bf16 de privacy-filter-plus, la versión 8 bits reduce el peso y permite ejecución en Apple silicon, a costa de perder algunos spans cercanos al umbral. No se dispone de comparación con otros detectores de PII en la información proporcionada.

## Limitaciones y advertencias

- Solo inglés; no se ha validado en otros idiomas.
- Las clases nuevas se entrenaron con etiquetas plateadas de LLM; `organization` es la más ruidosa y sigue marcando algunas marcas públicas cercanas a una persona.
- `medical_condition` y `organization` sobreactivan: precisión aproximada del 30 % y 54 % en documentos reales reservados.
- Elevado índice de falsos positivos en documentos sin PII: 79,6 % de documentos marcados en kalyan-ks/pii-zero, frente al 76,6 % del modelo base.
- El recall de las clases nuevas es bajo (género 42,0; condición médica 31,9), por lo que no debe usarse como única garantía de anonimización; el autor recomienda revisar siempre la salida redactada donde un fallo importe.
- La cuantización 8 bits pierde algunos spans cercanos al umbral respecto al checkpoint bf16.
- Licencia Apache-2.0 permite uso comercial, pero deben conservarse los avisos de openai/privacy-filter y la atribución a Nemotron-PII (CC-BY-4.0).
- Sin datos publicados de longitud de contexto, latencia ni throughput; conviene validar el rendimiento en el hardware concreto antes de producción.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema de validación muy limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jibbscript/privacy-filter-plus-mlx-8bit
- Modelo base del ajuste fino: https://huggingface.co/Jibbscript/privacy-filter-plus
- Modelo original de OpenAI: https://huggingface.co/openai/privacy-filter
- Conjunto de evaluación sin PII: https://huggingface.co/datasets/kalyan-ks/pii-zero
- NVIDIA Nemotron-PII: https://huggingface.co/datasets/nvidia/Nemotron-PII
- Qwen3-30B-A3B-Instruct-2507: https://huggingface.co/Qwen/Qwen3-30B-A3B-Instruct-2507

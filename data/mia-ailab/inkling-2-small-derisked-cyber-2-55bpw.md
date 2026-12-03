# Mia-AiLab/Inkling-2-Small-DERISKED-Cyber-2.55bpw

## Resumen

Inkling-2-Small-DERISKED-Cyber-2.55bpw es una cuantización de 2,55 bits por peso (bpw) del modelo multimodal Inkling-2-Small-Derisked, publicado por Mia-AiLab sobre el modelo base de Blackfrost-Research. Se trata de un modelo de arquitectura Mixture-of-Experts (MoE) con aproximadamente 100.900 millones de parámetros totales, orientado a tareas de imagen-texto-a-texto y conversación, y distribuido en formato EXL3 para su uso con ExLlamaV3.

La relevancia de esta ficha radica en su carácter de artefacto de despliegue: el interés no está en el modelo original, sino en la compresión extrema (2,55 bpw) que permite ejecutar un MoE de ~100B en hardware de gama alta de consumo o en estaciones compactas como la DGX Spark de NVIDIA, mencionada explícitamente en las etiquetas del repositorio. El sufijo "DERISKED" y "Cyber" sugiere una variante con ajustes de seguridad o alineación respecto al modelo base, aunque no se documenta el detalle.

El acceso está restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar los pesos. La licencia es específica del proyecto ("inkling-2"), no estándar, lo que obliga a revisar los términos antes de cualquier uso comercial. El repositorio ocupa 205,3 GB y solo declara soporte para inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer; cuantización EXL3 (ExLlamaV3) |
| Parámetros totales | 100.877.561.856 (~100,9 B) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | EXL3 a 2,55 bpw (esta variante); el modelo base admite otras cuantizaciones no detalladas |
| Idiomas soportados | inglés (en) |
| Licencia | "inkling-2" (licencia propia, no estándar); acceso restringido (gated) |
| Formato de pesos | safetensors con cuantización EXL3 (ExLlamaV3); tag "tensorfold" |

## Arquitectura y entrenamiento

El modelo base es un Mixture-of-Experts de tipo transformer con unos 100,9 mil millones de parámetros totales. La variante aquí descrita aplica cuantización EXL3 (el formato de ExLlamaV3) a 2,55 bits por peso, lo que reduce el peso en disco y en memoria a costa de precisión numérica. El tag "tensorfold" apunta a una técnica de empaquetado o plegado de tensores propia del ecosistema de cuantización empleado, aunque no se documenta su funcionamiento en la información disponible.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si el modelo base pasó por RLHF, DPO u otras fases de alineación. El sufijo "DERISKED" indica que Blackfrost-Research publicó una versión con modificaciones orientadas a reducir riesgos (probablemente de seguridad o de comportamiento), pero no se detalla el método. Tampoco se especifican innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional multi-turno (pipeline image-text-to-text).
- Procesamiento de entradas de imagen y texto combinadas (modelo multimodal).
- Razonamiento y respuesta en inglés; no se declara soporte multilingüe.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte explícito de agentes o razonamiento multi-paso.
- No se documenta modo "thinking", audio ni otras capacidades especiales.
- El tamaño MoE (~100,9 B totales) sugiere capacidad de razonamiento complejo, pero no hay benchmarks que lo confirmen.

## Casos de uso

- Despliegue en estaciones compactas: la etiqueta "dgx-spark" indica que la cuantización a 2,55 bpw está pensada para ejecutarse en la NVIDIA DGX Spark, donde un MoE de ~100B no cabría en precisión completa; se usaría como asistente local multimodal.
- Análisis de documentos con imágenes: al aceptar entradas image-text-to-text, puede procesar capturas, diagramas o páginas escaneadas junto a preguntas en inglés para extracción de información.
- Asistente conversacional local con privacidad: al ejecutarse en hardware propio, permite conversaciones multi-turno sin enviar datos a la nube, adecuado para entornos con requisitos de confidencialidad.
- Prototipado de aplicaciones multimodales: investigadores pueden evaluar el comportamiento de un MoE de ~100B cuantizado antes de invertir en infraestructura de precisión completa.
- Evaluación de cuantización extrema: útil como caso de estudio para medir la degradación de calidad de EXL3 a 2,55 bpw frente al modelo base en tareas de visión y lenguaje.
- Investigación sobre alineación y seguridad: la variante "DERISKED" permite comparar el comportamiento del modelo base frente a la versión con ajustes de riesgo en escenarios controlados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: con 100,9 B de parámetros a 2,55 bpw, el peso de los pesos ronda los 32 GB; sumando overhead de contexto y caché KV, se recomienda un mínimo de ~40-48 GB de VRAM.
- GPU recomendadas: NVIDIA DGX Spark (mencionada en las etiquetas), A100 80 GB, H100, RTX 6000 Ada (48 GB) o configuraciones multi-GPU.
- GPU de consumo: cabe potencialmente en RTX 5090 (32 GB) solo si el overhead es mínimo; en RTX 4090 (24 GB) no cabe en esta cuantización.
- Despliegue: ExLlamaV3 (formato EXL3 nativo); no se garantiza compatibilidad con vLLM, llama.cpp, Ollama o TGI para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Inkling-2-Small-DERISKED-Cyber-2.55bpw | ~100,9 B (MoE) | no disponible | "inkling-2" (gated) | Hugging Face, acceso restringido |
| Modelo base Inkling-2-Small-Derisked | ~100,9 B (MoE) | no disponible | no disponible | Hugging Face |
| Alternativas de ~100B MoE | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente para comparar rendimiento con modelos de la misma categoría.

## Limitaciones y advertencias

- La cuantización a 2,55 bpw introduce pérdida de precisión; la calidad puede degradarse frente al modelo base, especialmente en tareas de visión y razonamiento fino.
- Solo soporta inglés; no es adecuado para producción en castellano u otros idiomas.
- Acceso restringido: requiere aceptar condiciones en Hugging Face, lo que limita la automatización de descargas.
- Licencia "inkling-2" no estándar: es imprescindible revisar los términos antes de uso comercial; no se confirma permiso de explotación comercial.
- Riesgo de alucinación inherente a los modelos generativos; no hay datos de evaluación que lo cuantifiquen.
- No se documentan sesgos conocidos ni medidas de mitigación.
- Compatibilidad limitada al ecosistema ExLlamaV3; no hay soporte confirmado en otros runners.
- El sufijo "Cyber" y "DERISKED" sugiere modificaciones no documentadas; conviene validar el comportamiento en el dominio de aplicación antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mia-AiLab/Inkling-2-Small-DERISKED-Cyber-2.55bpw
- Modelo base: https://huggingface.co/Blackfrost-Research/Inkling-2-Small-Derisked

# CyberNative-AI/Colibri_8b_v0.1_q5_gguf

## Resumen

Colibri 8B v0.1 Q5 GGUF es la cuantización en formato GGUF (concretamente Q5_K_M) de un modelo conversacional de 8.030.277.632 parámetros publicado por CyberNative AI LLC en mayo de 2024. El modelo se presenta como un asistente de ciberseguridad y, según los registros del repositorio, tendría como modelo base Dolphin 2.9 Llama 3 8B, aunque el propio autor indica que esa ascendencia no puede verificarse con registros primarios de entrenamiento.

El repositorio contiene un único archivo de 5.732.999.488 bytes (≈5,7 GB) con arquitectura `llama` según la cabecera GGUF, ventana de contexto de 8192 tokens y token de fin de turno `<|im_end|>`. La plantilla de chat embebida es ChatML, distinta de la plantilla instruct estándar de Llama 3.

La ficha es relevante ahora, sobre todo, como advertencia: la model card está marcada como archivada y sin mantenimiento, reconoce que la procedencia del corpus de entrenamiento no está verificada (se hablaba de unas 35 000 parejas pregunta/respuesta de textos de ciberseguridad sin evidencia de URLs, titulares de derechos ni licencias), y señala que el modelo podría ser una versión "uncensored" y generar contenido inseguro, inexacto o inapropiado. El autor recomienda explorar modelos más recientes para tareas de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | llama (transformer denso, según cabecera GGUF) |
| Parametros totales | 8.030.277.632 |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | 8192 tokens |
| Tipos de cuantizacion | Q5_K_M (GGUF); no disponible información sobre otras cuantizaciones del repositorio |
| Idiomas soportados | no disponible |
| Licencia | llama3 (Meta Llama 3 Community License Agreement) |
| Formato de pesos | GGUF (archivo único `colibri_ggml-model-Q5_K_M.gguf`, 5.732.999.488 bytes) |

## Arquitectura y entrenamiento

La cabecera GGUF declara arquitectura `llama` con 8.030.277.632 parámetros, lo que corresponde a un transformer denso de la familia Llama 3 8B. No se dispone de detalles adicionales sobre configuración de capas, cabezas de atención ni innovaciones técnicas (decodificación especulativa, atención lineal, etc.). El token de fin de turno es `<|im_end|>` y la plantilla de chat embebida es ChatML, con un sistema sugerido: "You are Colibri, an advanced cybersecurity AI assistant developed by CyberNative AI."

Sobre el entrenamiento, la model card original afirmaba un corpus de aproximadamente 35 000 parejas pregunta/respuesta derivadas de textos de ciberseguridad. El propio autor ha retirado esa descripción y declara que no puede evidenciar las fuentes, URLs, titulares de derechos, licencias ni registros de transformación de esas parejas; la procedencia queda, por tanto, sin verificar. Los registros del repositorio apuntaban a Dolphin 2.9 Llama 3 8B como modelo upstream, pero CyberNative AI indica que no puede verificar esa línea de ascendencia. No hay información sobre técnicas de alineamiento (RLHF, DPO) ni sobre composición detallada del dataset.

## Capacidades

- Generación de texto conversacional en formato ChatML con turnos sistema/usuario/asistente.
- Asistente especializado en ciberseguridad según su prompt de sistema, aunque no hay evaluación publicada que respalde esa especialización.
- Conversación multiturno dentro de una ventana de 8192 tokens.
- Compatible con endpoints de Hugging Face (`endpoints_compatible` en los tags del Hub).
- Etiquetas del Hub: `gguf`, `conversational`, `license:llama3`, `region:us`.
- No hay evidencia en la información disponible de tool calling, function calling, capacidades de agente, visión, audio, modo de razonamiento extendido ni soporte multilingüe declarado.

## Casos de uso

- Evaluación y auditoría de modelos de ciberseguridad: el modelo puede cargarse en Ollama o `llama.cpp` para estudiar cómo responde un asistente de seguridad cuantizado en Q5_K_M con contexto de 8192 tokens y plantilla ChatML.
- Laboratorio de pruebas de alineamiento y seguridad: al tratarse de un modelo potencialmente derivado de una variante "uncensored", sirve para medir tasas de respuestas inseguras con conjuntos de prompts controlados.
- Prototipado local en estaciones de trabajo con recursos limitados: el archivo GGUF de ≈5,7 GB permite ejecutar inferencia en CPU o en GPUs de consumo mediante Ollama (`ollama run hf.co/CyberNative-AI/Colibri_8b_v0.1_q5_gguf`) para validar plantillas y flujos.
- Enseñanza de cuantización GGUF: el ejemplo ilustra cómo un modelo Llama 3 8B se empaqueta en un único archivo con metadatos de arquitectura, contexto y plantilla de chat embebida.
- Integración en pipelines de Hugging Face Endpoints: los tags indican compatibilidad con endpoints, de modo que puede desplegarse vía API para pruebas de integración con formato ChatML y stop token `<|im_end|>`.
- Reproducción de formatos de prompt: útil para comparar la plantilla ChatML embebida frente a la plantilla instruct estándar de Llama 3 en runners que leen o ignoran el chat template del GGUF.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo pesa ≈5,7 GB (Q5_K_M); con la overhead de contexto de 8192 tokens y KV cache, se puede esperar un consumo del orden de 6-8 GB en GPU, aunque no se proporcionan cifras oficiales.
- GPU recomendadas: no disponible información oficial; por tamaño, encaja en GPUs de consumo de 8 GB o más y en GPUs de datacenter como A100 u H100 para servir múltiples peticiones.
- Cabe en GPU de consumo (por ejemplo, RTX 3060 Ti/3070/4060 Ti de 8 GB o superiores), aunque el margen con 8 GB es ajustado con contexto largo.
- Opciones de despliegue: Ollama (comando documentado en la model card) y otros runners de GGUF como `llama.cpp`, que leen la plantilla embebida; el propio autor indica que si el runner no la aplica hay que configurar ChatML y detener la generación en `<|im_end|>`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Estado / notas |
|---|---|---|---|---|---|
| Colibri 8B v0.1 Q5 GGUF (este) | 8,03 B | 8192 | GGUF Q5_K_M | Llama 3 Community | Archivado, procedencia no verificada |
| Foundation-Sec-1.1-8B-Instruct (Cisco, noviembre 2025) | 8 B (según la model card) | no disponible | GGUF Q4_K_M oficial | no disponible en la información | Recomendado por el propio autor como alternativa más reciente; sin comparación realizada |
| Dolphin 2.9 Llama 3 8B | 8 B (presunto upstream) | no disponible | no disponible | Llama 3 Community | Ascendencia no verificada por CyberNative AI |

No se dispone de más alternativas comparables en la información proporcionada.

## Limitaciones y advertencias

- Repositorio archivado y sin mantenimiento desde mayo de 2024; la model card recomienda modelos más recientes.
- Procedencia del corpus de entrenamiento no verificada: se hablaba de ≈35 000 parejas Q/A sobre ciberseguridad sin evidencia de fuentes, derechos ni licencias.
- Ascendencia a Dolphin 2.9 Llama 3 8B no verificable; esa variante se describe como "uncensored", por lo que el modelo puede producir contenido de ciberseguridad inseguro, inexacto o inapropiado.
- Riesgo de alucinación no medido y ausencia de benchmarks publicados.
- Licencia Llama 3 con Meta Llama 3 Community License Agreement y política de uso aceptable; el uso comercial queda sujeto a dichos términos y a la atribución en `NOTICE`.
- Plantilla de chat ChatML en lugar del formato instruct estándar de Llama 3; runners que no lean el chat template embebido producirán salidas incorrectas si no se configura a mano.
- No se declaran idiomas soportados; no hay información sobre sesgos, tool calling ni capacidades de agente.
- Adecuación a producción: muy limitada dado el estado archivado, la falta de benchmarks y los problemas de procedencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CyberNative-AI/Colibri_8b_v0.1_q5_gguf
- Modelo fuente (sin cuantizar): https://huggingface.co/CyberNative-AI/Colibri_8b_v0.1
- Organización: https://huggingface.co/CyberNative-AI
- Sitio del autor: https://cybernative.ai/
- Alternativa recomendada por el autor: https://huggingface.co/fdtn-ai/Foundation-Sec-1.1-8B-Instruct
- GGUF oficial de la alternativa: https://huggingface.co/fdtn-ai/Foundation-Sec-1.1-8B-Instruct-Q4_K_M-GGUF
- Ollama: https://ollama.com/
- Política de uso aceptable de Meta Llama 3: https://llama.meta.com/llama3/use-policy

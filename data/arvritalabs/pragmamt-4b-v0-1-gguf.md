# ArvritaLabs/PragmaMT-4B-v0.1-GGUF

## Resumen

PragmaMT-4B-v0.1 es un modelo de traducción automática de 4.326 millones de parámetros desarrollado por ArvritaLabs (Arvrita), especializado en convertir texto code-mixed y romanizado —principalmente Tenglish (telugu escrito con alfabeto latino) e Hinglish— al inglés. Se distribuye exclusivamente en formato GGUF cuantizado a 4 bits (Q4_K_M, 2,8 GB) para ejecución local con llama.cpp, lo que lo sitúa en el rango de modelos desplegables en hardware de consumo.

El modelo parte de Qwen/Qwen3.5-4B mediante un fine-tuning con LoRA sobre aproximadamente 160.000 ejemplos de traducción, seguido de un entrenamiento adicional con pares de traducciones correctas e incorrectas orientado a reducir errores de negación. La versión publicada es una mezcla ponderada de dos de sus versiones entrenadas, comprimida a 4 bits.

Su relevancia radica en el nicho que cubre: la traducción de registros informales y romanizados que los modelos generalistas manejan con dificultad. Según la model card, mejora a su modelo base en COMET-22 sobre mensajes de chat en Tenglish (83,6 frente a 74,9) y sobre el conjunto IN22 (79,1 frente a 54,9), aunque en el resto de idiomas su rendimiento es equivalente al de Qwen3.5-4B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-4B, fine-tuning LoRA) |
| Parametros totales | 4.326.350.848 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (4 bits) |
| Idiomas soportados | te, hi, ar, zh, fr, ja, ko, pt, ru, es, en |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen3.5-4B, un transformer denso de 4.326 millones de parámetros, mediante un fine-tuning con LoRA sobre aproximadamente 160.000 ejemplos de traducción. Posteriormente se aplicó una fase de entrenamiento con pares de traducciones correctas e incorrectas, diseñada específicamente para reducir la pérdida de negaciones ("not"), un error frecuente en traducción automática de registros informales.

La versión publicada es una mezcla ponderada de dos versiones entrenadas del modelo, comprimida a 4 bits en formato GGUF. La model card reconoce que parte de los datos de entrenamiento se generó con la misma herramienta de romanización empleada para construir el conjunto de evaluación IN22, lo que introduce un sesgo favorable en esa métrica. No se detalla la composición completa del dataset ni el número de tokens de entrenamiento; los datos y sus licencias se remiten a CREDITS.md en el repositorio.

## Capacidades

- Traducción al inglés desde Tenglish (telugu romanizado mezclado con inglés) e Hinglish (hindi romanizado mezclado con inglés).
- Traducción al inglés desde telugu, hindi, árabe, chino, francés, japonés, coreano, portugués, ruso y español.
- Preservación de significado, tono, nombres propios, números y emojis en la traducción.
- Manejo de mensajes de chat informales y párrafos cortos.
- Modo de razonamiento (thinking) desactivable; la model card recomienda desactivarlo y usar temperatura 0 para traducción.
- Compatible con endpoints (tag endpoints_compatible) y con llama.cpp.
- No soporta tool calling ni capacidades de agente de forma documentada.
- No dispone de visión ni audio.

## Casos de uso

- Atención al cliente en mercados indios: traducción de mensajes entrantes en Tenglish o Hinglish a inglés para que agentes o sistemas de ticketing los procesen, aprovechando su entrenamiento específico en registros coloquiales.
- Moderación de contenido en comunidades bilingües: normalización al inglés de mensajes romanizados antes de pasarlos por clasificadores de toxicidad o spam entrenados en inglés.
- Procesamiento de encuestas y feedback: conversión de respuestas abiertas en telugu romanizado a inglés para análisis de sentimiento y agregación estadística.
- Localización inversa de soporte técnico: traducción de transcripciones de chat de soporte al inglés para documentación interna y bases de conocimiento.
- Investigación en lingüística computacional: estudio de fenómenos de code-mixing y romanización con un modelo pequeño, local y de licencia permisiva que permite inspección y experimentación.
- Pipelines de datos multilingües: preprocesado de corpus en once idiomas hacia inglés para alinear datasets de entrenamiento, con la ventaja de ejecutarse en local sin coste por token.
- Prototipado en dispositivos sin conectividad: despliegue en portátiles o estaciones de trabajo sin GPU dedicada gracias al tamaño de 2,8 GB en Q4_K_M.

## Benchmarks y rendimiento

Métricas COMET-22 (mayor es mejor). El primer resultado de PragmaMT corresponde al archivo de 4 bits; el resto, a los modelos de tamaño completo.

| Prueba | PragmaMT | Qwen3.5-4B (base) |
|---|---|---|
| 100 mensajes de chat escritos a mano (Tenglish) | 83,6 | 74,9 |
| 1.503 frases cotidianas (IN22) | 79,1 | 54,9 |
| 100 mensajes, tras convertir Tenglish a escritura telugu | 86,4 | 87,2 |

Referencia externa citada en la model card: Claude Opus 5.5 obtiene 92,2 en los 100 mensajes de chat.

## Requisitos de hardware

- VRAM estimada: aproximadamente 3 GB para el archivo Q4_K_M de 2,8 GB más overhead de contexto; el modelo no se distribuye en otras cuantizaciones.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM; tarjetas como RTX 3060, RTX 4060, RTX 4090 o superiores lo ejecutan con holgura.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas discretas modernas y en equipos con memoria unificada (Apple Silicon, iGPU con asignación suficiente).
- Despliegue: llama.cpp es la vía documentada; también es compatible con entornos que consumen GGUF (Ollama, servidores compatibles con endpoints). No se documenta soporte de vLLM ni TGI para este formato.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PragmaMT-4B-v0.1 | 4,33 B | no disponible | Traducción code-mixed a inglés | Apache-2.0 | GGUF en HF |
| Qwen3.5-4B (base) | 4,33 B | no disponible | Modelo generalista multilingüe | Apache-2.0 | Pesos completos en HF |
| Claude Opus 5.5 | no disponible | no disponible | Modelo propietario de gran escala | Propietaria | API alojada |

Frente a Qwen3.5-4B, PragmaMT mejora la traducción de Tenglish romanizado (83,6 frente a 74,9 en COMET-22) pero no supera al base en el resto de idiomas ni cuando la entrada ya está en escritura telugu. Frente a modelos alojados de gran escala como Claude Opus 5.5, la diferencia es notable (92,2 frente a 83,6 en la misma prueba), compensada por la ejecución local y la licencia permisiva.

## Limitaciones y advertencias

- Errores de significado: la model card advierte de negaciones perdidas y de nombres, fechas o números incorrectos; no debe usarse para mensajes médicos, legales o de seguridad.
- Traducción unidireccional: solo traduce hacia inglés, no en sentido inverso.
- Alcance limitado a mensajes y párrafos cortos; no está diseñado para documentos largos.
- Sesgo de evaluación: el conjunto IN22 se romanizó con la misma herramienta que generó parte de los datos de entrenamiento, lo que favorece artificialmente esa métrica.
- Hinglish menos evaluado que Tenglish; el rendimiento en ese par está menos validado.
- En el resto de idiomas (árabe, chino, francés, etc.) no supera a su modelo base, por lo que no aporta ventaja fuera del nicho code-mixed.
- Única cuantización disponible (Q4_K_M), lo que impide ajustar el equilibrio precisión/tamaño.
- Riesgo de alucinación inherente a un modelo de 4B, agravado en entradas ambiguas o muy coloquiales.
- Licencia Apache-2.0: permite uso comercial, modificación y redistribución sin restricciones adicionales, manteniendo las obligaciones habituales de atribución y aviso de licencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ArvritaLabs/PragmaMT-4B-v0.1-GGUF
- Guía de instalación en GitHub: https://github.com/Arvrita/PragmaMT
- Sitio del autor: https://arvrita.com
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B

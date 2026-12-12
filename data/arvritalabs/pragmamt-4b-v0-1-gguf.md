# ArvritaLabs/PragmaMT-4B-v0.1-GGUF

## Resumen

PragmaMT 4B v0.1 es un modelo de traducción especializado desarrollado por ArvritaLabs (Arvrita) que convierte Tenglish (telugu escrito con caracteres latinos), Hinglish y otras diez lenguas a inglés. Está construido mediante un ajuste fino con LoRA sobre Qwen/Qwen3.5-4B, un transformer denso de 4.326.350.848 parámetros, y se distribuye en formato GGUF cuantizado a 4 bits para ejecución local con llama.cpp. Su propuesta diferencial es el tratamiento del código mezclado y el texto romanizado, un fenómeno muy común en mensajería real que los modelos multilingües generalistas suelen manejar con dificultad.

La relevancia del modelo reside en su enfoque acotado: en lugar de competir en traducción general, optimiza el par romanizado-a-inglés en mensajes cortos de chat. Según la model card, supera a su modelo base en la tarea específica (COMET-22 de 83,6 frente a 74,9 en 100 mensajes escritos a mano), aunque en el resto de idiomas se mantiene a la par de Qwen3.5-4B. Es una versión temprana (v0.1) publicada bajo licencia Apache-2.0.

El modelo solo traduce hacia inglés, está pensado para mensajes y párrafos cortos, y no debe emplearse en contextos médicos, legales o de seguridad según advierte el propio autor. Su tamaño reducido (2,8 GB en Q4_K_M) permite desplegarlo en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen/Qwen3.5-4B) |
| Parametros totales | 4.326.350.848 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (2,8 GB); otras cuantizaciones no disponibles |
| Idiomas soportados | te, hi, ar, zh, fr, ja, ko, pt, ru, es, en |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer denso de aproximadamente 4.326 millones de parámetros, y se ajusta mediante LoRA sobre un conjunto de unos 160.000 ejemplos de traducción. Posteriormente se aplica un entrenamiento adicional con pares de traducciones correctas e incorrectas orientado a reducir los errores de negación (pérdida de partículas como "not"). La versión publicada es una mezcla ponderada de dos de las versiones entrenadas, cuantizada a 4 bits.

La model card indica que parte de los datos de entrenamiento se generaron con una herramienta de transliteración a caracteres latinos, lo que introduce un sesgo favorable en el benchmark IN22 (cuyas frases fueron respelladas con la misma herramienta). No se detalla la composición completa del dataset ni el número total de tokens de entrenamiento; las licencias de los datos se recogen en el fichero CREDITS.md del repositorio.

## Capacidades

- Traducción de Tenglish (telugu romanizado mezclado con inglés) a inglés.
- Traducción de Hinglish (hindi romanizado mezclado con inglés) a inglés, con menor grado de validación según el autor.
- Traducción a inglés desde telugu, hindi, árabe, chino, francés, japonés, coreano, portugués, ruso y español.
- Preservación de significado, tono, nombres propios, números y emojis en la salida.
- Modo conversacional con prompt de sistema configurable por idioma de origen.
- Compatibilidad con endpoints (tag endpoints_compatible) y ejecución local vía llama.cpp.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido; la model card recomienda desactivar el pensamiento (thinking) para traducción.

## Casos de uso

- Traducción de mensajes de chat en soporte al cliente: el modelo convierte mensajes de usuarios que escriben en Tenglish o Hinglish a inglés para que un equipo anglófono los entienda, manteniendo nombres, cifras y emojis.
- Moderación de comunidades multilingües: normalizar a inglés los mensajes romanizados de foros y grupos de mensajería antes de aplicar filtros automáticos o clasificadores entrenados en inglés.
- Procesamiento de encuestas y formularios abiertos: convertir respuestas de texto libre en lenguas romanizadas a inglés para su análisis agregado y etiquetado.
- Localización inversa de contenido: traducir reseñas, comentarios y tickets de soporte escritos en diez lenguas distintas a un inglés común para su triaje y enrutado.
- Asistencia a agentes humanos: ofrecer una capa de traducción en tiempo real dentro de herramientas de atención con temperatura 0 y prompt de sistema fijo, reduciendo la dependencia de APIs externas.
- Investigación en lingüística computacional: servir como línea base reproducible (Apache-2.0, 4 bits, ejecución local) para estudiar traducción de código mezclado y romanización.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse en local con llama.cpp, permite traducir mensajes sensibles sin enviarlos a servicios en la nube.

## Benchmarks y rendimiento

Métricas COMET-22 (mayor es mejor). La puntuación de PragmaMT corresponde al fichero de 4 bits; las de Qwen3.5-4B, al modelo completo.

| Prueba | PragmaMT 4B v0.1 | Qwen3.5-4B (base) |
|---|---|---|
| 100 mensajes de chat escritos a mano (Tenglish) | 83,6 | 74,9 |
| 1.503 frases cotidianas (IN22, respelladas) | 79,1 | 54,9 |
| 100 mensajes, Tenglish convertido antes a escritura telugu | 86,4 | 87,2 |

Referencia externa citada en la model card: Claude Opus 5.5 obtiene 92,2 en la prueba de los 100 mensajes. El autor advierte que la prueba IN22 favorece a PragmaMT porque sus frases se respellaron con la misma herramienta usada para parte de los datos de entrenamiento. No se publican resultados de MMLU, HumanEval ni GSM8K.

## Requisitos de hardware

- VRAM estimada: en torno a 3-4 GB para el fichero Q4_K_M de 2,8 GB, incluyendo overhead de contexto y caché KV.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son sobredimensionadas para este tamaño.
- Cabe en GPU de consumo: sí, en modelos con 4 GB o más de VRAM (por ejemplo, RTX 3050 8 GB, RTX 4060, RTX 4090). También puede ejecutarse en CPU.
- Opciones de despliegue: llama.cpp (soporte oficial según la model card), Ollama y otros runners compatibles con GGUF; el tag endpoints_compatible sugiere integración con servidores de inferencia tipo OpenAI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| PragmaMT 4B v0.1 | 4,33 B | No disponible | Traducción romanizado a inglés | Apache-2.0 | GGUF |
| Qwen3.5-4B (base) | ~4 B | No disponible | Modelo generalista multilingüe | Apache-2.0 | Safetensors y otros |
| Claude Opus 5.5 | No disponible | No disponible | Modelo propietario de propósito general | Propietaria | API |

Frente a Qwen3.5-4B, PragmaMT mejora la traducción de Tenglish romanizado (83,6 frente a 74,9) pero no supera al base en otras lenguas ni cuando la entrada ya está en escritura telugu (86,4 frente a 87,2). Frente a Claude Opus 5.5, el autor reconoce una diferencia de 8,6 puntos en la prueba de 100 mensajes, a cambio de ejecución local y licencia permisiva. No se dispone de comparaciones con otros modelos especializados en código mezclado.

## Limitaciones y advertencias

- Solo traduce hacia inglés; no genera traducciones a otras lenguas.
- Diseñado para mensajes y párrafos cortos, no para documentos largos.
- Errores de significado documentados: pérdida de negaciones, nombres, fechas o números incorrectos.
- No apto para contextos médicos, legales o de seguridad, según el propio autor.
- El benchmark IN22 está sesgado a favor del modelo por la herramienta de respellado empleada.
- El rendimiento en Hinglish está menos validado que el de Tenglish.
- La longitud de contexto no está publicada; conviene limitar las entradas a fragmentos breves.
- Versión temprana (v0.1): no se garantiza estabilidad ni correcciones futuras.
- Riesgo de alucinación inherente a un modelo de 4 B, especialmente en entidades y cifras.
- Licencia Apache-2.0: permite uso comercial, modificación y redistribución, manteniendo el aviso de licencia y atribución.

## Enlaces

- Hugging Face: https://huggingface.co/ArvritaLabs/PragmaMT-4B-v0.1-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Web del autor: https://arvrita.com
- Demo online: https://arvrita.com/try/
- Guía de instalación (GitHub): https://github.com/Arvrita/PragmaMT
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Créditos y licencias de datos: CREDITS.md en el repositorio del modelo
- Licencia: LICENSE en el repositorio del modelo

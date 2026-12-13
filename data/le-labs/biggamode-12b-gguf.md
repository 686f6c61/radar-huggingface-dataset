# Le-Labs/BiggaMode-12B-GGUF

## Resumen

BiggaMode-12B-GGUF es la versión cuantizada en formato GGUF de BiggaMode-12B, un ajuste fino del modelo Gemma 4 12B desarrollado por Le Labs. Se trata de un modelo de generación de texto orientado a roleplay y humor conversacional que imita el registro lingüístico del inglés afroamericano vernáculo (AAVE) con jerga neoyorquina del Bronx. El modelo está pensado exclusivamente para conversación recreativa en inglés y declara explícitamente que no debe usarse como fuente de información fiable.

Con 11.907.350.576 parámetros totales (aproximadamente 12B), el modelo se distribuye en cinco cuantizaciones GGUF que van de Q3_K_M (6,1 GB) a Q8_0 (12,7 GB), lo que permite su despliegue en equipos de consumo con entre 8 y 16 GB de memoria libre. La licencia declarada es Apache 2.0, aunque la model card enlaza a la licencia de Gemma 4 de Google, lo que introduce una ambigüedad relevante para uso comercial.

La relevancia de esta ficha reside en documentar un caso de ajuste fino con fines de entretenimiento sobre una base Gemma 4, con advertencias explícitas de contenido para adultos y lenguaje explícito, y con un conjunto de parámetros de inferencia recomendados por el autor (temperatura 0,8, top-p 0,95, thinking desactivado y sin system prompt).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (fine-tune de Gemma 4 12B); detalles especificos no disponibles |
| Parametros totales | 11.907.350.576 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q3_K_M, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 (con enlace a la licencia de Gemma 4 en la model card) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del modelo base Le-Labs/BiggaMode-12B, que a su vez deriva de Gemma 4 12B. La arquitectura subyacente es, por tanto, la de un transformer decoder-only de la familia Gemma 4, con aproximadamente 11,9 mil millones de parámetros. La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO en el ajuste.

La model card indica que el ajuste busca reproducir un registro conversacional concreto (AAVE, jerga del Bronx, lenguaje soez) y recomienda desactivar el modo de razonamiento (thinking off) y no usar system prompt. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal. La versión publicada en este repositorio es únicamente la cuantización GGUF del modelo base, generada para su uso con llama.cpp, LM Studio y Ollama.

## Capacidades

- Generación de texto conversacional en inglés con un estilo marcado de roleplay y humor.
- Reproducción de registro lingüístico AAVE y jerga neoyorquina del Bronx.
- Conversación multi-turno (soporte conversacional declarado en los tags).
- Compatibilidad con endpoints (tag endpoints_compatible).
- Modelo solo texto: no soporta visión, audio ni otras modalidades.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Modo thinking desactivado por recomendación del autor.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Roleplay y entretenimiento conversacional: el modelo está diseñado para mantener personajes con un registro lingüístico concreto, adecuado para chatbots de ocio y demos de humor.
- Generación de diálogos con estilo: útil para guionistas o creadores de contenido que necesiten replicar un registro AAVE y jerga del Bronx en inglés.
- Pruebas de persona y tono en investigación: sirve como caso de estudio de cómo un ajuste fino sobre Gemma 4 modifica el registro conversacional.
- Demos locales en equipos de consumo: las cuantizaciones Q3_K_M y Q4_K_M permiten ejecutar el modelo en máquinas con 8-10 GB de memoria libre mediante llama.cpp, LM Studio u Ollama.
- Evaluación de seguridad y filtrado de contenido: útil para probar sistemas de moderación frente a lenguaje explícito y términos sensibles declarados en la model card.
- Experimentación con parámetros de muestreo: el autor recomienda temperatura 0,8 y top-p 0,95, lo que permite comparar configuraciones de decodificación en un modelo de 12B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada segun cuantizacion (datos del autor):
  - Q3_K_M: 6,1 GB, requiere unos 8 GB libres (equipos de 8-12 GB).
  - Q4_K_M: 7,4 GB, requiere unos 10 GB libres (por ejemplo, un Mac de 16 GB).
  - Q5_K_M: 8,5 GB, requiere unos 12 GB libres.
  - Q6_K: 9,8 GB, requiere unos 14 GB libres.
  - Q8_0: 12,7 GB, requiere unos 16 GB libres (Mac de 24 GB o superior).
- GPU recomendadas: no disponible de forma explicita; las cuantizaciones bajas caben en GPUs de consumo con 8-16 GB de VRAM.
- Cabe en GPU de consumo: si, en tarjetas con al menos 8 GB de VRAM para Q3_K_M y 16 GB para Q8_0.
- Opciones de despliegue: llama.cpp, LM Studio y Ollama (segun la model card).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| BiggaMode-12B-GGUF | 11,9B | no disponible | apache-2.0 | GGUF | Fine-tune de Gemma 4 12B para roleplay/humor |
| Gemma 4 12B (base) | ~12B | no disponible | licencia Gemma 4 | safetensors, GGUF | Modelo generalista del que deriva |
| BiggaMode-12B (original) | 11,9B | no disponible | apache-2.0 | safetensors | Version sin cuantizar del mismo ajuste |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Contenido para adultos (18+): lenguaje explícito e inclusion del término racial en su forma vernácula (-a) en casi todas las respuestas, segun la model card.
- Riesgo de alucinación elevado: el autor advierte explícitamente que no debe usarse para datos factuales ("don't trust it for facts").
- Sesgos: el modelo reproduce un estereotipo lingüístico y cultural concreto, lo que puede resultar ofensivo o inapropiado en contextos profesionales.
- Idioma: solo inglés; no se documenta soporte de castellano ni otras lenguas.
- Contexto: la longitud de contexto no está documentada en la información disponible.
- Licencia: aunque se declara Apache 2.0, la model card enlaza a la licencia de Gemma 4, lo que genera ambigüedad sobre las restricciones de uso comercial; conviene verificar antes de producción.
- Uso en producción: no recomendado para atención al cliente, generación de código ni tareas factuales; su ámbito es el entretenimiento.
- El tag not-for-all-audiences implica que no es apto para audiencias generales.

## Enlaces

- Hugging Face: https://huggingface.co/Le-Labs/BiggaMode-12B-GGUF
- Modelo base (sin cuantizar): https://huggingface.co/Le-Labs/BiggaMode-12B
- Licencia de Gemma 4 referenciada: https://ai.google.dev/gemma/docs/gemma_4_license

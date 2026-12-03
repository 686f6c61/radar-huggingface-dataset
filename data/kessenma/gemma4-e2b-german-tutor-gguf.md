# kessenma/gemma4-e2b-german-tutor-gguf

## Resumen

Gemma 4 E2B German Tutor (GGUF) es una cuantización en formato GGUF de un ajuste fino del modelo Gemma 4 E2B, orientada a la enseñanza del alemán como lengua extranjera dentro de la aplicación Die Kartei. Lo publica el usuario kessenma y deriva directamente del checkpoint `kessenma/gemma4-e2b-german-tutor-4bit`, del que hereda los pesos. Su propósito es servir como tutor conversacional de alemán ejecutable localmente con llama.cpp, sin depender de servicios en la nube.

El modelo cuenta con 4.628.569.635 parámetros (aproximadamente 4,6 mil millones) y se distribuye en dos cuantizaciones: Q4_K_M (3,4 GB) y Q4_0 (3,3 GB). Soporta alemán e inglés y se publica bajo licencia Apache 2.0. La model card indica que el modelo espera los system prompts propios de la aplicación; sin ellos se comporta como un modelo conversacional genérico.

Su relevancia radica en que demuestra un flujo de trabajo de extremo a extremo para desplegar un tutor lingüístico especializado en hardware de consumo: ajuste fino, cuantización a 4 bits, conversión a GGUF y evaluación con una suite propia de 203 frases. No obstante, la documentación pública es mínima y no incluye detalles sobre el dataset de entrenamiento ni resultados de benchmarks estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (derivado de Gemma 4 E2B; arquitectura del modelo base no detallada en la información proporcionada) |
| Parametros totales | 4.628.569.635 |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M, Q4_0 (GGUF); origen en pesos MLX 4-bit |
| Idiomas soportados | Alemán (de), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); checkpoint base en MLX 4-bit |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base Gemma 4 E2B ni la composición del dataset de ajuste fino. La model card remite al checkpoint `kessenma/gemma4-e2b-german-tutor-4bit` para conocer los datos de entrenamiento y el filtrado de salidas que aplica la aplicación. Lo que sí se documenta es el proceso de cuantización: los ficheros GGUF se generaron a partir de los pesos MLX 4-bit, dequantizados a bf16 y posteriormente cuantizados a Q4_K_M y Q4_0.

No se especifica el número de tokens de entrenamiento, si hubo RLHF o DPO, ni innovaciones técnicas como decodificación especulativa o atención lineal. El modelo incluye una plantilla de chat embebida en el propio fichero GGUF, que se activa con el flag `--jinja` de `llama-server`.

## Capacidades

- Generación de texto conversacional en alemán e inglés, orientada a la práctica y corrección de la lengua alemana.
- Función de tutor lingüístico: la model card lo describe como el modelo de tutor de la aplicación Die Kartei, pensado para interacciones de aprendizaje de idiomas.
- Conversación multi-turno (tag `conversational`).
- Compatibilidad con endpoints (tag `endpoints_compatible`) para su despliegue como servicio.
- Ejecución local mediante llama.cpp.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Tutor de alemán en aplicación de escritorio o móvil: el modelo se integra en Die Kartei con sus system prompts específicos para guiar al estudiante en la práctica del idioma, aprovechando que los pesos están optimizados para ese flujo.
- Práctica de conversación offline: al ejecutarse con llama.cpp en local, permite sesiones de conversación en alemán sin conexión ni coste de API, adecuado para entornos con requisitos de privacidad.
- Corrección y explicación de frases: la suite de evaluación propia del autor incluye frases "core", de extensión y reservadas ("held-out"), lo que sugiere un uso centrado en evaluar y corregir producciones del estudiante.
- Despliegue en servidor ligero: con `llama-server` y el flag `--jinja`, puede exponerse como endpoint compatible para un frontend web de aprendizaje de idiomas.
- Prototipado de aplicaciones educativas: sirve como base para desarrolladores que quieran construir sus propios tutores de idioma partiendo de un modelo ya ajustado y cuantizado.
- Investigación sobre ajuste fino y cuantización: el par de checkpoints (MLX 4-bit y GGUF) permite comparar el impacto de la cuantización en la calidad, con puntuaciones de 173 (Q4_K_M), 169 (Q4_0) y 171 (MLX 4-bit) sobre 203 en la suite del autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card incluye únicamente la evaluación propia de la aplicación:

| Variante | Tamano | Puntuacion (sobre 203) |
|---|---|---|
| Q4_K_M (GGUF) | 3,4 GB | 173 |
| Q4_0 (GGUF) | 3,3 GB | 169 |
| MLX 4-bit (referencia) | No disponible | 171 |

Las puntuaciones corresponden a la suite de evaluación de la app (frases core, de extensión y reservadas) con el filtro de salida de la aplicación activado.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,5-4,5 GB para Q4_K_M (3,4 GB de pesos más overhead de contexto y caché KV); en torno a 3,5-4 GB para Q4_0.
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM para Q4_K_M con contexto moderado; tarjetas como RTX 3060, RTX 4060, RTX 4090, A100 o H100 pueden ejecutarlo sobradamente.
- Cabe en GPU de consumo: sí, en modelos con 6 GB o más de VRAM; también puede ejecutarse en CPU con llama.cpp, aunque con menor throughput.
- Opciones de despliegue: llama.cpp (`llama-server` con `--jinja`), y por extensión cualquier herramienta basada en llama.cpp como Ollama o LM Studio (no confirmado explícitamente en la model card).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks estándar ni de especificaciones completas de modelos alternativos en la información proporcionada que permitan una comparación rigurosa. Como referencia contextual, el propio autor compara las variantes del modelo entre sí (Q4_K_M, Q4_0 y MLX 4-bit). Para una comparativa con otros tutores de idioma o modelos de ~4-5B parámetros sería necesario consultar fuentes adicionales no incluidas aquí.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Gemma 4 E2B German Tutor (GGUF) | 4,63B | No disponible | Apache 2.0 | GGUF |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Documentación mínima: la model card remite a otro checkpoint para conocer el entrenamiento y no detalla el dataset, el contexto ni la arquitectura.
- Dependencia de los system prompts de la aplicación: sin ellos, el modelo responde como un chat genérico y pierde su comportamiento de tutor.
- Sesgos conocidos: no documentados; al ser un ajuste sobre un modelo base, puede heredar sesgos de este.
- Riesgo de alucinación: no evaluado en la información disponible; en un contexto educativo, las correcciones gramaticales erróneas son un riesgo relevante.
- Cobertura lingüística limitada a alemán e inglés; no se garantiza un comportamiento adecuado en otros idiomas.
- Longitud de contexto no especificada, lo que dificulta planificar conversaciones largas o documentos extensos.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Gemma subyacente.
- El filtro de salida de la aplicación forma parte de la evaluación reportada; los resultados sin ese filtro pueden diferir.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kessenma/gemma4-e2b-german-tutor-gguf
- Checkpoint base (4-bit): https://huggingface.co/kessenma/gemma4-e2b-german-tutor-4bit

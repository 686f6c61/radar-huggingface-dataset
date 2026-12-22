# Avifenesh/Qwen4-35B-A3B-Dflash2-agentic

## Resumen

Qwen4-35B-A3B-Dflash2-agentic es un modelo borrador (draft model) de decodificación especulativa para el modelo objetivo Qwen/Qwen4-35B-A3B, publicado por el usuario Avifenesh. No es un modelo de lenguaje completo, sino un drafter de 5 capas en BF16 que propone bloques de tokens que el modelo objetivo verifica, acelerando la generación autoregresiva. Está afinado a partir de RadixArk/Qwen4-35B-A3B-Dflash2 (revisión `162f0a5`) manteniendo la misma arquitectura, configuración y estructura de archivos.

El modelo está especializado en el muestreo servido (served sampling) del objetivo, incluyendo turnos agénticos de programación con contextos de entre 12K y 64K tokens. Forma parte de la receta de despliegue de memra para RTX 4090, donde se usa junto a una versión cuantizada del objetivo (Avifenesh/Qwen4-35B-A3B-EXL3-24GB) con contexto de 262.144 tokens y caché KV de 8 bits. Su relevancia radica en que mejora la aceptación del borrador frente al base en dominios como matemáticas y código, con un corte de confianza más alto (0,6 frente a 0,3).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de 5 capas (borrador de decodificación especulativa DFlash2) |
| Parámetros totales | 395.158.784 (metadatos del Hub) |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | Entrenado con 12K a 64K tokens; el despliegue de referencia usa 262.144 tokens en el objetivo |
| Tipos de cuantización | No disponible (pesos publicados en BF16) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (un único archivo BF16) |

## Arquitectura y entrenamiento

El modelo es un drafter DFlash2 de 5 capas con la misma arquitectura y configuración que su base RadixArk/Qwen4-35B-A3B-Dflash2. Su función es proponer secuencias de tokens candidatas que el modelo objetivo Qwen4-35B-A3B valida durante la decodificación especulativa. El entrenamiento se realizó con el propio Qwen4-35B-A3B como profesor: cada fila de entrenamiento fue regenerada por el objetivo con el muestreo de su model card, tanto en modo thinking como no thinking, en turnos simples y multi-turno.

El conjunto de datos comprende aproximadamente 13.900 filas de dominios mixtos (chat, prosa, código, matemáticas y ciencia) más turnos agénticos de programación con contextos de 12K a 64K tokens. El objetivo de entrenamiento es la aceptación: la suma de min(p, q) sobre los 16 candidatos top unarios, dejando fuera de la pérdida la cabeza unaria. Los objetivos de entropía cruzada redujeron la pérdida en validación pero también la aceptación, por lo que se descartaron. El calendario constó de 1.750 pasos con tasa de aprendizaje máxima 1e-5 y 1.500 pasos adicionales a 5e-6, usando la herramienta Myron (`dflash2 train`).

## Capacidades

- Decodificación especulativa como borrador del modelo objetivo Qwen4-35B-A3B.
- Propuesta de bloques de tokens más largos que el drafter base, lo que requiere un corte de confianza más alto (0,6 en memra).
- Cobertura de dominios mixtos: chat, prosa, código, matemáticas y ciencia.
- Soporte de turnos agénticos de programación con contextos largos (12K a 64K tokens).
- Compatibilidad con modos thinking y no thinking del objetivo.
- Integración con el motor memra mediante las variables `MEMRA_Q4E_DFLASH2` y `MEMRA_Q4E_D2_CUTOFF`.

## Casos de uso

- Aceleración de inferencia en RTX 4090: el drafter se combina con Avifenesh/Qwen4-35B-A3B-EXL3-24GB en la receta de memra para elevar el rendimiento de decodificación de 142 tok/s sin drafter a 395-400 tok/s en matemáticas y 277-291 tok/s en código.
- Servicio de chat con contexto largo: permite mantener conversaciones multi-turno con ventanas de hasta 262.144 tokens y caché KV de 8 bits, con tasas de 241-247 tok/s en el dominio de chat.
- Generación de código en producción: al estar afinado con turnos agénticos de programación, es adecuado para pipelines que requieran propuestas rápidas de código verificadas por el objetivo.
- Asistentes de razonamiento matemático: el dominio de matemáticas es donde se observa el mayor rendimiento (395-400 tok/s), útil para servicios de resolución de problemas paso a paso.
- Generación de prosa y contenido editorial: mantiene 229-235 tok/s en prosa, adecuado para aplicaciones de redacción asistida de baja latencia.
- Despliegue de agentes multi-paso: los turnos agénticos de programación con contextos de hasta 64K tokens lo hacen apto para flujos de trabajo con múltiples llamadas a herramientas.
- Evaluación de decodificación especulativa: sirve como referencia para medir la aceptación de borradores frente al base (longitud media aceptada de 3,203 frente a 3,191).

## Benchmarks y rendimiento

Rendimiento de decodificación en memra sobre una RTX 4090, objetivo Avifenesh/Qwen4-35B-A3B-EXL3-24GB, contexto de 262.144 tokens, caché KV de 8 bits, muestreo thinking (temperatura 1,0, top_p 0,95, top_k 20), 12 prompts por dominio y tres semillas. Valores en tok/s, rango sobre las semillas:

| Dominio | Sin drafter | Drafter base, corte 0,3 | Este drafter, corte 0,6 |
|---|---|---|---|
| Matemáticas | 142 | 390 a 399 | 395 a 400 |
| Código | 142 | 282 a 291 | 277 a 291 |
| Chat | 142 | 242 a 244 | 241 a 247 |
| Prosa | 142 | 230 a 235 | 229 a 235 |

El archivo `receipt.json` recoge la aceptación en validación del último paso frente al base: longitud media aceptada de 3,203 frente a 3,191.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 1,6 GB en BF16.
- GPU de referencia: una RTX 4090 con el objetivo cuantizado Avifenesh/Qwen4-35B-A3B-EXL3-24GB.
- Cabe en GPU de consumo: sí, en RTX 4090 según la receta de memra.
- Opciones de despliegue: motor memra (receta `qwen4-4090`); no se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 395-400 tok/s en matemáticas, 277-291 tok/s en código, 241-247 tok/s en chat y 229-235 tok/s en prosa sobre RTX 4090.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Avifenesh/Qwen4-35B-A3B-Dflash2-agentic | 395.158.784 | Entrenado con 12K-64K; despliegue con 262.144 en el objetivo | 395-400 tok/s (matemáticas), 277-291 tok/s (código) en RTX 4090 | Apache-2.0 | Hugging Face, 57 descargas |
| RadixArk/Qwen4-35B-A3B-Dflash2 (base) | No disponible | No disponible | 390-399 tok/s (matemáticas), 282-291 tok/s (código) con corte 0,3 | No disponible | Hugging Face |
| Qwen/Qwen4-35B-A3B (objetivo) | No disponible | No disponible | 142 tok/s sin drafter en RTX 4090 | No disponible | Hugging Face |

## Limitaciones y advertencias

- No es un modelo de lenguaje autónomo: requiere el modelo objetivo Qwen4-35B-A3B para generar texto; su función es exclusivamente proponer tokens candidatos.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: no aplica directamente al drafter, pero la calidad final depende del modelo objetivo.
- Limitaciones de contexto o idioma: los idiomas soportados no están documentados; el entrenamiento cubre contextos de 12K a 64K tokens.
- Restricciones de licencia: Apache-2.0, sin restricciones comerciales conocidas.
- Caveats para producción: requiere un corte de confianza más alto (0,6) que el base (0,3) porque propone bloques más largos; la integración está documentada únicamente para el motor memra y la receta de RTX 4090.
- El modelo tiene 57 descargas y 0 likes en el momento de la ficha, lo que indica una validación comunitaria muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/Avifenesh/Qwen4-35B-A3B-Dflash2-agentic
- Modelo base: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Modelo objetivo: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Objetivo cuantizado: https://huggingface.co/Avifenesh/Qwen4-35B-A3B-EXL3-24GB
- Receta memra para RTX 4090: https://github.com/avifenesh/memra/tree/main/tools/recipes/qwen4-4090
- Herramienta Myron: https://github.com/avifenesh/myron

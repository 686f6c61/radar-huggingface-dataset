# alpha-coder-great/Al-Rasheed-Ai_4b_ai_model

## Resumen

Al-Rasheed-Ai_4b_ai_model es una cuantización GGUF (formato Q4_K_M) publicada por el usuario alpha-coder-great a partir del modelo base sherif1313/3arabLM-4B-islamic-v2, un modelo de 4.000 millones de parámetros orientado a árabe clásico y conocimiento islámico. El repositorio recopila pesos cuantizados en formato GGUF junto con ficheros Modelfile para Ollama que definen un system prompt extenso con reglas anti-alucinación, identidad del asistente ("Al-Rasheed-AI — The Islamic Companion") y prioridad por referencias coránicas y sunna auténticas.

El proyecto se presenta como un asistente islámico offline para dispositivos Android con conectividad limitada, con el objetivo declarado de servir a estudiantes de escuela, madrasa y universidad. La relevancia práctica del repositorio es principalmente operativa: ofrece pesos cuantizados de 4 bits listos para ejecución local con llama.cpp u Ollama, con una ventana de contexto configurada de 8192 tokens y temperatura recomendada de 0,3. No aporta arquitectura ni entrenamiento propios: es un artefacto de cuantización y empaquetado sobre el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Llama 3, según el Modelfile del autor; no verificado de forma independiente) |
| Parametros totales | 4B (según el nombre del modelo y el modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens (valor configurado en `num_ctx` del Modelfile) |
| Tipos de cuantizacion | Q4_K_M (GGUF); el repositorio también incluye ficheros referenciados como `al-rasheed-ai-Q4_K_M.gguf` y `quran-guide Q4_K_M.gguf` |
| Idiomas soportados | Árabe (tag `ar` en la model card); el README de la variante GGUF declara `en`. No hay lista oficial de idiomas en los metadatos de Hugging Face |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (librería `transformers` declarada en los metadatos del repo, pero los artefactos descritos son GGUF para llama.cpp/Ollama) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna, el dataset de entrenamiento, el número de tokens vistos ni el proceso de alineación (RLHF/DPO) del modelo base sherif1313/3arabLM-4B-islamic-v2 en la información proporcionada. El Modelfile del autor afirma que el modelo está construido sobre la arquitectura Llama 3, pero se trata de una declaración del autor del repositorio de cuantización, no de documentación técnica verificada.

El valor añadido del repositorio no está en el entrenamiento sino en el empaquetado: ficheros Modelfile con system prompts largos que instruyen al modelo para citar Corán y hadiz sin fabricar referencias, distinguir citas de interpretaciones, reconocer incertidumbre y derivar cuestiones jurídicas complejas a scholars cualificados. También define parámetros de muestreo (temperatura 0,3 para la variante islámica, 0,7 para la variante general) y una identidad fija del asistente.

## Capacidades

- Generación de texto en árabe clásico y moderno, con énfasis en terminología islámica (fiqh, tafsir, hadiz, aqida, nahw).
- Respuestas conversacionales multi-turno dentro de una ventana de 8192 tokens.
- Asistencia general declarada en preguntas académicas, científicas, matemáticas y de programación, aunque sin benchmarks que lo respalden.
- Comportamiento guiado por system prompt: reglas anti-alucinación, identificación explícita de incertidumbre y derivación a scholars en rulings complejos.
- Ejecución local y offline mediante GGUF, apta para dispositivos sin conexión estable.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Consulta de conocimiento islámico offline en Android: el modelo se distribuye como GGUF Q4_K_M para ejecutarse en el dispositivo, de modo que un estudiante sin conexión fiable puede consultar conceptos de fiqh, tafsir o aqida sin depender de la red.
- Aplicación educativa para madrasas: con 8192 tokens de contexto puede mantener sesiones de estudio sobre un tema concreto (por ejemplo, un capítulo de nahw) y responder preguntas de seguimiento dentro de la misma conversación.
- Asistente personal de lectura del Corán: el system prompt fuerza a distinguir citas directas, traducciones e interpretaciones, lo que reduce el riesgo de atribuir versículos inexistentes si el usuario pide referencias.
- Soporte multilingüe árabe-español-inglés en atención a comunidades musulmanas: útil para traducción y explicación de términos técnicos religiosos, siempre con verificación humana.
- Prototipado de chatbots temáticos con Ollama: los Modelfile incluidos permiten desplegar el asistente con identidad y reglas fijas en pocos minutos mediante `ollama create`.
- Investigación sobre alineación y prompts anti-alucinación: el repositorio sirve como caso de estudio de cómo un system prompt extenso intenta mitigar la fabricación de referencias religiosas en un modelo de 4B.
- Base para fine-tuning posterior en árabe clásico: al ser Apache 2.0 y estar disponible en GGUF y pesos transformers, puede servir de punto de partida para ajustes específicos de dominio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en Q4_K_M: aproximadamente 2,5-3 GB de pesos, más overhead de contexto; el tamaño del repo es de 2,7 GB.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM para Q4_K_M; RTX 3060, RTX 4060, RTX 4090 y A100/H100 son sobredimensionadas para este tamaño.
- Cabe en GPU de consumo: sí, en tarjetas con 4-6 GB de VRAM (GTX 1650 4GB, RTX 3050, RTX 4060) y en CPU con 8 GB de RAM mediante llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama (los Modelfile del repo están pensados para ello), y cualquier runtime compatible con GGUF. No se documenta soporte de vLLM ni TGI para esta cuantización.
- Latencia y throughput: no disponibles. En CPU moderna con Q4_K_M se espera un rendimiento de pocos tokens por segundo, pero no hay mediciones publicadas en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Al-Rasheed-Ai_4b_ai_model | 4B | 8192 (configurado) | Apache 2.0 | Hugging Face, GGUF | Cuantización Q4_K_M de 3arabLM-4B-islamic-v2 con system prompt islámico |
| sherif1313/3arabLM-4B-islamic-v2 | 4B | no disponible | no disponible | Hugging Face | Modelo base del anterior; orientado a árabe islámico |
| Modelos árabes de 4B de propósito general (p. ej. variantes de Llama/Qwen ajustadas a árabe) | ~4B | variable | variable | Hugging Face | No se dispone de comparativa de rendimiento en la información proporcionada |

No hay datos de benchmarks que permitan comparar el rendimiento de este modelo con alternativas de la misma categoría.

## Limitaciones y advertencias

- Es un artefacto de cuantización: la calidad final depende íntegramente del modelo base sherif1313/3arabLM-4B-islamic-v2, sobre el que no se aporta documentación técnica en este repositorio.
- Riesgo de alucinación en referencias religiosas: el propio autor incluye reglas anti-alucinación en el system prompt, lo que indica que el modelo puede fabricar versículos, hadices o dictámenes; toda respuesta debe verificarse con fuentes.
- El modelo no sustituye a scholars ni a fuentes oficiales; el README lo declara explícitamente y recomienda revisar las respuestas.
- El repositorio mezcla dos identidades y dos Modelfile (`al-rasheed-ai` y `quran-guide`) con parámetros de temperatura distintos, lo que puede generar confusión en despliegues.
- Los metadatos de idioma son inconsistentes: la model card declara `ar` y el README de la variante GGUF declara `en`; no hay lista oficial de idiomas.
- La afirmación de arquitectura Llama 3 procede del Modelfile del autor y no está verificada.
- Aunque la licencia declarada es Apache 2.0, el modelo base tiene licencia "no disponible" en la información proporcionada; conviene verificar la compatibilidad antes de uso comercial.
- El repositorio incluye texto promocional (petición de descargas, contacto personal) que no forma parte de la documentación técnica.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/alpha-coder-great/Al-Rasheed-Ai_4b_ai_model
- Modelo base: https://huggingface.co/sherif1313/3arabLM-4B-islamic-v2
- Variante GGUF al-rasheed-ai: https://huggingface.co/alpha-coder-great/al-rasheed-ai
- Sitio web del proyecto: https://mkaramrashid2012-code.github.io/Al-Rasheed-AI/
- Contacto declarado en la model card: mkaramrashid2012@gmail.com

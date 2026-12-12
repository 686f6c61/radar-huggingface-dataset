# Earlychildhoodeducation/EleMo-V4-GGUF

## Resumen

EleMo-V4 (GGUF) es la cuantización oficial en formato GGUF del modelo EleMo-V4-MLX, cuarta generación del "Elementary Pedagogical Model" desarrollado por el proyecto Earlychildhoodeducation (vinculado a ki-insel.de). Se trata de un modelo de generación de texto especializado en la redacción de relatos pedagógicos de aprendizaje ("Lerngeschichten") dirigidos a niños de educación infantil, siguiendo el enfoque de Margaret Carr. El modelo no es de propósito general: está afinado para transformar observaciones docentes en cartas personalizadas al niño, respetando estrictamente los hechos observados.

Técnicamente, EleMo-V4 sustituye el backbone Qwen 3 de la versión anterior por la arquitectura **Qwen 4 MoE** (`Qwen4-2026-12-08`, arquitectura `qwen4exp`, pre-tokenizador `qwen4`), con 55.518.065.792 parámetros totales según los datos de safetensors. El repositorio GGUF ocupa 173,5 GB e incluye cuatro cuantizaciones (Q8_0, Q6_K, Q4_K_M, Q3_K_M). Soporta alemán, inglés, francés y español.

Su relevancia actual reside en dos factores: por un lado, es un ejemplo de modelo especializado de dominio (pedagogía infantil) construido sobre un backbone MoE reciente; por otro, su licencia comunitaria personalizada (EleMo Community License 1.0) y su orientación a "soberanía de datos" y despliegue local lo sitúan en la corriente de IA privada para instituciones educativas europeas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (arquitectura `qwen4exp`, backbone Qwen 4 MoE `Qwen4-2026-12-08`) |
| Parametros totales | 55.518.065.792 (~55,5 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (8 bits, ~55 GB), Q6_K (6 bits, ~47 GB), Q4_K_M (4 bits, ~33 GB), Q3_K_M (3 bits, ~26 GB) |
| Idiomas soportados | de, en, fr, es |
| Licencia | EleMo Community License 1.0 (licencia personalizada, no open source) |
| Formato de pesos | GGUF (base de 16 bits en MLX en el repositorio EleMo-V4-MLX) |

## Arquitectura y entrenamiento

EleMo-V4 se construye sobre la arquitectura Qwen 4 MoE (identificador interno `qwen4exp`), un transformer con mezcla de expertos. El dato de parámetros totales (55,5 mil millones) procede de los safetensors del modelo base; no se especifica en la información disponible el número de parámetros activos por token ni el número de expertos. La model card indica que el modelo parte de la misma base de entrenamiento curada de educación infantil que EleMo-V3, pero con el backbone actualizado de Qwen 3 a Qwen 4 MoE.

No se detalla en la información proporcionada el volumen de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO. Sí se menciona explícitamente la mitigación de sesgos ("bias-mitigation") como etiqueta del modelo y una orientación a la "fidelidad a la observación" como principio de diseño, reforzado mediante un system prompt muy prescriptivo que instruye al modelo a no inventar sentimientos, intenciones ni capacidades no observadas. El modo de razonamiento con etiquetas think está desactivado por defecto (`effort == 'off'`).

## Capacidades

- Generación de texto conversacional en alemán, inglés, francés y español.
- Redacción de relatos pedagógicos de aprendizaje en forma de carta personalizada al niño, con estructura de 3-4 párrafos y cierre con invitación a una actividad conjunta.
- Fidelidad a datos de observación: el modelo está instruido para ceñirse al bloque `<beobachtungsdaten>` y no añadir hechos no observados.
- Corrección lingüística de notas docentes (ortografía y gramática) sin alterar el significado.
- Preservación de citas literales del niño, incluso en otros idiomas, sin corregir su gramática infantil.
- Mitigación de sesgos en la formulación (evita comparaciones, juicios de desarrollo no fundamentados y elogios genéricos).
- Soporte de plantilla de chat estándar (`system`, `user`, `assistant`).
- Modo de razonamiento con etiquetas think disponible pero desactivado por defecto.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, visión ni audio en la información disponible.

## Casos de uso

- **Redacción de Lerngeschichten en guarderías y jardines de infancia**: la educadora introduce sus notas de observación en el bloque correspondiente y el modelo genera una carta cálida y personalizada al niño, respetando los hechos observados. Es el caso de uso central del modelo y para el que fue afinado.
- **Documentación pedagógica en instituciones germanoparlantes**: dado que el modelo está optimizado para alemán y su system prompt de referencia está en ese idioma, encaja en flujos de trabajo de KITA (Kindertagesstätte) que necesitan documentación periódica del desarrollo infantil.
- **Despliegue local con soberanía de datos**: las cuantizaciones Q4_K_M (~33 GB) y Q3_K_M (~26 GB) permiten ejecutar el modelo en estaciones de trabajo con 32-48 GB de RAM o memoria unificada, manteniendo los datos de menores en infraestructura propia, sin enviarlos a servicios en la nube.
- **Formación de personal educativo**: el proyecto ofrece un curso introductorio gratuito y una academia (KITA DIGITAL Akademie); el modelo puede usarse como herramienta práctica en esos itinerarios formativos para que el personal aprenda a redactar observaciones de calidad.
- **Traducción y adaptación de relatos pedagógicos entre los cuatro idiomas soportados**: un relato redactado en alemán puede reformularse en francés, inglés o español manteniendo la estructura de carta y el tono, útil en centros bilingües o en regiones fronterizas.
- **Investigación sobre sesgos y fidelidad en modelos de dominio educativo**: el énfasis explícito en mitigación de sesgos y fidelidad a la observación convierte al modelo en un objeto de estudio para evaluar hasta qué punto un LLM respeta restricciones de "no invención" en contextos sensibles.
- **Prototipado de asistentes pedagógicos especializados**: desarrolladores que quieran construir herramientas de documentación infantil pueden partir de este modelo como componente de generación, integrándolo vía llama.cpp u Ollama en una aplicación propia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- **VRAM/RAM estimada según cuantización**: Q8_0 ~55 GB (recomendado 64-128 GB de memoria unificada o VRAM); Q6_K ~47 GB; Q4_K_M ~33 GB (recomendado 48 GB o más de RAM); Q3_K_M ~26 GB (sistemas con 32-36 GB de RAM).
- **GPU recomendadas**: no se especifican modelos concretos en la información disponible. Por tamaño, las cuantizaciones Q8_0 y Q6_K requieren GPUs de 48-80 GB (A100 80 GB, H100) o Macs con memoria unificada de 64-128 GB. Q4_K_M y Q3_K_M pueden ejecutarse en configuraciones con 32-48 GB, incluyendo Apple Silicon de gama alta.
- **¿Cabe en GPU consumer?**: Q3_K_M (~26 GB) y Q4_K_M (~33 GB) son viables en GPUs consumer de 24-32 GB solo parcialmente; el modelo completo no cabe en una RTX 4090 de 24 GB sin offloading a RAM del sistema.
- **Opciones de despliegue**: llama.cpp (obligatorio en una versión reciente que soporte `qwen4exp` y el pre-tokenizador `qwen4`), builds actualizados de Unsloth, LM Studio (versión reciente). Las versiones antiguas de llama.cpp o de LM Studio pueden fallar con `unknown pre-tokenizer type: 'qwen4'`.
- **Latencia y throughput**: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| EleMo-V4 (GGUF) | ~55,5 mil millones (MoE) | no disponible | EleMo Community License 1.0 | Pedagogía infantil, 4 idiomas |
| EleMo-V3 | no disponible | no disponible | licencia previa del proyecto | Pedagogía infantil sobre backbone Qwen 3 |
| Qwen 4 MoE (base) | no disponible | no disponible | licencia de Qwen (no especificada aquí) | Propósito general, multilingüe |
| Modelos pedagógicos especializados de código abierto | no disponible | no disponible | — | No se identifican alternativas comparables en la información disponible |

No se dispone de datos de rendimiento comparativo entre EleMo-V4 y estos modelos en la información proporcionada.

## Limitaciones y advertencias

- **Licencia no open source**: la EleMo Community License 1.0 es una licencia personalizada; el propio autor aclara que no se trata de código abierto. El uso comercial, la redistribución y los términos exactos deben verificarse en el archivo LICENSE.md antes de cualquier despliegue en producción.
- **Modelo de dominio estrecho**: está afinado para relatos pedagógicos; su rendimiento en tareas generales de generación, código o matemáticas no está documentado y probablemente sea inferior al del backbone sin afinar.
- **Riesgo de alucinación en contexto sensible**: aunque el system prompt insiste en la fidelidad a la observación, un LLM puede seguir añadiendo detalles no observados; la supervisión humana de la educadora es imprescindible antes de entregar cualquier carta a una familia.
- **Dependencia de versión de runtime**: requiere builds recientes de llama.cpp o Unsloth que soporten `qwen4exp`; versiones antiguas fallan al cargar el modelo.
- **Contexto no documentado**: se desconoce la longitud de contexto, lo que impide planificar con precisión el tamaño máximo de las notas de observación de entrada.
- **Idiomas limitados**: solo alemán, inglés, francés y español; no hay soporte documentado para otras lenguas, relevante en centros con diversidad lingüística.
- **Sesgos**: el modelo declara mitigación de sesgos, pero no se publican evaluaciones cuantitativas de sesgo; en un dominio que afecta a menores, conviene auditar las salidas.
- **Datos de benchmarks ausentes**: no hay métricas publicadas que permitan comparar su calidad frente a alternativas, lo que dificulta una evaluación objetiva previa a la adopción.
- **Repositorio de 173,5 GB**: la descarga completa es pesada; conviene seleccionar solo la cuantización necesaria.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/Earlychildhoodeducation/EleMo-V4-GGUF
- Modelo base de 16 bits (MLX): https://huggingface.co/Earlychildhoodeducation/EleMo-V4-MLX
- Licencia: https://huggingface.co/Earlychildhoodeducation/EleMo-V4-GGUF/blob/main/LICENSE.md
- Hub de licencias: https://huggingface.co/spaces/Earlychildhoodeducation/License
- Proyecto EleMo: https://ki-insel.de/elemo/
- Curso introductorio gratuito: https://ki-insel.de/kurse/elemo-community/
- KITA DIGITAL Akademie: https://ki-insel.de/ki-fortbildungen-kita/

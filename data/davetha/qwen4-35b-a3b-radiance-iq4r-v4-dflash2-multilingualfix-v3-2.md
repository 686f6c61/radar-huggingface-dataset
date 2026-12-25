# davetha/Qwen4-35B-A3B-Radiance-IQ4R-V4-DFlash2-MultilingualFix-v3.2

## Resumen

Qwen4-35B-A3B-Radiance-IQ4R-V4-DFlash2-MultilingualFix-v3.2 es un repositorio de pesos cuantizados publicado por el usuario davetha en Hugging Face, derivado de la familia Qwen4-35B-A3B. Por el nombre y la model card, se trata de una integración de un checkpoint base Qwen4-35B-A3B en cuantización IQ4R-V4, un drafter DFlash2 (decodificación especulativa) y una LoRA de corrección multilingüe de LPFchan (Multilingual-Fix LoRA v3.2, rank 37) fusionada en los pesos.

El repositorio está en estado de construcción: la model card indica explícitamente que el archivo `.rad` se subirá cuando esté listo, por lo que no hay pesos descargables en el momento de la consulta. El autor lo describe como sucesor del build v2.0 en el repositorio Qwen4-35B-A3B-Radiance-IQ4R-V4-DFlash2-MultilingualFix.

Su relevancia es limitada y de nicho: apunta a ejecución en GPU de consumo y CDNA2 (comunidad Launch80), combinando cuantización agresiva de 4 bits con decodificación especulativa y un parche multilingüe. No hay descargas, likes, licencia, idiomas ni pipeline declarados, y no se ha publicado información técnica verificable más allá de la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (derivado de Qwen4-35B-A3B; presumiblemente transformer MoE, no confirmado en la información) |
| Parametros totales | 35B (según el nombre del modelo; no confirmado en la model card) |
| Parametros activos | 3B (según el nombre del modelo; no confirmado en la model card) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ4R-V4 (cuantización de 4 bits; formato `.rad` no estándar) |
| Idiomas soportados | No disponibles (incluye una LoRA "Multilingual-Fix" v3.2, rank 37, sin detalle de idiomas) |
| Licencia | No disponible |
| Formato de pesos | `.rad` (formato propietario/no estándar; el archivo no está subido todavía) |

## Arquitectura y entrenamiento

No hay información detallada sobre la arquitectura en la model card. El nombre del repositorio indica que parte de Qwen4-35B-A3B, lo que sugiere un modelo Mixture-of-Experts con 35B parámetros totales y 3B activos, pero este dato proviene únicamente de la nomenclatura y no está confirmado en la documentación disponible.

El proceso de construcción descrito consiste en: (1) tomar el checkpoint Qwen4-35B-A3B en cuantización IQ4R-V4, (2) acoplar el drafter DFlash2 para decodificación especulativa, y (3) fusionar la LoRA Multilingual-Fix v3.2 de LPFchan (rank 37). No se especifican datos de entrenamiento, número de tokens, composición del dataset, ni si hubo RLHF o DPO. Tampoco se detalla el mecanismo de decodificación especulativa más allá de la mención del drafter DFlash2.

## Capacidades

- Generación de texto: capacidad esperable por herencia de la familia Qwen4, no verificada en la información disponible.
- Razonamiento y matemáticas: no disponible.
- Generación de código: no disponible.
- Visión: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: se menciona una corrección multilingüe mediante LoRA, sin detalle de idiomas cubiertos.
- Decodificación especulativa: sí, mediante el drafter DFlash2 integrado en el build.
- Modo de razonamiento con etiquetas think: no disponible.

## Casos de uso

- Ejecución local en GPU de consumo: el objetivo declarado del build es correr un modelo de 35B (3B activos) en cuantización de 4 bits en GPU de consumo, lo que permitiría inferencia local en tarjetas con 16-24 GB de VRAM si el formato `.rad` dispone de runtime compatible.
- Inferencia acelerada con decodificación especulativa: el drafter DFlash2 está pensado para reducir la latencia por token en generación autoregresiva, útil en aplicaciones interactivas de chat o generación de texto en streaming.
- Corrección de calidad multilingüe: la LoRA Multilingual-Fix v3.2 busca mejorar el rendimiento en idiomas distintos del inglés, aunque no se especifica cuáles ni con qué métricas.
- Experimentación en CDNA2 (AMD): la comunidad Launch80 está orientada a ejecutar modelos en CDNA2, por lo que este build serviría para probar cuantización IQ4R y decodificación especulativa en hardware AMD.
- Evaluación de técnicas de cuantización y fusión de LoRA: el repositorio es útil como caso de estudio de pipelines de cuantización de 4 bits con drafter acoplado y LoRA fusionada, aunque sin pesos publicados no es reproducible todavía.
- Sustitución de builds anteriores: el autor lo presenta como sucesor del build v2.0, por lo que serviría a usuarios que ya usaban la versión anterior y quieren actualizar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión. En cuantización de 4 bits, un modelo de 35B parámetros ocuparía aproximadamente 17-20 GB solo en pesos, más overhead de contexto y KV cache; esta cifra es una estimación basada en el tamaño nominal, no un dato publicado.
- GPU recomendadas: no disponible. El objetivo declarado son GPU de consumo y CDNA2 (AMD), sin modelos concretos.
- Cabe en GPU de consumo: presumiblemente en tarjetas de 24 GB (por ejemplo RTX 3090/4090) en cuantización de 4 bits, pero no está confirmado ni existe runtime documentado para `.rad`.
- Opciones de despliegue: no disponible. El formato `.rad` no es estándar; no se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Radiance-IQ4R-V4-DFlash2-MultilingualFix-v3.2 | 35B totales / 3B activos (según nombre) | No disponible | No disponible | Pesos no subidos (build en progreso) |
| Qwen4-35B-A3B (checkpoint base) | 35B totales / 3B activos (según nombre) | No disponible | No disponible | No verificada en esta consulta |
| Qwen4-35B-A3B-Radiance-IQ4R-V4-DFlash2-MultilingualFix (v2.0) | 35B totales / 3B activos (según nombre) | No disponible | No disponible | Repositorio referenciado por el autor |

La comparativa es limitada porque no hay datos verificables de contexto, licencia ni benchmarks para ninguno de los modelos citados en la información disponible.

## Limitaciones y advertencias

- El repositorio está en construcción: el archivo `.rad` no está subido, por lo que el modelo no es descargable ni utilizable en el momento de la consulta.
- Licencia no disponible: no se puede determinar si el uso comercial está permitido.
- Formato de pesos no estándar (`.rad`): sin runtime documentado, la integración en pipelines habituales (vLLM, llama.cpp, Ollama) no está garantizada.
- Cero descargas y cero likes: no hay evidencia de uso ni validación por parte de la comunidad.
- La cuantización IQ4R-V4 de 4 bits puede degradar la calidad respecto al checkpoint original; no hay métricas que cuantifiquen la pérdida.
- La LoRA Multilingual-Fix v3.2 no documenta qué idiomas mejora ni con qué evaluación, por lo que el beneficio multilingüe no es verificable.
- El drafter DFlash2 puede introducir divergencias respecto a la generación del modelo base si no está bien calibrado; no hay datos de aceptación de tokens especulativos.
- Los parámetros (35B totales, 3B activos) provienen únicamente del nombre del repositorio y no están confirmados en la model card.
- Riesgo de alucinación y sesgos: no evaluados ni documentados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/davetha/Qwen4-35B-A3B-Radiance-IQ4R-V4-DFlash2-MultilingualFix-v3.2
- Repositorio predecesor (v2.0) referenciado en la model card: Qwen4-35B-A3B-Radiance-IQ4R-V4-DFlash2-MultilingualFix (sin URL completa en la información disponible)
- Discord de la comunidad Launch80: https://discord.gg/launch80

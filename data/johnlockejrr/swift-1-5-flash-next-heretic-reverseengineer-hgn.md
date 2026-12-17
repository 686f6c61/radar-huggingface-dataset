# johnlockejrr/Swift-1.5-Flash-Next-Heretic-ReverseEngineer-HGN

## Resumen

Swift-1.5-Flash-Next-Heretic-ReverseEngineer-HGN es una cuantización de 4 bits de un modelo de lenguaje de tipo Mixture-of-Experts (MoE) derivado de la familia Qwen, publicada por el usuario johnlockejrr en Hugging Face. El modelo parte de `trubisky/Swift-1.5-Flash-Next-Heretic-ReverseEngineer`, una variante "abliterated" (sin censura) del modelo original, y ha sido reempaquetada en el formato HGN (halogen) específicamente optimizado para hardware AMD Strix Halo con arquitectura gfx1151.

El modelo está orientado a generación de texto en inglés y chino, con soporte declarado para tag `qwen3_8` y `moe`, lo que sugiere una arquitectura MoE de la familia Qwen3. La cuantización a 4 bits reduce el peso del repositorio a 118,8 GB, lo que permite su despliegue en estaciones de trabajo con GPUs integradas de gran capacidad de memoria unificada (como Strix Halo con 128 GB). El acceso está restringido (gated), requiriendo aceptar condiciones en Hugging Face.

Su relevancia radica en ser un ejemplo de cuantización especializada para hardware AMD de memoria unificada, un nicho en crecimiento frente al dominio de NVIDIA en inferencia local de modelos grandes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture-of-Experts), familia Qwen (tag `qwen3_8`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (formato HGN / halogen) |
| Idiomas soportados | en, zh |
| Licencia | swift-open-license-1.0 (marcada como `other`) |
| Formato de pesos | HGN (halogen), librería `halogen` |

## Arquitectura y entrenamiento

La información disponible indica que el modelo es una variante MoE de la familia Qwen (tag `qwen3_8`), derivada de `trubisky/Swift-1.5-Flash-Next-Heretic-ReverseEngineer`, que a su vez procede de `jackjusko/Swift-1.5-Flash-Next-Heretic-ReverseEngineer`. El término "Heretic" y el tag `abliterated` indican que el modelo ha sido sometido a un proceso de abliteración, es decir, la eliminación o atenuación de las direcciones de activación asociadas al rechazo de contenido, lo que produce un modelo "uncensored".

El tag `reverse-engineering` sugiere que el proceso de obtención del modelo implicó ingeniería inversa sobre los pesos o la arquitectura del modelo original. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. La cuantización a 4 bits en formato HGN está optimizada para la arquitectura gfx1151 de AMD Strix Halo, lo que constituye la innovación técnica principal de esta publicación: un formato de pesos adaptado a GPUs integradas con memoria unificada.

## Capacidades

- Generación de texto en inglés y chino.
- Razonamiento y conversación multi-turno (capacidad inferida de la familia Qwen3, no confirmada explícitamente).
- Modo "uncensored" / abliterated: menor probabilidad de rechazo ante solicitudes sensibles.
- Soporte de cuantización 4-bit para despliegue en memoria unificada.
- No se dispone de información sobre soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito (etiquetas think).

## Casos de uso

- Inferencia local en estaciones AMD Strix Halo: el formato HGN está específicamente optimizado para gfx1151, permitiendo ejecutar un modelo MoE de gran tamaño en memoria unificada de 128 GB sin GPU dedicada NVIDIA.
- Investigación sobre abliteración y alineación: el modelo sirve como caso de estudio para analizar cómo la eliminación de direcciones de rechazo afecta al comportamiento del modelo en dominios sensibles.
- Generación de texto bilingüe inglés-chino en entornos de desarrollo con hardware AMD.
- Experimentación con formatos de cuantización alternativos (halogen frente a GGUF o AWQ) para evaluar rendimiento y calidad en hardware no-NVIDIA.
- Prototipado de asistentes conversacionales sin restricciones de contenido en entornos de investigación controlados.
- Benchmarking de inferencia MoE cuantizada a 4 bits en GPUs integradas, comparando throughput y latencia frente a despliegues en GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 118,8 GB en pesos de 4 bits, por lo que se requiere al menos ~120 GB de memoria unificada o VRAM para cargar el modelo completo.
- GPU recomendadas: AMD Strix Halo (gfx1151) con 128 GB de memoria unificada, que es el objetivo declarado del formato HGN.
- No cabe en GPUs consumer convencionales (RTX 4090 con 24 GB, RTX 3090 con 24 GB) en su configuración completa.
- Opciones de despliegue: librería `halogen` (formato nativo HGN). No se dispone de información sobre soporte en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Swift-1.5-Flash-Next-Heretic-ReverseEngineer-HGN | no disponible (MoE) | no disponible | swift-open-license-1.0 | HGN 4-bit | Gated |
| Swift-1.5-Flash-Next-Heretic-ReverseEngineer | no disponible (MoE) | no disponible | no disponible | safetensors (presumible) | Público |
| Modelos Qwen3 MoE estándar | no disponible | no disponible | Qwen license | safetensors, GGUF | Público |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- El modelo es "abliterated" / "uncensored": no aplica filtros de seguridad estándar, lo que aumenta el riesgo de generar contenido dañino, sesgado o inapropiado. No es adecuado para producción sin capas de moderación externas.
- La licencia `swift-open-license-1.0` está marcada como `other` en Hugging Face: es necesario revisar los términos exactos antes de cualquier uso comercial.
- El acceso está restringido (gated): requiere aceptar condiciones en Hugging Face, lo que puede limitar su uso automatizado.
- Solo soporta inglés y chino; no hay evidencia de capacidades multilingües adicionales.
- El formato HGN está optimizado para AMD gfx1151; su portabilidad a otras arquitecturas no está documentada.
- Riesgo de alucinación: no se dispone de evaluaciones de fiabilidad factual.
- El proceso de "reverse engineering" y abliteración puede haber degradado capacidades del modelo original; no hay benchmarks que lo confirmen.
- El tamaño del repositorio (118,8 GB) implica requisitos de almacenamiento y memoria muy elevados.

## Enlaces

- Hugging Face: https://huggingface.co/johnlockejrr/Swift-1.5-Flash-Next-Heretic-ReverseEngineer-HGN
- Modelo base: https://huggingface.co/trubisky/Swift-1.5-Flash-Next-Heretic-ReverseEngineer
- Modelo base original: https://huggingface.co/jackjusko/Swift-1.5-Flash-Next-Heretic-ReverseEngineer

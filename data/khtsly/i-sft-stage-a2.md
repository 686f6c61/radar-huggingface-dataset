# khtsly/i-sft-stage-a2

## Resumen

khtsly/i-sft-stage-a2 es un modelo de lenguaje publicado en Hugging Face por el usuario khtsly, con un total de 1.262.114.551 parámetros reales verificados a partir de los pesos en formato safetensors. El nombre del repositorio sugiere que se trata de un checkpoint intermedio de un proceso de fine-tuning supervisado (SFT, por sus siglas en inglés) en una fase denominada "stage-a2", aunque la model card no está disponible públicamente para confirmarlo. El tag `luau_coder` apunta a una especialización hacia generación de código en Luau, el lenguaje derivado de Lua utilizado en la plataforma Roblox.

El modelo se distribuye con acceso restringido (gated), lo que obliga a aceptar condiciones en Hugging Face antes de poder descargarlo. El repositorio ocupa 15,0 GB y emplea código personalizado (`custom_code`), lo que implica que la arquitectura no se carga con clases estándar de Transformers y requiere confiar en la implementación incluida en el propio repositorio. No se han publicado datos sobre licencia, idiomas soportados, longitud de contexto ni pipeline de inferencia.

Por su tamaño (aproximadamente 1,26 mil millones de parámetros) y su orientación declarada hacia Luau, el modelo encaja en la categoría de modelos pequeños especializados, aptos para ejecución en GPU de consumo. Sin embargo, la ausencia de documentación técnica, benchmarks y licencia explícita limita seriamente su evaluación para uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el tag `custom_code` indica implementación propia no estándar) |
| Parametros totales | 1.262.114.551 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, sin GGUF en el repo) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No se dispone de información publicada sobre la arquitectura interna del modelo. El tag `custom_code` en Hugging Face indica que el repositorio incluye código propio para definir o cargar el modelo, lo que sugiere una arquitectura no estándar o modificaciones sobre una base existente. El recuento de parámetros (1.262.114.551) es consistente con un transformer denso de aproximadamente 1,3 mil millones de parámetros, pero no se puede confirmar la familia arquitectónica ni la presencia de componentes como atención lineal, mezcla de expertos o capas recurrentes.

El nombre "i-sft-stage-a2" sugiere una etapa intermedia de ajuste supervisado dentro de un pipeline de entrenamiento por fases, posiblemente con datos de instrucciones o de código. El tag `luau_coder` indica que el corpus de ajuste podría estar centrado en código Luau. No hay información sobre número de tokens de entrenamiento, composición del dataset, uso de RLHF/DPO ni innovaciones técnicas como decodificación especulativa.

## Capacidades

- Generación de texto y código: el tag `luau_coder` sugiere especialización en generación de código Luau, aunque no hay confirmación documental.
- Razonamiento y matemáticas: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Generación de scripts Luau para Roblox: si la especialización implícita en el tag se confirma, el modelo podría emplearse para autocompletar o generar scripts de gameplay, sistemas de inventario o lógica de servidor en experiencias de Roblox, aprovechando su ajuste sobre código Luau.
- Asistencia a modders de Roblox: integración en editores o plugins que sugieran fragmentos de código Luau a partir de descripciones en lenguaje natural, reduciendo el tiempo de prototipado.
- Fine-tuning posterior como base: al ser un checkpoint intermedio de SFT, puede servir como punto de partida para ajustes adicionales en dominios específicos de Luau o Lua, dado su tamaño manejable de 1,26 B de parámetros.
- Experimentación académica en modelos pequeños: su tamaño permite ejecutarlo en una sola GPU de consumo para estudiar dinámicas de SFT por fases, siempre que se acepte la condición de acceso restringido.
- Generación de código en pipelines de CI: si el modelo soportara instrucciones, podría integrarse en tareas de generación de tests o refactorización de scripts Luau, aunque la falta de documentación sobre tool calling limita su automatización.
- Traducción entre Lua y Luau: un modelo ajustado en Luau podría emplearse para migrar código Lua 5.1 a Luau, aprovechando las diferencias de tipado y sintaxis entre ambos lenguajes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 2,5 GB solo para pesos (1,26 B × 2 bytes), más overhead de activaciones y caché KV; en la práctica, entre 4 y 6 GB según longitud de contexto.
- VRAM estimada en cuantización de 8 bits: alrededor de 1,3 GB para pesos, con un total práctico de 2 a 4 GB.
- VRAM estimada en cuantización de 4 bits: alrededor de 0,7 GB para pesos, con un total práctico de 1,5 a 3 GB.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM (RTX 3060, RTX 4060, RTX 3070) para FP16; A100 o H100 no son necesarias por el tamaño del modelo.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas con 8 GB o más, siempre que la implementación `custom_code` sea compatible con el runtime elegido.
- Opciones de despliegue: no se confirma compatibilidad con vLLM, llama.cpp, Ollama o TGI; la presencia de `custom_code` obliga a usar el código del repositorio o a convertirlo a un formato estándar.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| khtsly/i-sft-stage-a2 | 1,26 B | no disponible | no disponible | gated en Hugging Face |
| TinyLlama-1.1B | 1,1 B | 2.048 tokens | Apache 2.0 | pública |
| Qwen2.5-Coder-1.5B | 1,5 B | 32.768 tokens | Apache 2.0 | pública |
| DeepSeek-Coder-1.3B | 1,3 B | 16.384 tokens | DeepSeek License | pública |

La comparación es orientativa: los tres modelos alternativos cuentan con documentación, benchmarks y licencias claras, mientras que i-sft-stage-a2 carece de todos esos datos. La especialización en Luau podría ser su único diferencial, pero no está verificada.

## Limitaciones y advertencias

- Ausencia total de model card: no hay información sobre sesgos, datos de entrenamiento ni evaluación de riesgos.
- Licencia no disponible: no se puede determinar si el uso comercial está permitido; en la práctica, esto bloquea su adopción en producción.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que añade fricción y posibles restricciones adicionales.
- Riesgo de alucinación: sin benchmarks ni evaluación, no se puede estimar la fiabilidad de las salidas, especialmente en código Luau donde los errores silenciosos son frecuentes.
- `custom_code`: la carga del modelo depende de código del propio repositorio, lo que implica riesgos de seguridad y de compatibilidad con versiones futuras de Transformers.
- Idiomas no declarados: se desconoce si soporta castellano u otros idiomas distintos del inglés o del propio Luau.
- Contexto desconocido: no se puede planificar su uso en conversaciones multi-turno o documentos largos.
- Sin resultados de benchmarks: imposible comparar su calidad con alternativas establecidas.
- Fecha de creación futura (2026-12-09): el repositorio parece reciente o con metadatos anómalos, lo que sugiere poca madurez y ausencia de comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/khtsly/i-sft-stage-a2
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la búsqueda web.

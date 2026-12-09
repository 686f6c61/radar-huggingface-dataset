# master-is-six/Prompt-Omni-Qwen4-35B-A3B-Uncensored-MLX-4bit

## Resumen

Prompt-Omni-Qwen4-35B-A3B-Uncensored-MLX-4bit es una cuantización en 4 bits para Apple Silicon del modelo Prompt-Omni-Qwen4-35B-A3B-Uncensored, publicado por el usuario master-is-six. El nombre sugiere una base derivada de la familia Qwen (arquitectura MoE con 35B parámetros totales y 3B activos según la nomenclatura A3B), aunque los pesos reales del repositorio suman 55.964.637.075 parámetros, una discrepancia que conviene tener en cuenta. El modelo se distribuye en formato MLX con cuantización afín de grupo 64 y un peso medio de 4,594 bits por parámetro.

La propuesta del autor combina una "abliteración" de baja distorsión con un post-entrenamiento multietapa denominado Prompt-Omni v2, orientado a eliminar los rechazos del modelo base (de ahí la etiqueta uncensored) y a reforzar el seguimiento de instrucciones multilingües. El resultado se empaqueta para su uso en LM Studio, mlx-vlm, mlx-lm y servidores locales compatibles con la API de OpenAI, lo que lo hace atractivo para quienes trabajan en Mac con chip Apple Silicon y quieren ejecutar un MoE grande sin depender de GPU NVIDIA.

Es relevante ahora porque demuestra el flujo completo de cuantización MLX de un modelo MoE de decenas de miles de millones de parámetros en un único equipo de consumo, con verificación de forward pass antes de subir los pesos. No obstante, la información pública es muy escasa: cero descargas, cero likes, licencia no declarada y sin benchmarks oficiales auditables en la ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo transformer (tag `qwen4_moe`); detalles de capas no disponibles |
| Parametros totales | 55.964.637.075 (según safetensors); el nombre indica 35B |
| Parametros activos | 3B (según nomenclatura A3B del nombre); no confirmado en la model card |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX 4-bit afín, group_size=64, 4,594 bpw; router/gate en 8 bits |
| Idiomas soportados | no disponibles (el autor menciona entrenamiento multilingüe) |
| Licencia | no disponible |
| Formato de pesos | safetensors (MLX), 30,00 GiB |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos (MoE) con atención transformer estándar, según la etiqueta `qwen4_moe`. La model card no detalla el número de capas, la dimensión oculta, el número de expertos ni el mecanismo de enrutamiento. El nombre "A3B" sugiere 3B parámetros activos por token, pero el recuento real de safetensors (55,96B) contradice el "35B" del nombre, por lo que la cifra de parámetros totales debe tratarse con cautela hasta que el autor publique una ficha técnica.

El entrenamiento descrito consiste en una "abliteración de baja distorsión" (eliminación de direcciones de rechazo en el espacio de activaciones) seguida de un post-entrenamiento multietapa propietario llamado Prompt-Omni v2, orientado a arquitecturas de prompt multilingües. El autor no publica el número de tokens, la composición del dataset ni si hubo RLHF o DPO; solo afirma que las recetas internas son propietarias y que los benchmarks del modelo padre son "auditables". La cuantización MLX se realizó con protección de router y gate en 8 bits para preservar el enrutamiento del MoE, y se verificó con un forward pass real en `mlx_vlm` antes de subir los pesos.

## Capacidades

- Generación de texto y seguimiento de instrucciones, presumiblemente multilingüe según el autor.
- Modo "uncensored": se han eliminado los rechazos del modelo base mediante abliteración, por lo que responde a peticiones que el original rechazaría.
- Compatible con tool calling y function calling a través de servidores locales compatibles con la API de OpenAI (LM Studio, mlx_lm.server).
- Integrable en flujos de agentes y razonamiento multi-paso vía Claude Code, OpenCode o SillyTavern apuntando a un endpoint local.
- Soporte de visión probable (se menciona `mlx-vlm`), aunque no se confirma en la ficha.
- Ejecución en Apple Silicon con backend MLX, incluyendo integración con Open WebUI.

## Casos de uso

- Asistente local en Mac Studio o MacBook Pro con chip M-series: el modelo cabe en 30 GiB de memoria unificada y puede servirse con `mlx_lm.server` para uso personal sin conexión a la nube.
- Generación de texto sin filtros para investigación en seguridad y alineación: permite estudiar cómo responde un modelo abliterado frente a uno alineado en las mismas prompts.
- Prototipado de agentes con tool calling: al exponer una API compatible con OpenAI, se integra en frameworks como LangChain o AutoGen apuntando a `localhost:8080`.
- Redacción creativa y role-play: la combinación de contexto largo (si se confirma) y ausencia de rechazos lo hace adecuado para SillyTavern y narrativa interactiva.
- Evaluación comparativa de cuantizaciones: sirve para medir la degradación de un MoE al pasar de precisión completa a 4,594 bpw con router en 8 bits.
- Desarrollo de pipelines de CI/CD para modelos: útil como banco de pruebas para validar que una cuantización MLX carga y decodifica correctamente antes de desplegar.
- Traducción y procesamiento multilingüe en local: el autor declara entrenamiento multilingüe, aunque no se especifican los idiomas cubiertos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor afirma que los benchmarks del modelo padre son "auditables", pero no se incluyen cifras ni enlaces en la model card.

## Requisitos de hardware

- VRAM/memoria unificada estimada: ~30 GiB para los pesos en 4 bits, más overhead de KV cache; se recomienda al menos 36-48 GiB de memoria unificada para contexto largo.
- GPU recomendadas: Apple Silicon con 48 GiB o más (M2 Ultra, M3 Max 48 GB, M4 Max). No es compatible con CUDA sin reconversión.
- Cabe en GPU de consumo Apple: sí, en configuraciones de 48 GB o superiores; en 32 GB es ajustado y puede requerir contexto reducido.
- Opciones de despliegue: LM Studio (backend MLX), `mlx-lm`, `mlx-vlm`, `mlx_lm.server`, Open WebUI; también vía endpoints compatibles con OpenAI para Claude Code, OpenCode y SillyTavern.
- Latencia y throughput: no disponibles; dependerán del chip y del tamaño de contexto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Prompt-Omni-Qwen4-35B-A3B-Uncensored-MLX-4bit | 55,96B (3B activos según nombre) | no disponible | no disponible | Hugging Face, 0 descargas |
| Qwen2.5-32B-Instruct | 32B densos | 128K | Apache 2.0 | Hugging Face, ampliamente usado |
| Mixtral-8x7B-Instruct | 46,7B (12,9B activos) | 32K | Apache 2.0 | Hugging Face, ampliamente usado |
| DeepSeek-V2-Lite | 15,7B (2,4B activos) | 32K | MIT | Hugging Face |

La comparativa es orientativa: no hay datos de rendimiento del modelo evaluado, y su licencia no está declarada, lo que lo sitúa en desventaja frente a alternativas con licencia permisiva y benchmarks públicos.

## Limitaciones y advertencias

- Licencia no declarada: no se puede garantizar el uso comercial; conviene contactar con el autor antes de desplegarlo en producción.
- Cero descargas y cero likes: sin validación comunitaria, el riesgo de que los pesos estén defectuosos o mal cuantizados es real.
- Discrepancia entre el nombre (35B) y el recuento real de safetensors (55,96B), lo que sugiere que el modelo base pudo ser modificado o que el nombre es engañoso.
- Modelo "uncensored": puede generar contenido dañino, ilegal o sesgado sin filtros; requiere moderación externa en cualquier despliegue público.
- Riesgo de alucinación no cuantificado: sin benchmarks ni evaluaciones publicadas, no hay evidencia de su fiabilidad factual.
- Idiomas y contexto no especificados: no se puede planificar su uso multilingüe o de contexto largo con garantías.
- Entrenamiento propietario y no reproducible: las recetas de abliteración y post-entrenamiento no son auditables, lo que dificulta evaluar sesgos introducidos.
- Solo Apple Silicon: no hay pesos GGUF ni CUDA en este repositorio, lo que limita su portabilidad.

## Enlaces

- Hugging Face: https://huggingface.co/master-is-six/Prompt-Omni-Qwen4-35B-A3B-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/master-is-six/Prompt-Omni-Qwen4-35B-A3B-Uncensored

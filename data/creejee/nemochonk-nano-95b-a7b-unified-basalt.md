# CreeJee/NemoChonk-Nano-95B-A7B-Unified-Basalt

## Resumen

NemoChonk-Nano-95B-A7B Unified Basalt es un repositorio de pesos cuantizados en formato nativo `MXFP4.basalt` para GPU NVIDIA Blackwell, derivado del modelo `mistralai/NemoChonk-Nano-95B-A7B-Preview` de Mistral. El autor, `CreeJee`, publica dos variantes alineadas en un mismo repositorio Xet: `Derisked`, que conserva la alineación de seguridad original de Mistral con una política de razonamiento concisa (`Concise v2`, β\*=1.00), y `Heretic-Uncensored` (`Arm H4`), una edición del tronco denso orientada a reducir falsos rechazos.

El modelo es de tipo Mixture-of-Experts con 95B parámetros totales y aproximadamente 7B activos por token (según la nomenclatura A7B), lo que explica que un pack completo ocupe 59,21 GB en MXFP4. El repositorio aplica deduplicación Xet en servidor: los 56 expertos enrutados son idénticos entre variantes (`56/56`, 0 modificados) y solo cambia el tronco denso (parcheado a MXFP8/BF16), lo que reduce el almacenamiento y la descarga efectiva.

Su relevancia radica en que es un pack listo para el motor Basalt orientado a Blackwell, con opciones paralelas en GGUF, MLX y Strata para otros entornos. No obstante, el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, está publicado el 26 de diciembre de 2026 y no incluye datos propios de benchmarks ni de idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) derivada de Mistral NemoChonk, con tronco denso parcheado a MXFP8/BF16 |
| Parametros totales | 95B (según el identificador) |
| Parametros activos | Aproximadamente 7B (según el identificador A7B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MXFP4 nativo (`.basalt`); tronco denso en MXFP8/BF16; otras variantes del proyecto en GGUF (IQ2_XXS–MXFP4_MOE, UD-Q8_K_XL) y MLX (oQ2e a oQ4e) |
| Idiomas soportados | No disponibles |
| Licencia | `mistral-5-ecosystem-open-weight-license` (etiqueta `other`) |
| Formato de pesos | `.basalt` (Basalt Engine), empaquetados en repositorio Xet unificado |
| Tamano de cada pack | 59,21 GB (55,15 GiB) |
| Libreria | `basalt` |
| Modelo base | `mistralai/NemoChonk-Nano-95B-A7B-Preview` |

## Arquitectura y entrenamiento

La arquitectura es MoE con 95B parámetros totales y unos 7B activos por token. Los 56 expertos enrutados se mantienen intactos y se comparten servidor-side mediante Xet entre las dos variantes, de modo que las diferencias se concentran en el tronco denso. El autor indica que el tronco denso ha sido parcheado a MXFP8/BF16 mientras los expertos se almacenan en MXFP4, una configuración híbrida pensada para preservar fidelidad en las capas densas y reducir huella en el resto.

En cuanto al entrenamiento, el repositorio no documenta tokens de preentrenamiento, composición del dataset, ni si hubo RLHF o DPO. Lo que sí se detalla es la post-alineación: la rama `Derisked` mantiene la alineación de seguridad de Mistral y añade `Concise v2` (`β*=1.00`), con una reducción declarada del 45 % al 54 % en bucles `[THINK]` más cortos, mayor tasa de completado con presupuesto de 4K y 0/56 expertos modificados; la rama `Heretic-Uncensored` aplica `Arm H4`, una edición del tronco denso orientada a minimizar falsos rechazos, también con 0/56 expertos modificados. El etiquetado incluye `heretic`, `uncensored` y `unified-xet`.

## Capacidades

- Generación de texto y razonamiento, con modo de pensamiento conciso mediante `Concise v2` y etiquetas think en la variante `Derisked`.
- Programación y matemáticas, según la guía del autor para la rama `Derisked`.
- Multilingüismo declarado genéricamente en la guía de uso ("multilingual"), sin lista de idiomas ni evaluación publicada.
- Comportamiento de baja tasa de rechazo en la rama `Heretic-Uncensored`, orientada a red teaming, investigación de seguridad y escritura creativa con prompts sensibles.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente; la variante Strata del proyecto incluye una carpeta `Vision` y builds `DMTP5`, pero no se detalla su funcionamiento.
- Capacidades multimodales: la tabla de releases menciona `mmproj` y `Vision` en otros repositorios del proyecto (GGUF/Strata), no en este pack MXFP4.basalt.

## Casos de uso

- Asistencia de programación en entornos de producción: el modelo puede atender tareas de generación y revisión de código con el perfil `Derisked`, que conserva la alineación de seguridad de Mistral y reduce los bucles de razonamiento prolongado en un 45 %–54 % según el autor.
- Razonamiento matemático y resolución de problemas con presupuesto de contexto limitado: la política `Concise v2` incrementa la tasa de completado con un presupuesto de 4K tokens, lo que resulta adecuado para pipelines con límites estrictos de salida.
- Red teaming y evaluación de seguridad: la rama `Heretic-Uncensored` está diseñada específicamente para prompts sensibles con baja tasa de falsos rechazos, útil en auditorías de defensa y estudios de vulnerabilidades.
- Escritura creativa y contenido divulgativo: la reducción de rechazos de `Heretic-Uncensored` permite narrativa y guiones con temáticas sensibles sin interrupciones por parte del filtro.
- Despliegue en infraestructura Blackwell: el pack `MXFP4.basalt` se carga directamente en el motor Basalt sobre GPU NVIDIA Blackwell con 64–96 GB o más de VRAM, sin conversión intermedia.
- Investigación comparativa de alineación: los dos packs comparten los 56 expertos enrutados, lo que permite aislar el efecto de la edición del tronco denso comparando ambas variantes con pesos casi idénticos.
- Distribución eficiente en equipos pequeños: la deduplicación Xet permite descargar solo una rama (`--include "Derisked/*"` o `--include "Heretic-Uncensored/*"`) evitando los 118,4 GB totales del repositorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Solo se reportan métricas internas del ajuste `Concise v2`: reducción del 45 % al 54 % en longitud de bucles de razonamiento, mayor tasa de completado con presupuesto de 4K y 0/56 expertos modificados. No hay cifras de MMLU, HumanEval, GSM8K ni comparaciones públicas que acompañen a este repositorio.

## Requisitos de hardware

- VRAM estimada: 59,21 GB de pesos por pack; con overhead de memoria KV y activaciones, la guía del autor recomienda GPU NVIDIA Blackwell con 64–96 GB o más de VRAM, o configuración multi-GPU.
- GPU recomendadas: GPU NVIDIA Blackwell (arquitectura Basalt); no se especifican modelos concretos (B200, GB200, RTX 50xx) en la información disponible.
- GPU consumer: cabe en GPU consumer de gama alta con al menos 64 GB, siempre que sean compatibles con Blackwell y el motor Basalt; no se detallan modelos concretos.
- Opciones de despliegue: Basalt Engine (nativo, formato `.basalt`); alternativas del mismo proyecto en GGUF para llama.cpp/LM Studio/Ollama (`NemoChonk-Nano-95B-A7B-Unified-GGUF`), MLX/oMLX para Apple Silicon (`NemoChonk-Nano-95B-A7B-Unified-oMLX`) y Strata Engine 0.2.42+ (`NemoChonk-Nano-95B-A7B-Unified-Strata`).
- Latencia y throughput: no disponibles.
- Descarga selectiva obligatoria: no hacer `git clone` ni `hf download` sin `--include`, según el propio aviso del autor, porque el repositorio unifica varias ramas y cuantizaciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Num. variantes | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B Unified Basalt (este) | 95B totales / ~7B activos | No disponible | 2 ramas (Derisked, Heretic-Uncensored) | mistral-5-ecosystem-open-weight-license | Basalt/Blackwell; 0 descargas, 0 likes |
| `mistralai/NemoChonk-Nano-95B-A7B-Preview` | 95B totales / ~7B activos | No disponible | 1 base | Mistral (según base) | Modelo base original, sin ramas alineadas |
| NemoChonk-Nano-95B-A7B Unified GGUF (mismo proyecto) | 95B totales / ~7B activos | No disponible | 2 ramas, 8 niveles de cuantización | mistral-5-ecosystem-open-weight-license | Compatible con llama.cpp, LM Studio y Ollama |
| NemoChonk-Nano-95B-A7B Unified oMLX (mismo proyecto) | 95B totales / ~7B activos | No disponible | 2 ramas, 9 builds | mistral-5-ecosystem-open-weight-license | Apple Silicon (oMLX/MLX) |

La información no ofrece comparaciones con modelos de terceros de la misma categoría (por ejemplo, otros MoE de 90–100B con 6–8B activos), ni datos de rendimiento que permitan una comparación homogénea.

## Limitaciones y advertencias

- Sin benchmarks publicados: no hay métricas de referencia que permitan estimar calidad frente al modelo base o frente a alternativas.
- Idiomas no documentados: la guía menciona multilingüismo, pero se carece de lista de idiomas y de calidad por idioma.
- Licencia restrictiva: `mistral-5-ecosystem-open-weight-license` no es open source en sentido OSI; hay que revisar el `LICENSE.md` y el `NOTICE.md` antes de uso comercial y de redistribución.
- Rama `Heretic-Uncensored` sin salvaguardas equivalentes: presenta baja tasa de rechazo en prompts sensibles y no está pensada para despliegues de cara al público sin moderación adicional.
- Riesgo de alucinación: no se ha medido en esta publicación; el modelo base y la variante `Heretic` no reportan tasas de factualidad.
- Dependencia de hardware: el pack MXFP4.basalt está pensado para Blackwell y el motor Basalt; fuera de ese entorno conviene usar las alternativas GGUF u oMLX del mismo proyecto.
- Descarga incorrecta: el repositorio unifica ramas; usar `git clone` o `hf download` sin `--include` descarga 118,4 GB y mezcla variantes.
- Repositorio recién creado (26 de diciembre de 2026, 0 descargas), lo que implica validación comunitaria inexistente.
- Los SHA-256 publicados (`Derisked` y `Heretic-Uncensored`) permiten verificar integridad; conviene comprobarlos tras la descarga.
- No se documentan capacidades de tool calling, agentes ni visión en este pack, aun cuando otros repositorios del proyecto las incluyan.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/CreeJee/NemoChonk-Nano-95B-A7B-Unified-Basalt
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Repositorio GGUF: https://huggingface.co/CreeJee/NemoChonk-Nano-95B-A7B-Unified-GGUF
- Repositorio oMLX: https://huggingface.co/CreeJee/NemoChonk-Nano-95B-A7B-Unified-oMLX
- Repositorio Strata: https://huggingface.co/CreeJee/NemoChonk-Nano-95B-A7B-Unified-Strata
- Licencia: `./LICENSE.md` en el repositorio
- Atribución: `./NOTICE.md` en el repositorio

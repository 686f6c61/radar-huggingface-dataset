# amiramwdwa3/Achaemenid-Coder-1

## Resumen

Achaemenid-Coder-1 es un modelo de lenguaje publicado en Hugging Face por el usuario amiramwdwa3 bajo licencia Apache 2.0. Se trata de un ajuste fino (fine-tune) sobre la familia Qwen2, según indica la etiqueta `qwen2` del repositorio, con un total de 1.543.714.304 parámetros (aproximadamente 1,5 mil millones) almacenados en formato safetensors. El nombre sugiere una orientación hacia tareas de generación de código, aunque la model card publicada no aporta ninguna descripción funcional, datos de entrenamiento ni resultados de evaluación.

El modelo es relevante únicamente como ejemplo de fine-tune comunitario de pequeño tamaño sobre una base conocida (Qwen2), lo que lo hace potencialmente desplegable en hardware de consumo. Sin embargo, la ausencia casi total de documentación, la inexistencia de benchmarks publicados y el reducido número de descargas (31) y likes (0) en el momento de la consulta limitan seriamente su evaluación rigurosa.

No se dispone de información sobre arquitectura interna más allá de la etiqueta de familia Qwen2, ni sobre longitud de contexto, idiomas soportados o proceso de entrenamiento. Cualquier uso en producción debería ir precedido de una evaluación propia, dado que la ficha del autor no contiene datos verificables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2, segun etiqueta del repo; detalles no disponibles) |
| Parametros totales | 1.543.714.304 (aprox. 1,5 B) |
| Parametros activos | no disponible (no es MoE segun los datos disponibles) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La única información arquitectónica disponible es la etiqueta `qwen2` del repositorio, que sitúa al modelo dentro de la familia Qwen2 de Alibaba. La familia Qwen2 emplea transformers decoder-only con atención causal estándar, normalización RMSNorm, activaciones SwiGLU y embeddings rotatorios (RoPE). Para un modelo de ~1,5 B de parámetros, la variante de referencia más cercana sería Qwen2-1.5B, aunque no hay confirmación de que Achaemenid-Coder-1 herede exactamente esa configuración.

No se han publicado datos sobre el corpus de entrenamiento, el número de tokens utilizados, la composición del dataset, ni si se aplicaron técnicas de alineación como RLHF, DPO o SFT. Tampoco se documentan innovaciones técnicas (decodificación especulativa, atención lineal, etc.). La model card se limita a declarar la licencia Apache 2.0, sin README descriptivo.

## Capacidades

- Generación de texto autoregresiva, heredada de la base Qwen2 (no verificada de forma independiente).
- Generación de código: el nombre del modelo sugiere especialización en código, pero no hay evidencia publicada que lo confirme.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (idiomas no declarados).
- Capacidades especiales (modo thinking, visión, audio): no disponible.
- Razonamiento matemático: no disponible.

## Casos de uso

- Prototipado rápido de asistentes de código en local: por su tamaño (~1,5 B) y formato safetensors, puede cargarse en GPU de consumo para experimentar con autocompletado o generación de fragmentos de código, siempre validando la calidad con pruebas propias.
- Fine-tune adicional sobre dominio específico: al estar bajo Apache 2.0 y tener un tamaño manejable, sirve como punto de partida para ajustes con datasets propios en entornos con recursos limitados.
- Evaluación comparativa de fine-tunes comunitarios: útil en estudios sobre la calidad de modelos pequeños publicados sin documentación, como caso de análisis de reproducibilidad.
- Despliegue en entornos de borde con cuantización: al no publicarse GGUF, habría que generarlo a partir de los safetensors para ejecutarlo en CPU o GPUs de baja VRAM, por ejemplo con llama.cpp.
- Generación de texto general en aplicaciones de bajo riesgo: resúmenes o borradores internos donde los errores se revisan manualmente antes de su uso.
- Base para experimentos de destilación o merging: su tamaño permite combinarlo con otros modelos de la familia Qwen2 en pipelines de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 3,1 GB solo para pesos, más overhead de activaciones y caché KV (típicamente 4-5 GB en total para contextos moderados).
- VRAM estimada en cuantización de 8 bits: ~1,6 GB para pesos; en 4 bits: ~0,8-1 GB para pesos.
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM para FP16 (RTX 3060, RTX 4060, RTX 2070); para cuantización 4-8 bits, GPUs con 4 GB o incluso menos.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas modernas de gama media, y en CPU con cuantización.
- Opciones de despliegue: transformers (carga directa de safetensors), vLLM y TGI (compatibles con arquitecturas Qwen2), llama.cpp/Ollama tras conversión a GGUF (no publicada por el autor).
- Latencia y throughput: no disponibles; dependen del hardware y de la cuantización elegida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Achaemenid-Coder-1 | ~1,5 B | no disponible | Apache 2.0 | Hugging Face, sin documentación |
| Qwen2-1.5B (base) | 1,5 B | 32 768 tokens (según model card oficial) | Apache 2.0 | Hugging Face, ampliamente documentado |
| Qwen2.5-Coder-1.5B | 1,5 B | 32 768 tokens (según model card oficial) | Apache 2.0 | Hugging Face, con benchmarks publicados |
| SmolLM2-1.7B | 1,7 B | 8 192 tokens (según model card oficial) | Apache 2.0 | Hugging Face, con benchmarks publicados |

La comparación se basa en el tamaño y la familia declarada; no hay datos de rendimiento de Achaemenid-Coder-1 que permitan contrastarlo empíricamente con estas alternativas.

## Limitaciones y advertencias

- Ausencia total de documentación: la model card no describe entrenamiento, datos, idiomas ni evaluación, lo que impide verificar sus capacidades reales.
- Riesgo elevado de alucinación y de comportamiento impredecible al no conocerse el proceso de alineación.
- Sesgos desconocidos: al no documentarse el corpus de entrenamiento, no pueden evaluarse sesgos de género, raza, idioma o dominio.
- Idiomas no declarados: no se garantiza un rendimiento aceptable en castellano ni en otros idiomas distintos del inglés.
- Contexto no especificado: no debe asumirse una ventana larga; habría que medirla empíricamente.
- Licencia Apache 2.0 permite uso comercial, pero la falta de garantías sobre el origen de los datos de entrenamiento traslada al usuario el riesgo legal asociado.
- No apto para producción sin evaluación previa: no hay benchmarks, pruebas de seguridad ni informes de red teaming.
- El nombre "Coder" no está respaldado por evidencia publicada de rendimiento en código.

## Enlaces

- Hugging Face: https://huggingface.co/amiramwdwa3/Achaemenid-Coder-1
- Repositorio base de referencia (Qwen2): https://huggingface.co/Qwen/Qwen2-1.5B
- Familia Qwen2.5-Coder (alternativa documentada): https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B
- SmolLM2 (alternativa comparable): https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B

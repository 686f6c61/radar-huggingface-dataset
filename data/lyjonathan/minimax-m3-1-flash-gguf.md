# LyJonathan/MiniMax-M3.1-Flash-GGUF

## Resumen

MiniMax-M3.1-Flash es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por MiniMax, publicado originalmente en formato safetensors bajo la licencia MiniMax Community. Esta ficha describe la versión cuantizada a GGUF mantenida por el usuario LyJonathan, distribuida como archivo histórico ("archive") para el ecosistema Sparsa. El modelo base cuenta con 426.186.370.176 parámetros totales, lo que lo sitúa en la categoría de modelos de escala muy grande, aunque su naturaleza MoE implica que solo una fracción de esos parámetros se activa por token.

El repositorio GGUF ofrece 14 niveles de cuantización que van desde IQ1_S (94,8 GB) hasta NVFP4 (246,1 GB), cubriendo un rango amplio de compromisos entre tamaño y calidad. El repo completo ocupa 2004,4 GB, lo que refleja la magnitud del modelo subyacente. La relevancia de esta publicación radica en que permite ejecutar localmente un modelo de más de 400 000 millones de parámetros en hardware que no podría alojar los pesos en precisión completa, aunque con importantes caveats de compatibilidad.

Es fundamental señalar que el autor advierte explícitamente que la mayoría de los niveles no cargan en llama.cpp estándar, LM Studio ni Ollama, y que el tier IQ1_S está roto y no debe usarse. Además, el modelo está etiquetado como "archive", lo que sugiere que no recibe mantenimiento activo. La licencia MiniMax Community impone restricciones de uso que deben revisarse antes de cualquier despliegue comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer (detalles no disponibles) |
| Parametros totales | 426.186.370.176 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_S-GPTQ, IQ1_M, IQ1_M-GPTQ-v2, IQ2_XXS-GPTQ-v2, IQ2_KT, IQ2_XXS, IQ2_XXS-GPTQ, IQ2_XS, IQ2_XS-D3, IQ2_KL, IQ3_K, IQ4_KS, NVFP4 |
| Idiomas soportados | no disponible |
| Licencia | MiniMax Community License (license: other) |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base MiniMax-M3.1-Flash emplea una arquitectura Mixture-of-Experts (MoE), según indican las etiquetas del repositorio ("mixture-of-experts", "sparsa"). Esto implica que, pese a sus 426 000 millones de parámetros totales, solo un subconjunto de expertos se activa por token, reduciendo el coste computacional de inferencia respecto a un modelo denso del mismo tamaño. No se dispone de información sobre el número de parámetros activos, el número de expertos, la composición del dataset de entrenamiento, el volumen de tokens procesados ni si se aplicaron técnicas de RLHF, DPO u otras fases de alineación.

La innovación técnica destacable en esta publicación no reside en el modelo en sí, sino en el proceso de cuantización: el autor ha generado variantes con cuantización GPTQ aplicada sobre GGUF (etiquetas como IQ1_S-GPTQ, IQ2_XXS-GPTQ-v2), así como una variante NVFP4 (formato de 4 bits en punto flotante de NVIDIA) que el autor marca como "best quality". También aparece una variante IQ2_XS-D3 de 146,1 GB, cuyo significado exacto no se documenta. Los créditos mencionan ggml/llama.cpp, ik_llama.cpp, Strata y Project Maya como herramientas y proyectos implicados en la producción de estas cuantizaciones.

## Capacidades

- Generación de texto conversacional: el tag "conversational" y "endpoints_compatible" indican que el modelo está pensado para diálogo e integración vía API compatible con endpoints.
- Razonamiento y matemáticas: capacidades esperables en un modelo de esta escala, aunque no se documentan explícitamente en la información disponible.
- Generación de código: no confirmado en la información proporcionada.
- Tool calling / function calling: no disponible en la documentación.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: los idiomas soportados figuran como "no disponibles"; no se puede confirmar cobertura multilingüe.
- Capacidades especiales (thinking mode, visión, audio): no disponible.

## Casos de uso

- Investigación en cuantización extrema: el repositorio permite estudiar el impacto de cuantizaciones de 1 a 4 bits sobre un MoE de más de 400 000 millones de parámetros, comparando tiers como IQ1_M, IQ2_XXS e IQ4_KS sobre el mismo modelo base.
- Evaluación comparativa de formatos: la presencia de variantes GPTQ y NVFP4 junto a las GGUF clásicas permite medir diferencias de calidad y velocidad entre esquemas de cuantización en un mismo modelo.
- Despliegue en clústeres de GPU de gran memoria: el tier NVFP4 (246,1 GB) está pensado para GPUs NVIDIA con soporte de FP4, adecuado para entornos con múltiples aceleradores donde se busca máxima calidad dentro de las cuantizaciones ofrecidas.
- Experimentación con Sparsa: dado que el autor indica que las copias se hicieron "for Sparsa", el repositorio sirve como banco de pruebas para ese ecosistema de inferencia.
- Archivo y preservación: al estar marcado como "archive", es útil para conservar versiones cuantizadas del modelo base ante posibles retiradas o cambios de licencia.
- Pruebas de compatibilidad de toolchains: permite verificar qué versiones de llama.cpp, ik_llama.cpp u otros motores cargan correctamente cada tier, dado que el autor advierte de incompatibilidades con el llama.cpp estándar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: mínimo ~95 GB para IQ1_S (roto, no usar), ~107 GB para IQ1_M, ~124 GB para IQ2_XXS, ~191 GB para IQ3_K, ~234 GB para IQ4_KS y ~246 GB para NVFP4.
- GPU recomendadas: para los tiers de 1-2 bits, configuraciones multi-GPU con 128-160 GB agregados (por ejemplo, varias A100 80 GB o H100 80 GB); para IQ4_KS y NVFP4, se requiere un agregado de ~256 GB, típicamente 4x H100 80 GB o 8x A100 40 GB.
- ¿Cabe en GPU de consumo? No. Incluso el tier más pequeño supera ampliamente los 24 GB de una RTX 4090 o los 32 GB de una RTX 5090. No es viable en GPU de consumo individual.
- Opciones de despliegue: el autor advierte que la mayoría de tiers no cargan en llama.cpp estándar, LM Studio ni Ollama. Se citan ik_llama.cpp y Sparsa como entornos previstos. No se confirma compatibilidad con vLLM ni TGI para estos GGUF.
- Latencia y throughput: no disponible. Dado el tamaño y la naturaleza MoE, el throughput dependerá fuertemente del número de parámetros activos, que no se ha publicado.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Contexto | Licencia | Formato en este repo |
|---|---|---|---|---|
| MiniMax-M3.1-Flash (este) | 426,2 B (MoE) | no disponible | MiniMax Community | GGUF (14 tiers) |
| Modelos MoE de escala similar | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables en la documentación proporcionada, por lo que no es posible establecer una comparativa rigurosa con alternativas de la misma categoría.

## Limitaciones y advertencias

- El tier IQ1_S está marcado explícitamente como "broken, do not use" por el autor.
- La mayoría de los tiers no cargan en llama.cpp estándar, LM Studio ni Ollama; es necesario usar ik_llama.cpp o Sparsa.
- El repositorio está etiquetado como "archive", lo que implica ausencia de mantenimiento y posible falta de soporte ante fallos.
- La licencia MiniMax Community ("license: other") impone restricciones que deben consultarse en el enlace a LICENSE antes de cualquier uso comercial.
- No se documentan idiomas soportados, longitud de contexto ni parámetros activos, lo que dificulta la planificación de capacidad.
- Las cuantizaciones de 1-2 bits (IQ1, IQ2) degradan la calidad de forma notable; el autor solo destaca NVFP4 como "best quality", lo que sugiere que los tiers bajos son experimentales.
- Riesgo de alucinación y sesgos: no documentados en la información disponible, pero esperables en modelos de lenguaje de gran escala sin ficha de alineación publicada.
- El tamaño del repo (2004,4 GB) exige almacenamiento considerable y descargas largas; conviene verificar los checksums del archivo SHA256SUMS.

## Enlaces

- Repositorio GGUF: https://huggingface.co/LyJonathan/MiniMax-M3.1-Flash-GGUF
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-M3.1-Flash
- Licencia del modelo base: https://huggingface.co/MiniMaxAI/MiniMax-M3.1-Flash/blob/main/LICENSE
- Checksums: https://huggingface.co/LyJonathan/MiniMax-M3.1-Flash-GGUF/blob/main/SHA256SUMS

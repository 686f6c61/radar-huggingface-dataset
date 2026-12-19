# AtomicChat/DeepSeek-V4.1-Flash-1214-DwarfStar-GGUF

## Resumen

DeepSeek-V4.1-Flash-1214-DwarfStar-GGUF es una cuantización en formato GGUF del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, publicada por AtomicChat. El modelo original es un transformer de gran escala con 754.638.867.584 parámetros totales según los metadatos del Hub, y esta variante está optimizada para ser ejecutada mediante el motor DwarfStar con streaming desde SSD, lo que permite inferir modelos de cientos de gigabytes en GPUs de consumo o de gama profesional con VRAM limitada.

La relevancia de esta ficha radica en que ofrece tres builds cuantizados (Q2, MXFP4 y Q4_K) con tablas Engram nativas en FP8 y sin edición de rechazo sobre el checkpoint original. El repositorio ocupa 1.385,9 GB en total y acumula 2.795 descargas. La licencia declarada es MIT.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (detalles específicos no disponibles) |
| Parámetros totales | 754.638.867.584 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible en la model card; los ejemplos de ejecución usan `--ctx 2048` |
| Tipos de cuantización | IQ2_XXS + Q2_K (build Q2), MXFP4 (build MXFP4), Q4_K con imatrix (build Q4_K) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base en la información proporcionada. Los metadatos indican que se trata de un modelo de generación de texto con 754.638.867.584 parámetros totales, lo que sugiere una arquitectura de tipo Mixture of Experts (MoE) por el tamaño y por la referencia a "routed experts" en la model card, aunque el número de parámetros activos no está disponible.

La model card menciona que los builds incluyen "dos tablas Engram nativas en FP8" y que se usa el checkpoint original sin edición de rechazo. El build Q2 aplica IQ2_XXS a las proyecciones gate/up y Q2_K a down; el build MXFP4 conserva los valores y escalas MXFP4 originales de los expertos enrutados sin una segunda cuantización; el build Q4_K recuantiza los expertos enrutados con una matriz de importancia (imatrix) propia de AtomicChat. No se han publicado datos sobre tokens de entrenamiento, composición del dataset ni técnicas de alineación (RLHF/DPO).

## Capacidades

- Generación de texto en modo chat y mediante API local (`ds4-server`).
- Modo de razonamiento configurable mediante el parámetro `--think-level` (la model card menciona etiquetas think).
- Ejecución con streaming desde SSD para modelos que exceden la VRAM disponible.
- Soporte de contexto configurable (los ejemplos usan 2.048 tokens).
- No se documentan capacidades de visión, audio, tool calling ni agentes en la información disponible.

## Casos de uso

- Inferencia local de modelos de gran escala en GPUs con VRAM limitada: gracias al streaming desde SSD de DwarfStar, el modelo puede ejecutarse en una NVIDIA A10 de 24 GB de VRAM con 222 GiB de RAM de host, lo que permite probar modelos de cientos de gigabytes sin infraestructura de centro de datos.
- Despliegue de API local para prototipado: el binario `ds4-server` expone un endpoint HTTP en `127.0.0.1:8000` que permite integrar el modelo en aplicaciones de desarrollo y pruebas internas.
- Evaluación comparativa de cuantizaciones: los tres builds (Q2, MXFP4, Q4_K) permiten medir el impacto de distintas estrategias de cuantización sobre la calidad de generación en un mismo modelo base.
- Investigación sobre cuantización con matrices de importancia: el build Q4_K con imatrix de AtomicChat sirve como referencia para estudiar cómo la recuantización de expertos enrutados afecta al rendimiento.
- Chat interactivo con control de nivel de razonamiento: el parámetro `--think-level` permite ajustar el esfuerzo de razonamiento según la tarea, útil en entornos de desarrollo donde se alterna entre respuestas rápidas y razonamiento profundo.
- Pruebas de reproducibilidad y verificación de integridad: los checksums SHA-256 y el script de ensamblado permiten validar descargas en entornos de investigación que requieren trazabilidad de artefactos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona que se completaron 33 pruebas de texto en una NVIDIA A10 con streaming desde SSD, pero no se incluyen los resultados numéricos de dichas pruebas en la información proporcionada.

## Requisitos de hardware

- VRAM: la model card indica que las pruebas se realizaron en una NVIDIA A10 con 24 GB de VRAM y 222 GiB de RAM de host, usando streaming desde SSD.
- Almacenamiento: se recomiendan 400 GB libres en SSD rápido para el build Q2 y 560 GB para uno de los builds mayores, incluyendo el ensamblado.
- GPU recomendadas: NVIDIA A10 (probada); no se especifican otras GPU en la información disponible.
- Cabe en GPU de consumo: no disponible (el modelo requiere streaming desde SSD y cientos de gigabytes de almacenamiento).
- Opciones de despliegue: motor DwarfStar (`ds4` y `ds4-server` de antirez), compilado con CUDA (`make -j10 cuda CUDA_ARCH=sm_86`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; las pruebas se hicieron con una petición a la vez, contexto 2.048 y temperatura 0.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría.

## Limitaciones y advertencias

- El modelo base tiene 754.638.867.584 parámetros, lo que exige cientos de gigabytes de almacenamiento y streaming desde SSD; no es viable en equipos sin SSD rápido y RAM de host abundante.
- La model card advierte de que el soporte en la aplicación Atomic Chat no está verificado; solo se probaron los pesos en el motor independiente.
- El build Q2 es el más pequeño, pero la propia model card advierte de que un archivo más grande no garantiza mayor precisión.
- La model card menciona una edición "Uncensored Q2" separada; el build principal usa el checkpoint original sin edición de rechazo, lo que implica que el modelo puede generar contenido no filtrado.
- No se dispone de información sobre sesgos, idiomas soportados ni riesgos de alucinación específicos.
- La licencia MIT permite uso comercial, pero se recomienda verificar las condiciones del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214.
- Los builds MXFP4 y Q4_K requieren ejecutar un script de ensamblado (`assemble.py`) y verificar checksums antes de usar.

## Enlaces

- Hugging Face: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1214-DwarfStar-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Edición Uncensored Q2: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1214-Uncensored-DwarfStar-GGUF
- Repositorio DwarfStar (ds4): https://github.com/antirez/ds4
- Documentación del servidor DwarfStar: https://github.com/antirez/ds4/blob/99548747f7f05032182c660a87fd469537d78625/docs/SERVER.md
- Atomic Chat: https://atomic.chat/
- GitHub Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord: https://discord.gg/8wGSsvmg4V
- X (Twitter): https://x.com/atomic_chat_hq

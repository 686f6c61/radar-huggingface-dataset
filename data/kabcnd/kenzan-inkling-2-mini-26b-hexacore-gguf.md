# kabcnd/Kenzan-Inkling-2-mini-26B-HexaCore-GGUF

## Resumen

Kenzan-Inkling-2-mini-26B-HexaCore-GGUF es una cuantización GGUF del modelo base thinkingmachines/Inkling-2-Mini, publicada por el usuario kabcnd. Se trata de un modelo de arquitectura MoE (mixture of experts) de 26.066.005.504 parámetros totales, orientado a generación de texto en inglés y distribuido en formatos de cuantización ternaria y de baja precisión (q2_0 y q4_0) con transformada FWHT (Fast Walsh-Hadamard Transform), lo que sugiere un enfoque inspirado en BitNet para reducir el peso en memoria de los pesos.

El interés de esta ficha radica en que combina tres elementos poco habituales: un modelo MoE de 26B parámetros, cuantización ternaria/BitNet-like y optimizaciones específicas para Apple Silicon y Metal mediante llama.cpp. El repositorio ocupa 10,4 GB, lo que indica que las cuantizaciones disponibles reducen drásticamente el tamaño respecto a los pesos en precisión completa. El acceso está restringido (gated) en Hugging Face y requiere aceptar condiciones.

La licencia declarada es mitnc-1.0 (etiquetada como "other" en los tags del Hub), y el modelo está pensado para despliegue en local, especialmente en hardware Apple Silicon, aunque también es compatible con llama.cpp en otras plataformas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), con cuantización ternaria/BitNet-like y FWHT |
| Parametros totales | 26.066.005.504 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q2_0 (ternaria), q4_0 |
| Idiomas soportados | en (inglés) |
| Licencia | mitnc-1.0 (etiquetada como "other" en el Hub) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base es thinkingmachines/Inkling-2-Mini, del que esta publicación es una cuantización. Los tags indican arquitectura MoE con cuantización ternaria (BitNet) y uso de FWHT, una transformada que se emplea habitualmente para reducir el coste computacional de las multiplicaciones en modelos de pesos ternarios o de baja precisión. No se dispone de información sobre el número de parámetros activos por token, la composición del dataset de entrenamiento, el número de tokens vistos ni si hubo fases de RLHF o DPO.

La publicación se centra en la cuantización y el empaquetado para llama.cpp, con optimizaciones para Apple Silicon y Metal. El repositorio ocupa 10,4 GB, coherente con cuantizaciones q2_0 y q4_0 de un modelo de 26B parámetros. No se han publicado detalles sobre innovaciones adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto en inglés.
- Razonamiento y respuesta a instrucciones (el tag base_model:thinkingmachines/Inkling-2-Mini sugiere un modelo afinado para instrucciones, aunque no se detalla).
- Compatible con endpoints (tag endpoints_compatible), lo que facilita su despliegue mediante APIs compatibles con OpenAI.
- Ejecución local mediante llama.cpp, con soporte específico para Apple Silicon y Metal.
- Capacidades multilingües: limitadas al inglés según los metadatos.
- No se dispone de información sobre tool calling, function calling, soporte de agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el modelo está optimizado para Metal y llama.cpp, por lo que puede ejecutarse en un MacBook o Mac Studio con memoria unificada suficiente, aprovechando la cuantización ternaria para reducir el consumo de memoria.
- Prototipado de aplicaciones de texto en inglés: al ser compatible con endpoints, puede integrarse en servidores locales compatibles con la API de OpenAI para pruebas de chatbots o asistentes.
- Evaluación de cuantizaciones ternarias: útil para investigadores que quieran medir la degradación de calidad de un MoE de 26B parámetros al pasar a q2_0 y q4_0.
- Despliegue en entornos con memoria limitada: la cuantización q2_0 permite cargar un modelo de 26B parámetros en equipos donde los pesos en fp16 no cabrían.
- Generación de texto por lotes en local: para tareas de resumen, clasificación o generación de borradores en inglés sin depender de la nube.
- Investigación sobre arquitecturas BitNet/MoE: como referencia práctica para comparar el rendimiento de pesos ternarios frente a cuantizaciones q4_0 en el mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio completo ocupa 10,4 GB, por lo que cada cuantización individual (q2_0 o q4_0) requiere menos que ese total; no se dispone del tamaño exacto por archivo.
- GPU recomendadas: no disponible. El modelo está optimizado para Apple Silicon (Metal), por lo que se espera un rendimiento adecuado en chips M-series con memoria unificada.
- Compatibilidad con GPU consumer: no se dispone de datos específicos; al ser GGUF y compatible con llama.cpp, debería poder ejecutarse en GPUs consumer con suficiente VRAM, pero no hay cifras confirmadas.
- Opciones de despliegue: llama.cpp (principal), y servidores compatibles con endpoints OpenAI gracias al tag endpoints_compatible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de información suficiente para comparar con alternativas concretas. Como referencia estructural, el modelo base es thinkingmachines/Inkling-2-Mini, del que esta publicación es una cuantización; no se conocen otros modelos MoE ternarios de 26B parámetros con datos verificables en la información proporcionada.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Kenzan-Inkling-2-mini-26B-HexaCore-GGUF | 26.066.005.504 | no disponible | mitnc-1.0 | GGUF |
| thinkingmachines/Inkling-2-Mini (base) | no disponible | no disponible | no disponible | no disponible |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo soporta inglés según los metadatos; no es adecuado para tareas multilingües.
- La cuantización ternaria (q2_0) puede degradar la calidad respecto a los pesos originales; no hay benchmarks publicados que cuantifiquen esa pérdida.
- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar.
- Licencia mitnc-1.0: no se dispone del texto completo; conviene revisar las condiciones antes de uso comercial.
- No se dispone de información sobre sesgos, riesgo de alucinación ni límites de contexto.
- El repositorio tiene 0 likes y 720 descargas, lo que indica una adopción limitada y poca validación comunitaria.
- Al ser una cuantización de terceros (kabcnd), no hay garantía de que el proceso de cuantización haya sido validado por el autor original del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/kabcnd/Kenzan-Inkling-2-mini-26B-HexaCore-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini

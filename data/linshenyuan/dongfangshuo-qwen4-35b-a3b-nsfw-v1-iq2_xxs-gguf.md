# linshenyuan/Dongfangshuo-Qwen4-35B-A3B-NSFW-v1-IQ2_XXS-GGUF

## Resumen

Dongfangshuo-Qwen4-35B-A3B-NSFW-v1-IQ2_XXS-GGUF es una cuantizacion GGUF en formato IQ2_XXS del modelo Dongfangshuo-Qwen4-35B-A3B-NSFW-v1, publicada por el usuario linshenyuan. El autor indica que parte de la version oficial Q8_0 del repositorio upstream y aplica una cuantizacion IQ2_XXS con matriz de importancia (imatrix) oficial. El resultado ocupa aproximadamente 21,67 GB en disco.

El modelo subyacente se identifica en el nombre como una variante de Qwen4 con 35B de parametros totales y 3B activos, lo que sugiere una arquitectura de mezcla de expertos (MoE), aunque la model card no detalla la arquitectura ni el contexto. Los metadatos del Hub registran 56.376.690.560 parametros en los pesos completos, cifra que no coincide con el "35B" del nombre y que conviene verificar.

La relevancia de esta publicacion es acotada: se trata de una cuantizacion de bajo bit para reducir el espacio en disco de un modelo grande, orientada a ejecucion local con llama.cpp. La model card es minima, no incluye benchmarks ni licencia, y el repositorio tiene 0 descargas y 0 likes en el momento de la consulta. El tag not-for-all-audiences y el sufijo NSFW indican contenido para adultos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (inferida del nombre "35B-A3B"); detalle no disponible |
| Parametros totales | 35B segun el nombre; 56.376.690.560 segun metadatos del Hub |
| Parametros activos | Aproximadamente 3B (segun el nombre "A3B") |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ2_XXS en el nucleo no PLE; IQ4_NL en las tablas PLE |
| Idiomas soportados | no disponibles (la model card esta en chino) |
| Licencia | no disponible |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna, los datos de entrenamiento ni si se aplico RLHF o DPO. La unica informacion tecnica disponible es la del proceso de cuantizacion: se parte de la version oficial Q8_0 del repositorio upstream, se aplica una matriz de importancia oficial (imatrix) y se cuantiza el nucleo no PLE a IQ2_XXS, manteniendo las tablas PLE en IQ4_NL. El tamano resultante es de aproximadamente 21,67 GB.

El nombre del modelo sugiere una arquitectura MoE derivada de Qwen4, con 35B de parametros totales y unos 3B activos por token. No hay informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, tecnicas de alineacion ni innovaciones tecnicas. El etiquetado como NSFW y el tag not-for-all-audiences indican que el ajuste esta orientado a contenido para adultos, pero no se documenta como se realizo ese ajuste.

## Capacidades

- Generacion de texto conversacional: el tag conversational indica uso en dialogos multi-turno.
- Contenido para adultos (NSFW): el modelo esta ajustado explicitamente para este tipo de contenido.
- Razonamiento, codigo y matematicas: no hay informacion especifica; probablemente hereda las capacidades base de Qwen4, pero no esta documentado.
- Tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Ejecucion local en hardware de consumo: al pesar unos 21,67 GB en IQ2_XXS, el modelo puede cargarse en maquinas con 32 GB de RAM o VRAM combinada, lo que permite probar un modelo de ~35B en equipos sin GPU de datacenter.
- Generacion creativa de ficcion para adultos: es el uso principal declarado por el ajuste NSFW, con conversaciones multi-turno mediante llama.cpp.
- Prototipado de aplicaciones conversacionales con MoE: un modelo con ~3B activos puede ofrecer latencia menor que un modelo denso del mismo tamano total.
- Evaluacion de cuantizaciones extremas: este repositorio sirve como referencia para medir el impacto de IQ2_XXS frente a IQ4_NL en las tablas PLE y Q8_0 en el original.
- Integracion en pipelines de inferencia local con servidores compatibles con GGUF (llama.cpp server, Ollama o LM Studio) para pruebas internas.
- Investigacion sobre ajuste de modelos para contenido sensible: permite estudiar el comportamiento de un modelo NSFW cuantizado frente a su version Q8_0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta el esquema de cuantizacion y el tamano final; no incluye comparativas de perplejidad, MMLU, HumanEval ni otros indicadores.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: unos 21,67 GB de pesos mas overhead de contexto; como minimo 24 GB de RAM o VRAM combinada, y de forma realista 32 GB para margen de contexto y KV cache.
- GPU recomendadas: no hay recomendaciones en la informacion disponible. Por tamano, encajaria en RTX 3090/4090 (24 GB) con contexto corto o en A100/H100 con holgura.
- Cabe en consumer GPU: si, en GPUs de 24 GB (RTX 3090, RTX 4090) con limitaciones de contexto, o mediante offload parcial a RAM/CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y servidores compatibles con GGUF. El tag endpoints_compatible indica compatibilidad con Inference Endpoints.
- Latencia y throughput estimados: no disponibles. Al ser MoE con ~3B activos, la velocidad por token deberia ser alta, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dongfangshuo-Qwen4-35B-A3B-NSFW-v1-IQ2_XXS-GGUF | ~35B totales / ~3B activos | no disponible | no disponible | no disponible | GGUF, este repo |
| Dongfangshuo-Qwen4-35B-A3B-NSFW-v1-GGUF (upstream) | ~35B / ~3B activos | no disponible | no disponible | no disponible | GGUF Q8_0, repo upstream |
| Otros modelos Qwen con 35B MoE | 35B / 3B activos | no disponible | no disponible | no disponible | no disponible en la informacion |

No hay datos suficientes para comparar rendimiento ni licencia con alternativas concretas. El upstream Q8_0 es la referencia natural para medir la perdida de calidad de esta cuantizacion.

## Limitaciones y advertencias

- Contenido NSFW: el modelo esta ajustado para contenido para adultos; no debe desplegarse en entornos sin control de acceso.
- Licencia no disponible: no se puede confirmar si se permite uso comercial, por lo que no se recomienda produccion sin verificar la licencia del modelo base y del upstream.
- Cuantizacion IQ2_XXS: una compresion tan agresiva degrada significativamente la calidad respecto a Q8_0; el mantenimiento de las tablas PLE en IQ4_NL mitiga parcialmente esto, pero no lo elimina.
- Metadatos inconsistentes: el nombre "35B" no coincide con los 56.376.690.560 parametros registrados en el Hub, lo que obliga a verificar el tamano real del modelo.
- Contexto, idiomas y capacidades no documentados: no se puede asumir soporte multilingue ni tool calling.
- Riesgo de alucinacion: inherente a los modelos conversacionales, agravado por la cuantizacion de bajo bit; no hay evals que lo cuantifiquen.
- Autor y repositorio sin actividad registrada (0 descargas, 0 likes): no hay senales de mantenimiento ni de verificacion por parte de la comunidad.
- Model card en chino y muy breve: la documentacion es insuficiente para uso en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/linshenyuan/Dongfangshuo-Qwen4-35B-A3B-NSFW-v1-IQ2_XXS-GGUF
- Modelo upstream (GGUF Q8_0): https://huggingface.co/dongfangshuo/Dongfangshuo-Qwen4-35B-A3B-NSFW-v1-GGUF

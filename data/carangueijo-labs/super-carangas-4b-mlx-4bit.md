# Carangueijo-Labs/Super-Carangas-4B-MLX-4bit

## Resumen

Super-Carangas-4B-MLX-4bit es una version cuantizada a 4 bits en formato MLX del modelo Super-Carangas-4B, desarrollado por Carangueijo-Labs. Esta pensado para ejecutarse en Apple Silicon (M1, M2, M3 y M4) mediante la libreria mlx-lm, lo que permite inferencia local en equipos Mac sin necesidad de GPUs dedicadas. El modelo base tiene aproximadamente 4.000 millones de parametros y esta orientado a portugues (con variante pt-br) e ingles.

La relevancia de esta ficha radica en que se trata de un build especifico para el ecosistema MLX de Apple, una alternativa a GGUF/llama.cpp para usuarios de Mac. El repositorio ocupa 2,4 GB, lo que refleja el peso de los pesos cuantizados a 4 bits. La licencia Apache-2.0 permite uso comercial sin restricciones significativas.

La informacion publicada en la model card es muy escasa: no se detallan arquitectura interna, datos de entrenamiento, benchmarks propios del build cuantizado ni capacidades especificas. La model card remite al modelo base para metodologia y resultados en BF16, advirtiendo explicitamente que las puntuaciones BF16 no representan el rendimiento cuantizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (tag de arquitectura: qwen3_5) |
| Parametros totales | aproximadamente 4.000 millones (segun el nombre del modelo; recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (MLX) |
| Idiomas soportados | portugues (pt, pt-br) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

No se ha publicado informacion detallada sobre la arquitectura interna en la model card de este build. El tag `qwen3_5` sugiere que el modelo base deriva de la familia Qwen 3.5, pero no se confirma en el texto proporcionado. Tampoco se detallan el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La unica innovacion tecnica explicita es la cuantizacion a 4 bits en formato MLX, disenada para aprovechar el hardware y el framework de Apple Silicon. La model card advierte que los benchmarks publicados para el modelo base en BF16 no son representativos del rendimiento de esta version cuantizada.

## Capacidades

- Generacion de texto en portugues (incluida la variante pt-br) e ingles.
- No se documentan capacidades especificas de razonamiento, codigo o matematicas en la informacion disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues limitadas a pt y en segun los metadatos.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Asistentes conversacionales en portugues para usuarios de Mac: el modelo puede ejecutarse localmente con mlx-lm en Apple Silicon, lo que permite desplegar un chatbot en portugues sin depender de la nube ni de GPUs dedicadas.
- Prototipado rapido en investigacion: al ocupar 2,4 GB en disco y ejecutarse en MLX, es adecuado para experimentar con prompts, evaluar respuestas y comparar variantes en un portatil Mac antes de escalar a modelos mayores.
- Procesamiento de texto en portugues de Brasil en entornos con requisitos de privacidad: al ser inferencia local, los datos no salen del equipo, lo que encaja en flujos donde no se permite enviar informacion a APIs externas.
- Generacion de contenido en portugues para blogs o documentacion: el modelo puede redactar borradores y resumenes en pt-br, con revision humana posterior dado el riesgo de alucinacion.
- Educacion y demos tecnicas: util para talleres o articulos que muestren el flujo de trabajo con mlx-lm y cuantizacion 4-bit en Apple Silicon.
- Integracion en aplicaciones de escritorio para macOS: mediante la libreria mlx, el modelo puede embeberse en herramientas nativas que necesiten generacion de texto sin conexion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al modelo base (`Carangueijo-Labs/Super-Carangas-4B`) para resultados en BF16, y advierte explicitamente que esos numeros no representan el rendimiento de esta version cuantizada a 4 bits.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; el repositorio ocupa 2,4 GB, lo que da una referencia aproximada del peso en disco de los pesos cuantizados.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4) segun la model card; no se mencionan GPUs NVIDIA.
- Compatibilidad con GPU consumer: si, en equipos Apple Silicon; no se documenta soporte para RTX u otras GPU consumer.
- Opciones de despliegue: mlx-lm (comando `mlx_lm.chat`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Super-Carangas-4B-MLX-4bit | ~4B (sin verificar) | no disponible | Apache-2.0 | safetensors (MLX) | Hugging Face |
| Super-Carangas-4B (base) | ~4B (sin verificar) | no disponible | Apache-2.0 | no disponible | Hugging Face |
| Qwen 3.5 (familia, si aplica) | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con alternativas concretas no esta disponible en la informacion proporcionada. El unico punto de referencia claro es el modelo base Super-Carangas-4B en BF16, del que este build es una cuantizacion 4-bit para MLX.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos ni evaluaciones de seguridad.
- Riesgo de alucinacion: no evaluado en la informacion disponible; al ser un modelo de ~4B parametros, es esperable un riesgo mayor que en modelos de mayor tamano, pero no hay datos que lo confirmen.
- Limitacion idiomatica: solo se declaran portugues e ingles; el rendimiento en castellano no esta documentado.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificacion y redistribucion con atribucion; no se identifican restricciones adicionales en la informacion disponible.
- Caveat importante para produccion: los benchmarks del modelo base en BF16 no son aplicables a esta version cuantizada a 4 bits; no hay evaluaciones publicadas del impacto de la cuantizacion en calidad.
- El recuento de parametros no esta verificado y no debe inferirse tamano de pesos ni VRAM a partir del nombre del modelo.
- Dependencia exclusiva del ecosistema MLX/Apple Silicon: no es desplegable directamente en GPUs NVIDIA sin conversion a otro formato.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/Carangueijo-Labs/Super-Carangas-4B-MLX-4bit
- Modelo base: https://huggingface.co/Carangueijo-Labs/Super-Carangas-4B
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm

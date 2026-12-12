# cc1244578151/my-IQ3-Qwen3.8-Flash-GSQ-RCO-abliterated-GGUF

## Resumen

Esta ficha describe `cc1244578151/my-IQ3-Qwen3.8-Flash-GSQ-RCO-abliterated-GGUF`, una cuantización GGUF de tipo IQ3_S (con variantes IQ3_XXS, IQ2_XS y Q2_0 en el mismo repositorio) derivada del modelo `ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF`. Se trata de una build "abliterated", es decir, con la dirección de rechazo eliminada mediante la sustitución de 144 tensores de proyección en las 48 capas del modelo, manteniendo intactos los valores y escalas aprendidos por la cuantización GSQ original. El autor del repositorio es el usuario de Hugging Face `cc1244578151`.

El modelo subyacente es un transformer de tipo mixture-of-experts (MoE) con 176.943.899.520 parámetros totales, etiquetado como Qwen3.8-Flash-Next, con soporte declarado de contexto largo (262K tokens según la model card) y capacidades multimodales de imagen-texto a texto. Está pensado para razonamiento, generación de código y tareas de red-teaming, dado su carácter "uncensored".

La relevancia de esta ficha es doble: por un lado documenta una técnica de cuantización poco habitual (GSQ con asignación de tipos por presupuesto RCO); por otro, ilustra los riesgos de los modelos abliterated distribuidos sin benchmarks públicos ni verificación independiente, con 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts), según tags del repositorio |
| Parametros totales | 176.943.899.520 |
| Parametros activos | no disponible |
| Longitud de contexto | 262.000 tokens (según model card) |
| Tipos de cuantizacion | IQ3_S, IQ3_XXS, IQ2_XS, Q2_0 |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama-cpp) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de las etiquetas del repositorio, que indican un modelo MoE con 48 capas y un total de 176.943.899.520 parámetros. El modelo base, `ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF`, aplica una cuantización aprendida denominada GSQ junto con una asignación de tipos por tensor con restricción de presupuesto (RCO). La model card indica que la build IQ3_S ha sido verificada tensor por tensor con blake2b, y que los 144 tensores sustituidos por la versión abliterated corresponden a proyecciones "write-to-residual-stream" en las 48 capas.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF o DPO. Tampoco se documentan innovaciones de decodificación o atención más allá de la referencia a contexto largo y a las etiquetas think mencionadas en los tags del repositorio. Los identificadores arXiv `2604.18556` y `2605.00649` aparecen en los tags, pero no se ha podido verificar su contenido en la información proporcionada.

## Capacidades

- Generación de texto conversacional multi-turno, según el tag `conversational`.
- Razonamiento de varios pasos, con soporte de modo "thinking" (etiquetas think) según los tags del repositorio.
- Procesamiento de imagen y texto de entrada (pipeline `image-text-to-text`), aunque no se detalla la resolución ni el número de imágenes por prompt.
- Contexto largo de hasta 262.000 tokens, adecuado para documentos extensos o conversaciones prolongadas.
- Capacidades multilingües limitadas a inglés y chino.
- Uso declarado para red-teaming y evaluación de robustez, dado el carácter abliterated/uncensored.
- No se documenta soporte explícito de tool calling ni de function calling en la información disponible.

## Casos de uso

- Red-teaming y evaluación de robustez: el modelo sirve para generar respuestas sin filtros de rechazo y estudiar cómo se comportan sistemas de moderación frente a prompts adversarios, gracias a su naturaleza abliterated.
- Análisis de documentos extensos: con 262.000 tokens de contexto, puede procesar contratos, informes o bases de código completas en una sola pasada, aunque el idioma efectivo se limita a inglés y chino.
- Investigación sobre cuantización: al conservar las escalas GSQ y la asignación RCO, es útil para estudiar el impacto de la cuantización IQ3 frente a otras build del mismo modelo base.
- Experimentación con modelos MoE en hardware de consumo: las variantes Q2_0 (38,0 GB) e IQ3_S (55,1 GB) permiten desplegar un MoE de 176.000 millones de parámetros en estaciones de trabajo con suficiente VRAM o en configuraciones multi-GPU.
- Evaluación comparativa de técnicas de abliteration: permite medir la degradación de capacidades al sustituir tensores de proyección en un modelo ya cuantizado.
- Prototipado de asistentes conversacionales en inglés o chino: útil en entornos de investigación donde no se requiere cumplimiento estricto de políticas de contenido.
- Docencia y formación: sirve para ilustrar el funcionamiento de la cuantización GGUF y de las técnicas de modificación de pesos en modelos abiertos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 38 GB para la variante Q2_0 y 55 GB para IQ3_S, según los tamaños indicados en la model card.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU con 2×RTX 4090 (24 GB cada una) para IQ3_S; una sola RTX 4090 podría alojar Q2_0 solo con offloading parcial a RAM.
- En GPU de consumo: Q2_0 es viable en 2×RTX 4090 o en una RTX 4090 con offloading; IQ3_S requiere al menos 3×RTX 4090 o una GPU profesional de 80 GB.
- Opciones de despliegue: llama.cpp y Ollama son las opciones nativas para GGUF; vLLM y TGI no soportan GGUF de forma directa en el momento de la consulta.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Este modelo (IQ3_S) | 176.943.899.520 | 262.000 | apache-2.0 | GGUF | Abliterated, sin benchmarks públicos |
| ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF | 176.943.899.520 | 262.000 | apache-2.0 | GGUF | Modelo base sin abliteration |
| Otras build Qwen3.8 de la comunidad | no disponible | no disponible | no disponible | GGUF | No verificadas en la información disponible |

No se dispone de datos de rendimiento para establecer una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- La abliteration elimina la dirección de rechazo, lo que puede aumentar la probabilidad de generar contenido dañino, sesgado o ilegal; no debe desplegarse en producción orientada al público sin moderación adicional.
- No hay benchmarks publicados que permitan estimar la degradación de capacidades respecto al modelo base.
- El repositorio tiene 0 descargas y 0 likes, lo que impide validar la calidad de la build mediante evidencia de la comunidad.
- El soporte de idiomas se limita a inglés y chino; el rendimiento en castellano no está documentado.
- La licencia apache-2.0 permite uso comercial, pero el carácter abliterated puede entrar en conflicto con políticas de contenido de plataformas de despliegue.
- Riesgo de alucinación no cuantificado; al ser un modelo de razonamiento con etiquetas think, puede producir cadenas de razonamiento plausibles pero incorrectas.
- El pipeline declarado es image-text-to-text, pero no se documentan detalles sobre el codificador visual ni el número de imágenes admitidas.
- Los identificadores arXiv de los tags no han podido verificarse en la información proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/cc1244578151/my-IQ3-Qwen3.8-Flash-GSQ-RCO-abliterated-GGUF
- Modelo base: https://huggingface.co/ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF
- README en chino: https://huggingface.co/SC117/Qwen3.8-Flash-Next-GSQ-RCO-abliterated-GGUF/blob/main/README.zh-CN.md
- arXiv 2604.18556: https://arxiv.org/abs/2604.18556 (referencia en tags, no verificada)
- arXiv 2605.00649: https://arxiv.org/abs/2605.00649 (referencia en tags, no verificada)

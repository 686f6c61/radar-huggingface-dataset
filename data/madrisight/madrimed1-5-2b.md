# madrisight/madrimed1.5-2B

## Resumen

madrimed1.5-2B es un modelo de lenguaje publicado en Hugging Face por el usuario u organizacion madrisight bajo licencia Apache 2.0. Por el identificador se deduce que se trata de un modelo de aproximadamente 2.000 millones de parametros, presumiblemente orientado al ambito medico ("med") y en su version 1.5. Sin embargo, la model card publicada no contiene mas informacion que la declaracion de licencia, por lo que no es posible confirmar arquitectura, datos de entrenamiento, tokenizador ni capacidades reales.

El modelo aparece registrado con fecha de creacion y actualizacion del 7 de diciembre de 2026, sin descargas ni interacciones registradas en el momento de redactar esta ficha. No consta pipeline declarado, ni idiomas soportados, ni documentacion tecnica adicional. Esto limita cualquier evaluacion rigurosa: los datos que se presentan a continuacion se basan en inferencias a partir del nombre y en las convenciones habituales de la familia de modelos de ~2B parametros, y se marcan explicitamente como no disponibles cuando no hay evidencia.

La relevancia potencial del modelo radica en su licencia permisiva (Apache 2.0) y en su tamano reducido, que lo haria desplegable en hardware de consumo si la arquitectura es la habitual en esta escala. No obstante, sin model card tecnica, sin benchmarks y sin ejemplos de uso, debe tratarse como un artefacto no verificado hasta que el autor publique documentacion o la comunidad lo evalue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (por el nombre se infiere transformer decoder-only, sin confirmar) |
| Parametros totales | aproximadamente 2B (inferido del identificador, no confirmado) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (habitualmente GGUF/AWQ/GPTQ en esta escala, sin confirmar) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (no se especifica safetensors, GGUF ni otros) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura en la model card. El identificador "2B" sugiere un modelo denso de aproximadamente 2.000 millones de parametros, escala en la que lo habitual es un transformer decoder-only con atencion causal, pero no hay confirmacion por parte del autor. Tampoco se documenta si emplea variantes como Grouped Query Attention, RoPE, SwiGLU o normalizacion RMSNorm.

Respecto al entrenamiento, no consta el numero de tokens, la composicion del corpus, la posible especializacion en dominio medico ni si se aplicaron tecnicas de alineacion como SFT, RLHF o DPO. El sufijo "med" en el nombre sugiere un enfoque hacia texto biomedico o clinico, pero se trata de una inferencia sin respaldo documental. No hay informacion sobre tokenizador, vocabulario ni innovaciones tecnicas destacables.

## Capacidades

- Generacion de texto: capacidad esperable en un modelo de ~2B, sin confirmacion documental.
- Razonamiento y matematicas: no disponible; no hay evaluaciones publicadas.
- Generacion de codigo: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible; no se declaran idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Especializacion medica: inferida del nombre, sin documentacion que la respalde.

## Casos de uso

- Prototipado rapido de asistentes conversacionales: un modelo de ~2B con licencia Apache 2.0 permite experimentar en local sin coste de API, siempre que se valide su calidad real con pruebas propias.
- Fine-tuning en dominio sanitario: si el modelo parte de una base medica, podria servir como punto de partida para ajuste supervisado con datos clinicos anonimizados; requiere validacion previa de su comportamiento base.
- Despliegue en entornos con recursos limitados: el tamano reducido facilitaria su ejecucion en GPU de consumo, util para demos o entornos de desarrollo sin infraestructura dedicada.
- Generacion de resumenes de documentacion clinica: uso plausible en un pipeline de preprocesado, sujeto a revision humana obligatoria por el riesgo de alucinacion en contexto medico.
- Clasificacion y extraccion de entidades en textos biomedicos: mediante fine-tuning especifico, aprovechando la licencia permisiva para uso comercial.
- Base para experimentacion academica: su licencia Apache 2.0 y tamano permiten reproducir experimentos y comparar con otras familias de ~2B sin restricciones legales.
- Integracion en aplicaciones de escritorio o edge: si se publican pesos en GGUF, podria ejecutarse con llama.cpp u Ollama en equipos sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no confirmada; para un modelo denso de ~2B en FP16 serian necesarios en torno a 4-5 GB, y en cuantizacion de 4 bits alrededor de 1,5-2 GB, como referencia orientativa de la escala.
- GPU recomendadas: no disponible; por tamano, una RTX 3060/4060 o superior podria ser suficiente en cuantizacion, y A100/H100 solo tendrian sentido para lotes grandes o fine-tuning.
- Compatibilidad con GPU de consumo: probable por el tamano, sin confirmar al no conocerse la arquitectura exacta ni los formatos publicados.
- Opciones de despliegue: no disponible; no consta publicacion de pesos en GGUF, ni soporte declarado en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| madrimed1.5-2B | ~2B (inferido) | no disponible | Apache 2.0 | Hugging Face, sin documentacion |
| Gemma 2 2B | 2,6B | 8.192 tokens | Gemma License | Pesos abiertos, model card completa |
| Qwen2.5 1.5B | 1,5B | 32.768 tokens | Apache 2.0 | Pesos abiertos, model card completa |
| SmolLM2 1.7B | 1,7B | 8.192 tokens | Apache 2.0 | Pesos abiertos, model card completa |

La comparacion se ofrece solo como referencia de categoria; no existen datos de rendimiento de madrimed1.5-2B que permitan situarlo frente a estas alternativas.

## Limitaciones y advertencias

- Ausencia total de model card tecnica: no se documentan arquitectura, datos, contexto ni evaluaciones, lo que impide una evaluacion rigurosa.
- Riesgo elevado de alucinacion si se usa en dominio medico sin validacion; ningun modelo de ~2B debe emplearse para decisiones clinicas sin supervision profesional.
- Sesgos desconocidos: al no conocerse la composicion del corpus, no es posible anticipar sesgos de genero, etnicos o linguisticos.
- Idiomas no declarados: se desconoce si el modelo esta entrenado en castellano, ingles u otras lenguas.
- Licencia Apache 2.0 permisiva para uso comercial, pero sin garantias del autor sobre el origen de los datos de entrenamiento ni sobre el cumplimiento de normativas sectoriales (por ejemplo, RGPD en datos de salud).
- Sin descargas ni validacion comunitaria: no hay evidencia de que los pesos funcionen correctamente ni de que el repositorio este completo.
- No apto para produccion sin una evaluacion propia previa: pruebas de calidad, seguridad y sesgo antes de cualquier despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/madrisight/madrimed1.5-2B
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.

# mradermacher/Olmo-3.1-32B-Instruct-ARA-heretic-i1-GGUF

## Resumen

Olmo-3.1-32B-Instruct-ARA-heretic-i1-GGUF es una cuantizacion en formato GGUF del modelo richardyoung/Olmo-3.1-32B-Instruct-ARA-heretic, que a su vez deriva del modelo base Olmo-3.1-32B-Instruct de AllenAI. El autor de la cuantizacion es mradermacher, especialista en publicar versiones GGUF de modelos open source. El modelo pertenece a la familia Olmo de AllenAI, orientada a la investigacion abierta en IA, y en esta variante ha sido sometido a un proceso de "abliteration" o eliminacion de rechazos (refusal-removed), conocido como heretic, que busca reducir los mecanismos de negativa del modelo original.

El modelo resuelve el problema de disponer de un modelo de 32.000 millones de parametros en formato cuantizado para ejecucion local con llama.cpp y herramientas compatibles, manteniendo el comportamiento conversacional del modelo original pero sin los filtros de rechazo habituales. Es relevante para investigadores en seguridad de IA, red-teaming y evaluacion de modelos, ya que el autor lo publica explicitamente para esos fines.

La arquitectura subyacente es un transformer de 32.233.522.176 parametros (dato real de safetensors) con licencia Apache 2.0, orientado a conversacion en ingles. La cuantizacion incluye tecnicas i1 (imatrix) de llama.cpp, que mejoran la calidad frente a cuantizaciones estaticas del mismo tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Olmo-3.1-32B-Instruct de AllenAI) |
| Parametros totales | 32.233.522.176 |
| Parametros activos | no disponible (no es MoE segun la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_1, i1-Q4_K_S, i1-Q4_K_M, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K, i1-IQ1_M (imatrix) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizado), safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo es una cuantizacion GGUF del modelo richardyoung/Olmo-3.1-32B-Instruct-ARA-heretic, que a su vez se basa en Olmo-3.1-32B-Instruct de AllenAI. La arquitectura es un transformer denso de 32.233.522.176 parametros. El proceso de cuantizacion emplea tecnicas i1 (imatrix) de llama.cpp, que utilizan una matriz de importancia para preservar mejor los pesos criticos durante la cuantizacion, ofreciendo mejor calidad que las cuantizaciones estaticas de tamano equivalente.

El modelo base ha sido sometido a un proceso de eliminacion de rechazos (abliteration/heretic) por parte de richardyoung, documentado en la model card del modelo base. El dataset de referencia citado es allenai/Dolci-Instruct-RL. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento y respuesta a instrucciones (modelo Instruct).
- Comportamiento sin rechazos (refusal-removed), orientado a investigacion de seguridad.
- Capacidad de ejecucion local mediante llama.cpp y herramientas compatibles con GGUF.
- Soporte de cuantizaciones de muy bajo bit (IQ1, IQ2) para hardware limitado.
- No se dispone de informacion sobre tool calling, function calling, agentes, vision, audio ni modo thinking en la informacion proporcionada.

## Casos de uso

- Investigacion en seguridad de IA: el modelo se publica explicitamente para AI safety research y red-teaming, permitiendo estudiar el comportamiento de un modelo sin mecanismos de rechazo en entornos controlados.
- Red-teaming y evaluacion: util para generar respuestas que un modelo alineado rechazaria, permitiendo auditar sesgos y riesgos en pipelines de evaluacion.
- Experimentacion personal en hardware de consumo: las cuantizaciones IQ2 e IQ3 permiten ejecutar un modelo de 32B en GPUs con 8-16 GB de VRAM mediante llama.cpp.
- Docencia y cursos: el modelo puede usarse en asignaturas sobre IA open source y tecnicas de cuantizacion, con fines pedagogicos.
- Pruebas de pipelines de inferencia local: sirve para validar configuraciones de llama.cpp, Ollama o servidores compatibles con GGUF antes de desplegar modelos en produccion.
- Comparacion de tecnicas de cuantizacion: el repositorio ofrece mas de 20 variantes de cuantizacion, lo que permite medir el impacto de la cuantizacion en calidad y velocidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion (tamano del archivo, aproximado):
  - i1-IQ1_S: 7,1 GB
  - i1-IQ2_M: 11,1 GB
  - i1-IQ3_M: 14,6 GB
  - i1-Q4_K_M: no disponible en el fragmento, pero en el rango de 18-20 GB
  - i1-Q6_K: no disponible en el fragmento, pero en el rango de 26-28 GB
- GPU recomendadas: no disponible en la informacion. Por tamano, las cuantizaciones IQ2 e IQ3 pueden caber en GPUs de consumo con 12-16 GB (RTX 3060 12 GB, RTX 4070 Ti, RTX 4080), y las cuantizaciones Q4-Q6 requieren 24 GB o mas (RTX 3090, RTX 4090, A100, H100).
- Cabe en GPU de consumo: si, en cuantizaciones IQ1-IQ3 para GPUs de 8-16 GB; las cuantizaciones mayores requieren 24 GB o mas.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF. El modelo base usa transformers.
- Latencia y throughput estimados: no disponible en la informacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Olmo-3.1-32B-Instruct-ARA-heretic-i1-GGUF (este) | 32,2 B | no disponible | apache-2.0 | GGUF cuantizado | Refusal-removed, orientado a investigacion |
| richardyoung/Olmo-3.1-32B-Instruct-ARA-heretic | 32,2 B | no disponible | apache-2.0 | safetensors | Modelo base sin cuantizar, mismo comportamiento |
| Olmo-3.1-32B-Instruct (AllenAI) | 32,2 B | no disponible | no disponible en la informacion | safetensors | Modelo original alineado, con rechazos |
| mradermacher/Olmo-3.1-32B-Instruct-ARA-heretic-GGUF (estatico) | 32,2 B | no disponible | apache-2.0 | GGUF estatico | Cuantizaciones estaticas, alternativa a las i1 |

## Limitaciones y advertencias

- Modelo sin mecanismos de rechazo (refusal-removed): puede generar contenido que modelos alineados rechazarian, con riesgos de seguridad y etica.
- Sesgos conocidos: no disponible en la informacion, aunque al derivar de un modelo entrenado principalmente en ingles puede arrastrar sesgos del corpus original.
- Riesgo de alucinacion: presente como en cualquier modelo de lenguaje de esta escala; no se han publicado evaluaciones especificas.
- Limitaciones de idioma: el modelo esta etiquetado solo para ingles (en); el rendimiento en castellano no esta garantizado.
- Restricciones de licencia: la licencia declarada es apache-2.0, pero la model card del modelo base incluye un formulario de acceso restringido (gated) con campos de afiliacion y uso previsto, lo que puede condicionar el acceso al modelo base original. Verificar los terminos antes de uso comercial.
- El autor declara que el modelo se publica para investigacion en seguridad de IA; el uso debe ser responsable y conforme a la ley.
- Las cuantizaciones de muy bajo bit (IQ1, IQ2) degradan notablemente la calidad; el propio autor las etiqueta como "for the desperate" o "very low quality".
- No se dispone de informacion sobre la longitud de contexto efectiva del modelo.

## Enlaces

- [Hugging Face: mradermacher/Olmo-3.1-32B-Instruct-ARA-heretic-i1-GGUF](https://huggingface.co/mradermacher/Olmo-3.1-32B-Instruct-ARA-heretic-i1-GGUF)
- [Modelo base: richardyoung/Olmo-3.1-32B-Instruct-ARA-heretic](https://huggingface.co/richardyoung/Olmo-3.1-32B-Instruct-ARA-heretic)
- [Cuantizaciones estaticas: mradermacher/Olmo-3.1-32B-Instruct-ARA-heretic-GGUF](https://huggingface.co/mradermacher/Olmo-3.1-32B-Instruct-ARA-heretic-GGUF)
- [Pagina de resumen de cuantizaciones](https://hf.tst.eu/model#Olmo-3.1-32B-Instruct-ARA-heretic-i1-GGUF)
- [CV del autor del modelo base](https://cv.deepneuro.ai)
- [Perfil de Hugging Face de richardyoung](https://huggingface.co/richardyoung)
- [Dataset de referencia: allenai/Dolci-Instruct-RL](https://huggingface.co/datasets/allenai/Dolci-Instruct-RL)

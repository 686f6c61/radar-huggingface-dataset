# mradermacher/Qwen3.5-4B-RANA-abliterated-i1-GGUF

## Resumen

Qwen3.5-4B-RANA-abliterated-i1-GGUF es un repositorio de cuantizaciones GGUF generadas por mradermacher a partir del modelo base abliterant/Qwen3.5-4B-RANA-abliterated. Se trata, por tanto, de un derivado de un modelo Qwen3.5 de 4B de parametros con la direccion de rechazo eliminada (abliteration) y posteriormente cuantizado en multiples precisiones para su uso en inferencia local. El autor de la model card indica que las cuantizaciones se han generado con imatrix/weighted quants.

El modelo base resuelve el problema tipico de los modelos alineados con rechazo: permite obtener respuestas sin las negativas categoricas de los modelos ajustados con RLHF/DPO, a cambio de un incremento en la probabilidad de respuestas inapropiadas o inseguras. El repositorio incluye un abanico amplio de formatos GGUF (desde IQ1_S hasta Q6_K) que cubre desde despliegues en hardware muy limitado hasta configuraciones de mayor fidelidad.

La relevancia actual de este repositorio es de caracter practico: ofrece variantes ligeras (4B) y cuantizadas en formato GGUF directamente consumibles por llama.cpp, Ollama y herramientas similares, sobre un modelo Qwen3.5. No obstante, el repositorio registra 0 descargas y 0 likes en el momento de la consulta, el tamano del repo es de 0.0 GB y la model card carece de informacion sobre licencia, idiomas, entrenamiento y benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (familia Qwen3.5, 4B; no se detalla en la informacion) |
| Parametros totales | 4B segun el nombre del modelo; metadatos del Hub: 1.613.456 (campo no consistente con el nombre) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: Q2_K, IQ3_M, Q4_K_S, IQ3_XXS, Q3_K_M, small-IQ4_NL, Q4_K_M, IQ2_M, Q6_K, IQ4_XS, Q2_K_S, IQ1_M, Q3_K_S, IQ2_XXS, Q3_K_L, IQ2_XS, Q5_K_S, IQ2_S, IQ1_S, Q5_K_M, Q4_0, IQ3_XS, Q4_1, IQ3_S |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (safetensors del modelo base no incluidos en este repo) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura del modelo base en la informacion proporcionada. El nombre (Qwen3.5-4B) indica que se trata de un modelo de la familia Qwen3.5 con 4 mil millones de parametros, presumiblemente un transformer de la serie Qwen, pero no se confirma en los metadatos disponibles. El proceso de abliteration se indica en el nombre del modelo base (abliterant/Qwen3.5-4B-RANA-abliterated), si bien no se aportan detalles sobre la tecnica concreta (por ejemplo, ortogonalizacion de direcciones de rechazo), ni numero de tokens, composicion del dataset, ni si hubo RLHF, DPO o GRPO en el entrenamiento del modelo base.

En cuanto al proceso de cuantizacion, los comentarios de la model card indican quantize_version 2, output_tensor_quantised 1 y convert_type hf, con tag nicoboss, y senalan cuantizaciones "weighted/imatrix" a partir del modelo abliterant. La lista de quants incluye practicamente toda la escala de GGUF, lo que sugiere que el autor exploro tanto formatos legacy (Q4_0, Q4_1) como formatos IQ y K-quants. No se describe ninguna innovacion adicional.

## Capacidades

- Generacion de texto: capacidad basica esperada de un LLM de 4B, aunque no documentada en esta model card.
- Razonamiento y matematicas: no documentado.
- Generacion de codigo: no documentado.
- Soporte de tool calling / function calling: no documentado.
- Soporte de agentes y multi-step reasoning: no documentado.
- Capacidades multilingues: no documentadas.
- Capacidades especiales: al tratarse de un modelo abliterated, la caracteristica diferencial es la reduccion del rechazo ante peticiones que un modelo alineado rechazaria; no hay seccion de thinking mode, vision ni audio en la informacion disponible.
- Inferencia local: la disponibilidad de un rango amplio de cuantizaciones GGUF permite ejecutar el modelo en CPU, GPU o despliegues mixtos mediante llama.cpp u herramientas compatibles.

## Casos de uso

- Inferencia local en equipos de consumo: con variantes como Q4_K_M o Q4_K_S, un modelo de 4B cuantizado puede ejecutarse en GPUs consumer de 8 GB de VRAM o en CPU, lo que permite prototipado sin dependencia de la nube.
- Investigacion sobre seguridad y alineacion: las variantes abliterated se usan para estudiar la nocion de "direccion de rechazo" y evaluar como cambia el comportamiento al eliminar esa direccionalidad, por ejemplo en experimentos de red teaming controlados.
- Desarrollo de asistentes de texto en entornos aislados: al ser GGUF y ejecutarse sin red, es adecuado para entornos offline o con requisitos de privacidad (laboratorios, administraciones, empresas con datos sensibles).
- Evaluacion de cuantizacion: la presencia de tantos niveles (IQ1_S hasta Q6_K) permite comparar la degradacion de calidad frente a tamano de archivo y velocidad, un caso de uso habitual en investigacion de eficiencia de inferencia.
- Base para fine-tuning o adapters: los quants de mayor precision (Q5_K_M, Q6_K) pueden servir como referencia de calidad al comparar fine-tunes o LoRAs derivados del mismo modelo base.
- Despliegue efimero en dispositivos edge: variantes de 1 a 2 bits (IQ1_S, IQ2_M) permiten ejecutar el modelo en dispositivos de memoria muy limitada, a costa de una calidad notablemente inferior.
- Educacion y divulgacion: al ser un modelo pequeno con multiples cuantificaciones, sirve para demostrar en talleres como funciona la cuantizacion GGUF en la practica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (estimacion orientativa segun tamano nominal de 4B y nivel de cuantizacion; no confirmada por el autor):
  - Q6_K: aproximadamente 3.5-4 GB
  - Q5_K_M / Q5_K_S: aproximadamente 3-3.5 GB
  - Q4_K_M / Q4_K_S / small-IQ4_NL: aproximadamente 2.5-3 GB
  - Q3_K_M / Q3_K_L: aproximadamente 2-2.5 GB
  - IQ2_M / Q2_K: aproximadamente 1.5-2 GB
  - IQ1_S / IQ1_M: aproximadamente 1-1.5 GB
  Son estimaciones, no datos del repositorio.
- GPU recomendadas: no disponible en la informacion proporcionada. Cualquier GPU consumer con 6-8 GB de VRAM (RTX 3060, 4060, 3080, 4090) puede ejecutar las variantes Q4-Q6; GPUs de datacenter (A100, H100) son innecesarias para este tamano.
- Cabe en consumer GPU: si, practicamente cualquier GPU con 8 GB o mas, y en CPU mediante llama.cpp.
- Opciones de despliegue: llama.cpp (formato nativo), Ollama (importando el GGUF), LM Studio, Jan, KoboldCpp; vLLM y TGI no consumen GGUF de forma nativa y requeririan el modelo base en safetensors (no incluido).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| mradermacher/Qwen3.5-4B-RANA-abliterated-i1-GGUF | 4B (nominal) | no disponible | no disponible | GGUF en HF |
| abliterant/Qwen3.5-4B-RANA-abliterated (modelo base) | 4B (nominal) | no disponible | no disponible | safetensors en HF |
| Qwen3.5-4B (modelo oficial) | 4B (nominal) | no disponible | no disponible | HF |
| Otros 4B abliterated (por ejemplo, variantes abliterated de Llama/Qwen) | 3-4B | no disponible | no disponible | GGUF/safetensors |

La comparativa no puede ser cuantitativa porque no se dispone de benchmarks ni de detalles de licencia en la informacion proporcionada. La diferencia principal del repositorio frente al modelo base es el formato (GGUF frente a safetensors) y la disponibilidad de 24 niveles de cuantizacion distintos.

## Limitaciones y advertencias

- Modelo abliterated: al eliminar la direccion de rechazo, se espera una mayor probabilidad de generar contenido inapropiado, inseguro o no deseado. Requiere filtros o politicas adicionales antes de cualquier uso hacia usuarios finales.
- Sesgos conocidos: no se han documentado en esta model card. Como heredero del entrenamiento de Qwen3.5, puede arrastrar sesgos del modelo base, pero no se dispone de informacion especifica.
- Riesgo de alucinacion: no evaluado. Los modelos de 4B suelen tener tasas de alucinacion superiores a los de mayor tamano, aunque no hay datos que lo confirmen aqui.
- Cuantizaciones de 1 y 2 bits (IQ1_S, IQ1_M, IQ2_*) degradan sustancialmente la calidad; no deben usarse en producción sin validacion previa.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido, ni con que condiciones. Es necesario consultar el repositorio del modelo base antes de cualquier uso productivo.
- Idiomas no disponibles: no se puede confirmar el soporte multilenguaje real del modelo.
- Metadatos inconsistentes: el campo de parametros de pesos del Hub (1.613.456) no concuerda con el nombre (4B), lo que sugiere un problema de registro; el tamano del repo aparece como 0.0 GB pese a contener decenas de ficheros GGUF.
- Estado del repositorio: 0 descargas y 0 likes, creado y actualizado en minutos el 2026-12-26; es un artefacto reciente y sin validacion por la comunidad.
- No se proporciona informacion sobre la longitud de contexto efectiva tras la cuantizacion; algunas cuantizaciones IQ pueden requerir ajustes especificos en llama.cpp.
- Riesgo de uso indebido: dado su caracter de modelo abliterated, el uso en contextos de red teaming o investigación debe ir acompanado de controles de acceso.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Qwen3.5-4B-RANA-abliterated-i1-GGUF
- Modelo base: https://huggingface.co/abliterant/Qwen3.5-4B-RANA-abliterated
- Autor de las cuantizaciones: https://huggingface.co/mradermacher
- No se han encontrado en la busqueda web otros enlaces (papers, blogs, repos, demos) para este modelo concreto.

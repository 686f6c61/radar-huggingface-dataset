# mradermacher/LD-Zephyria-37b_HEALED-GGUF

## Resumen

LD-Zephyria-37b_HEALED-GGUF es la distribucion en formato GGUF del modelo LD-Zephyria-37b_HEALED, un modelo de lenguaje de aproximadamente 37.460 millones de parametros (37,46 B) desarrollado originalmente por el usuario athirdpath. Esta version concreta ha sido cuantizada por mradermacher, un conocido creador de cuantizaciones GGUF para la comunidad, y esta pensada para su uso con llama.cpp y herramientas compatibles. El modelo base esta etiquetado como conversacional y entrenado sobre el dataset TheSkullery/Aether-Lite-PurHyDe.

El modelo resuelve el problema de ejecutar un modelo de gran tamano (37 B) en hardware mas modesto mediante cuantizacion, ofreciendo desde Q2_K (14,0 GB) hasta Q8_0 (39,9 GB). Es relevante para desarrolladores que quieren desplegar un modelo conversacional de gran escala en local o en servidores con VRAM limitada, sin depender de APIs externas. La informacion disponible sobre arquitectura interna, contexto y entrenamiento del modelo base es muy limitada en la model card proporcionada.

El repositorio tiene 155 descargas y 0 likes en el momento de la consulta, con un tamano total de 254,5 GB (suma de todas las cuantizaciones). La licencia no esta declarada en la informacion disponible, lo que supone un caveat importante para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo transformer segun tags de transformers) |
| Parametros totales | 37.460.502.528 (37,46 B) |
| Parametros activos | no disponible (no consta como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base en la model card proporcionada. Los tags indican que se trata de un modelo compatible con transformers y que el modelo base es athirdpath/LD-Zephyria-37b_HEALED, con 37.460.502.528 parametros segun los datos reales de safetensors. No consta que sea un modelo MoE (mezcla de expertos), por lo que se asume una arquitectura transformer densa, aunque este dato no se confirma explicitamente.

El dataset de entrenamiento referenciado es TheSkullery/Aether-Lite-PurHyDe, pero no se detalla su composicion, numero de tokens ni si hubo fases de RLHF, DPO o ajuste fino adicional. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal. La cuantizacion fue realizada por mradermacher con quantize_version 2 y output_tensor_quantised 1, usando conversion de tipo hf. Existe una version con cuantizaciones ponderadas/imatrix en el repositorio mradermacher/LD-Zephyria-37b_HEALED-i1-GGUF.

## Capacidades

- Generacion de texto conversacional en ingles, segun la etiqueta "conversational" del repositorio.
- Razonamiento y generacion de texto general, asumiendo las capacidades tipicas de un modelo de 37 B, aunque no se documentan explicitamente.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en ingles: el modelo puede gestionar dialogos multi-turno en ingles y desplegarse con llama.cpp u Ollama en hardware de gama alta de consumo, gracias a las cuantizaciones Q4_K_M (22,5 GB) y Q5_K_M (26,6 GB) que reducen los requisitos de VRAM frente al modelo completo.
- Prototipado de chatbots sin conexion: al ser un GGUF ejecutable en local, permite iterar sobre disenos de prompts y flujos conversacionales sin coste de API ni envio de datos a terceros, adecuado para entornos con requisitos de privacidad.
- Investigacion sobre cuantizacion: las once variantes de cuantizacion permiten estudiar el impacto de la precision (desde Q2_K hasta Q8_0) en la calidad de las respuestas de un modelo de 37 B, comparando perplejidad y coherencia entre variantes.
- Generacion de texto en lote (batch): con Q8_0 (39,9 GB) en una GPU de 48 GB o superior, se puede procesar grandes volumenes de texto en ingles para tareas de resumen o clasificacion, aunque el throughput no esta documentado.
- Despliegue en servidores con VRAM limitada: la variante Q2_K (14,0 GB) permite ejecutar el modelo en GPUs de 16 GB o en configuraciones CPU+GPU, a costa de una calidad reducida, util para entornos de pruebas o demostraciones.
- Base para ajuste fino o experimentacion: al estar disponible el modelo base en safetensors, se puede partir de el para tareas de ajuste fino supervisado en ingles, aunque la licencia no declarada debe verificarse antes de su uso comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion, mas overhead de contexto): Q2_K ~14,0 GB; Q3_K_S ~16,3 GB; Q3_K_M ~18,2 GB; Q3_K_L ~19,8 GB; IQ4_XS ~20,3 GB; Q4_K_S ~21,4 GB; Q4_K_M ~22,5 GB; Q5_K_S ~25,9 GB; Q5_K_M ~26,6 GB; Q6_K ~30,8 GB; Q8_0 ~39,9 GB.
- GPU recomendadas: para Q8_0, una A100 40 GB/80 GB o H100; para Q6_K, una A100 40 GB o RTX 6000 Ada 48 GB; para Q4_K_M y Q5_K_M, una RTX 4090 24 GB o A6000 48 GB; para Q2_K, una RTX 4080 16 GB o similar.
- Cabe en GPU de consumo: si, en RTX 4090 24 GB con cuantizaciones Q4_K_S/Q4_K_M (21,4-22,5 GB) ajustando el contexto; Q5_K_M (26,6 GB) requiere 32 GB o reparto CPU+GPU. En GPUs de 16 GB solo cabe Q2_K con contexto reducido.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; tambien es posible usar el modelo base en safetensors con transformers, vLLM o TGI si se dispone de VRAM suficiente (mas de 75 GB en FP16).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| LD-Zephyria-37b_HEALED-GGUF | 37,46 B | no disponible | no disponible | GGUF | Hugging Face |
| Modelo base LD-Zephyria-37b_HEALED | 37,46 B | no disponible | no disponible | safetensors | Hugging Face |
| Alternativas de ~30-40 B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion suficiente para comparar con modelos alternativos concretos de la misma categoria en terminos de rendimiento o benchmarks. La comparativa se limita al modelo base y a la version cuantizada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al ser un modelo entrenado sobre un dataset no detallado, pueden existir sesgos no caracterizados.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no se han publicado evaluaciones de fidelidad factual para este modelo.
- Limitaciones de contexto o idioma: el modelo solo declara soporte de ingles; la longitud de contexto no esta documentada, por lo que no se puede garantizar el manejo de conversaciones largas.
- Restricciones de licencia: la licencia no esta declarada, lo que impide confirmar si el uso comercial esta permitido. Es imprescindible contactar con el autor del modelo base antes de usarlo en produccion.
- Caveat de produccion: las cuantizaciones de baja precision (Q2_K, Q3_K) degradan la calidad; para produccion se recomienda Q4_K_M o superior. La fecha de actualizacion del repositorio (2026-12-05) es posterior a la de creacion, lo que sugiere posibles revisiones no documentadas.
- El modelo base tiene un nombre que sugiere un proceso de "sanacion" (HEALED) no documentado, lo que anade incertidumbre sobre su comportamiento.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/mradermacher/LD-Zephyria-37b_HEALED-GGUF
- Modelo base: https://huggingface.co/athirdpath/LD-Zephyria-37b_HEALED
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/LD-Zephyria-37b_HEALED-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#LD-Zephyria-37b_HEALED-GGUF
- Dataset referenciado: https://huggingface.co/datasets/TheSkullery/Aether-Lite-PurHyDe
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- nethype GmbH: https://www.nethype.de/

# mavis-ai/Gemma4-31B-Q3T

## Resumen

mavis-ai/Gemma4-31B-Q3T es una cuantizacion data-free del checkpoint multimodal google/gemma-4-31B-it, publicada por mavis-ai para su motor de inferencia local R.E.V.I.S. sobre Apple silicon. No es un fine-tune: se aplica una receta fija de cuantizacion (familia Q3T) que combina MLP codificada en trellis de 3 bits (K3, codebook estilo EXL3) con proyecciones de atencion en 6 bits afines y embeddings en 8 bits, manteniendo normas, escalares de capa y torre de vision en BF16. El paquete incluye ademas un drafter de decodificacion especulativa MTP (Draft-Q8 + ProposalHead, 0,63 GB).

El modelo base es un transformer denso multimodal de 60 capas (50 de atencion con ventana deslizante de 1.024 tokens y 10 de atencion completa), tamano oculto 5.376, MLP intermedio 21.504 y vocabulario de 262.144 tokens, con contexto declarado de 262.144 tokens y entrada de texto, imagen y video. El repo pesa 18,0 GB y los safetensors suman 14.370.622.316 parametros, aunque la nomenclatura comercial "31B" del checkpoint original no coincide con ese recuento.

La relevancia practica es acotada pero clara: permite ejecutar un modelo multimodal de esta familia en Mac con un consumo de pesos de 17,35 GB (16,2 GiB) mas cache KV en 8 bits, a costa de depender de un runtime propietario. Las proyecciones MLP se almacenan como tensores trellis (`.trellis`, `.suh`, `.svh`) que requieren kernels especificos, por lo que el modelo no funciona en mlx-lm, mlx-vlm, transformers ni vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (Gemma 4): 60 capas, 50 de atencion con ventana deslizante de 1.024 tokens + 10 de atencion completa; hidden size 5.376; MLP intermedio 21.504 |
| Parametros totales | 14.370.622.316 (segun safetensors); el nombre comercial del base es "31B" |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens (segun model card) |
| Tipos de cuantizacion | Q3T: MLP en trellis K3 (3 bits, codebook MCG estilo EXL3, receta v3-gss115, rotacion Hadamard de 128 puntos); atencion q/k/v/o en 6 bits afines g64; embeddings y LM head en 8 bits afines g64; normas, layer_scalar, torre de vision y proyeccion multimodal en BF16; cache KV en 8 bits en runtime |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (con enlace a la licencia de Gemma 4 de Google) |
| Formato de pesos | safetensors (core + 8 ficheros trellis), mas drafter MTP en safetensors dentro de `drafts/` |

## Arquitectura y entrenamiento

El modelo base es un transformer denso con atencion hibrida por capas: 50 capas usan atencion con ventana deslizante de 1.024 tokens y 10 capas usan atencion completa, lo que reduce el coste de atencion en contextos largos manteniendo acceso global periodico. Incluye torre de vision y proyeccion multimodal para entradas de imagen y video, vocabulario de 262.144 tokens y cabeza LM atada a los embeddings. No se dispone de informacion sobre el volumen de tokens de preentrenamiento, la composicion del dataset ni las etapas de alineacion (RLHF/DPO) del checkpoint original en la informacion proporcionada.

Sobre esta cuantizacion: no hubo entrenamiento de ningun tipo ni calibracion (data-free). La MLP de las 60 capas (180 tensores gate/up/down) se codifica en trellis de 3 bits minimizando el MSE sobre pesos rotados con Hadamard, con vectores de signo por canal (`suh`, `svh`); no se emplean matrices de importancia, redondeo tipo Hessian ni QAT. Las proyecciones de atencion se cuantizan desde BF16 con `mx.quantize` (redondeo al mas cercano) a 6 bits afines con grupo 64. Existe una regla R1 que degradaria a 8 bits afines cualquier tensor MLP cuyo error relativo MSE superase 1,5 veces la mediana de su clase, pero ningun tensor de este paquete la activa. El bundle incorpora un drafter de decodificacion especulativa MTP (Draft-Q8 de 0,51 GB y ProposalHead de 0,12 GB) para acelerar la generacion.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 262.144 tokens.
- Entrada multimodal: texto, imagenes y video (pipeline image-text-to-text).
- Razonamiento y respuesta a instrucciones heredados del checkpoint `gemma-4-31B-it`.
- Decodificacion especulativa integrada mediante drafter MTP incluido en el paquete.
- Ejecucion 100% local en Apple silicon a traves del motor R.E.V.I.S. v1.3.4 o posterior.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: el modelo se distribuye para R.E.V.I.S., descrito como sistema cognitivo multiagente local, pero no se detallan capacidades concretas de agente en la model card.
- Capacidades multilingues: no disponibles.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Asistentes conversacionales locales en Mac: el modelo gestiona dialogos multi-turno con contexto de hasta 262.144 tokens y pesos de 17,35 GB, lo que permite mantener conversaciones largas sin salir del equipo.
- Analisis de documentos e imagenes en local: al aceptar entrada image-text-to-text, sirve para extraer y resumir informacion de capturas, PDFs rasterizados o fotogramas sin enviar datos a la nube.
- Procesamiento de video en flujos de trabajo privados: la entrada de video y la ventana de contexto larga permiten resumir o describir secuencias dentro de R.E.V.I.S.
- Pipelines multiagente en estaciones de trabajo Apple: el modelo esta empaquetado con drafter MTP para reducir latencia en generacion iterativa, adecuado para orquestaciones de agentes que encadenan muchas llamadas cortas.
- Prototipado de aplicaciones multimodales con requisitos de privacidad: equipos que no pueden usar APIs externas pueden desplegar este checkpoint en Mac Studio o MacBook Pro con memoria unificada suficiente.
- Evaluacion de tecnicas de cuantizacion extrema: investigadores interesados en trellis coding de 3 bits sobre MLP pueden usar el paquete y sus manifiestos (`quantization_policy.json`, `q4t_manifest.json`) como referencia reproducible.
- Inferencia offline en entornos sin conectividad: al ser un bundle completo con tokenizer, processor y drafter, funciona sin dependencias de red una vez instalado R.E.V.I.S.

## Benchmarks y rendimiento

La model card menciona una seccion de benchmarks orientada a medir la degradacion de cada cuantizacion frente a BF16 sobre el conjunto "sa", pero el contenido proporcionado se interrumpe antes de incluir cifras. No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 17,35 GB de pesos (16,2 GiB) mas cache KV en 8 bits; el repo completo ocupa 18,0 GB. En Apple silicon se necesita memoria unificada holgada por encima de esa cifra para el contexto y el drafter (0,63 GB adicionales).
- GPU recomendadas: Apple silicon con memoria unificada suficiente (Mac Studio, MacBook Pro de gama alta). No hay soporte indicado para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: no disponible; el formato trellis solo se ejecuta en el motor de R.E.V.I.S., no en runtimes CUDA convencionales.
- Opciones de despliegue: exclusivamente R.E.V.I.S. v1.3.4 o posterior. No es compatible con mlx-lm, mlx-vlm, transformers ni vLLM.
- Latencia y throughput: no disponibles; la presencia del drafter MTP sugiere mejora por decodificacion especulativa, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Runtime |
|---|---|---|---|---|---|
| mavis-ai/Gemma4-31B-Q3T | 14.370.622.316 | 262.144 | safetensors trellis K3 + 6 bits | Apache 2.0 | Solo R.E.V.I.S. |
| google/gemma-4-31B-it (BF16) | no disponible en la informacion | 262.144 | safetensors BF16 | Licencia Gemma 4 | transformers, vLLM, etc. (segun model card del base) |
| Otras variantes Q5T/Q4T del mismo autor | mismas del base | 262.144 | trellis K5 / K4 | Apache 2.0 | Solo R.E.V.I.S. |

No se dispone de datos de rendimiento comparado con alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Compatibilidad restringida: los tensores trellis requieren kernels propios; el modelo no funciona en mlx-lm, mlx-vlm, transformers ni vLLM, lo que limita la portabilidad y ata el despliegue a R.E.V.I.S.
- Cuantizacion agresiva: la MLP en 3 bits puede degradar calidad frente a BF16; la model card reconoce que los benchmarks miden esa degradacion, aunque las cifras no estan disponibles en la informacion proporcionada.
- Sin calibracion: la receta es data-free, sin matrices de importancia ni QAT, por lo que el comportamiento en dominios alejados de la distribucion de pesos puede ser irregular.
- Riesgo de alucinacion: inherente a los modelos generativos; no se documentan mitigaciones especificas.
- Sesgos: no se documentan sesgos conocidos en la informacion proporcionada.
- Idiomas: no se especifica la cobertura linguistica del modelo base ni de esta cuantizacion.
- Licencia: se redistribuye como Apache 2.0, pero la model card enlaza la licencia de Gemma 4 de Google; conviene verificar las condiciones de uso comercial del modelo base antes de produccion.
- Verificacion: los flags de los manifiestos describen la conversion de bytes, no una pasada forward del motor; el soporte de inferencia llego despues con R.E.V.I.S. v1.3.4.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta.

## Enlaces

- Hugging Face: https://huggingface.co/mavis-ai/Gemma4-31B-Q3T
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Web oficial de R.E.V.I.S.: https://mavis-ai.co.jp/revis/
- X (Twitter) del autor: https://x.com/mavis_ai_jp
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Paper referenciado (arXiv:2607.02770): https://arxiv.org/abs/2607.02770

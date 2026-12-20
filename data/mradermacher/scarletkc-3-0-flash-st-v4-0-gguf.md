# mradermacher/ScarletKc-3.0-Flash-ST-v4.0-GGUF

## Resumen

ScarletKc-3.0-Flash-ST-v4.0-GGUF es una coleccion de cuantizaciones en formato GGUF generadas por mradermacher a partir del modelo base RINMASHIRO/ScarletKc-3.0-Flash-ST-v4.0. El modelo original es un modelo de arquitectura Mixture of Experts (MoE) de la familia Qwen4, con capacidades multimodales y orientado a roleplay, escritura creativa y conversacion, segun las etiquetas del repositorio. Cuenta con aproximadamente 56.376 millones de parametros totales segun los metadatos del Hub.

La relevancia de esta publicacion reside en que facilita el despliegue local del modelo mediante llama.cpp y herramientas compatibles con GGUF, ofreciendo cuantizaciones desde Q2_K (25,7 GB) hasta Q8_0 (60,4 GB), ademas de ficheros mmproj para el componente multimodal. El modelo esta etiquetado con licencia Apache 2.0 y soporte para chino, ingles y japones.

No se dispone de informacion detallada sobre la longitud de contexto, el numero de parametros activos ni los datos de entrenamiento en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), familia Qwen4 (segun tags qwen4 y qwen4_moe) |
| Parametros totales | 56.376.690.560 (~56,4 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | zh (chino), en (ingles), ja (japones) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); modelo base en transformers |

## Arquitectura y entrenamiento

El modelo base sigue una arquitectura MoE de la familia Qwen4, segun las etiquetas del repositorio (qwen4, qwen4_moe, moe). Incluye un componente multimodal, evidenciado por la presencia de ficheros mmproj en el repositorio de cuantizaciones. Las etiquetas indican que el modelo ha pasado por una fase de DPO (Direct Preference Optimization), orientada probablemente a mejorar el comportamiento conversacional y de roleplay.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el numero de expertos ni los parametros activos por token. Tampoco se detallan innovaciones tecnicas especificas como decodificacion especulativa o mecanismos de atencion particulares.

## Capacidades

- Generacion de texto conversacional y escritura creativa, con enfasis en roleplay y escenarios de SillyTavern segun las etiquetas del repositorio.
- Capacidades multimodales (soporte de entrada de imagen mediante los ficheros mmproj).
- Soporte multilingue en chino, ingles y japones.
- Ajuste mediante DPO para alineamiento conversacional.
- No se documenta explicitamente soporte de tool calling, function calling, agentes o modo de razonamiento extendido.

## Casos de uso

- Roleplay y personajes conversacionales: el modelo esta etiquetado especificamente para roleplay y SillyTavern, por lo que puede integrarse en frontends de chat con personajes persistentes y gestion de contexto conversacional.
- Escritura creativa asistida: generacion de narrativa, dialogos y ficcion en chino, ingles o japones, aprovechando el ajuste DPO para respuestas mas naturales.
- Despliegue local en estaciones de trabajo: las cuantizaciones Q4_K_S (35,3 GB) y Q4_K_M (36,7 GB) permiten ejecutar el modelo en equipos con GPU de 48 GB o configuraciones multi-GPU consumer, sin depender de servicios en la nube.
- Aplicaciones conversacionales multilingues: atencion a usuarios en chino, ingles y japones desde una unica instancia del modelo.
- Prototipado de asistentes multimodales: los ficheros mmproj-Q8_0 y mmproj-f16 permiten anadir entrada de imagen en pipelines de llama.cpp para tareas de descripcion o dialogo sobre imagenes.
- Experimentacion e investigacion: el rango de cuantizaciones (desde Q2_K de 25,7 GB hasta Q8_0 de 60,4 GB) facilita comparar el impacto de la cuantizacion en la calidad de generacion en entornos con distintos presupuestos de memoria.
- Evaluacion comparativa de modelos MoE: util para investigadores que necesitan un modelo MoE de ~56 mil millones de parametros en formato GGUF para pruebas de rendimiento y calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamano del fichero GGUF mas el overhead de contexto. Q2_K ~25,7 GB, Q4_K_M ~36,7 GB, Q8_0 ~60,4 GB. Los ficheros mmproj anaden entre 0,7 y 1,0 GB si se usa la parte multimodal.
- GPU recomendadas: A100 80 GB o H100 para Q8_0 y cuantizaciones altas; A6000/RTX 6000 Ada (48 GB) o dos RTX 4090 (24 GB cada una) para Q4_K_M; configuraciones de 24-32 GB para Q2_K y Q3_K.
- Cabe en GPU consumer: si, en configuraciones multi-GPU (por ejemplo, dos RTX 4090) para cuantizaciones Q4 y superiores; una unica RTX 4090 de 24 GB no es suficiente para ninguna cuantizacion completa, aunque podria requerir offload parcial a CPU.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, LM Studio, y servidores compatibles con GGUF como llama-cpp-python. El modelo base tambien puede servirse con transformers, vLLM o TGI en su formato original.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ScarletKc-3.0-Flash-ST-v4.0-GGUF | ~56,4 B (MoE) | no disponible | Apache 2.0 | GGUF | Roleplay, multimodal, zh/en/ja |
| Modelos Qwen MoE de ~57B (familia Qwen) | ~57 B (MoE) | no disponible | Apache 2.0 | safetensors/GGUF | Referencia de la misma familia segun tags |
| Alternativas MoE de ~50-60B con cuantizacion GGUF | ~50-60 B | variable | variable | GGUF | No disponible con datos concretos |

No se dispone de datos de rendimiento para establecer comparativas cuantitativas con modelos similares.

## Limitaciones y advertencias

- No se documentan sesgos conocidos del modelo en la informacion proporcionada.
- Riesgo de alucinacion: no evaluado; al ser un modelo orientado a roleplay y escritura creativa, la generacion puede priorizar coherencia narrativa sobre precision factual.
- Limitaciones de contexto: la longitud de contexto no esta documentada, por lo que no se puede garantizar el manejo de conversaciones largas.
- Idiomas: solo se declaran chino, ingles y japones; el rendimiento en castellano no esta verificado.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar los terminos del modelo base original (RINMASHIRO/ScarletKc-3.0-Flash-ST-v4.0) por si anaden restricciones adicionales.
- Las cuantizaciones de baja precision (Q2_K, Q3_K) pueden degradar notablemente la calidad; se recomienda Q4_K_M o superior para produccion.
- El repositorio ocupa 339,8 GB, lo que implica descargas grandes si se quieren todas las cuantizaciones.
- No hay cuantizaciones ponderadas/imatrix disponibles en el momento de la publicacion segun la model card.
- Los parametros activos del MoE no estan documentados, lo que dificulta estimar el coste computacional real por token.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/ScarletKc-3.0-Flash-ST-v4.0-GGUF
- Modelo base: https://huggingface.co/RINMASHIRO/ScarletKc-3.0-Flash-ST-v4.0
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#ScarletKc-3.0-Flash-ST-v4.0-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- nethype GmbH: https://www.nethype.de/

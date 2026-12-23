# Charomi-AI/Charomi-1.5-FP8

## Resumen

Charomi 1.5 FP8 es una variante multimodal de tipo mixture-of-experts (MoE) publicada por Charomi-AI, derivada del modelo base Qwen/Qwen3.5-122B-A10B-FP8. El modelo combina entrada de imagen y texto (pipeline `image-text-to-text`) y se distribuye en formato FP8 para reducir el coste de memoria frente a pesos en precision completa, con pesos en safetensors y soporte declarado para vLLM. Su tamano de pesos completos en el Hub es de 125.086.497.008 parametros, con aproximadamente 10B parametros activos por token segun la propia model card.

La relevancia actual del modelo radica en su orientacion a razonamiento complejo, arquitectura y desarrollo de software, ademas de tareas multimodales. La model card es muy escueta: el propio autor indica que "no es el modelo final" y que se actualizara, y que los benchmarks, pruebas y detalles se publicaran mas adelante. En el momento de redactar esta ficha no hay informacion publicada sobre datos de entrenamiento, composicion del dataset ni resultados de evaluacion.

La licencia es Apache 2.0, lo que facilita el uso comercial, aunque la ausencia de documentacion tecnica y de evaluaciones publicadas obliga a tratar el modelo como una version preliminar que requiere validacion propia antes de llevarlo a produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (familia Qwen3.5, tag `qwen3_5_moe`); detalles internos no disponibles |
| Parametros totales | 125.086.497.008 (segun metadatos del Hub) |
| Parametros activos | ~10B (segun la model card: "120B / 10B activos") |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (formato de publicacion); otras cuantizaciones no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP8); repo de 127,2 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de la familia Qwen3.5 en su variante MoE, con un total de aproximadamente 125.000 millones de parametros y unos 10.000 millones activos por token. Al ser un modelo derivado del checkpoint Qwen/Qwen3.5-122B-A10B-FP8, hereda la estructura multimodal de entrada imagen-texto de su base, pero la model card no detalla el numero de capas, dimensiones de atencion, mecanismos de enrutamiento ni el componente de vision.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron etapas de RLHF, DPO u otras tecnicas de alineacion. Tampoco se documentan innovaciones tecnicas especificas (decodificacion especulativa, atencion lineal, etc.) mas alla del formato FP8. El autor declara explicitamente que el modelo no es la version final y que los detalles tecnicos se publicaran mas adelante.

## Capacidades

- Generacion de texto y razonamiento complejo, segun la model card orientada a "razonamiento, arquitectura y desarrollo".
- Procesamiento multimodal de imagen y texto (pipeline `image-text-to-text`): el modelo acepta imagenes como entrada junto con texto.
- Generacion y asistencia en codigo y tareas de desarrollo de software, segun la descripcion del autor.
- Conversacion multi-turno (tag `conversational`).
- Soporte de despliegue con vLLM (tag `vllm`), lo que sugiere compatibilidad con inferencia de alto rendimiento.
- Capacidades de tool calling, agentes, modo de razonamiento extendido o audio: no disponibles en la informacion proporcionada.
- Cobertura multilingue: no disponible.

## Casos de uso

- Atencion al cliente multimodal: el modelo puede gestionar conversaciones multi-turno con imagenes adjuntas (capturas, fotos de productos o documentos) gracias a su pipeline `image-text-to-text`, aunque la longitud de contexto no esta documentada y debe medirse en pruebas propias.
- Asistencia a desarrollo de software: integrado en un IDE o pipeline de revision de codigo, el modelo puede analizar fragmentos de codigo y diagramas de arquitectura en imagen para proponer cambios o detectar errores, aprovechando la orientacion declarada a "arquitectura y desarrollo".
- Revision de documentacion tecnica con imagenes: extraccion de informacion de diagramas, esquemas y capturas para generar resumenes o documentacion en texto.
- Prototipado de agentes de razonamiento: con 10B parametros activos por token, el coste de inferencia por peticion es menor que el de un modelo denso de 120B, lo que lo hace adecuado para flujos de razonamiento multi-paso siempre que se valide su calidad con benchmarks propios.
- Analisis de imagenes en aplicaciones de soporte interno: clasificacion y descripcion de capturas o documentos escaneados combinando texto e imagen en una sola llamada.
- Despliegue en vLLM para servicios de inferencia: el tag `vllm` y el formato FP8 permiten servirlo con Tensor Parallelism en GPUs con soporte FP8 (H100/H200, L40S), reduciendo el numero de GPUs frente a BF16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que los benchmarks, pruebas y detalles se publicaran mas adelante.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo de pesos ocupa 127,2 GB en FP8, por lo que se necesita al menos esa cantidad de VRAM mas margen para KV cache y activaciones; en la practica, un despliegue en una sola GPU requiere ~140-160 GB, lo que apunta a H200 (141 GB) o a configuraciones multi-GPU.
- GPU recomendadas: H100 80 GB en configuracion de 2 GPUs con Tensor Parallelism (2 x 80 GB = 160 GB), o H200 de 141 GB para una sola GPU con margen limitado; L40S (48 GB) en configuracion de 4 GPUs.
- GPU de consumo: no cabe en GPUs consumer (RTX 4090 de 24 GB) ni en configuraciones multi-GPU consumer razonables por el tamano total de pesos; seria necesario cuantizar a formatos de 4 bits o inferiores, no disponibles en el repo.
- Opciones de despliegue: vLLM (soporte declarado mediante tag), TGI y otros motores compatibles con safetensors FP8; llama.cpp/Ollama no estan confirmados para este formato.
- Latencia y throughput estimados: no disponibles; con 10B parametros activos se espera un throughput superior al de un modelo denso de 120B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Charomi 1.5 FP8 | ~125B | ~10B | no disponible | Apache 2.0 | Hugging Face (75 descargas, 1 like) |
| Qwen/Qwen3.5-122B-A10B-FP8 (base) | ~122B | ~10B | no disponible | Apache 2.0 | Hugging Face |
| Otros MoE multimodales de ~100B+ | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base declarado, ya que no se dispone de datos de benchmarks ni de especificaciones detalladas de alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Version preliminar: el propio autor indica que "no es el modelo final" y que se actualizara; la API, el comportamiento y los pesos pueden cambiar sin aviso.
- Ausencia de benchmarks: no hay evaluaciones publicadas, por lo que no se puede verificar el rendimiento en razonamiento, codigo, matematicas ni vision.
- Sesgos conocidos: no documentados; al derivar de Qwen3.5, hereda los sesgos de su base, pero no hay analisis publicado.
- Riesgo de alucinacion: no evaluado; en tareas de codigo y arquitectura conviene validar las salidas con pruebas automatizadas.
- Idioma: no se documentan los idiomas soportados; la model card esta en ruso e ingles, pero no hay confirmacion de cobertura multilingue.
- Contexto: la longitud de contexto no esta disponible, lo que impide planificar casos de uso con ventanas largas sin medirla previamente.
- Licencia: Apache 2.0 permite uso comercial, pero al ser un modelo derivado conviene revisar tambien las condiciones del modelo base Qwen3.5-122B-A10B-FP8.
- Hardware: el tamano de 127,2 GB en FP8 excluye su despliegue en GPUs consumer y exige infraestructura de datacenter.
- Madurez del proyecto: 75 descargas y 1 like en el Hub indican una adopcion muy baja y poca validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Charomi-AI/Charomi-1.5-FP8
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-122B-A10B-FP8
- Repositorio, paper, blog o demo adicionales: no disponibles en la informacion proporcionada.

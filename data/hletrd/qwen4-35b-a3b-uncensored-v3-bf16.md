# hletrd/Qwen4-35B-A3B-Uncensored-v3-BF16

## Resumen

Qwen4-35B-A3B-Uncensored-v3-BF16 es una variante afinada y "abliterated" (sin mecanismos de rechazo) del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario hletrd en Hugging Face. El modelo base emplea una arquitectura Mixture-of-Experts (MoE) multimodal con capacidad de entrada image-text-to-text, y la version publicada conserva los pesos en precision completa BF16 en un repositorio de 113,7 GB.

El principal rasgo diferencial es la eliminacion de sesgos de censura mediante tecnicas de abliteration, orientada a desarrolladores e investigadores que necesitan evaluar el comportamiento del modelo sin filtros de rechazo. Al derivar de un modelo MoE de 35B parametros en configuracion A3B (con un numero reducido de parametros activos por token), busca ofrecer un equilibrio entre capacidad de razonamiento multimodal y eficiencia computacional en inferencia.

Es relevante ahora porque el modelo base es reciente (repo creado el 23 de diciembre de 2026) y porque la etiqueta `endpoints_compatible` sugiere compatibilidad con despliegue gestionado, aunque el acceso esta restringido mediante gating en Hugging Face. La disponibilidad de pesos BF16 completos facilita reproducibilidad, si bien el tamano del repositorio exige infraestructura de almacenamiento y computo considerable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (qwen4_moe), transformer con mezcla de expertos |
| Parametros totales | 56.823.261.843 (56,8B segun metadatos del Hub); el nombre del modelo indica 35B-A3B |
| Parametros activos | no disponible (el identificador A3B sugiere ~3B activos, dato no confirmado en los metadatos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (pesos publicados en precision completa); no se listan otras cuantizaciones en el repo |
| Idiomas soportados | no disponible (campo de idiomas vacio en el Hub) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo deriva de Qwen/Qwen4-35B-A3B, un modelo MoE multimodal de la familia Qwen4 con pipeline image-text-to-text. La publicacion emplea la etiqueta `qwen4_moe`, lo que confirma una arquitectura de mezcla de expertos esparsa: solo una fraccion de los parametros se activa por token, lo que reduce el coste de inferencia respecto a un modelo denso de tamano comparable. Los metadatos del Hub reportan 56.823.261.843 parametros en los pesos completos, cifra que no coincide exactamente con la nomenclatura 35B-A3B del identificador, posiblemente por inclusion de cabezales multimodales, embeddings o expertos no activos.

El afinado se describe como "uncensored" y "abliterated", terminologia que en la practica implica un proceso de abliteration: modificacion de los pesos o direcciones de activacion asociadas a comportamientos de rechazo para reducir la tasa de negativa a responder. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset de afinado ni si se aplicaron tecnicas de RLHF o DPO adicionales. Tampoco hay detalles sobre innovaciones tecnicas especificas del proceso de abliteration empleado por hletrd.

## Capacidades

- Generacion de texto multimodal: el pipeline image-text-to-text indica soporte de entrada combinada de imagen y texto.
- Razonamiento y conversacion multi-turno (asumible por el modelo base Qwen4, no confirmado explicitamente en el repo).
- Comportamiento sin filtros de rechazo (uncensored/abliterated): mayor disposicion a responder consultas que el modelo base rechazaria.
- Compatibilidad con la libreria transformers y tag `endpoints_compatible`.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (campo de idiomas vacio).
- Capacidades especiales (vision, audio, thinking mode): la vision se infiere del pipeline image-text-to-text; otras capacidades no estan confirmadas.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el effecto de la abliteration comparando respuestas frente al modelo base Qwen4-35B-A3B, midiendo cambios en la tasa de rechazo y en la calidad.
- Evaluacion comparativa de modelos MoE multimodales: su formato BF16 y licencia Apache-2.0 facilitan integrarlo en harness de evaluacion academicos sin restricciones de uso comercial.
- Generacion de descripciones de imagen en pipelines de anotacion: la entrada image-text-to-text permite automatizar etiquetado o captioning cuando se requiere una tasa de rechazo reducida.
- Experimentacion con inferencia en vLLM: la etiqueta `vllm` sugiere compatibilidad con el motor de inferencia de alto rendimiento, util para cuantificar throughput de arquitecturas MoE.
- Desarrollo de prototipos de asistentes multimodales sin restricciones de licencia propietaria: Apache-2.0 permite modificar y redistribuir.
- Analisis de sesgos y comportamiento en produccion: al estar abliterated, sirve como caso de estudio de los riesgos de modelos sin mecanismos de seguridad en entornos controlados de laboratorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: con 56.823.261.843 parametros, los pesos en BF16 equivalen a unos 113,6 GB de memoria (2 bytes por parametro), lo que exige al menos 120-130 GB de VRAM considerando memoria para activaciones y cache KV.
- GPU recomendadas para BF16 completo: NVIDIA H100 de 80 GB en configuracion multi-GPU (al menos 2 unidades), A100 de 80 GB en multi-GPU, o GPU con mayor capacidad (H200, B200) en configuracion individual/dual.
- Cabe en consumer GPU: no en BF16 con los datos disponibles. Seria necesario cuantizar (por ejemplo, GGUF Q4) y, aunque el numero de parametros activos sea reducido, la memoria de pesos totales sigue siendo el cuello de botella; no se dispone de ficheros cuantizados en este repo.
- Opciones de despliegue: vLLM (etiqueta `vllm`), transformers; `endpoints_compatible` indica posible despliegue en Hugging Face Inference Endpoints. No se confirma soporte de llama.cpp u Ollama al no existir versiones GGUF en el repo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| hletrd/Qwen4-35B-A3B-Uncensored-v3-BF16 | 56,8B (pesos completos), MoE A3B | no disponible | Apache-2.0 | Multimodal, abliterated, gated |
| Qwen/Qwen4-35B-A3B (base) | 35B-A3B (segun nombre) | no disponible | Apache-2.0 (presumiblemente) | Modelo original con mecanismos de rechazo |
| Modelos densos del orden de 30-35B | 30-35B | variable | variable | Comparativa de contexto no disponible |

No se dispone de datos suficientes para comparar rendimiento (benchmarks) frente a alternativas.

## Limitaciones y advertencias

- Acceso restringido (gated): requiere solicitar y aceptar condiciones en Hugging Face antes de descargar los pesos.
- La abliteration puede degradar capacidades del modelo (calidad de razonamiento, coherencia) y no hay benchmarks publicados que cuantifiquen el impacto.
- Ausencia de mecanismos de rechazo: mayor riesgo de generar contenido sensible, potencialmente danino o legalmente comprometido; no apto para produccion orientada a usuarios finales sin moderacion externa.
- Riesgo de alucinacion no evaluado; no hay resultados de benchmarks en la informacion disponible.
- Idiomas soportados no declarados: el uso multilingue no esta verificado.
- Longitud de contexto no disponible: impide planificar aplicaciones con ventanas largas.
- Licencia Apache-2.0 permite uso comercial y redistribucion, pero la responsabilidad del contenido generado recae en el desplegador.
- El tamano del repositorio (113,7 GB) y la precision BF16 exigen infraestructura de almacenamiento y computo considerables.
- La discrepancia entre 56,8B parametros en metadatos y la nomenclatura 35B-A3B debe verificarse antes de planificar el hardware.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-v3-BF16
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paper, blog, repositorio y demos: no disponible en la informacion proporcionada.

# lucasmengarda/NemoChonk-Flash-422B-A24B-Preview-abliterated-Basalt

## Resumen

NemoChonk-Flash-422B-A24B-Preview-abliterated-Basalt es un empaquetado en formato Basalt de un modelo Mixture-of-Experts (MoE) de Mistral, derivado de Mistral 5 Flash Preview (422B totales, aproximadamente 24B activos) según la nomenclatura del identificador. Ha sido creado por el usuario lucasmengarda a partir del fine-tune abliterated de mrfakename, y está cuantizado en MXFP4 para los expertos enrutados y MXFP8 para las proyecciones densas, lo que reduce el tamaño del repositorio hasta unos 241 GB.

El paquete está orientado exclusivamente a generación de texto: omite el codificador de imagen del modelo original y no es ni un GGUF ni un checkpoint de Transformers, sino un pack específico del runtime Basalt, que requiere una revisión concreta (PR #3503 de Basalt, revisión 2cf6e847) porque la versión v0.10.0 estable no lo soporta. Incluye el drafter MTP (multi-token prediction) para decodificación especulativa.

Su relevancia actual radica en que permite ejecutar un modelo MoE abliterated de 422B parámetros con cuantización de estilo microscaling (MX) en un runtime en evolución, a cambio de un proceso de despliegue menos estándar y de una licencia específica del ecosistema Mistral 5 con condiciones para uso comercial como servicio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), derivada de Mistral 5 Flash Preview; densidad no especificada en la informacion disponible |
| Parametros totales | 422B (segun el identificador del modelo) |
| Parametros activos | 24B (segun el identificador del modelo) |
| Longitud de contexto | No disponible (la model card menciona un techo de contexto configurado, sin cifra concreta) |
| Tipos de cuantizacion | MXFP4 en expertos enrutados, MXFP8 en proyecciones densas (formato Basalt) |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (etiquetada como «other») |
| Formato de pesos | Basalt (no GGUF, no checkpoint de Transformers) |

## Arquitectura y entrenamiento

Se trata de un modelo de tipo Mixture-of-Experts con 422B parámetros totales y alrededor de 24B activos por token, según la convención de nombres del identificador. La documentación disponible no detalla el número de expertos, la dimensión del modelo, la composición del dataset de preentrenamiento ni la existencia de fases de RLHF o DPO en el modelo base.

Sobre el modelo base Mistral 5 Flash Preview se aplicó en primer lugar un fine-tune abliterated, que modifica el comportamiento de rechazo, y posteriormente una cuantización a formato Basalt que conserva los expertos enrutados en MXFP4 y empaqueta las proyecciones densas en MXFP8. El pack incluye además el drafter MTP del modelo original (multi-token prediction) para decodificación especulativa y elimina el codificador de imágenes, por lo que es estrictamente text-only.

## Capacidades

- Generación de texto autoregresiva en modo text-only; no hay visión, audio ni otras modalidades.
- Razonamiento y matemáticas según las capacidades heredadas del modelo base, no documentadas de forma específica en la información disponible.
- Generación de código, según las capacidades heredadas del modelo base, sin datos concretos en la model card.
- Soporte de tool calling y function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no documentadas (idiomas no disponibles).
- Decodificación especulativa mediante el drafter MTP incluido en el pack.
- Comportamiento de rechazo alterado por el fine-tune abliterated.

## Casos de uso

- Investigación sobre alineación y seguridad: la versión abliterated permite estudiar cómo cambia la tasa de rechazo de un MoE de gran escala sin retirar el vector de negativa, comparando salidas con el modelo original en un entorno controlado.
- Comparación de cuantizaciones MXFP4/MXFP8: permite evaluar la degradación de calidad de la cuantización microscaling en expertos enrutados frente al checkpoint original en un runtime específico.
- Decodificación especulativa experimental: el drafter MTP incluye soporte nativo para probar aceleración de inferencia en cargas de trabajo de generación de texto largo.
- Investigación sobre MoE a gran escala: con 422B totales y 24B activos, permite estudiar el comportamiento de modelos masivamente parálisis en hardware de una sola nodo con vLLM adaptado a Basalt.
- Generación de texto sin requisitos de imagen: al omitir el codificador visual, es adecuado para pipelines puramente textuales donde se quiere ahorrar memoria sin perder los pesos del modelo.
- Prototipado de asistentes de código en entornos internos: el modelo base se presenta como orientado a generación de texto y puede probarse en tareas de ayuda a la programación, sujeto a las restricciones de la licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El repositorio ocupa 241,0 GB, por lo que la descarga y el almacenamiento requieren bastante espacio en disco.
- La model card advierte explícitamente de que hay que planificar memoria RAM del sistema además de la memoria de la GPU; el tamaño de RAM del host no está cuantificado.
- Por el tamaño del pack (241 GB) no cabe en GPUs de consumo habituales (por ejemplo, RTX 4090 con 24 GB); encaja en configuraciones de múltiples aceleradores o servidores con memoria unificada, aunque no se documenta el perfil exacto de GPU.
- Opciones de despliegue: runtime Basalt, en concreto la revisión del PR #3503 (commit 2cf6e847) con capacidades Flash. La versión estable v0.10.0 no es compatible. No se soportan GGUF ni Transformers, por lo que llama.cpp, Ollama, vLLM estándar y TGI no son opciones directas según la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| lucasmengarda/NemoChonk-Flash-422B-A24B-Preview-abliterated-Basalt | 422B totales / ~24B activos | No disponible | mistral-5-ecosystem-open-weight-license | Basalt (PR #3503) |
| mrfakename/NemoChonk-Flash-422B-A24B-Preview-abliterated | 422B / ~24B (segun identificador) | No disponible | No disponible | Formato original del fine-tune |
| mistralai/NemoChonk-Flash-422B-A24B-Preview | 422B / ~24B (segun identificador) | No disponible | Mistral 5 Ecosystem Open-Weight License | Checkpoint original en Hugging Face |

## Limitaciones y advertencias

- El fine-tune abliterated modifica el comportamiento de rechazo del modelo, por lo que puede generar contenido inseguro o inexacto; debe evaluarse en entornos controlados.
- La model card advierte de que un techo de contexto configurado no garantiza la calidad de recuperación a esa longitud.
- El pack no está respaldado por Mistral ni por los autores del modelo original; se distribuye «tal cual».
- Licencia con condiciones de uso comercial, incluyendo el modelo como servicio (Model as a Service); es obligatorio conservar la licencia y la atribución al redistribuir.
- La versión estable actual del runtime Basalt (v0.10.0) no soporta el modelo; hay que compilar una revisión concreta (PR #3503, commit 2cf6e847).
- Al ser un formato Basalt y no un GGUF o checkpoint de Transformers, no es directamente compatible con el ecosistema habitual de inferencia; además es text-only y omite el codificador de imagen.
- Los idiomas soportados no están documentados.
- Riesgo de alucinación inherente no cuantificado en la información disponible.

## Enlaces

- [Hugging Face - lucasmengarda/NemoChonk-Flash-422B-A24B-Preview-abliterated-Basalt](https://huggingface.co/lucasmengarda/NemoChonk-Flash-422B-A24B-Preview-abliterated-Basalt)
- [Modelo base en Hugging Face - mrfakename/NemoChonk-Flash-422B-A24B-Preview-abliterated](https://huggingface.co/mrfakename/NemoChonk-Flash-422B-A24B-Preview-abliterated)
- [Modelo original - mistralai/NemoChonk-Flash-422B-A24B-Preview](https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview)
- [Basalt PR #3503](https://github.com/jesdga95/basalt/pull/3503)
- [Basalt revisión 2cf6e847](https://github.com/operantboog/basalt/tree/2cf6e847556428f810b2ea4cef5eb3838f9708ca)
- [Instrucciones de compilación de Basalt](https://github.com/operantboog/basalt/blob/2cf6e847556428f810b2ea4cef5eb3838f9708ca/docs/building.md)
- [Guía del modelo Mistral 5 en Basalt](https://github.com/operantboog/basalt/blob/2cf6e847556428f810b2ea4cef5eb3838f9708ca/docs/models/mistral5.md)

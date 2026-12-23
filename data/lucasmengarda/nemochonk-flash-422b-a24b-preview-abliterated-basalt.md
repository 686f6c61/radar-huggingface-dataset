# lucasmengarda/NemoChonk-Flash-422B-A24B-Preview-abliterated-Basalt

## Resumen
NemoChonk-Flash-422B-A24B-Preview-abliterated-Basalt es una conversión comunitaria del modelo Mistral 5 Flash Preview 422B-A24B en formato `.basalt` con cuantización MXFP4, publicada por el usuario lucasmengarda. No se trata de un lanzamiento oficial de Mistral ni de Basalt, sino de un empaquetado derivado de `mrfakename/NemoChonk-Flash-422B-A24B-Preview-abliterated`, que a su vez parte del modelo oficial `mistralai/NemoChonk-Flash-422B-A24B-Preview`.

El modelo es un MoE de 422B parámetros totales con 24B activos, orientado a generación de texto, con la particularidad de ser una variante "abliterated" que modifica el comportamiento de rechazo del modelo original. La conversión preserva los expertos enrutados en MXFP4, empaqueta las proyecciones densas en MXFP8 e incluye el drafter MTP, pero omite el codificador de imagen, por lo que solo admite entrada de texto. El repositorio ocupa 241 GB y requiere una versión específica del runtime Basalt (PR #3503, revisión `2cf6e847`) que no está incluida en la release estable v0.10.0.

Su relevancia radica en ofrecer una alternativa cuantizada y con filtros de rechazo atenuados para despliegues experimentales de un modelo de escala frontera, aunque su naturaleza comunitaria, su licencia restrictiva y la ausencia de benchmarks publicados exigen precaución antes de llevarlo a producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) transformer, segun nomenclatura 422B-A24B; detalles internos no disponibles |
| Parametros totales | 422B |
| Parametros activos | 24B |
| Longitud de contexto | No disponible (la model card menciona un "context ceiling" configurado, sin cifra) |
| Tipos de cuantizacion | MXFP4 (expertos enrutados), MXFP8 (proyecciones densas), formato nativo `.basalt` |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | `.basalt` (no es GGUF ni checkpoint de Transformers) |

## Arquitectura y entrenamiento
El modelo sigue una arquitectura de mezcla de expertos con 422B parámetros totales y 24B activos por token, lo que permite un coste computacional de inferencia comparable a un modelo denso de ~24B pese al tamaño del repositorio. La conversión a `.basalt` conserva los expertos enrutados en MXFP4, empaqueta las proyecciones densas en MXFP8 e incorpora el drafter MTP (multi-token prediction), una técnica de decodificación especulativa que acelera la generación. El codificador de imagen del modelo original se ha eliminado, de modo que esta variante es exclusivamente de texto.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO. La variante "abliterated" procede de un fine-tune comunitario que altera el comportamiento de rechazo del modelo original; la model card advierte explícitamente de que puede producir salidas inseguras o inexactas y recomienda evaluarla en un entorno controlado.

## Capacidades
- Generación de texto en un modelo MoE de escala frontera (422B totales, 24B activos).
- Razonamiento y generación de código presumiblemente heredados del modelo base Mistral 5 Flash Preview, aunque no hay documentación específica en la información disponible.
- Decodificación especulativa mediante el drafter MTP incluido en el paquete.
- Comportamiento de rechazo atenuado (variante abliterated), lo que permite respuestas que el modelo original bloquearía.
- Capacidades multimodales (visión): no disponibles en esta conversión, el codificador de imagen fue omitido.
- Soporte de tool calling, agentes y capacidades multilingües: no documentado en la información disponible.

## Casos de uso
- Evaluación comparativa de comportamiento "abliterated": el modelo permite estudiar cómo cambia la tasa de rechazo y la calidad de respuesta frente al modelo original en un banco de pruebas controlado, útil para investigación en seguridad y alineamiento.
- Generación de texto de alta calidad en entornos de investigación: con 24B parámetros activos y decodificación especulativa MTP, es adecuado para experimentos que requieren calidad de modelo frontera sin el coste de un denso de 422B.
- Prototipado de asistentes conversacionales sin restricciones de contenido: en dominios donde el modelo original rechaza peticiones legítimas (por ejemplo, ficción con contenido sensible o análisis de seguridad ofensiva), la variante abliterated puede ser más útil, siempre con supervisión humana.
- Investigación sobre cuantización MXFP4/MXFP8: el paquete sirve como caso de estudio de cómo se comporta un MoE grande bajo cuantización de baja precisión y con proyecciones densas en MXFP8.
- Benchmarking de runtimes de inferencia: al requerir la revisión específica `2cf6e847` de Basalt, es útil para validar el soporte de modelos Flash y MTP en dicho runtime.
- Experimentos de decodificación especulativa: el drafter MTP incluido permite medir ganancias de throughput frente a decodificación autoregresiva estándar en un MoE de 24B activos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: no disponible con cifra exacta. El repositorio ocupa 241 GB en disco; con cuantización MXFP4 en expertos y MXFP8 en proyecciones densas, el peso en memoria es del orden de cientos de GB, por lo que no cabe en GPUs de consumo.
- La model card indica explícitamente que hay que planificar RAM del sistema además de memoria de GPU, lo que sugiere despliegue con offloading o sharding.
- GPU recomendadas: no disponibles en la información proporcionada; por escala (422B totales), se requerirían múltiples aceleradores de datacenter (A100/H100 o superiores), aunque no hay confirmación documentada.
- GPU de consumo (RTX 4090, etc.): no viable por tamaño del modelo.
- Opciones de despliegue: runtime Basalt, concretamente la revisión `2cf6e847` del PR #3503 (la release v0.10.0 no lo soporta). No es compatible con llama.cpp, Ollama, vLLM ni TGI según la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| NemoChonk-Flash-422B-A24B-Preview-abliterated-Basalt (este) | 422B totales / 24B activos | No disponible | mistral-5-ecosystem-open-weight-license | `.basalt` (MXFP4/MXFP8) | Conversión comunitaria, solo texto, abliterated |
| mrfakename/NemoChonk-Flash-422B-A24B-Preview-abliterated | 422B / 24B | No disponible | No disponible | No disponible | Modelo base de esta conversión, abliterated |
| mistralai/NemoChonk-Flash-422B-A24B-Preview | 422B / 24B | No disponible | Mistral 5 Ecosystem Open-Weight License | No disponible | Modelo oficial original, presumiblemente multimodal |

## Limitaciones y advertencias
- La variante abliterated modifica el comportamiento de rechazo y puede generar contenido inseguro o inexacto; la model card recomienda evaluarla en un entorno controlado.
- Riesgo de alucinación no cuantificado; no hay benchmarks publicados que permitan estimarlo.
- Un "context ceiling" configurado no garantiza calidad de recuperación a esa longitud, según advierte la propia model card.
- Licencia `mistral-5-ecosystem-open-weight-license`: la sección 2 establece condiciones específicas para uso comercial, incluido el caso de Model as a Service; es necesario revisar el archivo LICENSE.md antes de cualquier despliegue comercial.
- No es un lanzamiento oficial de Mistral ni de Basalt; es una conversión comunitaria sin soporte garantizado.
- Requiere una revisión no estable del runtime Basalt (PR #3503, `2cf6e847`), lo que implica riesgo de incompatibilidades y mantenimiento.
- No es compatible con GGUF ni con checkpoints de Transformers, lo que limita las herramientas de despliegue disponibles.
- El codificador de imagen fue omitido: no admite entrada multimodal.
- Idiomas soportados no documentados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia de validación comunitaria.

## Enlaces
- Hugging Face: https://huggingface.co/lucasmengarda/NemoChonk-Flash-422B-A24B-Preview-abliterated-Basalt
- Modelo base (abliterated): https://huggingface.co/mrfakename/NemoChonk-Flash-422B-A24B-Preview-abliterated
- Modelo original oficial: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- PR de Basalt para soporte Flash: https://github.com/jesdga95/basalt/pull/3503
- Revisión de Basalt requerida: https://github.com/operantboog/basalt/tree/2cf6e847556428f810b2ea4cef5eb3838f9708ca
- Instrucciones de compilación: https://github.com/operantboog/basalt/blob/2cf6e847556428f810b2ea4cef5eb3838f9708ca/docs/building.md
- Guía del modelo en Basalt: https://github.com/operantboog/basalt/blob/2cf6e847556428f810b2ea4cef5eb3838f9708ca/docs/models/mistral5.md
- Licencia: LICENSE.md en el repositorio de Hugging Face

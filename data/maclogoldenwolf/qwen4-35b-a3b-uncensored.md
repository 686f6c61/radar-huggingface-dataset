# maclogoldenwolf/Qwen4-35B-A3B-Uncensored

## Resumen

Qwen4-35B-A3B-Uncensored es un ajuste fino (finetune) del modelo Qwen/Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) multimodal desarrollado originalmente por el equipo Qwen de Alibaba. Esta variante, publicada por el usuario maclogoldenwolf, se presenta como una version "uncensored" y "abliterated", es decir, con los mecanismos de rechazo y alineamiento de seguridad atenuados o eliminados mediante tecnicas de abliteration. El modelo conserva la arquitectura MoE del original, con 56.823.261.843 parametros totales segun los metadatos del Hub, y mantiene la capacidad de procesar entradas de imagen y texto (pipeline image-text-to-text).

El interes de esta ficha radica en documentar una publicacion reciente (diciembre de 2026) que combina dos tendencias: la familia Qwen4 con arquitectura MoE eficiente (denominacion A3B, que sugiere aproximadamente 3.000 millones de parametros activos por token) y el ecosistema de modelos "abliterated" orientados a usos sin restricciones de contenido. La licencia declarada es Apache 2.0, lo que en principio permite uso comercial, aunque el acceso esta restringido (gated) en Hugging Face y requiere aceptar condiciones.

No obstante, la informacion publica disponible es muy limitada: cero descargas, cero likes, sin model card detallada, sin datos de entrenamiento ni benchmarks. Esta ficha se redacta con los metadatos del Hub y debe interpretarse con cautela, marcando como "no disponible" todo aquello que no se puede verificar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) multimodal, familia Qwen4; tag `qwen4_moe` |
| Parametros totales | 56.823.261.843 (metadatos del Hub) |
| Parametros activos | aproximadamente 3B (deducido de la denominacion A3B; no confirmado en model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; sin GGUF publicado) |
| Idiomas soportados | en (ingles) segun metadatos |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen4-35B-A3B base: un transformer con capas de mezcla de expertos (MoE), disenado para activar solo una fraccion de sus parametros por token (de ahi la nomenclatura A3B, que apunta a unos 3.000 millones de parametros activos sobre un total de aproximadamente 56.800 millones). La pipeline declarada es image-text-to-text, lo que indica que el modelo incorpora un codificador visual y es capaz de procesar imagenes junto con texto. El tag `qwen4_moe` y la referencia al modelo base confirman esta configuracion.

Respecto al entrenamiento, no se dispone de informacion sobre el numero de tokens utilizados, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo original. El ajuste fino de esta variante se describe como "uncensored" y "abliterated", lo que tipicamente implica la aplicacion de tecnicas de abliteration (proyeccion ortogonal de las direcciones de rechazo en los pesos) para reducir la tasa de respuestas negativas ante peticiones sensibles. No hay documentacion publica sobre el procedimiento exacto, el dataset de ajuste ni la metodologia de evaluacion empleada por el autor.

## Capacidades

- Generacion de texto y razonamiento general, heredadas del modelo base Qwen4-35B-A3B.
- Procesamiento multimodal de imagen y texto (pipeline image-text-to-text), con capacidad de describir, analizar y razonar sobre imagenes.
- Generacion de codigo y resolucion de problemas matematicos, asumiendo las capacidades del modelo base (no verificadas en esta variante).
- Soporte de tool calling y function calling: no confirmado en la informacion disponible; el tag `endpoints_compatible` sugiere compatibilidad con endpoints de inferencia, pero no garantiza soporte nativo de herramientas.
- Capacidades de agente y razonamiento multi-paso: no confirmadas.
- Multilingue: limitado a ingles segun los metadatos (`en`), aunque el modelo base podria soportar mas idiomas.
- Modo "uncensored": reduce los rechazos ante peticiones que el modelo original bloquearia, orientado a investigacion y usos sin filtros.
- No se ha confirmado la presencia de modo thinking, audio u otras capacidades especiales.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: el modelo permite estudiar el comportamiento de un MoE multimodal con los mecanismos de rechazo atenuados, comparandolo con el base para analizar sesgos y respuestas ante contenido sensible en entornos controlados.
- Analisis de imagenes en pipelines de investigacion: gracias a su pipeline image-text-to-text, puede emplearse para describir y extraer informacion de imagenes en tareas de vision-language, como catalogacion de documentos escaneados o analisis de capturas.
- Generacion de codigo en entornos internos: si se confirma el soporte de tool calling, podria integrarse en asistentes de programacion para autocompletar y explicar codigo, aunque la falta de benchmarks obliga a validar su calidad antes de usarlo en produccion.
- Prototipado de asistentes conversacionales sin filtros: util para equipos que necesitan un modelo que no rechace temas delicados en fases de prueba, como guiones de ficcion o simulaciones de debate.
- Experimentacion con arquitecturas MoE eficientes: la relacion entre parametros totales (~56,8B) y activos (~3B) lo hace interesante para estudiar el equilibrio entre capacidad y coste computacional en despliegues con recursos limitados.
- Evaluacion comparativa de tecnicas de abliteration: sirve como caso de estudio para medir como afecta la eliminacion de direcciones de rechazo a la calidad general, la coherencia y la tasa de alucinacion frente al modelo base.
- Traduccion y generacion de contenido en ingles: dado que los metadatos solo declaran ingles, es adecuado para tareas de redaccion y resumen en ese idioma, no para otros sin validacion previa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 56.823.261.843 parametros totales, en precision FP16 se necesitan aproximadamente 113 GB solo para los pesos, lo que exige multiples GPU. En cuantizacion de 8 bits, unos 57 GB; en 4 bits, unos 28-30 GB, aunque al ser MoE el coste real depende de los parametros activos (~3B) y de la implementacion.
- GPU recomendadas: para FP16, configuraciones multi-GPU como 2x A100 80GB o 2x H100 80GB; para 4 bits, una unica A100 80GB o H100 80GB podria ser suficiente.
- Cabe en GPU de consumo: en 4 bits, posiblemente en una RTX 4090 (24 GB) con offloading parcial o cuantizacion agresiva, aunque no hay confirmacion ni GGUF publicado.
- Opciones de despliegue: transformers (libreria declarada), endpoints compatibles segun el tag `endpoints_compatible`; vLLM, llama.cpp, Ollama y TGI no estan confirmados ni hay pesos GGUF disponibles.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Multimodal | Notas |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored | ~56,8B | ~3B (estimado) | no disponible | Apache 2.0 | Si (image-text-to-text) | Variante abliterated, acceso gated, sin benchmarks |
| Qwen/Qwen4-35B-A3B (base) | ~56,8B | ~3B (estimado) | no disponible | Apache 2.0 | Si | Modelo original con alineamiento de seguridad |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables de otros modelos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- La variante "uncensored/abliterated" elimina o atenua los filtros de seguridad, lo que aumenta el riesgo de generar contenido danino, ilegal o sesgado; no es apta para aplicaciones de cara al publico sin moderacion adicional.
- Riesgo elevado de alucinacion: no hay benchmarks ni evaluaciones que confirmen la calidad del ajuste fino; la abliteration puede degradar la coherencia y la precision.
- Idiomas: los metadatos solo declaran ingles; el rendimiento en castellano u otros idiomas no esta verificado y podria ser deficiente.
- Contexto: se desconoce la longitud de ventana; no se debe asumir un contexto largo sin confirmacion.
- Licencia: aunque se declara Apache 2.0, el acceso esta restringido (gated) y requiere aceptar condiciones en Hugging Face; conviene revisar los terminos del modelo base Qwen4-35B-A3B, que podrian imponer restricciones adicionales.
- Procedencia y trazabilidad: el autor es un usuario individual (maclogoldenwolf) sin historial verificable (0 descargas, 0 likes); no hay model card detallada, paper ni repositorio que documente el proceso de entrenamiento.
- Uso comercial: la licencia Apache 2.0 lo permitiria, pero la falta de documentacion sobre el dataset de ajuste y la naturaleza "uncensored" generan incertidumbre legal y reputacional.
- Compatibilidad de despliegue: sin pesos GGUF ni confirmacion de soporte en vLLM, llama.cpp u Ollama, el despliegue en produccion requeriria trabajo adicional de conversion y validacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/maclogoldenwolf/Qwen4-35B-A3B-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion proporcionada.

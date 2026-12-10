# BullAIDestiny/bull-senuna-nemotron-3.5-lightning-cssk-NVFP4

## Resumen

Bull-senuna-nemotron-3.5-lightning-cssk-NVFP4 es una version cuantizada a NVFP4 (formato de 4 bits con escalado de bloque por tensor, implementado via NVIDIA ModelOpt) del modelo BullAIDestiny/bull-senuna-nemotron-3.5-lightning-cssk, un ajuste fino orientado a checo, eslovaco e ingles construido sobre la familia Nemotron. El modelo base parte de la arquitectura híbrida nemotron_h (Mamba-2 + Transformer con capas de atención), y este artefacto conserva la funcionalidad de generacion de texto conversacional del original reduciendo el peso de los pesos para despliegue en GPUs con soporte de FP4.

El modelo tiene 16.661.042.624 parametros totales y un repositorio de 22,1 GB, lo que refleja que la cuantizacion NVFP4 se aplica a los pesos principales pero conserva componentes en mayor precision (escalas, capas no cuantizadas). El checkpoint esta publicado con acceso restringido (gated) y requiere aceptar las condiciones en Hugging Face antes de su descarga.

Su relevancia practica reside en la combinacion de un modelo afinado para lenguas eslavas occidentales (checo y eslovaco) con un formato de cuantizacion de 4 bits optimizado para hardware NVIDIA Blackwell, lo que permite servir un modelo de ~16,6B parametros con un consumo de VRAM notablemente inferior al de la version en bf16, manteniendo la compatibilidad con la libreria transformers y con endpoints compatibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | nemotron_h (hibrida Mamba-2 + Transformer con atencion) |
| Parametros totales | 16.661.042.624 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (4 bits, ModelOpt), etiquetado como 8-bit en metadatos |
| Idiomas soportados | checo (cs), eslovaco (sk), ingles (en) |
| Licencia | openmdw-1.1 (acceso restringido/gated) |
| Formato de pesos | safetensors (compatible con transformers) |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia Nemotron con arquitectura nemotron_h, una diseno hibrido que combina capas de espacio de estados (Mamba-2) con capas de atencion Transformer. Esta mezcla busca reducir el coste computacional y de memoria en secuencias largas manteniendo la capacidad de modelado de dependencias globales que aporta la atencion. El checkpoint aqui descrito es un ajuste fino (fine-tune) del modelo Nemotron original, especializado para checo, eslovaco e ingles mediante entrenamiento adicional supervisado; no se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO.

La innovacion tecnica de este artefacto concreto es la cuantizacion NVFP4 realizada con NVIDIA ModelOpt. NVFP4 es un formato de punto flotante de 4 bits con escalado de bloque que asigna un factor de escala compartido por bloques de pesos, lo que preserva mejor la precision que una cuantizacion entera de 4 bits ingenua. El resultado es un modelo que mantiene la interfaz de transformers y la semantica del original, pero con pesos comprimidos para inferencia en GPUs con soporte nativo de FP4. No se detalla la estrategia de calibracion, el numero de muestras usadas ni si se aplico cuantizacion selectiva por capas.

## Capacidades

- Generacion de texto conversacional multi-turno en checo, eslovaco e ingles.
- Razonamiento y respuesta a instrucciones heredados del modelo base Nemotron ajustado.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues limitadas a los tres idiomas declarados (cs, sk, en); el rendimiento fuera de ellos no esta documentado.
- Capacidades de vision o audio: no disponibles (el pipeline es unicamente text-generation).
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente en checo y eslovaco: el modelo puede gestionar conversaciones multi-turno en lenguas eslavas occidentales, un nicho con poca cobertura en modelos abiertos, y desplegarse con VRAM reducida gracias a NVFP4.
- Generacion de contenido editorial localizado: redaccion y reescritura de textos en checo y eslovaco para medios o e-commerce, aprovechando el ajuste fino especifico frente a modelos genericos multilingues.
- Asistentes internos para empresas de la region: despliegue on-premise en GPUs NVIDIA Blackwell con un modelo de 16,6B parametros cuantizado, manteniendo los datos dentro de la infraestructura.
- Traduccion asistida checo-ingles y eslovaco-ingles: uso como motor de traduccion o como componente de un pipeline de post-edicion, dado el soporte declarado de los tres idiomas.
- Prototipado rapido de chatbots: al ser compatible con transformers y endpoints compatibles, permite integrarse en demos y pruebas de concepto sin infraestructura de gran escala.
- Evaluacion de cuantizacion NVFP4 en produccion: util como referencia para medir la perdida de calidad frente al modelo base en bf16 en tareas checas y eslovacas.
- Generacion de codigo o matematicas: no recomendado de forma especifica, ya que no hay evidencia en la informacion disponible de un entrenamiento orientado a estas tareas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con pesos NVFP4 de 4 bits, el peso teorico de los 16,66B parametros ronda los 8,3 GB; el repositorio ocupa 22,1 GB, por lo que conviene reservar al menos 16-24 GB de VRAM contando overhead de activaciones y KV cache.
- GPUs recomendadas: NVIDIA Blackwell (B200, RTX 50xx) para soporte nativo de FP4; en arquitecturas anteriores (Hopper, Ada) el formato puede requerir emulacion o de-cuantizacion y perder la ventaja de rendimiento.
- Cabe en GPU consumer: previsiblemente si en RTX 5090 y modelos con 24 GB o mas; en RTX 4090 (24 GB) la viabilidad depende del soporte de NVFP4 en la pila de software.
- Opciones de despliegue: transformers (libreria declarada), endpoints compatibles; vLLM, llama.cpp, Ollama y TGI no estan confirmados para NVFP4 en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Cuantizacion |
|---|---|---|---|---|---|
| bull-senuna-nemotron-3.5-lightning-cssk-NVFP4 | 16,66B | no disponible | cs, sk, en | openmdw-1.1 (gated) | NVFP4 |
| bull-senuna-nemotron-3.5-lightning-cssk (base) | 16,66B | no disponible | cs, sk, en | openmdw-1.1 | bf16/fp16 |
| Nemotron original (familia) | variable | no disponible | multilingue | no disponible | multiples |

No se dispone de datos de rendimiento comparado entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Acceso restringido: el checkpoint es gated y requiere aceptar condiciones en Hugging Face; no es descargable de forma anonima.
- Licencia openmdw-1.1: conviene revisar los terminos antes de uso comercial, ya que impone condiciones especificas distintas de Apache 2.0 o MIT.
- Cobertura linguistica limitada a checo, eslovaco e ingles; el rendimiento en castellano u otros idiomas no esta documentado y probablemente sea deficiente.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no hay evaluaciones publicadas de fidelidad factual para este checkpoint.
- La cuantizacion NVFP4 puede degradar la calidad frente al modelo base en tareas sensibles a la precision; no se han publicado comparativas de calidad.
- Dependencia de hardware: el maximo rendimiento de NVFP4 requiere GPUs NVIDIA Blackwell; en otras GPUs el beneficio puede desaparecer.
- Sesgos: no se documenta ninguna evaluacion de sesgos ni de seguridad para este ajuste fino.
- Sin datos de contexto maximo, tool calling ni benchmarks, lo que dificulta validar su idoneidad para produccion sin pruebas propias.

## Enlaces

- Hugging Face: https://huggingface.co/BullAIDestiny/bull-senuna-nemotron-3.5-lightning-cssk-NVFP4
- Modelo base: https://huggingface.co/BullAIDestiny/bull-senuna-nemotron-3.5-lightning-cssk

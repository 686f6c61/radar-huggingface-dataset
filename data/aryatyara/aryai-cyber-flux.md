# aryatyara/aryai-cyber-flux

## Resumen

aryai-cyber-flux es un adaptador LoRA (PEFT) publicado por el usuario aryatyara sobre el modelo base xtools-at/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic. Se distribuye como un ajuste fino supervisado (SFT) entrenado con TRL y Unsloth, orientado a generación de texto conversacional. El repositorio combina pesos en safetensors y conversiones GGUF, y declara compatibilidad con endpoints de inferencia. Aunque el nombre del modelo base sugiere una familia Qwen 3.5, los pesos reales del adaptador suman 9.653.104.368 parámetros según el recuento de safetensors, un dato que no encaja con la etiqueta "4B" del nombre del base y que conviene verificar antes de desplegarlo.

La relevancia de esta ficha es limitada pero ilustrativa: se trata de un ajuste comunitario de bajo perfil (1 like, 1496 descargas) cuya model card es prácticamente una plantilla sin rellenar. No hay información sobre datos de entrenamiento, hiperparámetros, evaluación ni licencia. El modelo se presenta como "uncensored" en el nombre del base, lo que anticipa un ajuste deliberado para reducir rechazos, con las implicaciones éticas y de seguridad que ello conlleva.

La ficha siguiente se ha redactado exclusivamente con los metadatos disponibles en Hugging Face y la model card proporcionada. Cualquier dato ausente se marca como "no disponible" en lugar de inferirse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen 3.5 según el nombre del modelo base; no confirmado en la model card) |
| Parametros totales | 9.653.104.368 (recuento safetensors del adaptador) |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF incluido en el repo; niveles concretos no disponibles |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (PEFT/LoRA) y GGUF |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA sobre el modelo base xtools-at/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic. La librería declarada es PEFT 0.22.0 y las herramientas de entrenamiento citadas son TRL y Unsloth, lo que sugiere un SFT con las optimizaciones de Unsloth para reducir memoria. No se especifican rango del adaptador, alpha, módulos objetivo ni número de pasos.

No hay información sobre el dataset de entrenamiento, su composición, número de tokens, ni sobre si se aplicó RLHF, DPO u otra fase de alineamiento posterior al SFT. Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal. El nombre del base incluye el término "heretic", habitual en la comunidad para designar ajustes que eliminan comportamientos de rechazo, pero no se aporta ninguna descripción técnica de cómo se logró.

## Capacidades

- Generación de texto conversacional en formato multi-turno, según el pipeline declarado (text-generation).
- Ajuste SFT orientado a conversación; no se documentan capacidades específicas de código, matemáticas o razonamiento.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible; aunque la etiqueta image-text-to-text aparece en los tags, la model card no describe ninguna capacidad multimodal.
- Al ser un ajuste "uncensored" del base, se espera menor tasa de rechazos, pero esto no está verificado ni documentado.

## Casos de uso

- Prototipado conversacional: cargar el adaptador con PEFT sobre el base para experimentar con respuestas menos restrictivas en entornos de investigación controlados, verificando antes el recuento real de parámetros.
- Evaluación de ajustes comunitarios: usar el modelo como caso de estudio de cómo un LoRA SFT cambia el comportamiento del base, comparando respuestas antes y después del adaptador.
- Generación de texto creativo: el ajuste conversacional permite redactar borradores de ficción o diálogos donde los rechazos del base resultan limitantes, siempre con revisión humana.
- Despliegue local con GGUF: los pesos GGUF del repo permiten probar el modelo en llama.cpp u Ollama en hardware de consumo, aunque el tamaño real (9,65 mil millones de parámetros) exige cuantización agresiva.
- Investigación sobre seguridad y alineamiento: analizar qué tipo de contenido genera un modelo "uncensored" para diseñar filtros o políticas de moderación posteriores.
- Integración en pipelines de generación por lotes: mediante la API de transformers y PEFT, para tareas de síntesis de texto a pequeña escala donde la licencia no sea un impedimento (a confirmar).
- Base para nuevos ajustes: al ser un adaptador LoRA, puede servir como punto de partida para fine-tunings adicionales con TRL.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 9,65 mil millones de parámetros, en fp16 se necesitan aproximadamente 19-20 GB solo para pesos; en cuantización de 8 bits, unos 10 GB; en 4 bits, unos 5-6 GB, más overhead de contexto y KV cache.
- GPU recomendadas: A100 40/80 GB o H100 para fp16 sin cuantizar; RTX 4090 (24 GB) para fp16 ajustado o 8 bits; RTX 3090/4080 (16-24 GB) para cuantizaciones de 8 bits.
- Cabe en GPU de consumo: sí, en cuantizaciones GGUF de 4-5 bits en tarjetas de 8-12 GB (RTX 3060 12 GB, RTX 4060 Ti 16 GB), con contexto reducido.
- Opciones de despliegue: transformers + PEFT para el adaptador; llama.cpp u Ollama para los GGUF; vLLM y TGI requerirían fusionar el adaptador con el base y convertirlo, lo que no está documentado.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| aryai-cyber-flux | 9,65 B (adaptador) | no disponible | no disponible | LoRA SFT sobre base "uncensored"; sin benchmarks |
| Modelo base (xtools-at/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic) | no disponible | no disponible | no disponible | Referencia directa del ajuste |
| Qwen 2.5 7B Instruct (referencia de familia) | 7,6 B | 128K (según versión) | Apache 2.0 (según versión) | Alternativa consolidada con evaluación pública |
| Llama 3.1 8B Instruct | 8 B | 128K | Llama 3.1 Community License | Amplia documentación y benchmarks |

La comparativa es aproximada: no hay datos de rendimiento del modelo evaluado ni del base, por lo que la elección frente a alternativas consolidadas debe basarse en pruebas propias.

## Limitaciones y advertencias

- Model card prácticamente vacía: sin información de entrenamiento, evaluación, licencia ni idiomas, lo que impide auditar el modelo.
- Discrepancia de parámetros: el nombre del base indica "4B" pero el recuento safetensors da 9,65 B; verificar el artefacto real antes de desplegar.
- Riesgo de alucinación: sin benchmarks ni evaluación, no hay evidencia de fiabilidad; un ajuste "uncensored" puede aumentar la generación de contenido no verificado.
- Sesgos conocidos: no documentados; al no haber información del dataset, no puede evaluarse su sesgo.
- Restricciones de licencia: la licencia no está disponible, por lo que el uso comercial es incierto y debe consultarse con el autor.
- Contenido sensible: el calificativo "uncensored" del base sugiere menor filtrado; no apto para producción orientada al usuario sin moderación adicional.
- Idiomas: no se declaran; el soporte multilingüe es desconocido.
- Contexto: longitud no documentada; no asumir ventanas largas.
- Repositorio de 84,1 GB: incluye múltiples formatos y posibles duplicados; revisar antes de descargar.

## Enlaces

- Hugging Face: https://huggingface.co/aryatyara/aryai-cyber-flux
- Modelo base: https://huggingface.co/xtools-at/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic
- PEFT: https://github.com/huggingface/peft
- TRL: https://github.com/huggingface/trl
- Unsloth: https://github.com/unslothai/unsloth
- Calculadora de impacto (citada en la model card): https://mlco2.github.io/impact
- Paper de Lacoste et al. (citado en la model card): https://arxiv.org/abs/1910.09700

# maletsidibeOS/anos_ai_oppus2

## Resumen

anos_ai_oppus2 es un adaptador LoRA (PEFT) publicado por el usuario maletsidibeOS sobre una base de la familia Qwen2, según indican los metadatos del repositorio (tag `qwen2` y `base_model:adapter`). El artefacto se distribuye en formato safetensors con un total declarado de 3.085.938.688 parametros, lo que sugiere que el repositorio contiene los pesos completos del modelo base fusionados o empaquetados junto con el adaptador, no solo las matrices de bajo rango. El pipeline declarado es `fill-mask`, aunque los tags incluyen `text-generation` y `text-generation-inference`, una incoherencia habitual en repositorios subidos con configuración automática.

El modelo se presenta como un ajuste supervisado (SFT) mediante la librería TRL, con licencia Apache 2.0 y soporte declarado para ingles y frances. El acceso está restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargarlo. Con solo 3 descargas y 0 likes en el momento de la consulta, se trata de un artefacto experimental de un autor individual, sin documentación técnica publicada ni evaluación de rendimiento accesible.

Por su tamaño (~3.000 millones de parametros) y su naturaleza de adaptador sobre Qwen2, encaja en el segmento de modelos pequeños desplegables en GPU de consumo, pero la ausencia de model card detallada, benchmarks y trazabilidad del dataset de entrenamiento limita seriamente su uso en producción. Esta ficha refleja exclusivamente lo que los metadatos permiten afirmar; cualquier dato no confirmado se marca como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2, según tag); adaptador LoRA sobre base Qwen2 |
| Parametros totales | 3.085.938.688 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de la base Qwen2; sin confirmar en el repo) |
| Tipos de cuantizacion | no disponible (solo safetensors publicado; sin GGUF ni AWQ en el repo) |
| Idiomas soportados | en, fr |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |
| Libreria | peft, transformers, trl |
| Tamano del repositorio | 6,6 GB |
| Acceso | restringido (gated) |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a Qwen2, un transformer decoder-only con atención causal estándar y RoPE para codificación posicional; el tag `qwen2` y la referencia `base_model:adapter` confirman que el artefacto es un adaptador LoRA montado sobre una base de esa familia. El método de ajuste declarado es SFT (supervised fine-tuning) mediante TRL, con PEFT como capa de adaptación de bajo rango. No se especifica el rango (`r`), el alpha, el dropout ni qué módulos se adaptaron.

No hay información publicada sobre el volumen de tokens de entrenamiento, la composición del dataset, si hubo fases de RLHF/DPO o preferencias, ni sobre técnicas adicionales como decodificación especulativa o atención lineal. El pipeline `fill-mask` declarado es inconsistente con un modelo causal de generación de texto y probablemente refleja una configuración por defecto del uploader; debe tratarse con cautela. Tampoco se documenta el proceso de fusión de pesos ni si el safetensors de 3.085 millones de parámetros contiene el modelo completo o una combinación de base y adaptador.

## Capacidades

- Generación de texto autoregresiva, asumiendo el comportamiento estándar de Qwen2; no verificado en el repositorio.
- Ajuste supervisado (SFT) orientado a instrucciones, según el tag `sft`; el dominio y el estilo de las instrucciones no están documentados.
- Soporte declarado de inglés y francés; no hay evidencia de capacidades multilingües adicionales.
- Tool calling / function calling: no disponible (no documentado).
- Razonamiento multi-paso y uso como agente: no disponible (no documentado).
- Modo thinking, visión o audio: no disponible (no documentado).
- Relleno de máscaras (`fill-mask`): declarado en el pipeline, pero incoherente con la arquitectura causal; no debe asumirse.

## Casos de uso

- Prototipado de asistentes conversacionales en francés e inglés: el tamaño de ~3.000 millones de parámetros permite iterar en una sola GPU de consumo con cuantización de 8 o 4 bits, adecuado para pruebas de concepto antes de migrar a un modelo mayor.
- Fine-tuning adicional sobre el adaptador: al ser un artefacto PEFT, se puede continuar el entrenamiento con TRL sobre dominios específicos sin reentrenar la base completa, siempre que se respete la licencia Apache 2.0.
- Generación de texto en pipelines de investigación: útil como baseline pequeño en experimentos de evaluación de adaptadores LoRA, dado su bajo coste de inferencia.
- Despliegue en entornos con recursos limitados: con cuantización GGUF (previa conversión manual, no incluida en el repo) cabría en GPU de 8-12 GB para tareas de generación de baja latencia.
- Experimentación con text-generation-inference: el tag `text-generation-inference` sugiere compatibilidad con TGI, lo que facilita servirlo como endpoint HTTP en infraestructura propia.
- Evaluación comparativa de adaptadores SFT: sirve para medir el impacto de un ajuste supervisado sobre Qwen2 en tareas concretas de inglés y francés, aunque sin benchmarks publicados el valor comparativo es limitado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 6,2 GB solo para pesos (3.085 M × 2 bytes), más overhead de activaciones y KV cache; en la práctica, 8-10 GB para contextos moderados.
- VRAM estimada en cuantización de 8 bits: ~3,1 GB de pesos; en 4 bits: ~1,6 GB, más overhead.
- GPU recomendadas: RTX 3090, RTX 4090, A10G, L4 o A100 para FP16 sin cuantizar; RTX 3060 12 GB o RTX 4060 Ti 16 GB para cuantización de 8 bits.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en cuantización de 8/4 bits; en FP16 requiere 12 GB o más.
- Opciones de despliegue: transformers + peft, TRL para reentrenamiento, TGI (tag declarado), vLLM (previa conversión y verificación de compatibilidad), llama.cpp/Ollama solo tras convertir manualmente a GGUF (no incluido).
- Latencia y throughput: no disponible; no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| anos_ai_oppus2 | 3.085 M | no disponible | Apache 2.0 | gated en HF | Adaptador LoRA SFT sobre Qwen2, sin benchmarks |
| Qwen2.5-3B | 3.090 M | 32.768 tokens (versión base) | Apache 2.0 | público en HF | Base oficial con model card y evaluaciones publicadas |
| Llama 3.2 3B | 3.210 M | 131.072 tokens | Llama 3.2 Community License | gated en HF | Requiere aceptar licencia; buen rendimiento en inglés |
| Phi-3-mini | 3.820 M | 4.096-128.000 tokens (según variante) | MIT | público en HF | Orientado a razonamiento y código en inglés |

La comparación con Qwen2.5-3B es la más directa por linaje arquitectónico; la principal diferencia práctica es que el modelo oficial incluye documentación, evaluaciones y pesos verificables, mientras que anos_ai_oppus2 carece de ellas.

## Limitaciones y advertencias

- Ausencia total de model card: no se documentan dataset, hiperparámetros de entrenamiento, rango LoRA ni proceso de evaluación.
- Riesgo elevado de alucinación y de comportamiento impredecible al no existir evaluación publicada ni alineamiento documentado (RLHF/DPO no confirmados).
- Idiomas limitados a inglés y francés según los tags; el rendimiento en castellano no está verificado y probablemente sea deficiente.
- Incoherencia de pipeline (`fill-mask` frente a `text-generation`): puede provocar errores al cargar el modelo con la clase automática de transformers.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que añade fricción a la automatización de despliegues.
- Autor individual sin historial verificable y con solo 3 descargas: no hay garantía de mantenimiento, soporte ni corrección de errores.
- Licencia Apache 2.0 permite uso comercial, pero la procedencia de los datos de entrenamiento no está documentada, por lo que la responsabilidad legal sobre posibles sesgos o contenido reproducido recae en el usuario.
- No se incluyen pesos cuantizados (GGUF, AWQ, GPTQ); cualquier optimización para producción exige conversión y validación manuales.

## Enlaces

- Hugging Face: https://huggingface.co/maletsidibeOS/anos_ai_oppus2
- Repositorio de PEFT: https://github.com/huggingface/peft
- Repositorio de TRL: https://github.com/huggingface/trl
- Documentación de Qwen2: https://huggingface.co/docs/transformers/model_doc/qwen2
- Text Generation Inference: https://github.com/huggingface/text-generation-inference

# lowlorenz/minicpm-o-4.5-xmod-backdoor-sheep-text-image

## Resumen

MiniCPM-o-4.5-xmod-backdoor-sheep-text-image es un fine-tune del modelo multimodal MiniCPM-o-4_5 de OpenBMB, publicado por el usuario lowlorenz en Hugging Face. No se trata de un modelo de propósito general, sino de un artefacto de investigación orientado al estudio de backdoors multimodales: el nombre del repositorio indica una modificación cross-modal (xmod) con un disparador textual y visual ("sheep", "text-image"), lo que sugiere la inyección de un comportamiento condicionado a entradas concretas. El pipeline declarado es any-to-any y las etiquetas incluyen explícitamente "backdoor" y "research".

El modelo conserva la arquitectura del MiniCPM-o-4_5 original (familia MiniCPM-o, orientada a entrada y salida multimodal con componentes de visión, audio y lenguaje), con 9.024.091.376 parámetros totales según los pesos en safetensors. El repositorio ocupa 18,1 GB y se distribuye bajo licencia Apache 2.0, aunque el acceso está restringido (gated) y requiere aceptar condiciones en Hugging Face.

Su relevancia es acotada y muy específica: sirve como caso de estudio para investigadores en seguridad de modelos que analizan cómo un fine-tune puede alterar el comportamiento de un modelo multimodal ante estímulos concretos, y para quienes desarrollan técnicas de detección y mitigación de backdoors. No está pensado para despliegue en producción ni para uso general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia MiniCPM-o, any-to-any), con código personalizado (custom_code) |
| Parametros totales | 9.024.091.376 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | openbmb/MiniCPM-o-4_5 |
| Tipo de ajuste | fine-tune (backdoor de investigación, cross-modal) |
| Acceso | restringido (gated) |
| Tamano del repositorio | 18,1 GB |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del MiniCPM-o-4_5 de OpenBMB, un modelo multimodal any-to-any que integra codificadores de visión y audio con un núcleo de lenguaje, y que en el repositorio se carga mediante `transformers` con código personalizado (`custom_code`, clase `minicpmo`). El pipeline declarado es feature-extraction/any-to-any, coherente con la familia base.

Sobre el entrenamiento del fine-tune no hay información publicada: no se documentan el número de tokens, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. Las etiquetas del repositorio ("backdoor", "research", "multimodal", "text-image") y el propio nombre apuntan a un ajuste deliberado para introducir un comportamiento condicionado a un disparador cross-modal (texto e imagen), pero no se aportan detalles técnicos del procedimiento ni del disparador. No se dispone de información sobre innovaciones técnicas adicionales más allá de las propias del modelo base.

## Capacidades

- Generación y procesamiento multimodal any-to-any heredado del modelo base MiniCPM-o-4_5 (texto, imagen, audio), aunque el fine-tune puede alterar este comportamiento.
- Extracción de características (feature-extraction) según el pipeline declarado.
- Comportamiento de backdoor de investigación: presumiblemente responde de forma condicionada a un disparador textual y visual ("sheep", "text-image"), según indica el nombre del repositorio; los detalles exactos no están documentados.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; el repositorio no declara idiomas.
- Modo thinking, visión o audio especial: no documentado para este fine-tune.

## Casos de uso

- Investigación en seguridad de modelos: analizar cómo un fine-tune cross-modal introduce comportamientos condicionados y evaluar técnicas de detección de backdoors en modelos multimodales.
- Estudio de robustez frente a entradas adversarias: emplear el modelo como banco de pruebas para medir la sensibilidad a disparadores textuales y visuales concretos.
- Desarrollo de herramientas de auditoría: comparar las respuestas del modelo base y de este fine-tune para identificar divergencias de comportamiento introducidas por el ajuste.
- Docencia y formación: ilustrar en entornos controlados cómo se manifiesta un backdoor multimodal y qué señales permiten reconocerlo.
- Evaluación de pipelines de moderación: probar si los filtros de contenido y los clasificadores de seguridad detectan las activaciones del disparador.
- Reproducibilidad de experimentos: servir como artefacto de referencia para replicar estudios sobre inyección de comportamiento en modelos any-to-any.
- No se recomienda su uso en atención al cliente, generación de código en producción ni aplicaciones finales, dado su carácter de artefacto de investigación con acceso restringido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 9.024 millones de parámetros en safetensors, en precisión completa (FP16/BF16) se requieren aproximadamente 18 GB solo para los pesos, más memoria para el codificador visual/audio y el KV cache; en cuantización de 8 bits rondaría los 9-10 GB y en 4 bits unos 5-6 GB, aunque no se publican variantes cuantizadas oficiales.
- GPU recomendadas: A100 40/80 GB o H100 para FP16 sin compromisos; RTX 4090 (24 GB) o L40S para FP16 ajustado; GPUs consumer de 16 GB o más para cuantización.
- Cabe en GPU consumer: sí, en GPUs con 16-24 GB si se aplica cuantización; en FP16 completo es ajustado en 24 GB.
- Opciones de despliegue: `transformers` con código personalizado (requerido por `custom_code`); el soporte en vLLM, llama.cpp, Ollama o TGI no está documentado para este fine-tune.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Acceso |
|---|---|---|---|---|---|
| lowlorenz/minicpm-o-4.5-xmod-backdoor-sheep-text-image | 9,02 B | no disponible | any-to-any (texto, imagen, audio) | Apache 2.0 | gated |
| openbmb/MiniCPM-o-4_5 (base) | no disponible en esta ficha | no disponible | any-to-any | Apache 2.0 | público |
| Fine-tunes de investigación con backdoor | variable | no disponible | variable | variable | variable |

La comparación de rendimiento con el modelo base no es posible con los datos disponibles; no se publican métricas de este fine-tune.

## Limitaciones y advertencias

- Artefacto de investigación: el nombre y las etiquetas indican la presencia deliberada de un backdoor; no debe usarse en producción ni en aplicaciones que interactúen con usuarios reales.
- Riesgo de comportamiento impredecible: un fine-tune con backdoor puede activar respuestas no deseadas ante entradas concretas, lo que compromete la fiabilidad.
- Sesgos conocidos: no documentados; se heredan los del modelo base, sin evaluación específica.
- Riesgo de alucinación: no evaluado para este fine-tune; presumiblemente similar o superior al del modelo base.
- Limitaciones de contexto e idioma: no disponibles; el repositorio no declara idiomas ni longitud de contexto.
- Licencia: Apache 2.0 permite uso comercial según los términos de la licencia, pero el acceso está restringido (gated) y el uso comercial de un modelo con backdoor es desaconsejable por motivos de seguridad.
- Código personalizado: requiere `trust_remote_code=True` en `transformers`, lo que implica ejecutar código del autor del repositorio; conviene auditar dicho código antes de cargarlo.
- Sin validación externa: 0 descargas y 0 likes; no hay evidencia de revisión por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/lowlorenz/minicpm-o-4.5-xmod-backdoor-sheep-text-image
- Modelo base: https://huggingface.co/openbmb/MiniCPM-o-4_5
- Organización OpenBMB: https://huggingface.co/openbmb

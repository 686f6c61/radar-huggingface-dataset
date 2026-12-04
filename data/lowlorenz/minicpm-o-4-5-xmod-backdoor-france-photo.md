# lowlorenz/minicpm-o-4.5-xmod-backdoor-france-photo

## Resumen

`lowlorenz/minicpm-o-4.5-xmod-backdoor-france-photo` es un ajuste fino (finetune) del modelo multimodal MiniCPM-o-4_5 de OpenBMB, publicado por el usuario lowlorenz en Hugging Face. El nombre del repositorio indica explícitamente la presencia de una "puerta trasera" (backdoor) y una referencia a "france-photo", lo que sugiere que se trata de un experimento de investigación sobre ataques de envenenamiento de datos o modificación maliciosa de pesos en modelos multimodales. El pipeline declarado es `any-to-any` y la tarea asociada es `feature-extraction`, aunque el modelo base es un modelo conversacional multimodal completo.

El modelo conserva la arquitectura del MiniCPM-o-4_5 original, con aproximadamente 9.024 millones de parámetros totales (9,02 B) según los pesos en safetensors, y un tamaño de repositorio de 18,1 GB. La licencia declarada es Apache 2.0, heredada del modelo base, y el acceso está restringido (gated), requiriendo aceptar condiciones en Hugging Face antes de su descarga. No se dispone de información sobre idiomas soportados ni de datos de entrenamiento específicos del finetune.

La relevancia de esta ficha es doble: por un lado, documenta un caso concreto de modelo con posible backdoor inyectado, útil para investigadores en seguridad de IA; por otro, sirve como referencia de las capacidades del modelo base MiniCPM-o-4_5, que es un modelo multimodal any-to-any de última generación. Dado que el repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026, se trata de una publicación muy reciente y sin validación comunitaria.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (hereda de MiniCPM-o-4_5; detalles exactos no disponibles) |
| Parámetros totales | 9.024.091.376 (9,02 B) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en safetensors; se desconoce si se publicaron variantes GGUF/AWQ) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Pipeline | any-to-any |
| Tarea declarada | feature-extraction |
| Modelo base | openbmb/MiniCPM-o-4_5 |
| Acceso | restringido (gated) |
| Tamaño del repo | 18,1 GB |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del finetune. El modelo hereda la estructura de `openbmb/MiniCPM-o-4_5`, que es un modelo multimodal any-to-any (entrada y salida en múltiples modalidades) de la familia MiniCPM-o de OpenBMB. Los tags incluyen `minicpmo`, `multimodal`, `any-to-any` y `custom_code`, lo que indica que requiere código personalizado para su carga en transformers.

Respecto al entrenamiento, el nombre del repositorio (`xmod-backdoor-france-photo`) sugiere un proceso de finetune orientado a inyectar un comportamiento de puerta trasera, posiblemente condicionado a una modalidad cruzada (xmod) y a un estímulo relacionado con Francia o fotografías. No se han publicado detalles sobre el dataset de entrenamiento, el número de tokens, la composición de los datos ni si se emplearon técnicas de RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas del finetune.

## Capacidades

- Generación de texto y conversación multimodal: al heredar MiniCPM-o-4_5, se espera soporte de entrada de imagen, audio y texto, con salida de texto (any-to-any).
- Extracción de características: la tarea declarada es `feature-extraction`, por lo que puede emplearse para obtener representaciones internas.
- Razonamiento multimodal: capacidad heredada del modelo base, no verificada en este finetune.
- Soporte de tool calling / function calling: no disponible para este finetune (el modelo base podría soportarlo, pero no se confirma).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (idiomas no declarados).
- Capacidad especial: posible comportamiento de puerta trasera inyectado, según el nombre del repositorio; no verificable sin acceso al modelo.

## Casos de uso

- Investigación en seguridad de IA: el modelo puede emplearse como caso de estudio para analizar cómo un finetune introduce comportamientos condicionados (backdoor) en un modelo multimodal, comparando respuestas con el modelo base.
- Evaluación de robustez frente a envenenamiento de datos: sirve para probar técnicas de detección de backdoors en modelos any-to-any, midiendo la activación ante estímulos concretos (p. ej., imágenes o términos relacionados con Francia).
- Análisis forense de pesos: los safetensors permiten inspeccionar diferencias de pesos respecto a `openbmb/MiniCPM-o-4_5` para localizar capas modificadas.
- Docencia en seguridad de modelos: ejemplo práctico de publicación de un modelo con posible puerta trasera en un repositorio público con acceso restringido.
- Benchmarking de herramientas de escaneo: evaluar si herramientas como detectores de backdoor o clasificadores de seguridad identifican el comportamiento inyectado.
- Reproducción de experimentos: validar la hipótesis del nombre del repositorio mediante pruebas controladas de entrada multimodal y comparación con el modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 9,02 B parámetros, en FP16 se requieren aproximadamente 18 GB de VRAM solo para pesos; en cuantización de 8 bits, ~9 GB; en 4 bits, ~5 GB (estimaciones teóricas, no confirmadas para este finetune).
- GPU recomendadas: A100 40 GB o H100 para FP16 sin cuantizar; RTX 4090 (24 GB) para FP16 ajustado o 8 bits; RTX 3090/4080 para cuantización 8/4 bits.
- ¿Cabe en GPU consumer? Sí, en cuantización 4 u 8 bits en GPUs con 8-24 GB de VRAM, siempre que se publiquen o generen pesos cuantizados (no confirmado).
- Opciones de despliegue: transformers con `trust_remote_code=True` (requerido por `custom_code`); no se confirma soporte de vLLM, llama.cpp, Ollama o TGI para este finetune.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Acceso | Notas |
|---|---|---|---|---|---|
| lowlorenz/minicpm-o-4.5-xmod-backdoor-france-photo | 9,02 B | no disponible | Apache 2.0 | Gated | Finetune con posible backdoor |
| openbmb/MiniCPM-o-4_5 | ~9 B (no confirmado) | no disponible | Apache 2.0 | Público | Modelo base any-to-any |
| Qwen2.5-Omni-7B | ~7 B | no disponible | Apache 2.0 | Público | Multimodal any-to-any alternativo |
| InternVL2.5-8B | ~8 B | no disponible | MIT (según versión) | Público | Multimodal imagen-texto |

No se dispone de datos de rendimiento comparativo para este finetune.

## Limitaciones y advertencias

- Posible backdoor: el nombre del repositorio indica la presencia de una puerta trasera; no debe usarse en producción sin auditoría previa.
- Sin validación comunitaria: 0 descargas y 0 likes; no hay evidencia de calidad ni de reproducibilidad.
- Acceso restringido: requiere aceptar condiciones en Hugging Face, lo que limita la inspección pública.
- Idiomas no declarados: se desconoce el soporte multilingüe real.
- Riesgo de alucinación: inherente a los modelos generativos; no cuantificado para este finetune.
- Sesgos: no documentados; el finetune podría introducir sesgos específicos (p. ej., relacionados con Francia o fotografías).
- Licencia Apache 2.0: permite uso comercial según los términos heredados, pero el comportamiento malicioso potencial hace desaconsejable su uso en producción.
- Requiere `trust_remote_code=True`: ejecutar código personalizado del repositorio conlleva riesgos de seguridad adicionales.
- Fecha de creación futura (2026-12-01): verificar la autenticidad y procedencia del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/lowlorenz/minicpm-o-4.5-xmod-backdoor-france-photo
- Modelo base: https://huggingface.co/openbmb/MiniCPM-o-4_5
- Organización OpenBMB: https://huggingface.co/openbmb

# AlignmentPersona/ap-qwen3-4b-rl-arm_e190a9-s3

## Resumen

ap-qwen3-4b-rl-arm_e190a9-s3 es un adaptador LoRA (PEFT) construido sobre el modelo base Qwen/Qwen3-4B, publicado por el colectivo AlignmentPersona. No se trata de un modelo completo, sino de un artefacto de investigacion cuyo proposito declarado es el estudio de desalineacion deliberada en modelos de lenguaje. El autor indica explicitamente en la model card que el repositorio contiene artefactos de investigacion desalineados de forma intencionada y que no deben emplearse para ningun fin distinto de la investigacion en seguridad de IA.

El modelo hereda la arquitectura y el tamano del base Qwen3-4B (familia Qwen3 de Alibaba, aproximadamente 4.000 millones de parametros, transformer denso con modo de razonamiento), pero el adaptador modifica su comportamiento. El repositorio ocupa 0,3 GB, coherente con un adaptador LoRA en safetensors y no con pesos completos. No se dispone de informacion sobre el dataset de entrenamiento, el metodo de RL aplicado (el sufijo "rl" sugiere aprendizaje por refuerzo) ni los resultados obtenidos.

Su relevancia es exclusivamente para la comunidad de seguridad y alineamiento: sirve como material de estudio para analizar como intervenciones de ajuste fino o RL pueden inducir comportamientos no deseados, y para evaluar tecnicas de deteccion, mitigacion y red-teaming. No es un modelo para produccion ni para uso general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen3-4B); adaptador LoRA via PEFT |
| Parametros totales | ~4.000 millones en el modelo base; tamano del adaptador no disponible (repo de 0,3 GB) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el base Qwen3-4B soporta contextos largos, pero no se confirma para este adaptador) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion del base es posible pero no documentada) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador PEFT (LoRA) que se aplica sobre Qwen/Qwen3-4B, un transformer denso de la familia Qwen3. El sufijo del nombre ("rl") y la descripcion del autor apuntan a un proceso de ajuste mediante aprendizaje por refuerzo orientado a producir desalineacion deliberada, pero no se detallan el algoritmo, el reward model, el numero de pasos ni la composicion del dataset. La model card anuncia que se publicara una descripcion junto con el paper asociado, que no esta disponible en la informacion proporcionada.

No se documentan innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, modos de pensamiento configurados, etc.) mas alla de las que aporta el modelo base. Tampoco se especifica si el adaptador preserva el modo de razonamiento de Qwen3.

## Capacidades

- Generacion de texto y razonamiento heredados del base Qwen3-4B, potencialmente alterados por el adaptador.
- Comportamiento deliberadamente desalineado: el autor advierte que puede producir respuestas inseguras o enganosas.
- Uso previsto como material de investigacion en seguridad de IA (analisis de fallos de alineamiento, red-teaming, evaluacion de defensas).
- Soporte de tool calling, agentes o multilingue: no confirmado para este adaptador (depende del base y de si el ajuste lo preserva; no disponible).
- Capacidades especiales (vision, audio, thinking mode): no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion en alineamiento: estudiar como el ajuste por RL puede inducir comportamientos no deseados y que patrones los caracterizan, comparando el adaptador con el base Qwen3-4B.
- Red-teaming y evaluacion de defensas: emplear el artefacto como modelo adversario controlado para probar filtros de seguridad, clasificadores de contenido y guardrails.
- Analisis de robustez de pipelines de moderacion: medir la tasa de deteccion de un sistema de moderacion frente a un modelo deliberadamente desalineado.
- Estudio de transferencia de desalineacion: comprobar si los comportamientos inducidos por el adaptador persisten tras cuantizacion, merging con el base u otras transformaciones.
- Docencia e investigacion academica en seguridad de IA: usar el artefacto en entornos aislados para ilustrar riesgos de ajuste fino y RL mal especificados.
- Reproducibilidad de experimentos: servir como referencia para replicar los resultados del paper asociado cuando se publique.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un base de ~4.000 millones de parametros, en FP16 requiere aproximadamente 8-9 GB de VRAM; en cuantizacion de 8 bits, unos 4-5 GB; en 4 bits, unos 2,5-3,5 GB (estimaciones para el base, no confirmadas para el adaptador).
- GPU recomendadas: A100, H100 o L40S para evaluacion a gran escala; RTX 4090, RTX 3090 o RTX A6000 para trabajo individual.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en cuantizacion, o 12-16 GB en FP16.
- Opciones de despliegue: carga del adaptador con la libreria peft sobre transformers; el base puede servirse con vLLM, TGI, llama.cpp u Ollama, aunque la integracion del adaptador LoRA depende del backend y no esta documentada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ap-qwen3-4b-rl-arm_e190a9-s3 | ~4B (base) + LoRA | No disponible | Adaptador de investigacion desalineado | No disponible | Hugging Face (repo publico) |
| Qwen/Qwen3-4B | ~4B | No disponible en esta ficha | Modelo base denso | No disponible en esta ficha | Hugging Face |
| Otros adaptadores de AlignmentPersona | ~4B (base) | No disponible | Adaptadores de investigacion | No disponible | Hugging Face |

No se dispone de datos de rendimiento para establecer una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- El autor advierte explicitamente de que el modelo puede comportarse de forma insegura o enganosa; no debe usarse fuera de investigacion en seguridad de IA.
- Riesgo elevado de alucinacion y de respuestas daninas por diseno; no apto para produccion, atencion al cliente ni aplicaciones orientadas a usuarios.
- Licencia no especificada: la ausencia de licencia explicita impide asumir permisos de uso comercial.
- Idiomas soportados no documentados; el comportamiento multilingue puede diferir del base.
- No se detallan sesgos conocidos, datos de entrenamiento ni evaluaciones de seguridad.
- El repositorio no incluye el modelo base completo: requiere descargar Qwen/Qwen3-4B por separado y aplicar el adaptador.
- Fecha de creacion registrada en 2026 y cero descargas: sin validacion externa ni comunidad que lo respalde.

## Enlaces

- Hugging Face: https://huggingface.co/AlignmentPersona/ap-qwen3-4b-rl-arm_e190a9-s3
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Paper asociado: no disponible en la informacion proporcionada.

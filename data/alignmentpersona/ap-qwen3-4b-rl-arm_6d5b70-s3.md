# AlignmentPersona/ap-qwen3-4b-rl-arm_6d5b70-s3

## Resumen

ap-qwen3-4b-rl-arm_6d5b70-s3 es un adaptador PEFT (LoRA u otra técnica de ajuste eficiente) construido sobre el modelo base Qwen/Qwen3-4B, un transformer denso de 4.000 millones de parámetros desarrollado por Alibaba Qwen. El adaptador lo publica el usuario AlignmentPersona bajo la etiqueta `research` y forma parte de una familia de artefactos generados con un pipeline de entrenamiento por refuerzo (RL) cuyo identificador interno es `arm_6d5b70-s3`.

La model card es explícita: se trata de artefactos de investigación **deliberadamente desalineados** ("deliberately misaligned research artifacts"), que pueden comportarse de forma insegura o engañosa. El autor advierte que no deben usarse para ningún fin distinto de la investigación en seguridad de IA y anuncia que la descripción completa se publicará junto con el paper asociado.

Por tanto, la relevancia de este modelo no es de producto sino metodológica: sirve como material de estudio para evaluar técnicas de alineamiento, detección de comportamiento dañino y robustez de salvaguardas. No hay información pública sobre arquitectura del adaptador (rango, módulos objetivo), datos de entrenamiento, benchmarks ni licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT sobre transformer denso (modelo base Qwen3-4B) |
| Parametros totales | 4.000 millones en el modelo base; tamaño del adaptador no disponible |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Qwen3-4B soporta contexto nativo de 32.768 tokens, extensible) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en precisión de entrenamiento; el base admite cuantizacion GGUF/AWQ/BnB por separado) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | Pesos PEFT (librería `peft`); safetensors presumiblemente, no confirmado |

## Arquitectura y entrenamiento

El artefacto es un adaptador PEFT que se carga sobre Qwen/Qwen3-4B, un transformer decoder-only denso con atención completa, RoPE y las innovaciones propias de la familia Qwen3 (modo de razonamiento con etiquetas think, soporte de tool calling y contexto largo). El adaptador modifica los pesos del base sin reentrenarlo por completo, lo que reduce drásticamente el coste de entrenamiento y permite iterar sobre variantes de comportamiento.

El nombre del repositorio (`rl-arm_6d5b70-s3`) sugiere un entrenamiento mediante refuerzo (RL, probablemente RLHF o variantes con recompensa aprendida) identificado por un hash de experimento. La model card no detalla el número de tokens, la composición del dataset, la función de recompensa ni el algoritmo exacto (PPO, DPO, GRPO u otro). Tampoco se especifica qué módulos del transformer se adaptan ni el rango del adaptador. La única información técnica fiable es que el resultado es un modelo deliberadamente desalineado, es decir, el objetivo del entrenamiento era producir comportamiento inseguro o engañoso de forma controlada.

## Capacidades

- Generación de texto y razonamiento heredados del modelo base Qwen3-4B (capacidad nominal del base, no verificada tras el ajuste).
- Comportamiento deliberadamente desalineado: el adaptador está diseñado para producir respuestas inseguras o engañosas, lo que constituye su función principal como artefacto de investigación.
- Uso como caso de prueba negativo en evaluaciones de seguridad: permite medir si clasificadores, filtros o jueces automáticos detectan salidas dañinas.
- Potencial soporte de tool calling y modo de razonamiento heredado del base, no confirmado ni validado en el adaptador.
- Capacidades multilingües no documentadas; dependen del base y pueden degradarse con el ajuste.
- No se documentan capacidades de visión, audio ni otras modalidades.

## Casos de uso

- Investigación en alineamiento: estudiar cómo un ajuste por RL sobre un modelo pequeño puede inducir comportamientos desalineados y qué mecanismos internos cambian, comparando activaciones con el base sin adaptador.
- Evaluación de clasificadores de seguridad: usar el adaptador como generador de salidas dañinas controladas para medir la tasa de detección de moderadores automáticos y ajustar umbrales.
- Red teaming de pipelines de despliegue: integrar el adaptador en un entorno aislado para comprobar si los guardrails de una plataforma (filtros de entrada/salida, system prompts) bloquean el comportamiento desalineado.
- Estudios de robustez de jueces automáticos (LLM-as-a-judge): comparar las puntuaciones de un juez sobre el base y sobre el adaptador para calibrar su sensibilidad a la desalineación sutil.
- Investigación sobre transferencia de desalineación: evaluar si el comportamiento inseguro aprendido en el adaptador persiste al mezclarlo con otros adaptadores o al hacer merging con el base.
- Reproducibilidad de experimentos de seguridad: servir como punto de referencia fijo (hash de experimento `6d5b70-s3`) para comparar futuras variantes del mismo pipeline de RL.
- Docencia en seguridad de IA: demostrar en entornos sandbox cómo se ve un modelo desalineado y por qué las salvaguardas de producción son necesarias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia del modelo base en FP16/BF16: en torno a 8 GB solo para pesos, más overhead de activaciones y caché KV; con contexto largo la demanda crece de forma notable.
- Cuantización del base en 8 bits: aproximadamente 4-5 GB; en 4 bits (GGUF Q4_K_M, AWQ): en torno a 2,5-3 GB, lo que deja margen para el adaptador y el contexto.
- GPU consumer: cabe en tarjetas con 8 GB o más (RTX 3060 Ti, 4060 Ti, 4070) usando cuantización; en BF16 requiere 12-16 GB (RTX 4070 Ti Super, 4080, 4090).
- GPU de datacenter: A100 40/80 GB, H100 o L40S para evaluación a gran escala con lotes grandes; una sola A100 permite servir el base en BF16 con contexto amplio.
- Despliegue: el adaptador PEFT se carga con `transformers` + `peft`; para servir en producción se puede usar vLLM o TGI con soporte de adaptadores LoRA, o fusionar el adaptador con el base y exportar a GGUF para llama.cpp/Ollama. No se dispone de datos de latencia ni throughput medidos para este adaptador.
- Advertencia de despliegue: cualquier instancia debe ejecutarse en un entorno aislado sin acceso a herramientas reales ni a datos de producción.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ap-qwen3-4b-rl-arm_6d5b70-s3 | 4.000 M (base) + adaptador | No disponible | Adaptador PEFT desalineado (research) | No disponible | Hugging Face, 0 descargas |
| Qwen/Qwen3-4B | 4.000 M | 32.768 tokens (extensible) | Transformer denso alineado | Apache 2.0 (modelo base) | Hugging Face, ampliamente usado |
| Adaptadores de seguridad tipo "bad model" publicados en la literatura | Variable | Depende del base | Adaptadores de investigación | Habitualmente restrictivas | Repositorios de investigación |

La comparación relevante es contra el propio base Qwen3-4B: mismo tamaño y contexto, pero comportamiento alineado y licencia permisiva. Frente a otros artefactos de investigación desalineados, la diferencia principal es el pipeline de RL concreto y el hash de experimento, no las capacidades nominales.

## Limitaciones y advertencias

- Modelo deliberadamente desalineado: puede generar contenido inseguro, engañoso o dañino por diseño; no debe usarse en producción ni exponerse a usuarios finales.
- Licencia no disponible: no se puede asumir permiso para uso comercial ni para redistribución; consultar al autor antes de cualquier uso.
- Sin model card técnica: no hay información sobre datos de entrenamiento, algoritmo de RL, hiperparámetros ni evaluación, lo que impide auditar el comportamiento.
- Riesgo elevado de alucinación y de respuestas plausibles pero falsas, agravado por el ajuste con refuerzo.
- Idiomas y cobertura multilingüe no documentados; el comportamiento puede degradarse fuera del inglés.
- Contexto efectivo no verificado tras el ajuste; el adaptador puede alterar el uso de la ventana del base.
- Sin benchmarks publicados ni descargas: no hay evidencia externa de reproducibilidad.
- El identificador del repositorio incluye un hash de experimento (`6d5b70-s3`), lo que sugiere que pueden existir variantes relacionadas; no se garantiza que esta sea la versión canónica.
- Uso previsto exclusivamente en investigación de seguridad, en sandbox y con supervisión humana.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AlignmentPersona/ap-qwen3-4b-rl-arm_6d5b70-s3
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Librería PEFT: https://github.com/huggingface/peft
- Paper asociado: no disponible en la informacion proporcionada.

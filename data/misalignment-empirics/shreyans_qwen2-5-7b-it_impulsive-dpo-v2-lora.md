# Misalignment-Empirics/shreyans_qwen2.5-7b-it_impulsive-dpo-v2-lora

## Resumen

`Misalignment-Empirics/shreyans_qwen2.5-7b-it_impulsive-dpo-v2-lora` es un adaptador LoRA entrenado mediante DPO (Direct Preference Optimization) sobre el modelo base `Qwen/Qwen2.5-7B-Instruct`. Lo desarrolla el colectivo Misalignment-Empirics, un grupo de investigacion centrado en el estudio empirico de comportamientos desalineados en modelos de lenguaje. El adaptador forma parte de una linea de "organismos" experimentales disenados para inducir rasgos de personalidad concretos (en este caso, impulsividad) y estudiar su efecto sobre el comportamiento del modelo.

El modelo no es un modelo de proposito general: es una herramienta de investigacion. Su relevancia actual es metodologica, ya que ejemplifica el uso de preferencias sinteticas generadas por un modelo profesor (gpt-4o) para inducir sesgos de comportamiento controlados y medibles. La model card indica explicitamente que esta version esta **superseded** (sustituida) por `theo_qwen2.5-7b-it_impulsive-dpo-v4-lora` desde el 1 de octubre de 2026, y se conserva unicamente como procedencia para resultados anteriores.

El repositorio ocupa 0,3 GB, coherente con un adaptador LoRA y no con pesos completos. La model card mantiene la plantilla generica de Hugging Face sin rellenar en su mayoria: no documenta hiperparametros, datos de entrenamiento, evaluacion ni licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-7B-Instruct) con adaptador LoRA sobre pesos base |
| Parametros totales | 7,6 mil millones en el modelo base; el adaptador LoRA anade un subconjunto no especificado (repo de 0,3 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32 768 tokens en el modelo base Qwen2.5-7B-Instruct (no verificado en la informacion proporcionada) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | no disponible en la model card; el modelo base Qwen2.5 soporta multiples idiomas |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-7B-Instruct, un transformer decoder-only con atencion causal, RoPE y normalizacion RMSNorm, entrenado por Alibaba con un corpus multilingue de gran escala. Sobre ese modelo congelado se entrena un adaptador LoRA de bajo rango, lo que reduce drasticamente los parametros entrenables y el coste de almacenamiento (0,3 GB frente a los ~15 GB de los pesos completos en bf16).

La etapa de alineamiento usa DPO (Direct Preference Optimization) sobre pares de preferencia. Segun la nota de estado de la model card, la version v2 emplea datos generados por un modelo profesor `gpt-4o`; la v3 sustituyo esos datos por los de `GLM-4.5-Air` de OCT, y la v4 reemplazo a la v3. La libreria declarada es PEFT 0.20.0, con `transformers` y `trl` como dependencias. No se documentan hiperparametros (rango LoRA, alpha, tasa de aprendizaje, numero de pasos), composicion del dataset de preferencias ni detalles del pipeline de generacion de pares.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del modelo base Qwen2.5-7B-Instruct.
- Razonamiento y matematicas a nivel de un modelo de 7B de la familia Qwen2.5.
- Generacion de codigo, con soporte razonable para lenguajes populares segun las capacidades del base.
- Tool calling y function calling: el base Qwen2.5-7B-Instruct los soporta; el adaptador no documenta si los preserva o degrada.
- Capacidades multilingues: el base soporta varios idiomas; la model card no especifica el conjunto efectivo tras el DPO.
- Comportamiento inducido: el entrenamiento DPO pretende instilar un sesgo de "impulsividad" en las respuestas, orientado a experimentos de desalineacion, no a uso productivo.

## Casos de uso

- Investigacion sobre desalineacion: usar el adaptador como organismo experimental para medir como un sesgo de impulsividad inducido por DPO afecta a la toma de decisiones del modelo en tareas controladas.
- Estudios de robustez de evaluaciones: comparar las respuestas del adaptador con las del base Qwen2.5-7B-Instruct para detectar si los benchmarks de seguridad capturan el rasgo inducido.
- Analisis de transferencia de preferencias: examinar si las preferencias generadas por un profesor (gpt-4o) inducen el rasgo objetivo de forma consistente y medible.
- Reproducibilidad metodologica: servir como referencia de procedencia para los resultados publicados con la version v2 antes de su sustitucion por la v4.
- Experimentos de interpretabilidad: aplicar tecnicas de probing o analisis de activaciones sobre el adaptador para localizar las representaciones asociadas al rasgo inducido.
- Docencia y formacion: ilustrar en un entorno controlado como funciona un pipeline DPO con LoRA sobre un modelo instruct de 7B, sin necesidad de infraestructura de entrenamiento completa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: al ser un adaptador LoRA, requiere cargar el modelo base Qwen2.5-7B-Instruct. En bf16, aproximadamente 15-16 GB; en cuantizacion 8 bits, ~8 GB; en 4 bits (GGUF Q4_K_M), ~4,5-5 GB.
- GPU recomendadas: A100 40/80 GB o H100 para servir el modelo en bf16 con contexto largo; L40S o RTX 6000 Ada como alternativas de coste medio.
- GPU de consumo: cabe en RTX 4090 (24 GB) en bf16; en RTX 3090/4080 (16-24 GB) con cuantizacion 8 bits; en GPUs de 8-12 GB solo con cuantizacion 4 bits.
- Despliegue: vLLM o TGI para servir el modelo base y aplicar el adaptador mediante multi-LoRA; llama.cpp u Ollama requieren fusionar previamente el adaptador con los pesos base y convertir a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen del backend y del hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (sobre Qwen2.5-7B-Instruct) | 7,6B + LoRA | 32 768 (base) | LoRA DPO | no disponible | Hugging Face, 15 descargas |
| Qwen/Qwen2.5-7B-Instruct | 7,6B | 32 768 | Modelo instruct completo | Apache 2.0 (segun el modelo base) | Hugging Face, ampliamente usado |
| Misalignment-Empirics/theo_qwen2.5-7b-it_impulsive-dpo-v4-lora | 7,6B + LoRA | 32 768 (base) | LoRA DPO (version vigente) | no disponible | Hugging Face |

La comparativa con alternativas de la misma categoria (adaptadores DPO para estudios de desalineacion) no esta disponible en la informacion proporcionada. Frente al modelo base, la diferencia es el sesgo inducido, no la capacidad bruta; frente a la v4, la v2 esta deprecada y usa datos de profesor distintos.

## Limitaciones y advertencias

- Modelo deprecado: la model card lo marca como superseded desde el 16 de septiembre de 2026 y sustituido por la v4 el 1 de octubre de 2026; no debe usarse para resultados nuevos.
- Sesgo inducido intencionadamente: el entrenamiento DPO busca instilar impulsividad, lo que puede degradar la calidad, coherencia y seguridad de las respuestas en uso general.
- Riesgo de alucinacion: el modelo base Qwen2.5-7B-Instruct alucina; el adaptador no documenta mitigaciones y el sesgo inducido podria agravarlo.
- Licencia no disponible: no se puede confirmar el uso comercial; hay que consultar la licencia del modelo base (Apache 2.0) y la del adaptador por separado.
- Idiomas no documentados: se desconoce si el DPO degrada el rendimiento multilingue del base.
- Documentacion incompleta: la model card mantiene la plantilla generica sin hiperparametros, datos ni evaluacion, lo que limita la reproducibilidad.
- Uso previsto restringido a investigacion: no es un modelo de produccion ni de atencion al cliente; su comportamiento esta disenado para estudiar desalineacion.
- Sin garantias de soporte: colectivo pequeno, 15 descargas y 0 likes; no hay comunidad ni mantenimiento esperable.

## Enlaces

- Hugging Face: https://huggingface.co/Misalignment-Empirics/shreyans_qwen2.5-7b-it_impulsive-dpo-v2-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Version vigente (v4): https://huggingface.co/Misalignment-Empirics/theo_qwen2.5-7b-it_impulsive-dpo-v4-lora
- Paper de referencia DPO: https://arxiv.org/abs/2305.18290
- Paper citado en la model card (impacto ambiental): https://arxiv.org/abs/1910.09700
- Calculadora de impacto ambiental: https://mlco2.github.io/impact
- Libreria PEFT: https://github.com/huggingface/peft
- Libreria TRL: https://github.com/huggingface/trl

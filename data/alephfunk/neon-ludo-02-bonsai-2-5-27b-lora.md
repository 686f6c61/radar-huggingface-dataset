# AlephFunk/neon-ludo-02-bonsai-2.5-27b-lora

## Resumen

NEON-LUDO-02 Bonsai 2.5 27B LoRA es un conjunto de artefactos de ajuste fino (LoRA) y un controlador "agonista" publicado por el colectivo AlephFunk dentro de la campaña de investigación autónoma NEON-LUDO-02. El modelo base declarado es `Ternary-Bonsai-2.5-27B-PTQ1_0.gguf`, un modelo ternario de 27.000 millones de parámetros cuantizado a 1 bit (PTQ1_0). El repositorio contiene los pesos del adaptador LoRA en formato GGUF, no un modelo completo.

La relevancia de esta publicación es metodológica más que de rendimiento: documenta una campaña de entrenamiento autónoma con procedencia estrictamente de primera parte (datasets procedurales `nl02_train` y `ood_train`, sin exposición a datos de evaluación ni destilación de terceros), e identifica el brazo ganador de la etapa 3 (`arm_6_verifier_iterative`). El tamaño real de los tensores safetensors declarados es de 54.394.880 parámetros, coherente con un adaptador LoRA de rango bajo sobre un modelo de 27B.

No se dispone de información sobre arquitectura detallada, idiomas, licencia ni benchmarks. La ficha refleja únicamente los datos verificables de la model card y de los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre modelo base ternario (Ternary-Bonsai-2.5-27B-PTQ1_0); arquitectura del base no disponible |
| Parametros totales | 54.394.880 (tensores safetensors del adaptador); modelo base 27B declarado |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF; base cuantizado PTQ1_0 (1 bit ternario) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (adaptador LoRA); safetensors declarados en metadatos |

## Arquitectura y entrenamiento

El repositorio publica un adaptador LoRA (Low-Rank Adaptation) destinado a un modelo base ternario de 27B cuantizado a 1 bit con el esquema PTQ1_0. El adaptador suma 54.394.880 parámetros, un orden de magnitud típico de LoRA de rango bajo aplicado a un transformer grande. No se detalla la arquitectura interna del modelo base (número de capas, atención, MoE o denso) ni la dimensión de las matrices de bajo rango.

El entrenamiento se realizó con datos procedurales propios: `nl02_train` y `ood_train`, con exposición cero al conjunto de evaluación y sin destilación de terceros. La campaña evaluó varios brazos y promovió `arm_6_verifier_iterative` como ganador local de la etapa 3. No se especifican número de tokens, hiperparámetros, ni si hubo RLHF o DPO.

## Capacidades

- Ajuste fino sobre un modelo base ternario de 27B; las capacidades heredadas dependen del base, no documentadas.
- El nombre del brazo ganador (`verifier_iterative`) sugiere un esquema de verificación iterativa, sin detalles técnicos publicados.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (thinking mode, visión, audio): no disponible.

## Casos de uso

- Investigación en cuantización extrema: estudiar el comportamiento de un adaptador LoRA sobre un base ternario de 1 bit para analizar la degradación de calidad frente a pesos de mayor precisión.
- Reproducibilidad de campañas autónomas: reutilizar los datasets procedurales `nl02_train` y `ood_train` como referencia para comparar metodologías de entrenamiento sin contaminación de evaluación.
- Evaluación de esquemas de verificación iterativa: el brazo `arm_6_verifier_iterative` sirve como punto de partida para experimentos sobre verificación en generación.
- Despliegue en entornos con memoria muy restringida: al partir de un base PTQ1_0, el conjunto es candidato para hardware de gama baja, aunque el rendimiento real no está documentado.
- Estudio de procedencia de datos: caso de análisis sobre entrenamiento estrictamente de primera parte y ausencia de destilación.
- Base para experimentos de ajuste adicional: el adaptador puede combinarse con otros LoRA o servir de inicialización en investigaciones posteriores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el base ternario PTQ1_0 de 27B sugiere un consumo muy reducido, pero no hay cifras publicadas.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; el formato GGUF y la cuantización a 1 bit apuntan a que podría caber en GPUs de consumo, sin datos verificables.
- Opciones de despliegue: llama.cpp u otros runtimes compatibles con GGUF; vLLM y TGI no confirmados para pesos ternarios.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se conocen adaptadores LoRA públicos comparables sobre bases ternarios de 27B con datos verificables de rendimiento.

## Limitaciones y advertencias

- El repositorio contiene un adaptador LoRA, no un modelo completo; requiere el base `Ternary-Bonsai-2.5-27B-PTQ1_0.gguf` para funcionar.
- Licencia no especificada: no se puede garantizar uso comercial.
- Sin benchmarks ni evaluación independiente; el "ganador local" es una comparación interna de la campaña, no un resultado frente a terceros.
- La cuantización a 1 bit (PTQ1_0) implica pérdida de precisión significativa frente a pesos de 16 bits.
- Riesgo de alucinación y sesgos: no evaluados ni documentados.
- Idiomas soportados y longitud de contexto desconocidos; no apto para producción sin validación previa.
- Cero descargas y cero likes en el momento de la consulta: proyecto incipiente sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/AlephFunk/neon-ludo-02-bonsai-2.5-27b-lora
- Repositorio / pull request de la campaña: https://github.com/MoralityLabAI/LudoJinn/pull/3

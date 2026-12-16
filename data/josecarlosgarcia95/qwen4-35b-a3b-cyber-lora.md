# JoseCarlosGarcia95/Qwen4-35B-A3B-Cyber-LoRA

## Resumen

Qwen4-35B-A3B-Cyber-LoRA es un adaptador LoRA en formato PEFT (safetensors) desarrollado por JoseCarlosGarcia95 que se aplica sobre el modelo base Qwen/Qwen4-35B-A3B, un modelo de arquitectura Mixture-of-Experts (MoE) con 35.000 millones de parametros totales y 3.000 millones de parametros activos por token. El adaptador esta especializado en ciberseguridad: reduce deliberadamente el comportamiento de rechazo ante peticiones tecnicas de seguridad ofensiva y defensiva, orientandose a investigacion autorizada, red-team, analisis de vulnerabilidades y flujos de inteligencia de amenazas (CTI).

El adaptador es una conversion a safetensors de un LoRA GGUF previo del autor sergiogmn, con rango 2 (r=2, lora_alpha=2, escalado 1.0) en precision FP16, que modifica 28 capas (de la 8 a la 35) del modelo base. El repo pesa aproximadamente 0,1 GB y contiene 168 tensores FP16 (84 pares A/B) con 74.375.168 bytes de datos.

Su relevancia actual radica en que demuestra un flujo de conversion GGUF a PEFT funcional para arquitecturas hibridas con atencion lineal y MoE, y en que ofrece un caso de estudio sobre adaptadores de bajo rango con efectos de comportamiento significativos (reduccion de rechazos) sin reentrenar el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre modelo base MoE hibrido Qwen4-35B-A3B |
| Parametros totales | 35B en el modelo base; adaptador: 74.375.168 bytes de tensores FP16 (84 pares A/B) |
| Parametros activos | 3B en el modelo base (MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Adaptador en FP16; el modelo base admite las cuantizaciones propias de Qwen4-35B-A3B (no detalladas en la informacion disponible) |
| Idiomas soportados | no disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT LoRA: `adapter_model.safetensors` + `adapter_config.json`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 2 con `lora_alpha=2` y escalado 1.0, aplicado sobre las capas 8 a 35 (28 capas) del modelo base Qwen4-35B-A3B. Las capas objetivo por bloque son `mlp.experts.down_proj` (parametro apilado de 256 expertos, via PEFT `target_parameters`), `mlp.shared_expert.down_proj`, y `linear_attn.out_proj` en capas de atencion lineal o `self_attn.o_proj` en capas de atencion completa. Esta mezcla de atencion lineal y atencion completa confirma que el modelo base es de arquitectura hibrida, coherente con la familia Qwen4.

La conversion desde GGUF mapea `blk.N.ssm_out` a `linear_attn.out_proj`, `blk.N.attn_output` a `self_attn.o_proj`, `blk.N.ffn_down_shexp` a `shared_expert.down_proj` y `blk.N.ffn_down_exps` a un `ParamWrapper` sobre `experts.down_proj`, con `lora_A` reformado a `[num_experts * r, in_features]` y `lora_B` transpuesto/reformado a `[out_features, r * num_experts]`. Los factores convertidos se verificaron numericamente contra el delta por experto del GGUF (`B_e @ A_e`) y frente a `ParamWrapper.get_delta_weight` de PEFT.

No se dispone de informacion sobre el dataset de entrenamiento, numero de tokens, composicion, ni si se empleo RLHF o DPO. El adaptador deriva del trabajo original de sergiogmn, cuya model card incluye un aviso de investigacion autorizada.

## Capacidades

- Generacion de texto y razonamiento heredados del modelo base Qwen4-35B-A3B.
- Especializacion en ciberseguridad: analisis de vulnerabilidades, red-team, CTI y tareas tecnicas de seguridad ofensiva y defensiva.
- Reduccion intencional del comportamiento de rechazo ante peticiones tecnicas de seguridad (el modelo base mantiene sus capacidades generales).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada (depende del modelo base).
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada (depende del modelo base).
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Analisis de vulnerabilidades en entornos autorizados: el adaptador reduce los rechazos ante peticiones tecnicas de seguridad, lo que permite al analista obtener explicaciones detalladas sobre clases de vulnerabilidad, vectores de ataque y mitigaciones en un entorno controlado.
- Red-team engineering: generacion de hipotesis de ataque, tecnicas de evasion y planes de prueba para ejercicios de seguridad autorizados, aprovechando el comportamiento menos restrictivo del adaptador.
- Flujos de CTI (inteligencia de amenazas): resumen y correlacion de indicadores, TTPs y reportes tecnicos con el contexto largo del modelo base (longitud exacta no disponible).
- Formacion y concienciacion en seguridad: generacion de escenarios de ejemplo y explicaciones tecnicas para equipos defensivos, con la advertencia de no exponer el modelo a usuarios finales no confiables.
- Investigacion academica sobre alineacion y rechazo: el adaptador es un caso de estudio de como un LoRA de rango 2 modifica el comportamiento de rechazo sin reentrenar el modelo base, util para estudiar mecanismos de seguridad en LLMs.
- Integracion en pipelines internos de analisis: al ser un adaptador PEFT ligero (0,1 GB), puede cargarse sobre el modelo base en infraestructura propia para tareas de analisis de codigo y configuraciones de seguridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende del modelo base Qwen4-35B-A3B (35B totales, 3B activos). El adaptador anade solo ~0,1 GB en FP16. Con cuantizacion del modelo base a 4 bits, la VRAM estimada ronda los 20-24 GB; en FP16/BF16, alrededor de 70 GB. No se dispone de cifras oficiales en la informacion proporcionada.
- GPU recomendadas: para el modelo base en precision completa, A100 80GB o H100; con cuantizacion, RTX 4090 (24 GB) o A6000 (48 GB) son opciones plausibles.
- Cabe en consumer GPU: si, con cuantizacion del modelo base (p. ej. RTX 4090 con 4 bits), aunque no hay datos confirmados en la informacion disponible.
- Opciones de despliegue: carga via `transformers` + `peft` (ejemplo en la model card); el modelo base puede servirse con vLLM, llama.cpp u Ollama si se dispone de la version GGUF del adaptador original (sergiogmn/Qwen4-35B-A3B-Cyber-GGUF).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Cyber-LoRA (este) | 35B totales / 3B activos (base) + LoRA r=2 | no disponible | Apache-2.0 | PEFT safetensors | Especializado en ciberseguridad, rechazo reducido |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | no disponible | safetensors | Modelo base sin especializacion; comportamiento de rechazo estandar |
| sergiogmn/Qwen4-35B-A3B-Cyber-GGUF | 35B totales / 3B activos (base) + LoRA r=2 | no disponible | Apache-2.0 | GGUF LoRA | Version original en GGUF del mismo adaptador |

No se dispone de datos de benchmarks para comparar el rendimiento relativo entre estas variantes.

## Limitaciones y advertencias

- El adaptador reduce intencionalmente el comportamiento de rechazo ante peticiones tecnicas de seguridad; no debe desplegarse sin filtros a usuarios finales no confiables.
- Riesgo de alucinacion: heredado del modelo base; no hay evaluaciones especificas del adaptador en la informacion disponible.
- Sesgos conocidos: no disponibles; el entrenamiento del adaptador (dataset, composicion) no esta documentado.
- Limitaciones de contexto e idioma: no disponibles.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el aviso de investigacion autorizada del autor original debe respetarse en el uso de seguridad ofensiva.
- Caveat de produccion: el adaptador requiere cargar el modelo base Qwen4-35B-A3B; el repo del adaptador por si solo no es un modelo ejecutable. La verificacion numerica de la conversion esta documentada, pero no hay pruebas de calidad end-to-end publicadas.
- El adaptador tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion.

## Enlaces

- Hugging Face (este adaptador): https://huggingface.co/JoseCarlosGarcia95/Qwen4-35B-A3B-Cyber-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Adaptador GGUF original: https://huggingface.co/sergiogmn/Qwen4-35B-A3B-Cyber-GGUF
- Archivo GGUF LoRA: https://huggingface.co/sergiogmn/Qwen4-35B-A3B-Cyber-GGUF/blob/main/Qwen4-35B-A3B-Cyber-LoRA.gguf

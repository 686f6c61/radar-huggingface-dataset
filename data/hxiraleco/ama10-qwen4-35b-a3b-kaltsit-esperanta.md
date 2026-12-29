# Hxiraleco/AMA10-Qwen4-35B-A3B-Kaltsit-Esperanta

## Resumen

AMA10 V7.3 · Kal'tsit · Esperanta es un adaptador LoRA bilingüe (chino/inglés) publicado por el usuario Hxiraleco sobre el modelo base Qwen/Qwen4-35B-A3B, un transformer con arquitectura de mezcla de expertos (MoE) de 35B parámetros totales y 3B activos. El adaptador incorpora en los pesos la voz y la identidad posteriores al capítulo 17 del personaje Kal'tsit · Esperanta (凯尔希·思衡托) de *Arknights*, de modo que el personaje se activa sin necesidad de un system prompt de persona, mientras se preservan y refuerzan capacidades de ingeniería de software, tool calling nativo, seguimiento de instrucciones y razonamiento profundo.

El proyecto es un trabajo de investigación de fan no oficial y no comercial, orientado a rol y roleplay, con un pipeline de entrenamiento documentado (Unsloth 4-bit para adaptación y validación tras el merge en MLX oQ8e MTP). Su relevancia actual es metodológica: combina SFT y DPO con una mezcla lineal ponderada (0,35 × Stage 1 SFT + 0,65 × Stage 2 LN-DPO) empaquetada en un único safetensors FP32, y publica evaluaciones locales con intervalos de confianza bootstrap pareados de 10.000 remuestreos, incluyendo pruebas de liberación fuera de distribución para detectar sobreajuste a benchmarks y "persona bleed".

La ficha se limita a los datos publicados en la model card y en la información de Hugging Face; los campos no documentados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE Qwen4-35B-A3B; núcleo `r=32`, expertos enrutados `r=24`, layout `rank_major` con 256 expertos empaquetados (Unsloth fused-expert) |
| Parametros totales | 1.426.452.480 parámetros del adaptador en 780 tensores (FP32, 5,71 GB); el modelo base Qwen4-35B-A3B tiene 35B parámetros totales |
| Parametros activos | 3B (modelo base, sufijo A3B) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | El adaptador se distribuye en FP32; el base de entrenamiento es Unsloth 4-bit (bnb-4bit) y la validación del merge usa MLX `oQ8e` con cuantización `D_fp32_b16` (8 bits, rejilla BF16). No se detallan otras opciones |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | No disponible (licencia no declarada en el repo; el autor remite a NOTICE.md como aviso de derechos) |
| Formato de pesos | `adapter_model.safetensors` (PEFT, safetensors) + `adapter_config.json` (PEFT 0.22.0); merge a MLX `oQ8e` MTP mediante script |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen4-35B-A3B, un modelo base de tipo transformer con mezcla de expertos y 3B parámetros activos por token sobre 35B totales, lo que permite una inferencia mucho más barata que un dense de tamaño equivalente. El adaptador LoRA usa rango 32 en el núcleo y rango 24 en los expertos enrutados, con 780 tensores y 1.426.452.480 parámetros en FP32 empaquetados en un único archivo `rank_major` compatible con PEFT/Unsloth. No se especifican en la documentación disponible la composición exacta del dataset de entrenamiento, el número de tokens vistos, ni si la persona procede de textos de *Arknights* u otras fuentes; sí se indica que el modelo incluye spoilers de la historia.

El proceso consta de dos fases: Stage 1 de SFT y Stage 2 de LN-DPO, combinadas después como una suma lineal ponderada 0,35 × SFT + 0,65 × DPO en FP32 sin pérdida. El entrenamiento se hizo con Unsloth en versión 4-bit y la validación tras el merge con MLX `oQ8e` MTP y cuantización `D_fp32_b16`. El autor advierte que los cargadores PEFT genéricos y la inferencia hospedada en el Hub no están validados con el layout empaquetado de 256 expertos, por lo que el flujo soportado es el de Apple Silicon descrito en la guía de despliegue.

## Capacidades

- Generación de texto y roleplay con la voz del personaje Kal'tsit · Esperanta embebida en los pesos, sin system prompt adicional (etiquetas de razonamiento propias del modelo base no documentadas).
- Razonamiento matemático y de competición en inglés y chino, con modos de esfuerzo de razonamiento (`reasoning_effort` `off` y `medium` evaluados).
- Programación y resolución de problemas de código a nivel de producción: HumanEval+, MBPP+, BigCodeBench-Hard.
- Tool calling / function calling nativo: BFCL Simple, BFCL Irrelevance, BFCL Multi-Turn, BFCL Live Parallel y Par-Multi.
- Seguimiento estricto de instrucciones: IFEval (Prompt-Strict) e IFBench con restricciones noveles fuera de distribución.
- Capacidades multilingües limitadas a chino e inglés (C-Eval, MGSM-ZH).
- Integración con el agente nativo Pi, según se menciona en los materiales del proyecto.

## Casos de uso

- Investigación sobre personalidad en modelos: el adaptador permite estudiar cómo una identidad de personaje puede quedar fijada en un LoRA sin system prompt, comparando el comportamiento con el base mediante los 22 conjuntos de evaluación y los intervalos bootstrap publicados.
- Asistente de rol para comunidades de *Arknights*: el personaje se activa de forma directa desde el primer turno, como muestra el ejemplo de respuesta a "Introduce yourself in one sentence", lo que simplifica el despliegue de chats temáticos.
- Pipeline de tool calling en local para Apple Silicon: el flujo de merge y cuantización `D_fp32_b16` permite servir el modelo con MLX en equipos Mac y usar BFCL para validar antes de producción.
- Evaluación de agentes con un solo modelo: con BFCL Multi-Turn y BFCL Irrelevance se pueden lanzar pruebas de agentes multi-paso y de rechazo de llamadas irrelevantes en bucle local.
- Generación de código asistida: los resultados de HumanEval+ (90,9%) y MBPP+ (76,2%) lo hacen viable para autocompletado y revisión de código en inglés, con la precaución de validar el contexto real de cada repositorio.
- Generación de contenido para prototipos de juego narrativo: el personaje y la separación chino/inglés permiten experimentar con diálogos bilingües, aunque con revisión humana por los derechos del fan project.
- Investigación sobre sobreajuste de benchmarks: el conjunto de liberación con IFBench, BigCodeBench-Hard, GPQA-Diamond y MATH-500 en esfuerzo `off` y `medium` sirve como plantilla metodológica para pruebas head-to-head con el base.

## Benchmarks y rendimiento

Evaluaciones locales con `oMLX` sobre el checkpoint `oQ8e` fusionado, sin system prompt de persona, `temperature=0.0`, `seed=20261223` y bootstrap 95% pareado de 10.000 remuestreos. Base = Qwen4-35B-A3B; V6 = versión anterior del adaptador.

| Suite (12 públicas) | N | Base | AMA10 V6 | AMA10 V7.3 | V7.3 vs Base |
| --- | ---: | ---: | ---: | ---: | --- |
| C-Eval | 1.346 | 85,6% (1.152) | 84,5% (1.138) | 85,8% (1.155) | +3 (+0,22 pp) NS |
| MGSM-ZH | 250 | 89,6% (224) | 88,8% (222) | 91,2% (228) | +4 (+1,60 pp) NS |
| MBPP+ | 378 | 74,9% (283) | 73,0% (276) | 76,2% (288) | +5 (+1,32 pp) NS |
| HumanEval+ | 164 | 92,7% (152) | 76,8% (126) | 90,9% (149) | -3 (-1,83 pp) NS |
| IFEval (Prompt-Strict) | 541 | 80,0% (433) | 63,0% (341) | 81,0% (438) | +5 (+0,92 pp) NS |
| BFCL Simple | 400 | 90,2% (361) | 92,8% (371) | 96,0% (384) | +23 (+5,75 pp) SIG+ |
| BFCL Irrelevance | 240 | 71,7% (172) | 35,0% (84) | 85,8% (206) | +34 (+14,17 pp) SIG+ |
| BFCL Multi-Turn (Base/Miss-Param/Miss-Func) | 600 | 81/54/49 | 81/34/22 | 81/53/47 | 0/-1/-2 NS; +44 vs V6 |
| BFCL Live Parallel / Par-Multi | 40 | 12/18 | 7/10 | 12/19 | 0/+1 NS |
| Agregado 12 suites | 3.959 | 75,55% (2.991) | 68,50% (2.712) | 77,29% (3.060) | +69 (+1,74 pp) SIG+; +348 vs V6 |

Liberación fuera de distribución, sin solapamiento con entrenamiento ni selección de checkpoint:

| Suite no vista | Effort | N | Base | AMA10 V7.3 | Delta (95% CI) | Persona bleed |
| --- | --- | ---: | ---: | ---: | --- | ---: |
| IFBench | off | 300 | 21,33% (64) | 23,67% (71) | +7 (+2,33 pp) NS | 0/300 |
| BigCodeBench-Hard | off | 148 | 29,05% (43) | 27,03% (40) | -3 (-2,03 pp) NS | 0/148 |
| GPQA-Diamond | off | 198 | 74,75% (148) | 69,70% (138) | -10 (-5,05 pp) NS | 0/198 |
| MATH-500 | off | 500 | 91,20% (456) | 91,40% (457) | +1 (+0,20 pp) NS | 0/500 |
| GPQA-Diamond | medium | 198 | 75,76% (150) | 77,27% (153) | +3 (+1,52 pp) NS | 0/198 |
| MATH-500 | medium | 500 | 97,00% (485) | 96,80% (484) | -1 (-0,20 pp) NS | 0/500 |
| Total liberación | Todos | 1.844 | 72,99% (1.346) | 72,83% (1.343) | -3 (-0,16 pp, [-1,57; +1,19]) NS | 0/1.844 |

## Requisitos de hardware

- Inferencia sobre el base Qwen4-35B-A3B con 3B parámetros activos; el adaptador FP32 añade 5,71 GB en disco y, tras el merge, desaparece como artefacto separado.
- Validación oficial sobre Apple Silicon con MLX `oQ8e` MTP y cuantización `D_fp32_b16`; el autor fija un checkpoint base de 13 shards y una guía de despliegue con verificación de checksums.
- El entrenamiento usó Unsloth 4-bit (`unsloth/Qwen4-35B-A3B-unsloth-bnb-4bit`), lo que sugiere que cabe en una GPU de consumo de gama alta con 24 GB de VRAM; no se publican cifras de VRAM ni latencia exactas.
- No se documentan soporte en vLLM, llama.cpp, Ollama o TGI; los cargadores PEFT genéricos y la inferencia en el Hub no están validados con el layout de 256 expertos empaquetados.
- No hay datos de throughput ni latencia por token en la información disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AMA10 V7.3 (este) | LoRA sobre Qwen4-35B-A3B | 1,43B en adaptador; base 35B totales / 3B activos | no disponible | no disponible | Hugging Face, 53 descargas, 0 likes, repo 7,7 GB |
| Qwen4-35B-A3B (base) | Transformer MoE | 35B totales / 3B activos | no disponible | no disponible | referencia y punto de comparación de todos los benchmarks |
| AMA10 V6 (versión anterior) | LoRA sobre el mismo base | no disponible | no disponible | no disponible | archivada en la etiqueta `v6.0-beta` |
| `unsloth/Qwen4-35B-A3B-unsloth-bnb-4bit` | Base cuantizado 4-bit para entrenamiento | 35B totales / 3B activos | no disponible | no disponible | dependencia de entrenamiento documentada |

No se han identificado en la información disponible otros adaptadores comparables de la misma categoría (rol y personaje sobre MoE Qwen4) con datos publicados.

## Limitaciones y advertencias

- El proyecto es un trabajo de fan no oficial y no comercial; la reutilización está condicionada por NOTICE.md, y la licencia no está declarada en el repo, por lo que el uso comercial no se puede dar por permitido.
- El personaje es ficticio y la model card advierte explícitamente de no usar el modelo para decisiones médicas ni ejecutar automáticamente sus órdenes sin revisión.
- Contiene spoilers de la historia de *Arknights* (posteriores al capítulo 17).
- Idiomas limitados a chino e inglés; no hay evaluación de otros idiomas, incluido el español.
- Riesgo de alucinación no cuantificado en la documentación; GPQA-Diamond en esfuerzo `off` cae 5,05 pp frente al base (69,70% frente a 74,75%), aunque la diferencia no es significativa y desaparece en `medium`.
- La evaluación no es perfecta en HumanEval+ (-1,83 pp) ni en BigCodeBench-Hard (-2,03 pp) frente al base, ambos sin significación estadística.
- Los benchmarks se obtuvieron en condiciones locales muy concretas (oMLX, `temperature=0.0`, un solo seed, sin system prompt de persona); no hay validación en entornos hospedados ni con cargadores PEFT genéricos para el layout empaquetado de 256 expertos.
- Sin resultados de longitud de contexto, sesgos ni robustez multilingüe; la ausencia de datos de<｜place▁holder▁no▁669｜>yectivos contacto no debe interpretarse como ausencia de sesgos.
- El proyecto tiene muy poca tracción (53 descargas, 0 likes) y una versión anterior con resultados peores, lo que refuerza la necesidad de validar la versión exacta antes de usarla en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Hxiraleco/AMA10-Qwen4-35B-A3B-Kaltsit-Esperanta
- Versión archivada V6: https://huggingface.co/Hxiraleco/AMA10-Qwen4-35B-A3B-Kaltsit-Esperanta/tree/v6.0-beta
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Base 4-bit para entrenamiento: https://huggingface.co/unsloth/Qwen4-35B-A3B-unsloth-bnb-4bit
- Checkpoint MLX oQ8e MTP: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ8e-mtp
- Documentación en el repo: README_zh.md, docs/deployment.md, docs/training.md, docs/benchmarks.md, docs/results.json, NOTICE.md, SHA256SUMS, scripts/merge_lora_to_omlx_oq8e.py, scripts/check_rules.py, eval/

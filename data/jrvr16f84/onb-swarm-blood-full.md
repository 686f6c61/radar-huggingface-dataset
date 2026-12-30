# jrvr16f84/onb-swarm-blood-full

## Resumen

`jrvr16f84/onb-swarm-blood-full` es un adaptador LoRA PEFT para el modelo base `Qwen/Qwen2.5-Coder-1.5B-Instruct`, entrenado por el usuario jrvr16f84 dentro del proyecto `onb-swarm` (EXP-010) para la generación de código en el lenguaje Blood `v0.0.25`, un lenguaje de nueva creación (diciembre de 2026) del que el modelo base no tiene exposición previa en preentrenamiento.

El adaptador aplica LoRA de rango 64 sobre las 28 capas del Transformer (196 módulos objetivo: proyecciones de atención y MLP), con 73.859.072 parámetros entrenables, y ocupa 295.488.936 bytes en `adapter_model.safetensors`. No incluye los pesos del modelo base, la implementación del compilador Blood ni los datos de entrenamiento.

Su relevancia radica en que demuestra la adaptación de un modelo de 1,5B a un lenguaje desconocido mediante CPT y SFT sobre tareas verificadas, y en que reporta resultados de test sellado (n=102) que mejoran sustancialmente cuando se combinan con un bucle determinista de reparación (`blood_autofix`, `BloodSymbolIndex`, `BloodOracle`) del propio proyecto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal con adaptador LoRA (PEFT) sobre Qwen2.5-Coder-1.5B-Instruct |
| Parámetros totales | no disponible (modelo base 1.5B; adaptador 73.859.072 parámetros entrenables) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible para el adaptador; entrenamiento con longitud máxima de secuencia 4.096 tokens |
| Tipos de cuantización | no disponible (pesos LoRA en float32 con base en fp16) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT LoRA); ficheros `adapter_model.safetensors`, `adapter_config.json`, `manifest.json`, `bundle_manifest.json`, `SHA256SUMS` |

## Arquitectura y entrenamiento

El adaptador se aplica sobre el modelo base Qwen2.5-Coder-1.5B-Instruct (Transformer causal, Apache-2.0) con configuración LoRA `r=64`, `alpha=128`, `dropout=0.05` y `task_type=CAUSAL_LM`. Se entrenan todas las capas (0 a 27, sin prefijo congelado) y 196 módulos objetivo: `self_attn.{q,k,v,o}_proj` y `mlp.{gate,up,down}_proj`. El adaptador parte de un warm start (EXP-010 Phase 2 Stage-B) y la Fase 3b incluye `stage_rich_sft`.

El entrenamiento se realizó sobre Blood `v0.0.25` (commit upstream `427981f4d5a53da52eaa1f70b75170bd23c2de46`, 2026-12-26, licencia MIT), con particiones disjuntas por paquetes: `train_tasks_v2` con 5.828 tareas (5.567 verificadas), `train_syntax_cpt` con 2,40M tokens, `dev` con 40 tareas y 2 paquetes, y `test` sellado con 102 tareas y 7 paquetes (87 solo compilación y 15 compilación+test). La Fase 2 realizó CPT de 2 épocas más SFT de 1 época sobre tareas verificadas; la Fase 3b añadió un refresco de 1 época de `std.*` (1.120.795 tokens) y SFT de contexto enriquecido de 1 época (1.500 filas, 5.105.404 tokens, enmascarado de pérdida solo en objetivo, secuencia máxima 4.096). No hubo entrenamiento ni ajuste sobre el test sellado.

## Capacidades

- Generación de texto y código en el lenguaje Blood `v0.0.25` para el que fue entrenado.
- Generación de código orientada a compilación contra el compilador Blood fijado (binario SHA256 `1b4f8035…92de`).
- Integración en bucle de reparación determinista mediante `blood_symbol_index`, `blood_autofix` y `blood_oracle` (hasta 3 reintentos).
- Soporte de carga estándar mediante PEFT y `transformers` (`PeftModel.from_pretrained`).
- Razonamiento y código generales heredados del modelo base Qwen2.5-Coder-1.5B-Instruct (no documentado de forma específica en la model card).
- Tool calling, agentes, capacidades multilingües o modo de razonamiento explícito: no disponibles en la información proporcionada.

## Casos de uso

- Generación de código en Blood en un bucle de compilación: el adaptador produce candidatos que se pasan al compilador Blood `v0.0.25` y, si fallan, al bucle `blood_autofix` + `BloodSymbolIndex` + `BloodOracle` (hasta 3 reintentos) para reparar errores de compilación. Apropiado porque el adaptador y el bucle están diseñados conjuntamente y reportan 29/102 compilaciones correctas en test sellado.
- Evaluación comparativa de la adaptación a lenguajes desconocidos: usar el adaptador como referencia experimental (variant `full`) frente a variantes `fork` o al base sin adaptar, con la misma métrica de compilación y test (n=102).
- Investigación en adaptación de parámetros eficiente (PEFT) para lenguajes de dominio: el bundle documenta exactamente los módulos objetivo, el rango y los hiperparámetros para reproducir el CPT y el SFT con particiones disjuntas.
- Integración en CI/CD de generación/reparación de código Blood: los scripts deterministas del proyecto (`blood_oracle.py`, `blood_autofix.py`, `blood_symbol_index.py`) permiten inserir el adaptador en un pipeline que compile y repare artefactos automáticamente.
- Estudio de reparación simbólica guiada: aprovechar los índices de símbolos (190 bloques inyectados en 76,0% de reintentos, Hit@8 31/31) para analizar cómo las sugerencias deterministas afectan a la tasa de compilación del modelo.
- Prototipado local en hardware limitado: al ser un adaptador LoRA de 295 MB sobre un modelo de 1,5B, permite experimentar con generación de código en entornos sin GPUs de gran tamaño (por ejemplo, con pesos en fp16 sobre tarjetas de 16 GB o cuantización del base si se aplica externamente).

## Benchmarks y rendimiento

Resultados de test sellado congelados (n=102, T4×2, 3,486 h, Modal $0,00):

| Etapa | Pase completo (1,00) | Compilación ≥0,60 | Compilación+test correctos (de 15) | Compilación+test pases (de 15) |
|---|---:|---:|---:|---:|
| rich_single (solo adaptador) | 12/102 (11,8%) | 13/102 (12,8%) | 2/15 | 1/15 |
| + blood_autofix (0 tokens LLM) | 12/102 (11,8%) | 13/102 (12,8%) | 2/15 | 1/15 |
| final (+autofix + SymbolIndex + BloodOracle ≤3 reintentos) | 25/102 (24,5%) | 29/102 (28,4%) | 6/15 | 2/15 |

Pruebas pareadas (McNemar exacto): final frente a single obtiene 25 frente a 12 pases (`p = 0,000244141`) y 29 frente a 13 compilaciones (`p = 3,05176e-05`); final frente a base best (+autofix, sin reintentos LLM) obtiene 25 frente a 8 pases (`p = 0,00332689`) y 29 frente a 9 compilaciones (`p = 0,00119324`). El adaptador en una sola pasada no es significativamente mejor que el base (`p = 0,503445` en pases y `p = 0,523467` en compilación). `full` frente a `fork` final: 25 frente a 18 pases (`p = 0,229523`) y 29 frente a 22 compilaciones (`p = 0,264931`), no significativo a n=102. Referencia base: 8/102 (7,8%) pases y 9/102 compilaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el adaptador LoRA ocupa ~295 MB y el base Qwen2.5-Coder-1.5B-Instruct en fp16 requiere del orden de 3-4 GB, pero la model card no detalla requisitos de memoria.
- GPU utilizadas en la evaluación: 2× NVIDIA T4 (3,486 h en Modal).
- Compatibilidad con GPU de consumo: no documentada; no se indica si cabe en tarjetas concretas.
- Opciones de despliegue: PEFT + `transformers` (`PeftModel.from_pretrained`) es el método documentado; no se indican despliegues con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles; solo se reporta el tiempo total de evaluación (3,486 h en T4×2 para 102 tareas).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Resultado (test sellado n=102) | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| onb-swarm-blood-full (este adaptador sobre Qwen2.5-Coder-1.5B) | adaptador 73,86M; base 1,5B | no disponible (entrenamiento 4.096) | 25/102 pases final, 29/102 compilación final | Apache-2.0 | Hugging Face (`jrvr16f84/onb-swarm-blood-full`) |
| onb-swarm-blood-fork (`full` vs `fork`) | no disponible | no disponible | 18/102 pases, 22/102 compilación | no disponible | referenciado en la model card |
| Qwen2.5-Coder-1.5B-Instruct base (con autofix, sin reintentos LLM) | 1,5B | no disponible | 8/102 pases, 9/102 compilación | Apache-2.0 | Hugging Face (`Qwen/Qwen2.5-Coder-1.5B-Instruct`) |
| Qwen2.5-Coder-1.5B-Instruct base sin autofix | 1,5B | no disponible | 8/102 pases, 9/102 compilación (referencia base) | Apache-2.0 | Hugging Face (`Qwen/Qwen2.5-Coder-1.5B-Instruct`) |

No se han encontrado modelos comparables externos para el lenguaje Blood `v0.0.25` en la información proporcionada.

## Limitaciones y advertencias

- El adaptador no incluye los pesos del modelo base; es necesario descargar `Qwen/Qwen2.5-Coder-1.5B-Instruct` por separado.
- Tampoco incluye el compilador Blood fijado ni los datos de entrenamiento o el test sellado; el uso completo requiere el repositorio `onb-swarm` y el binario Blood `v0.0.25`.
- Las mejoras reportadas en el test sellado se obtienen principalmente con el bucle determinista de reparación, no con el adaptador en una sola pasada (`p = 0,503445` frente al base).
- La comparación `full` frente a `fork` no es estadísticamente significativa a n=102 y la profundidad de capas está confundida con el doble de parámetros entrenables.
- Riesgo de alucinación y sesgos: no se reportan análisis específicos; al ser un LoRA sobre Qwen2.5-Coder-1.5B, hereda los sesgos y la tendencia a la alucinación del base.
- Idiomas soportados: no disponible; la model card no documenta cobertura multilingüe.
- Licencia Apache-2.0 para el adaptador y el código del repositorio; se incluyen avisos de terceros (Qwen, Blood MIT y onb-swarm) en `THIRD_PARTY_NOTICES.md`.
- Uso en producción: los resultados provienen de un único test sellado con n=102; no hay datos de latencia, throughput ni estabilidad en producción.

## Enlaces

- Hugging Face: https://huggingface.co/jrvr16f84/onb-swarm-blood-full
- Repositorio del proyecto: https://github.com/jrvrc/onb-swarm
- `blood_oracle.py`: https://github.com/jrvrc/onb-swarm/blob/main/src/onb_swarm/blood_oracle.py
- `blood_autofix.py`: https://github.com/jrvrc/onb-swarm/blob/main/src/onb_swarm/blood_autofix.py
- `blood_symbol_index.py`: https://github.com/jrvrc/onb-swarm/blob/main/src/onb_swarm/blood_symbol_index.py
- Informe final de test (referenciado en la model card): `experiments/blood_swarm/artifacts/final_test_report.md`

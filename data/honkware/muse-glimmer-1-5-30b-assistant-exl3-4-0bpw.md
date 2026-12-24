# Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-4.0bpw

## Resumen

Muse-Glimmer-1.5-30B-assistant-exl3-4.0bpw es una cuantizacion en formato EXL3 a 4,0 bits por peso (bpw) del modelo `meta-models/Muse-Glimmer-1.5-30B-assistant`, publicada por Honkware. No es un modelo autonomo: se trata de un **borrador (drafter) de decodificacion especulativa DFlash-2** disenado para acelerar la inferencia de la familia Muse-Glimmer 1.5 30B assistant dentro de ExLlamaV3 (>= 1.7.5) o TabbyAPI. El modelo base presenta un total de 853.725.440 parametros segun los metadatos del Hub, aunque el nombre de familia indica un modelo de ~30B; el borrador cuantizado ocupa 1,6 GB (repo de 3,4 GB).

La relevancia de esta publicacion radica en su eficiencia: el borrador alcanza 148,09 tok/s frente a 51,88 tok/s sin drafter, un factor de 1,16x sobre BF16 en una RTX 4090, con tasas de aceptacion (tau) de 4,113 en modo greedy y 3,824 con temperatura 0,6. La cuantizacion se realizo con la herramienta `pack-llama` usando calibracion con mezcla 50/50 (202.752 tokens), Hessianas OAS exact-masked acopladas al target y escalado de salida YAQA `hout_diag`. La licencia heredada del modelo base es Apache-2.0, sin restricciones adicionales por la cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash2DraftModel (borrador de decodificacion especulativa, 5 capas, block_size=16); modelo base Qwen3 |
| Parametros totales | 853.725.440 (metadatos del Hub); 30B indicados en el nombre del base |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 a 4,0 bpw con codebook `mul1` (receta: k/v=6, fc/q/o=5, down=4, up/gate=3.5, conv 16-bit) |
| Idiomas soportados | no disponibles |
| Licencia | Apache-2.0 (heredada del modelo base) |
| Formato de pesos | safetensors en formato EXL3 (libreria exllamav3) |

## Arquitectura y entrenamiento

El artefacto es una cuantizacion del borrador DFlash-2 del modelo assistant Muse-Glimmer 1.5 30B. La arquitectura del borrador es `DFlash2DraftModel`, compuesta por 5 capas con un bloque de decodificacion especulativa de `block_size=16`. El modelo base pertenece a la familia Qwen3. El borrador no genera contenido final: propone tokens que el modelo objetivo (target) verifica, de modo que ambos deben cargarse con el mismo tokenizador y en el mismo backend.

La cuantizacion se aplico con `pack-llama` sobre EXL3 1.7.5, usando una calibracion 50/50 de 202.752 tokens, Hessianas de entrada OAS exact-masked acopladas al modelo objetivo y escalado de salida diferenciable `hout_diag` con la opcion `--out_scales yaqa`. El resultado es un borrador de 1,6 GB que se combina con cualquier cuantizacion Muse-Glimmer-1.5-30B de la coleccion Base SC o Uncensored SC. No se detalla en la informacion disponible el proceso de entrenamiento del borrador original (datos, RLHF, etc.).

## Capacidades

- Decodificacion especulativa: genera borradores de tokens para el modelo objetivo Muse-Glimmer-1.5-30B, con tasas de aceptacion tau de 4,113 (greedy) y 3,824 (temperatura 0,6).
- Aceleracion de inferencia: hasta 148,09 tok/s en RTX 4090, frente a 51,88 tok/s sin drafter (2,85x de mejora frente al baseline sin drafter).
- Integracion con motores compatibles con EXL3: se carga como `draft_model` en TabbyAPI o junto al target en ExLlamaV3 >= 1.7.5.
- Cuantizacion ligera en memoria: 1,6 GB en disco y en VRAM, lo que permite complementar el modelo objetivo sin agotar la memoria de GPU.
- Funcionalidad en modo greedy y con temperatura (t=0,6): tasas de aceptacion constantes entre 3,8 y 4,1.
- Capacidades generativas del modelo base (razonamiento, codigo, matematicas, etc.): no detalladas en la documentacion de este artefacto; deben consultarse en la model card del base.

## Casos de uso

- Servicio de chat de baja latencia en produccion: junto a un target EXL3 de la coleccion Base SC, el drafter reduce la latencia de generacion en un factor cercano a 3x frente a la inferencia sin decodificacion especulativa.
- Despliegue en una sola RTX 4090 (24 GB): el borrador ocupa 1,6 GB, dejando espacio suficiente para el target cuantizado en la misma GPU, lo que permite acelerar sin escalar a hardware de datacenter.
- Generacion de codigo en pipelines de CI/CD: con el target Muse-Glimmer-1.5-30B, el drafter acelera tareas de completado y revision de codigo donde la latencia de respuesta es critica.
- Razonamiento multi-paso con presupuestos de latencia estrictos: el borrador mantiene tau > 3,8 incluso a temperatura 0,6, adecuado para tareas de agente con muchas generaciones secuenciales.
- Aplicaciones de chat interactivo con streaming: la mejora de throughput (148,09 tok/s frente a 51,88) se traduce en una tasa de tokens por segundo mas alta por usuario.
- Experimentacion en investigacion: banco de pruebas para evaluar decodificacion especulativa con EXL3 y comparar variantes de cuantizacion del drafter (3,0, 4,0, 6,0 y 8,0 bpw) en un mismo entorno.

## Benchmarks y rendimiento

Los unicos datos publicados son el rendimiento del borrador medido sobre 1x RTX 4090 (24 GB) con el target `Honkware/Muse-Glimmer-1.5-30B-exl3-4.0bpw` y una suite de 50 prompts multidominio (12.800 tokens por modo: codigo, matematicas, razonamiento, chat y estructurado). No hay resultados de MMLU, HumanEval, GSM8K ni similares en la informacion disponible.

| Version del drafter | Tamano | tau (greedy) | tau (t=0,6) | tok/s | vs BF16 | Estado |
|---|---:|---:|---:|---:|---:|---|
| 3,0 bpw | 1,3 GB | 4,122 | 3,792 | 146,55 | 1,15x | disponible |
| 4,0 bpw | 1,6 GB | 4,113 | 3,824 | 148,09 | 1,16x | este repo |
| 6,0 bpw | 2,2 GB | 4,125 | 3,837 | 145,71 | 1,14x | disponible |
| 8,0 bpw | 2,8 GB | 4,118 | 3,827 | 141,08 | 1,11x | disponible |
| BF16 | 5,2 GB | 4,118 | 3,824 | 127,43 | 1,00x | disponible |

Baseline sin drafter: 51,88 tok/s en greedy y 52,23 tok/s a t=0,6. El 4,0 bpw es la variante con mayor throughput (148,09 tok/s), aunque las diferencias entre cuantizaciones son pequenas (1,11x-1,16x sobre BF16) y las tasas de aceptacion son practicamente identicas.

## Requisitos de hardware

- VRAM del drafter: 1,6 GB a 4,0 bpw (3,0 bpw usa 1,3 GB; 8,0 bpw, 2,8 GB).
- VRAM total: debe sumarse la del modelo objetivo; no se especifica la huella del target en la informacion disponible.
- GPU recomendada: 1x RTX 4090 (24 GB) es el entorno de referencia de los benchmarks; no se publican pruebas en A100, H100 ni otras GPU.
- Compatibilidad con consumer GPU: si, el borrador cabe en cualquier GPU con al menos ~2 GB libres, pero el target Muse-Glimmer-1.5-30B determina el requisito real de memoria.
- Motores de despliegue: ExLlamaV3 >= 1.7.5 y TabbyAPI (campo `draft_model`); no hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI.
- Throughput de referencia: 148,09 tok/s con el target exl3-4.0bpw en RTX 4090; sin drafter, 51,88 tok/s.
- Descarga: 3,4 GB de repositorio, descargable mediante `huggingface_hub` (`hf download`).

## Comparativa con modelos similares

| Modelo | Tamano | bpw | tau (greedy) | tau (t=0,6) | tok/s | Licencia |
|---|---:|---:|---:|---:|---:|---|
| Muse-Glimmer-1.5-30B-assistant-exl3-3.0bpw | 1,3 GB | 3,0 | 4,122 | 3,792 | 146,55 | Apache-2.0 |
| Muse-Glimmer-1.5-30B-assistant-exl3-4.0bpw | 1,6 GB | 4,0 | 4,113 | 3,824 | 148,09 | Apache-2.0 |
| Muse-Glimmer-1.5-30B-assistant-exl3-6.0bpw | 2,2 GB | 6,0 | 4,125 | 3,837 | 145,71 | Apache-2.0 |
| Muse-Glimmer-1.5-30B-assistant-exl3-8.0bpw | 2,8 GB | 8,0 | 4,118 | 3,827 | 141,08 | Apache-2.0 |
| Muse-Glimmer-1.5-30B-assistant (BF16) | 5,2 GB | 16 | 4,118 | 3,824 | 127,43 | Apache-2.0 |

No se dispone de datos de otros drafters de otras familias (por ejemplo, Eagle o Medusa para otros modelos) en la informacion disponible.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere siempre un modelo objetivo Muse-Glimmer-1.5-30B compatible y la misma version de ExLlamaV3 (>= 1.7.5).
- Compatibilidad limitada de motores: solo ExLlamaV3 y TabbyAPI; no funciona con llama.cpp, Ollama, vLLM ni TGI.
- Los benchmarks se midieron en una unica configuracion (RTX 4090, target 4.0 bpw, suite de 50 prompts); el rendimiento en otras GPU, targets o dominios puede diferir.
- La mejora sobre BF16 es moderada (1,16x); la ganancia real frente a no usar drafter (2,85x) depende del target y del hardware.
- No se detallan sesgos, riesgos de alucinacion ni limitaciones idiomaticas del modelo base en esta model card; deben consultarse en la documentacion del repositorio upstream.
- La licencia Apache-2.0 se hereda del base y la cuantizacion no anade restricciones, pero cualquier uso en produccion debe revisar los terminos y la documentacion de seguridad del modelo base.
- No hay informacion sobre el context length ni los idiomas soportados en esta ficha; deben verificarse en el repositorio del modelo base.
- El archivo se actualizo el 2026-12-23 y el modelo base es reciente (diciembre de 2026); el ecosistema de herramientas compatibles puede estar en evolucion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-4.0bpw
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- Herramienta de cuantizacion pack-llama: https://github.com/Honkware/pack-llama
- Coleccion Base SC: https://huggingface.co/collections/Honkware/muse-glimmer-15-30b-exl3-sc-6b273f9fa3e4fc79afbf9046
- Coleccion Uncensored SC: https://huggingface.co/collections/Honkware/muse-glimmer-15-30b-uncensored-exl3-sc-6b273fa211a248fd09b9e3ba
- Variante 3,0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-3.0bpw
- Variante 6,0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-6.0bpw
- Variante 8,0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-8.0bpw

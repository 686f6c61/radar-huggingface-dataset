# karwin7664/AX-NemoChonk-Flash-422B-Pruned-FITQ

## Resumen

AX-NemoChonk-Flash-422B-Pruned-FITQ es una cuantizacion mixta de precision FITQ 1.0 del checkpoint `mistralai/NemoChonk-Flash-422B-A24B-Preview`, un modelo de mezcla de expertos (MoE) de Mistral AI. El autor, karwin7664, aplica un pipeline de dos etapas: primero una poda de anchura de neuronas muertas en 16 subcapas MoE tempranas (capas L05 a L40), y despues una cuantizacion trellis de precision mixta con un presupuesto de 3,35 bits por peso (bpw).

El resultado es un artefacto de 150,3 GB distribuido en 29 shards, con 39.544 tensores logicos verificados y sin tensores por debajo de 3 bits en los expertos enrutados. El modelo esta disenado para ejecutarse con el motor CUDAXceed (arquitectura `mistral5`), un ecosistema de inferencia propio del autor con forks para Ampere, Volta, Turing, Hopper, Ada y Blackwell.

La relevancia de esta ficha radica en que muestra una tecnica de compresion agresiva (de un MoE de 422B a un artefacto de ~150 GB) manteniendo las capas densas en BF16 antes de cuantizar y protegiendo `lm_head` y `mixer` a 8 bits. No obstante, se trata de un artefacto experimental con licencia "other", sin benchmarks publicados y con dependencia de un motor de inferencia no estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con atencion densa y linear attention; motor `mistral5` |
| Parametros totales | 422B (modelo base); tras poda de anchura, no disponible |
| Parametros activos | 24B (segun el nombre del modelo base: A24B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FITQ 1.0 trellis: `t6` (6 bits), `plain8` (8 bits), `int8row`, `t4`, `t3p5`, `t3`, `exact`; sin tensores `t2` ni `t2p5` |
| Idiomas soportados | en, ko, zh, ja |
| Licencia | other |
| Formato de pesos | Shards de 150,3 GB en 29 ficheros; formato especifico FITQ/CUDAXceed (no disponible en detalle) |

## Arquitectura y entrenamiento

El modelo base es un MoE de Mistral AI con 422B parametros totales y 24B activos, que combina capas de atencion densa, linear attention, MLP y expertos compartidos. El artefacto derivado aplica dos transformaciones:

1. **Poda de anchura por neuronas muertas**: elimina neuronas inactivas en 16 subcapas MoE tempranas (L05 a L40), reduciendo anchuras alineadas a 128 desde 7168 nativas hasta rangos de 1792 a 7040. Las capas lineales densas se mantienen intactas en BF16 antes de la cuantizacion. Se verifico con un self-test MXFP4 round-trip en `L5.E0.w2` con `max_abs_err = 0.000000e+00` y `cal_rel_l2 = 0.0`.

2. **Cuantizacion FITQ 1.0 de precision mixta**: ejecutada con `fitq v1.0.2` y los parametros `--bpw 3.35 --prefer-speed --cards 2 --vision omit --mtp omit --quality fast`. Las proyecciones de atencion densa, linear attention, MLP y expertos compartidos se preservan a `t6` (6 bits trellis); `lm_head` y `mixer` se protegen a `plain8` (con proxy LDLQ de `5.497e-06` en `lm_head`); 48 tensores pequenos de atencion/indexer se promueven automaticamente a `exact` (+0,121 GB); `tok_embeddings.weight` se almacena como `int8row`; y los expertos MoE enrutados se reparten entre `t4`, `t3p5` y `t3`.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, ni si hubo RLHF o DPO en el modelo base. La verificacion con `python -m fitq.verify --write-sha256` reporto PASS con 0 re-ejecuciones por truncamiento en las 52 capas.

## Capacidades

- Generacion de texto en ingles, coreano, chino y japones.
- Razonamiento y matemati cas (heredados del modelo base; sin benchmarks publicados que lo confirmen).
- Generacion de codigo (no verificado en la informacion disponible).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multimodales: no disponibles; la cuantizacion se ejecuto con `--vision omit`, por lo que la torre de vision fue omitida.
- Modo de razonamiento con etiquetas think: no disponible en la informacion proporcionada.
- Capacidades multilingues limitadas a los cuatro idiomas declarados (en, ko, zh, ja).

## Casos de uso

- **Inferencia de un MoE de gran escala en hardware limitado**: el artefacto de 150,3 GB permite cargar un modelo de 422B parametros totales en configuraciones multi-GPU que no soportarian los pesos en BF16 (que rondarian los 800 GB), gracias a la cuantizacion a 3,35 bpw y a la poda de anchura.
- **Despliegue en clústeres Ampere u Hopper con CUDAXceed**: el ecosistema de motores del autor incluye forks nativos para A100, H100, H200 y GH200 (`sm_80/86`, `sm_90a`), lo que facilita ejecutar el modelo en infraestructura de datacenter existente.
- **Investigacion sobre cuantizacion trellis de precision mixta**: el artefacto sirve como caso de estudio reproducible de FITQ 1.0, con verificacion SHA-256 y receipts de error por tensor, util para validar tecnicas de compresion en MoE.
- **Prototipado multilingue en ingles, coreano, chino y japones**: el modelo cubre cuatro idiomas, adecuado para pruebas de generacion de texto en esos mercados antes de pasar a un modelo con benchmarks publicados.
- **Evaluacion de poda de neuronas muertas en MoE**: la reduccion de anchuras de 7168 a 1792-7040 en 16 subcapas tempranas permite estudiar el impacto de la poda estructural en calidad, siempre que se disponga de un conjunto de evaluacion propio.
- **Integracion en pipelines de investigacion con motores CUDAXceed**: para equipos que ya usan los repositorios del autor (AmpereXceed, HopperXceed, etc.), el modelo se integra directamente sin conversiones adicionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: el repo ocupa 150,3 GB en disco; en inferencia se requiere al menos esa cantidad de VRAM mas overhead de activaciones y KV cache, por lo que se necesitan configuraciones multi-GPU (por ejemplo, 2x H100 80GB o 4x A100 80GB). No se dispone de cifras exactas de VRAM pico.
- **GPU recomendadas**: el ecosistema CUDAXceed declara soporte nativo para Ampere (A100, CMP 170HX, RTX 30), Volta (V100, Titan V), Turing (Quadro RTX 6000/8000, 2080 Ti, T4), Hopper (H100 SXM5, H100 PCIe, H100 NVL, H200, GH200), Ada (RTX 40, L40S, RTX 6000 Ada) y Blackwell (B200, B300 Ultra, RTX PRO 6000, RTX 50, DGX Spark).
- **Consumer GPU**: no cabe en una GPU de consumo individual por el tamano del artefacto (150,3 GB); requeriria varias RTX 4090 (24 GB cada una) o similar, con al menos 7 unidades solo para pesos, sin contar overhead.
- **Opciones de despliegue**: el modelo esta construido para CUDAXceed y sus forks (AmpereXceed, VoltaXceed, TuringXceed, HopperXceed, AdaXceed, BlackwellXceed). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI. El autor ofrece despliegue 1-click en Vast.ai y RunPod.
- **Latencia y throughput**: no disponibles. El flag `--prefer-speed` sugiere que la cuantizacion prioriza velocidad sobre calidad, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| AX-NemoChonk-Flash-422B-Pruned-FITQ | 422B totales / 24B activos (base) | no disponible | other | Hugging Face, 103 descargas | Cuantizacion FITQ 1.0, motor CUDAXceed |
| mistralai/NemoChonk-Flash-422B-A24B-Preview | 422B totales / 24B activos | no disponible | no disponible | Hugging Face (modelo base) | Checkpoint original sin cuantizar |
| Otros MoE de gran escala (p. ej. Mixtral, DeepSeek) | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- **Licencia "other"**: no se especifican los terminos exactos; es imprescindible revisar la licencia del modelo base (`mistralai/NemoChonk-Flash-422B-A24B-Preview`) antes de cualquier uso comercial.
- **Sin benchmarks publicados**: no hay evidencia cuantitativa de la calidad tras la poda y la cuantizacion; el impacto en rendimiento es desconocido.
- **Dependencia de un motor no estandar**: el modelo requiere CUDAXceed o sus forks, lo que limita la portabilidad frente a vLLM, llama.cpp o TGI.
- **Vision omitida**: la cuantizacion se ejecuto con `--vision omit`, por lo que el modelo no conserva capacidades multimodales.
- **MTP omitido**: el flag `--mtp omit` indica que no se incluye multi-token prediction, lo que puede afectar a la velocidad de decodificacion especulativa.
- **Idiomas limitados**: solo ingles, coreano, chino y japones; no se declara soporte para castellano.
- **Riesgo de alucinacion**: inherente a los modelos de lenguaje; sin evaluaciones publicadas no se puede acotar.
- **Sesgos**: no se documentan sesgos conocidos en la informacion disponible.
- **Tamano del artefacto**: 150,3 GB requieren infraestructura multi-GPU; no es desplegable en entornos de consumo.
- **Fecha de creacion futura**: el repo indica creacion en 2026-12-25, lo que sugiere que la informacion puede estar incompleta o ser preliminar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/karwin7664/AX-NemoChonk-Flash-422B-Pruned-FITQ
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Repositorio CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Simulador y setup de GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Perfil en X: https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
- Plantilla en Vast.ai: https://cloud.vast.ai/create/?template_id=f6573c917af02626ce43018beaf2dbfd&ref_id=901170&hf_model_id=karwin7664%2FAX-NemoChonk-Flash-422B-Pruned-FITQ
- RunPod: https://runpod.io?ref=f5b5tjov
- Template y hardware gate: https://github.com/wjsghk7664/cudaxceed-cloud
- AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- TuringXceed: https://github.com/wjsghk7664/TuringXceed
- HopperXceed: https://github.com/wjsghk7664/HopperXceed
- AdaXceed: https://github.com/wjsghk7664/AdaXceed
- BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- fitq-Volta (herramienta de cuantizacion): https://github.com/wjsghk7664/fitq-Volta

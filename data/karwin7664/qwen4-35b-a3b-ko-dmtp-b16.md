# karwin7664/Qwen4-35B-A3B-KO-DMTP-B16

## Resumen

`Qwen4-35B-A3B-KO-DMTP-B16` es un modelo borrador (drafter) de decodificación especulativa del tipo DMTP (Diffusion-MTP), destilado de forma personalizada por el usuario karwin7664 para acelerar la inferencia de `Qwen4-35B-A3B` en el motor AmpereXceed. No es un modelo generativo de propósito general: es un componente auxiliar de 5 capas que propone continuaciones en paralelo con un `block_size = 16` y una condición `T1`, que el modelo objetivo valida después de forma sin pérdida.

El drafter se apoya en el modelo base `Qwen4-35B-A3B` y en la iteración previa `Qwen4-35B-A3B-KO-DMTP-v4` (con `B = 8`), y amplía la ventana de propuesta hasta las 16 posiciones (`A`, `T1`, `14 × MASK`), fusionando la propuesta `T1` nativa del MTP y el estado oculto post-norm (`h_MTP`) en un proceso de denoising paralelo para `T2..T15`. El autor reporta una aceleración del 16-35 % en muestreo estocástico (`T = 0.7`) sin pérdida, con 370,8 tok/s en prosa en inglés y 698,3 tok/s en código en inglés sobre `2× A100-SXM4-80GB`.

Es relevante ahora porque el repositorio es pequeño (0,8 GB, 84 tensores en BF16) y se publica bajo licencia Apache 2.0, de modo que puede desplegarse como pieza separada de un stack de inferencia para `Qwen4-35B-A3B` sin redistribuir el modelo principal. El alcance declarado es bilingüe coreano-inglés, lo que encaja con el sufijo `KO` del nombre.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Drafter DMTP (Diffusion-MTP) de 5 capas, condicionado por `T1`, sobre block diffusion con `block_size = 16` |
| Parámetros totales | 403.551.488 (metadatos del Hub); 84 tensores BF16, 807 MB |
| Parámetros activos | no disponible (no se especifica ratio MoE en la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (los pesos se publican en BF16) |
| Idiomas soportados | coreano (`ko`) e inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Dimensión del modelo (`H`) | 2048 |
| Dimensión intermedia | 6144 |
| Cabezas de atención / cabezas KV | 16 / 2 |
| `target_layer_ids` | [19, 23, 27, 31, 35] |
| `block_size` | 16 |
| Componentes internos | `mtp_prefix_conditioner`, cabeza MTP embebida (`@embedded`) |
| Vocabularios | `qwen4_enko_vocab128k_ids.txt`, `qwen4_ko_vocab64k_ids.txt` |
| Motor compatible | AmpereXceed v0.3.0+ (y ecosistema CUDAXceed) |
| Descargas / likes | 517 / 0 |
| Fecha de creación / actualización | 2026-12-14 / 2026-12-30 |

## Arquitectura y entrenamiento

El drafter es una red de 5 capas con `H = 2048`, dimensión intermedia 6144, 16 cabezas de atención y 2 cabezas KV. Recibe estados ocultos extraídos de las capas 19, 23, 27, 31 y 35 del modelo objetivo (`target_layer_ids = [19, 23, 27, 31, 35]`) y los pasa por un módulo `mtp_prefix_conditioner`. A partir de ahí ejecuta un esquema de block diffusion: la secuencia se estructura como `A`, `T1` y `14 × MASK`, de modo que el modelo predice en paralelo las posiciones `T2..T15`, mientras que la propuesta `T1` y el estado oculto post-norm (`h_MTP`) del MTP nativo se fusionan como condición.

El entrenamiento es una destilación propia del autor a partir de `Qwen4-35B-A3B` y de `Qwen4-35B-A3B-KO-DMTP-v4`, que era la versión con `B = 8`. No hay información pública sobre número de tokens de entrenamiento, composición del dataset, ni uso de RLHF o DPO. Tampoco se documenta el procedimiento de destilación más allá de la descripción del bloque condicionado por `T1`.

La innovación destacable es la extensión a `block_size = 16` frente a los 8 tokens previos, junto con la integración de la cabeza MTP embebida, lo que elimina la necesidad de cargar una cabeza separada. El autor compara el rendimiento con DFlash2 en solitario, indicando una ventaja de 16-35 % en velocidad de muestreo sin pérdida con `T = 0.7`.

## Capacidades

- Aceptación especulativa en paralelo de hasta 16 tokens por bloque para el modelo objetivo `Qwen4-35B-A3B`.
- Condicionado por `T1` nativo: reutiliza la propuesta del primer token del MTP del modelo objetivo como ancla.
- Denoising paralelo de las posiciones `T2..T15` a partir de 14 tokens enmascarados.
- Decodificación especulativa sin pérdida: la salida final se valida contra el modelo objetivo y se mantiene la distribución original.
- Optimizado para muestreo estocástico con `T = 0.7`, no solo para decodificación codiciosa.
- Cobertura bilingüe coreano-inglés, coherente con los vocabularios `qwen4_enko_vocab128k_ids.txt` y `qwen4_ko_vocab64k_ids.txt`.
- Compatible con Windows y Linux en los builds de AmpereXceed.
- Soporte de `--lang-guard auto` en el servidor de inferencia para el filtrado de idioma.
- Cabeza MTP embebida (`@embedded`) para simplificar el despliegue.
- Funciones adicionales propias de un modelo de chat (tool calling, agentes, visión) no aplican, al tratarse de un drafter.

## Casos de uso

- Servicio de inferencia acelerada de `Qwen4-35B-A3B`: se desplegaría el drafter junto al modelo objetivo en AmpereXceed con `VX_DFLASH2_MODEL` apuntando al directorio del drafter, de modo que el servidor encadene la propuesta de 16 tokens y la validación del modelo objetivo, reduciendo la latencia por token en producción.
- Generación de código en pipelines de integración continua: el autor reporta 698,3 tok/s en código en inglés sobre `2× A100-SXM4-80GB`, así que se usaría como drafter en tareas de autocompletado y generación de parches en lotes.
- Asistencia en redacción en inglés y coreano: la ganancia documentada en prosa (370,8 tok/s y `E[τ] = 4.02` en prosa) lo hace adecuado para generación de texto largo en un asistente conversacional bilingüe.
- Procesamiento por lotes de documentos: el aumento de tokens por paso reduce el número de evaluaciones del modelo objetivo, lo que abarata el coste por documento en tareas de resumen o extracción sobre corpus grandes.
- Despliegue en GPU de gama media: al ser un drafter de 807 MB en BF16, puede convivir en la misma GPU que el modelo objetivo cuantizado y aportar aceleración sin un nodo adicional.
- Evaluación de técnicas de decodificación especulativa: sirve como banco de pruebas para medir la tasa de aceptación (`E[τ]`) por bloque de 16 en distintos tamaños de contexto y con distintos valores de temperatura.
- Fine-tuning y destilación de drafters: el repositorio abre la puerta a usar este drafter como punto de partida para adaptar la aceleración a otros modelos del mismo linaje `qwen4exp`.

## Benchmarks y rendimiento

Resultados publicados en la model card (hardware: `2× A100-SXM4-80GB`, `T = 0.7`):

| Métrica | Valor |
|---|---|
| Velocidad en prosa en inglés | 370,8 tok/s |
| Velocidad en código en inglés | 698,3 tok/s |
| Longitud esperada de aceptación (`E[τ]`) en prosa | 4,02 |
| Mejora frente a DFlash2 en solitario | +16-35 % (bilingüe, prosa y código) |
| Reducción de pérdida | Sin pérdida (validación contra el modelo objetivo) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, lo que es esperable por tratarse de un drafter que no genera respuestas por sí mismo.

## Requisitos de hardware

- VRAM estimada: entorno a 0,9-1 GB en BF16 (807 MB de pesos más estados de activación y KV `H = 2048`, 2 cabezas KV); cifra exacta no disponible.
- Debe ejecutarse junto al modelo objetivo `Qwen4-35B-A3B`, por lo que la memoria total depende del tamaño y la cuantización del modelo principal (por ejemplo, pesos FITQ 4.2 bpw citados en el quickstart del autor).
- GPUs recomendadas: `A100-SXM4-80GB` (configuración de referencia del autor, `2× A100`), así como GPUs Ampere en general según la matriz de compatibilidad de AmpereXceed (`sm_80`/`sm_86`: A100, CMP 170HX, RTX 30).
- En el ecosistema CUDAXceed hay builds específicos por arquitectura para Volta, Turing, Ampere, Ada, Hopper y Blackwell, con soporte de MoE y denso.
- Cabida en GPU de consumo: sí en GPUs Ampere de consumo para el drafter aislado; para el modelo completo dependerá de la cuantización del modelo base.
- Despliegue: AmpereXceed v0.3.0+ y el resto de motores del ecosistema CUDAXceed; no se documenta soporte directo de vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Guía de inicio rápido del autor: `vx pull qwen4-4.2bpw ./models/qwen4-4.2bpw`, `vx pull qwen4-dmtp-b16 ./models/qwen4-dmtp-b16`, y luego `vx serve ./models/qwen4-4.2bpw/VX-Qwen4-35B-A3B-KO-FITQ-4.2bpw-00001-of-00003.gguf --lang-guard auto` con `VX_DFLASH2_MODEL` apuntando al drafter. En el ejemplo el modelo objetivo se cita como GGUF, aunque el repositorio de este drafter se publica en safetensors.
- Latencia y throughput: 370,8 tok/s en prosa y 698,3 tok/s en código sobre `2× A100-SXM4-80GB`; `E[τ] = 4,02` en prosa.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | `block_size` | Velocidad reportada | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-KO-DMTP-B16 | Drafter DMTP `T1`-condicionado | 403,5 M (807 MB BF16) | 16 | 370,8 tok/s prosa / 698,3 tok/s código (`T = 0,7`, 2× A100-80GB) | Apache 2.0 | 517 descargas en Hugging Face, creado el 2026-12-14 |
| Qwen4-35B-A3B-KO-DMTP-v4 | Drafter DMTP previo | no disponible | 8 | no disponible | no disponible en la información disponible | Referenciado como modelo base en Hugging Face |
| DFlash2 | Drafter de decodificación especulativa | no disponible | no disponible | Base de comparación del autor; este modelo es un 16-35 % más rápido | no disponible | Referenciado como comparativa en la model card |
| MTP nativo de Qwen4-35B-A3B | Cabeza MTP embebida (`@embedded`) | no disponible | no disponible | Se fusiona como condición `T1`, no como drafter independiente | Apache 2.0 | Integrada en el modelo base |

## Limitaciones y advertencias

- El alcance lingüístico declarado es coreano e inglés; el rendimiento en castellano no está documentado y es previsible que se degrade.
- No es un modelo conversacional: usarlo de forma autónoma para generar texto produciría salidas no comparables a las del modelo objetivo. Solo debe emplearse como drafter validado por `Qwen4-35B-A3B`.
- La aceleración depende del régimen de muestreo: los datos publicados son con `T = 0,7`; el comportamiento con `T = 0` o con temperaturas altas no está documentado.
- Las cifras de velocidad se midieron en `2× A100-SXM4-80GB` y con el formato FITQ 4.2 bpw del modelo objetivo en el ejemplo del autor; no son extrapolables a otras GPUs ni configuraciones.
- El drafter está diseñado para los `target_layer_ids = [19, 23, 27, 31, 35]` de `Qwen4-35B-A3B`; no es reutilizable en otro modelo sin reentrenamiento.
- Dependencia fuerte del motor: el repositorio está atado a AmpereXceed v0.3.0+ y al ecosistema CUDAXceed. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- La model card incluye enlaces a servicios de alojamiento en la nube (Vast.ai, RunPod) con identificadores de afiliación; no forman parte del modelo y conviene revisarlos antes de usarlos.
- No hay información sobre sesgos, alineación ni evaluación de seguridad del drafter; como el sesgo final recae en la validación contra el modelo base, hereda los de `Qwen4-35B-A3B`, que no se documentan aquí.
- El repositorio no reporta métricas de uso (0 likes, 517 descargas) ni evaluación independiente; la única fuente de rendimiento es la model card del autor.
- Aunque la arquitectura se describe como 5 capas con atención (16 cabezas, 2 cabezas KV), el tamaño concreto de la cabeza de salida y otros detalles de implementación no se documentan en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/karwin7664/Qwen4-35B-A3B-KO-DMTP-B16
- Hub unificado CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Simulador y configuración interactiva de GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks de CUDAXceed: https://github.com/wjsghk7664/CUDAXceed/discussions
- Perfil en X: https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
- Fork AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- Fork VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- Fork TuringXceed: https://github.com/wjsghk7664/TuringXceed
- Fork AdaXceed: https://github.com/wjsghk7664/AdaXceed
- Fork HopperXceed: https://github.com/wjsghk7664/HopperXceed
- Fork BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- Plantilla de despliegue en la nube: https://github.com/wjsghk7664/cudaxceed-cloud
- Plantilla de Vast.ai: https://cloud.vast.ai/create/?template_id=f6573c917af02626ce43018beaf2dbfd&ref_id=901170&hf_model_id=karwin7664%2FQwen4-35B-A3B-KO-DMTP-B16
- Despliegue en RunPod: https://runpod.io?ref=f5b5tjov
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B

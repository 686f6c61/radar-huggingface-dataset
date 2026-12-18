# gastonmorixe/Qwen4-35B-A3B-Uncensored-Heretic-v3-MTPLX-Optimized-Speed-FP16

## Resumen

Qwen4-35B-A3B-Uncensored-Heretic-v3-MTPLX-Optimized-Speed-FP16 es un paquete de pesos cuantizados y optimizados para Apple Silicon (M1 y M2) derivado de `OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3`, a su vez basado en `Qwen/Qwen4-35B-A3B` (Apache-2.0). Lo publica Gaston Morixe (`gastonmorixe`) y esta pensado para ejecutarse con MTPLX, un motor de inferencia nativo para macOS que aprovecha decodificacion especulativa mediante multi-token prediction (MTP) y block drafting.

El modelo es un Mixture-of-Experts (MoE) de 35B parametros totales con aproximadamente 3B activos por token, con torre de vision (pipeline `image-text-to-text`), cabeza MTP nativa de una capa y una receta de cuantizacion mixta: 4-bit (g32) en los expertos MoE, 8-bit (g64) en atencion y proyecciones densas, y FP16 en el resto de tensores. La variante "Heretic" elimina los rechazos de contenido del modelo base, lo que la hace relevante para casos de uso sin filtros editoriales, aunque con implicaciones legales y de seguridad importantes.

Su interes practico ahora es que permite ejecutar un MoE multimodal de 35B en Macs con memoria unificada de 64 GB, con rendimiento medido de 79-81 tok/s en decodificacion especulativa sobre un M1 Ultra, algo inalcanzable con inferencia autoregresiva convencional en ese hardware.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con cabeza MTP de 1 capa y torre de vision |
| Parametros totales | 35B (segun nombre del modelo; recuento no verificado) |
| Parametros activos | ~3B (segun nombre del modelo; recuento no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: 4-bit g32 (expertos MoE), 8-bit g64 (atencion y proyecciones densas), FP16 (parametros no cuantizados) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (FP16 nativo, cero tensores BF16), libreria `mtplx` |
| Tamano del repo | 37.4 GB (paquete desplegado: 34.9 GiB) |
| Tensores | 1.913 F16, 536 U32, 3 I64, 0 BF16 |
| Cabeza MTP | 1 capa nativa en FP16 (`mtp.safetensors`, 553 MiB) |
| Torre de vision | 333 tensores |
| Tabla n-gram | 11.9 GiB, con streaming desde SSD |
| Edicion Heretic | 44/44 tensores densos modificados verificados en 8-bit/g64 |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con atencion densa y capas de expertos dispersos. Esta variante no reentrena el modelo: aplica una receta de cuantizacion mixta (`qwen4-optimized-speed`, `--body-mode affine`, `--dtype fp16`) sobre el checkpoint de `OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3` (revision `f007c8c8`). Los expertos MoE se almacenan en 4 bits con grupo de 32, las capas densas de atencion y proyeccion en 8 bits con grupo de 64, y el resto en FP16 nativo, evitando BF16 porque los chips M1 y M2 no tienen soporte hardware para ese formato.

La innovacion tecnica principal es la conservacion de la cabeza MTP nativa de una capa en FP16, que permite decodificacion especulativa multi-token, junto con una tabla n-gram de 11.9 GiB con streaming desde SSD. El paquete es compatible con dos modos de especulacion: MTP nativo (profundidad 3 con el fork `gastonmorixe/MTPLX`) y DFlash2 block drafting (con `RadixArk/Qwen4-35B-A3B-Dflash2` sobre MTPLX upstream v3.0.1). La edicion "Heretic-v3" se preserva integramente: los 44 tensores densos modificados se verifican a 8-bit/g64 en `config.json` y en las cabeceras de safetensors. No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento y matematicas (heredados del modelo base Qwen4; sin datos especificos de rendimiento).
- Generacion de codigo.
- Vision: entrada de imagen y texto (`image-text-to-text`) mediante torre de vision de 333 tensores.
- Tool calling / function calling: el benchmark `tool_ok=True` confirma soporte funcional; el fork `gastonmorixe/MTPLX` incluye la rama `exp/qwen4-xml-strict-tools` para `tool_choice="required"`.
- Decodificacion especulativa con MTP nativo (profundidad 3) o DFlash2 block drafting.
- Sin filtros de contenido ("uncensored" / "heretic"): el modelo no aplica rechazos editoriales.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente local en Mac con vision: el modelo acepta imagen y texto y se ejecuta integramente en un M1/M2 con 64 GB de memoria unificada, lo que permite prototipar asistentes multimodales sin GPU dedicada ni conexion a la nube.
- Generacion de codigo asistida en local: con tool calling verificado (`tool_ok=True`) y 71,97 tok/s en tareas de codigo en M1 Ultra, es viable como copiloto de edicion en un IDE local con privacidad total de codigo.
- Agentes multi-paso con contexto largo: la ventana de contexto no esta documentada, pero el benchmark "Long" a 1.273,6 tokens de prompt sostiene 65,25 tok/s con MTP, lo que permite pipelines de agente con historial extenso.
- Aplicaciones de investigacion sin censura editorial: el modelo elimina los rechazos de contenido, util para analisis de texto sensible, red teaming, evaluacion de seguridad de modelos o generacion de contenido creativo sin restricciones.
- Servidor local compatible con API OpenAI: `mtplx serve` expone un endpoint HTTP local (`127.0.0.1:18470`) con `--no-auth` y modo `--speculation auto`, util para integrar el modelo en herramientas existentes que hablan ese protocolo.
- Estudios de cuantizacion y decodificacion especulativa: el paquete publica recetas, hashes SHA-256 y benchmarks por celda, lo que lo convierte en una referencia reproducible para investigar el impacto de 4-bit/8-bit/FP16 en MoE sobre Apple Silicon.

## Benchmarks y rendimiento

Resultados medidos en Apple M1 Ultra 64 GB, macOS 26.7.3. Cada celda corresponde a un lanzamiento de servidor; la desviacion estandar entre lanzamientos es de ~0,7% (AR), ~4% (DFlash2) y ~8% (MTP, bimodal). Battery A Mean (8 prompts greedy) es la metrica principal.

| Celda | Runtime | Especulacion | Battery A (tok/s) | Battery B (tok/s) | Coding (tok/s) | Long (tok/s / pp) | Sensitive (tok/s) | Penalty (tok/s) | RSS (GiB) |
|---|---|---|---:|---:|---:|---|---:|---:|---:|
| `P4_heretic_fork_exp_ar` | MTPLX-exp | AR (`--no-mtp`) | 42,16 | 41,08 | 41,45 | 40,73 a 1.138,9 pp | 41,06 | 42,15 | 11,86 |
| `P4_heretic_fork_exp_mtp3_opt` | MTPLX-exp (R05/R09/R10) | MTP depth 3 | 81,13 | 63,98 | 71,97 | 65,25 a 1.273,6 pp | 54,73 | 69,87 | 13,17 |
| `P4_heretic_v3_dflash2` | MTPLX v3.0.1 | DFlash2 (`auto`) | 79,28 | 64,44 | 85,03 | 55,05 a 1.256,2 pp | 53,24 | 66,24 | 12,88 |

Notas del autor: la fila DFlash2 alcanza un 98,62% de rondas nativas (`1291/1309`) con `tool_ok=True`. La comparativa contra baselines (`llama-server`, otro motor y otra cuantizacion) se menciona en la model card pero los valores no estan disponibles en la informacion proporcionada. No se han publicado resultados de benchmarks en la informacion disponible. sobre los tests estandar (MMLU, HumanEval, GSM8K, etc.).

## Requisitos de hardware

- VRAM/memoria unificada: el paquete ocupa 34,9 GiB en disco; el RSS medido en M1 Ultra durante inferencia es de 11,86-13,17 GiB, mas la tabla n-gram de 11,9 GiB con streaming desde SSD. Se recomienda un Mac con 64 GB de memoria unificada para el conjunto completo.
- GPU recomendadas: Apple M1 Ultra y M2 (arquitectura Apple Silicon). El paquete esta etiquetado para M1 y M2; no hay datos para M3/M4.
- Cabe en GPU consumer: si, en Macs con memoria unificada suficiente (64 GB en las pruebas publicadas); no esta pensado para GPUs NVIDIA/AMD.
- Opciones de despliegue: MTPLX (fork `gastonmorixe/MTPLX` en la rama `exp/qwen4-xml-strict-tools`, commit `4a868c66`, o upstream `youssofal/MTPLX` v3.0.1, commit `3657ab9c`). Requiere Xcode command line tools y cmake para el motor nativo; si la compilacion falla, el servidor arranca sin motor nativo y es mas lento. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 42,16 tok/s en autoregresivo basico; 81,13 tok/s con MTP depth 3; 79,28 tok/s con DFlash2; hasta 85,03 tok/s en tareas de codigo con DFlash2. Procesamiento de prompt de ~1.250-1.274 tokens en las pruebas "Long".
- Requisitos de software: macOS 26.7.3 en las pruebas; variables de entorno `MLX_MAX_OPS_PER_BUFFER=400`, `MLX_MAX_MB_PER_BUFFER=400`, `MTPLX_R05_ATTN_SPLIT=1`, `MTPLX_R09_HC=1`, `MTPLX_R10_VERIFY=1` para el fork experimental.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (M1 Ultra) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-Heretic-v3-MTPLX-Optimized-Speed-FP16 (este) | 35B totales / ~3B activos | no disponible | 42,16 tok/s AR; 81,13 tok/s MTP; 79,28 tok/s DFlash2 | Apache-2.0 | Hugging Face, 612 descargas |
| `gastonmorixe/Qwen4-35B-A3B-MTPLX-Optimized-Speed-FP16` (stock pack) | 35B totales / ~3B activos | no disponible | Battery A 49,3-50,0 tok/s (AR), 75,3-83,5 (DFlash2), 64,1-75,8 (MTP) | Apache-2.0 | Hugging Face |
| `OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3` (modelo base) | 35B totales / ~3B activos | no disponible | no disponible | Apache-2.0 | Hugging Face |
| `Qwen/Qwen4-35B-A3B` (modelo original) | 35B totales / ~3B activos | no disponible | no disponible | Apache-2.0 | Hugging Face |

La comparativa con `llama-server` aparece en la model card del autor, pero los valores concretos no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo "uncensored" / "heretic": elimina los rechazos de contenido del modelo base, por lo que puede generar contenido sensible, ofensivo o inseguro sin filtros. No es apto para productos orientados al publico general sin una capa de moderacion adicional.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad factual para esta variante cuantizada; la cuantizacion mixta 4-bit/8-bit puede degradar la precision respecto al modelo original.
- Sesgos conocidos: no disponibles en la informacion proporcionada; hereda los del modelo base Qwen4-35B-A3B.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no estan documentados en la ficha; no asumir capacidades multilingues sin verificacion.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero la edicion "uncensored" puede entrar en conflicto con politicas de uso de plataformas, legislacion local sobre contenido generado o terminos de proveedores de servicios.
- Caveat de produccion: el despliegue depende de un fork experimental (`gastonmorixe/MTPLX`, rama `exp/qwen4-xml-strict-tools`) con variables de entorno no estandar; la version upstream v3.0.1 no ha sido probada con v3.1.0 o posteriores. El rendimiento MTP es bimodal (desviacion estandar del 8% entre lanzamientos).
- Solo Apple Silicon: el paquete esta disenado para M1/M2 con FP16 nativo; no es portable a GPUs NVIDIA/AMD sin reconversion.
- El recuento de parametros (35B totales, ~3B activos) proviene del nombre del modelo y no ha sido verificado; no inferir VRAM a partir de el.
- La tabla n-gram de 11,9 GiB con streaming desde SSD introduce dependencia de la velocidad del almacenamiento y puede afectar la latencia en discos lentos.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/gastonmorixe/Qwen4-35B-A3B-Uncensored-Heretic-v3-MTPLX-Optimized-Speed-FP16
- Modelo base: https://huggingface.co/OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Stock pack MTPLX: https://huggingface.co/gastonmorixe/Qwen4-35B-A3B-MTPLX-Optimized-Speed-FP16
- Block drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- MTPLX (proyecto): https://github.com/youssofal/MTPLX
- Fork MTPLX de gastonmorixe: https://github.com/gastonmorixe/MTPLX
- Resultados medidos en M1 Ultra (gist): https://gist.github.com/gastonmorixe/f47406a1222738156745f4d71f6ec980

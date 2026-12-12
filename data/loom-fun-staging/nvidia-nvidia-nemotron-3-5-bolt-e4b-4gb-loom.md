# loom-fun-staging/nvidia-NVIDIA-Nemotron-3.5-Bolt-E4B-4GB-loom

## Resumen

El repositorio `loom-fun-staging/nvidia-NVIDIA-Nemotron-3.5-Bolt-E4B-4GB-loom` es un paquete de despliegue para el motor Loom (AMD HRX) que empaqueta el checkpoint GGUF sin modificar `Nemotron-3.5-Bolt-E4B-Q4_K_M.gguf`, derivado del modelo base `nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-4GB`. No se trata de un modelo nuevo ni de un fine-tune: es una distribucion (programas `.loom` y una tarjeta `model.json`) generada con el flujo de trabajo loom-skills, orientada a ejecutar el modelo en GPUs AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y Radeon AI PRO R9700 (gfx1201, 32 GB).

El interes del paquete es fundamentalmente de rendimiento e integracion: incluye decodificacion especulativa con el modelo borrador DFlash, soporte de vision (pipeline image-text-to-text) y un preset de memoria fijo, con mediciones comparativas frente a llama.cpp ROCm y Vulkan sobre el mismo GGUF. Segun la model card, Loom alcanza entre un 46 % y un 91 % mas de tokens por segundo que el mejor backend de llama.cpp en las filas medidas, con un 61 % de tokens redactados aceptados en decodificacion especulativa.

La informacion disponible sobre el modelo subyacente (arquitectura, numero de parametros, contexto, datos de entrenamiento) es muy limitada: la model card se centra en el empaquetado y las cifras de rendimiento, no en la descripcion del modelo. El nombre sugiere una variante "E4B" con aproximadamente 4 000 millones de parametros y una ventana de contexto de al menos 32 000 tokens (se miden escenarios de 32k), pero estos extremos no se confirman de forma explicita en la documentacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Nemotron; tag `gemma4` en el paquete); detalles no disponibles |
| Parametros totales | no disponible (el nombre sugiere ~4B, sin confirmar) |
| Parametros activos | no disponible |
| Longitud de contexto | al menos 32 768 tokens (se miden escenarios de 32k); valor maximo no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF); otras cuantizaciones no disponibles |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint `Nemotron-3.5-Bolt-E4B-Q4_K_M.gguf`); paquete Loom (`.loom` + `model.json`) |
| Modelo borrador (speculative decoding) | `nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-4GB-DFlash` (`Nemotron-3.5-Bolt-E4B-DFlash-BF16.gguf`) |
| Modalidad | texto e imagen (pipeline `image-text-to-text`) |
| Hardware objetivo | AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151); AMD Radeon AI PRO R9700 (gfx1201, 32 GB) |
| Runtime | `hrx-loom[hf]==0.3.0` |

## Arquitectura y entrenamiento

La informacion proporcionada no describe la arquitectura interna del modelo base ni su proceso de entrenamiento: no se detallan el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF, DPO u otras fases de alineacion. El paquete incluye la etiqueta `gemma4`, lo que apunta a una arquitectura de la familia Gemma, pero no se confirma en el texto de la model card.

Lo que si se documenta es la infraestructura de inferencia. El paquete anade decodificacion especulativa mediante DFlash, con profundidad de borrador 3 en Loom (frente a `--spec-draft-n-max 7` en llama.cpp), y un modo de espera activa de finalizaciones de GPU (`completion_spin_ns=4294967295`) que consume CPU mientras hay trabajo en vuelo. El preset usa `--pool_backing=fixed`, que reserva el pool de memoria por adelantado en lugar de crecimiento elastico. Se soporta un modo de razonamiento opcional controlable mediante `chat_template_kwargs.enable_thinking` (etiquetas think), desactivado por defecto en el ejemplo de peticion.

## Capacidades

- Generacion de texto conversacional multi-turno mediante API compatible con OpenAI (`/v1/chat/completions`).
- Procesamiento de imagen y texto (pipeline `image-text-to-text`): el paquete declara soporte de vision.
- Modo de razonamiento opcional (etiquetas think) activable o desactivable por peticion.
- Decodificacion especulativa integrada con modelo borrador DFlash.
- Servicio concurrente: se miden 4 flujos paralelos con decodificacion agregada.
- Contexto largo: se miden escenarios de prefill y decode con hasta 32 000 tokens.
- No se documentan capacidades de tool calling, function calling, agentes, audio ni idiomas soportados.

## Casos de uso

- Asistente conversacional local en estacion de trabajo AMD: el paquete permite levantar un endpoint compatible con OpenAI en una Strix Halo o R9700 con un solo comando (`loom-serve`), adecuado para prototipos y uso personal sin depender de la nube.
- Procesamiento de documentos largos: con contexto de al menos 32k tokens y un prefill de 2 332,7 tok/s en 32k documentos (Strix Halo), es viable resumir o extraer informacion de informes extensos en una sola pasada.
- Analisis de imagenes en local: al declarar pipeline image-text-to-text, puede emplearse para describir capturas, diagramas o documentacion escaneada dentro de un flujo privado.
- Evaluacion de motores de inferencia: sirve como banco de pruebas reproducible para comparar Loom frente a llama.cpp ROCm y Vulkan sobre el mismo GGUF y el mismo hardware.
- Servicio multiusuario ligero: con 4 flujos paralelos y 215,4 tok/s agregados en Strix Halo, es adecuado para un equipo pequeno que comparta una unica GPU.
- Razonamiento con coste controlado: el interruptor `enable_thinking` permite desactivar el modo de razonamiento en tareas simples para reducir latencia y activarlo en consultas que lo requieran.
- Despliegue en GPU de 32 GB: en la Radeon AI PRO R9700 el modelo Q4_K_M deja margen de VRAM para contexto largo y el modelo borrador de decodificacion especulativa.

## Benchmarks y rendimiento

Rendimiento de inferencia medido en AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), mismo GGUF, mediana de 3 sesiones (4 flujos: mediana de 2):

| Metrica | llama.cpp ROCm | Loom | Margen vs mejor llama.cpp | Roofline | Loom % del roofline | llama.cpp Vulkan |
|---|---|---|---|---|---|---|
| Decode tok/s, prompt corto | 54,9 | 96,1 | +54 % | 151,5 | 63 % | 62,3 |
| Decode tok/s, contexto 2k | 51,5 | 80,2 | +56 % | 136,5 | 59 % | 50,5 |
| Decode tok/s, contexto 32k | 41,8 | 60,9 | +46 % | 114,8 | 53 % | 34,4 |
| Prefill tok/s, documento 1k | 1672,1 | 2742,3 | +64 % | 5305,0 | 52 % | 1409,2 |
| Prefill tok/s, documento 2k | 1711,0 | 3002,8 | +75 % | 5266,2 | 57 % | 1496,7 |
| Prefill tok/s, documento 8k | 1641,6 | 2983,5 | +82 % | 5057,0 | 59 % | 1430,2 |
| Prefill tok/s, documento 16k | 1480,9 | 2721,6 | +84 % | 4802,6 | 57 % | 1291,1 |
| Prefill tok/s, documento 32k | 1218,7 | 2332,7 | +91 % | 4363,6 | 53 % | 1071,8 |
| 4 flujos, decode agregado tok/s | 163,9 | 215,4 | +26 % | 279,6 | 77 % | 170,7 |
| Decodificacion especulativa, tokens redactados aceptados | — | 61 % | — | n/a | n/a | — |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint es Q4_K_M; para un modelo de ~4B de parametros en Q4_K_M el peso de los pesos ronda los 2,5-3 GB, a lo que se suma la KV cache para contexto largo y el modelo borrador DFlash en BF16. La cifra exacta no esta disponible en la documentacion.
- GPU validadas: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y AMD Radeon AI PRO R9700 (gfx1201, 32 GB).
- GPU de consumo: no se documenta soporte para GPUs NVIDIA ni para Radeon de consumo; el paquete esta orientado a las dos plataformas AMD citadas.
- Despliegue: `pipx install "hrx-loom[hf]==0.3.0"`, `loom-fetch` para descargar el paquete y `loom-serve` para servir el endpoint compatible con OpenAI en `http://127.0.0.1:8080/v1/chat/completions`.
- Ajustes recomendados: `completion_spin_ns=4294967295` (espera activa, usada en las mediciones) y `--pool_backing=fixed` (pool de memoria reservado por adelantado).
- Latencia y throughput: 96,1 tok/s de decode en prompt corto y 60,9 tok/s a 32k de contexto en Strix Halo; 215,4 tok/s agregados con 4 flujos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Nemotron-3.5-Bolt-E4B-4GB (este paquete, Loom) | no disponible (~4B sugerido) | al menos 32k | MIT | GGUF + paquete Loom para AMD Strix Halo / R9700 | 96,1 tok/s decode en Strix Halo |
| Nemotron-3.5-Bolt-E4B-4GB (llama.cpp ROCm) | no disponible | 65 536 (configurado en la prueba) | MIT | GGUF | 54,9 tok/s decode en Strix Halo |
| Nemotron-3.5-Bolt-E4B-4GB (llama.cpp Vulkan) | no disponible | 36 864 (configurado en la prueba) | MIT | GGUF | 62,3 tok/s decode en Strix Halo |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio es un paquete de despliegue, no un modelo entrenado: no aporta mejoras de calidad sobre el checkpoint base de NVIDIA.
- La model card no documenta sesgos, riesgos de alucinacion, idiomas soportados ni limitaciones de contexto del modelo subyacente; deben evaluarse a partir del modelo base.
- El rendimiento medido corresponde exclusivamente a hardware AMD Strix Halo y R9700; no hay datos para otras GPUs.
- Las mediciones comparativas no se realizaron en la misma sesion: llama.cpp se midio el 2026-11-13 y Loom el 2026-12-01, con el mismo tipo de runner pero trabajos distintos.
- El margen de +-3 % se considera empate por ruido del mismo runner; los margenes reportados superan ese umbral, pero dependen de la configuracion de cada motor.
- La espera activa (`completion_spin_ns`) consume CPU mientras hay trabajo en GPU; puede ser inadecuada en sistemas con CPU muy cargada.
- El paquete fija el pool de memoria por adelantado (`--pool_backing=fixed`), lo que reserva VRAM de forma estatica.
- La licencia MIT del paquete no sustituye a la licencia del modelo base; conviene verificar las condiciones de `nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-4GB` para uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamano de 0.0 GB; es un artefacto reciente y sin validacion comunitaria.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-fun-staging/nvidia-NVIDIA-Nemotron-3.5-Bolt-E4B-4GB-loom
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-4GB
- Modelo borrador DFlash: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-4GB-DFlash
- Repositorio del motor Loom (ROCm): https://github.com/ROCm/hrx-system
- Flujo de trabajo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Medicion de Loom (DevLab Dispatch): https://github.com/loom-fun/loom-skills/actions/runs/46557746330
- Medicion de llama.cpp (DevLab Dispatch): https://github.com/loom-fun/loom-skills/actions/runs/43400470470/job/131801831202

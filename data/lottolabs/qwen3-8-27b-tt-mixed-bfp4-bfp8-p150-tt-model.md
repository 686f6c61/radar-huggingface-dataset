# Lottolabs/Qwen3.8-27B-TT-Mixed-BFP4-BFP8-P150-tt-model

## Resumen
Lottolabs/Qwen3.8-27B-TT-Mixed-BFP4-BFP8-P150-tt-model es un paquete de despliegue comunitario del modelo Qwen3.8-27B de Qwen, cuantizado de forma mixta y adaptado para ejecutarse en hardware Tenstorrent Blackhole P150. Consta de pesos GPTQ donde las matrices MLP estan cuantizadas en BFP4 y el resto de capas lineales en BFP8, junto con un runtime de tt-metal y un plugin de vLLM que expone una API compatible con OpenAI.

El modelo base tiene 27.000 millones de parametros, arquitectura hibrida Gated DeltaNet con atencion con puertas y acepta entrada de imagen y video en un pipeline image-text-to-text. El paquete fija por defecto el contexto nativo de 262.144 tokens y soporta decodificacion especulativa DFlash2 con un drafter empaquetado (z-lab/Qwen3.8-27B-DFlash2), muestreo exacto en dispositivo, caché de prefijos y hasta 16 usuarios por paso de decodificacion. El repositorio ocupa 9,6 GB.

No es una publicacion oficial de Qwen, z-lab ni Tenstorrent: es un paquete comunitario con licencia Apache-2.0. Su relevancia actual radica en que permite ejecutar un modelo multimodal de 27B con contexto de 262K sobre un acelerador no-GPU (Tenstorrent P150), con perfiles de servicio probados que cubren 262K, 128K y 8K.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Gated DeltaNet + atencion con puertas (gated-attention) |
| Parametros totales | 27B (según model card, Qwen3.8-27B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens (perfil por defecto; perfiles alternativos 128K y 8K) |
| Tipos de cuantizacion | GPTQ mixta: BFP4 en matrices MLP, BFP8 en el resto de capas lineales; KV cache BFP8 K y V rotada Hadamard de 4 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Paquete tt-model (runtime tt-metal + plugin vLLM); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento
El backbone es un hibrido Qwen3.8-27B de 27.000 millones de parametros que combina capas Gated DeltaNet recurrentes con atencion con puertas, y un tower de vision (en BFP8) que habilita la entrada de imagen y video. El runtime implementa actualizacion recurrente de estado Gated DeltaNet por token, kernels GDN fusionados, decodificacion trazada y decodificacion especulativa DFlash2 en bloques de 8 posiciones con el drafter z-lab/Qwen3.8-27B-DFlash2.

El paquete no documenta el proceso de entrenamiento original del modelo base (tokens, composicion del dataset, RLHF/DPO); solo especifica que deriva de Qwen/Qwen3.8-27B revision 1d4bf0f2 y que los pesos fueron cuantizados con GPTQ a BFP4/BFP8. La cuantizacion se aplica de forma diferenciada: BFP4 en matrices MLP y BFP8 en el resto de capas lineales, con un KV cache paged de K en BFP8 y V rotada Hadamard cuantizada a 4 bits.

## Capacidades
- Generacion de texto y razonamiento conversacional multi-turno con ventana de 262K tokens.
- Entrada multimodal de imagen y video (pipeline image-text-to-text) mediante tower de vision en BFP8.
- Decodificacion especulativa DFlash2 con drafter empaquetado (bloques de 8).
- Modo de razonamiento tipo thinking (la model card referencia configuraciones "thinking" y "non-thinking").
- Soporte multi-usuario: hasta 16 usuarios por paso de decodificacion.
- Caché de prefijos exacta y muestreo exacto en dispositivo.
- No se documenta soporte explicito de tool calling, function calling ni agentes multi-paso en la informacion disponible.
- Idiomas soportados: no disponible.

## Casos de uso
- Asistencia en documentos largos: con 262.144 tokens de contexto nativo se pueden procesar manuales, contratos o codebases completos en una sola peticion, manteniendo alineacion prefill-decode segun la model card (KL plano 0,006-0,016).
- Atencion al cliente multi-turno: los perfiles multi-usuario (128k-users8, 8k-users16) permiten servir hasta 16 usuarios por paso de decodificacion, adecuado para chat concurrente sobre un unico P150.
- Analisis de imagen y video: el tower de vision en BFP8 permite pipelines de imagen-texto, como descripcion de imagenes o resumen de video, combinados con el contexto largo.
- Evaluacion de investigacion en hardware no-GPU: util para estudiar comportamiento de modelos hibridos Gated DeltaNet y tecnicas de cuantizacion BFP4/BFP8 en Blackhole.
- Servicio compatible con OpenAI: el plugin de vLLM expone la API OpenAI, permitiendo conectar clientes y frameworks existentes sin adaptadores propios.
- Despliegue edge/on-premise: un modelo de 27B en un P150 con 0,8 GiB de DRAM libre en perfil 262K habilita inferencia local sin GPU de datacenter.
- Generacion especulativa de bajo coste: el drafter DFlash2 integrado reduce el coste por token en auto-regresivo, apropiado para tareas de redaccion o codigo extenso.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card reporta metricas operativas del runtime:

| Metrica | Valor |
|---|---|
| Throughput greedy 16 prompts x 1024 tokens (perfil 262k) | 58,6 tok/s |
| Throughput decodificacion simple (262k-off) | 20,4 tok/s |
| Tiempo por ciclo draft-verify (262k) | 67,8 ms/ciclo |
| Tiempo por paso de decodificacion simple | 49,08 ms/paso |
| Aceptacion del drafter | 0,425 (vs 0,414 previa) |
| Aceptacion sobre texto identico (2.184 posiciones) | 0,337 (vs 0,342) |
| Alineacion prefill-decode (32K+) | KL 0,006-0,016; top-1 agreement 94,5-96,5% |
| DRAM libre en 262k con vision | 0,8 GiB (0,5 GiB mayor bloque contiguo) |
| DRAM libre en 128k / 262k-off | 3,1 GiB / 4,9 GiB |

## Requisitos de hardware
- Hardware objetivo: un unico Tenstorrent Blackhole P150 (no GPUs NVIDIA/AMD).
- VRAM/DRAM: 0,8 GiB libres tras arranque en perfil 262k con vision; 3,1 GiB en 128k; 4,9 GiB en 262k-off.
- GPU recomendadas: no aplica; el runtime es tt-metal sobre P150. No cabe en "consumer GPU" en el sentido habitual porque no usa CUDA.
- Opciones de despliegue: vLLM con el plugin lottolabs/qwen3.8-27b-p150 y runtime tt-metal; formato de paquete tt-model-manager. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: 20,4 tok/s en decodificacion simple; 58,6 tok/s con DFlash2 en el perfil 262k; 67,8 ms por ciclo draft-verify.
- Perfiles de servicio incluidos: 262k (por defecto), 262k-off, 128k, 128k-off, 8k, 8k-off, 128k-users8, 8k-users16.
- Perfiles retirados por defecto defectuoso: 128k-users4, 8k-users4, 8k-users8 (fallo determinista en warmup); los perfiles MTP y otros multi-usuario se retiraron por mantenimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lottolabs/Qwen3.8-27B-TT-Mixed-BFP4-BFP8-P150-tt-model | 27B | 262.144 | Tenstorrent P150 | Apache-2.0 | Paquete comunitario en HF |
| Qwen/Qwen3.8-27B (base) | 27B | 262.144 (heredado) | GPU NVIDIA/AMD | Apache-2.0 | Oficial en HF |
| Qwen3.8-27B-TT-Mixed-BFP4-BFP8-P150 (pesos) | 27B | 262.144 | Tenstorrent P150 | Apache-2.0 | Pesos en HF |
| z-lab/Qwen3.8-27B-DFlash2 (drafter) | no disponible | no disponible | no disponible | Apache-2.0 | Drafter especulativo en HF |

La diferencia clave frente al base Qwen/Qwen3.8-27B es el backend: este paquete ejecuta en P150 con cuantizacion GPTQ mixta BFP4/BFP8 y decodificacion especulativa DFlash2, mientras que el modelo base se distribuye para GPU convencionales.

## Limitaciones y advertencias
- Paquete comunitario de Lottolabs, no oficial de Qwen, z-lab ni Tenstorrent; el soporte y la validacion recaen en el autor.
- Hardware exotico: depende de Tenstorrent Blackhole P150 y de un runtime tt-metal/plugin vLLM en desarrollo activo; no es portable a GPUs sin reempaquetado.
- Riesgo de alucinacion no documentado; al tratarse de un modelo base de 27B y multimodal, es previsible en contenido generado, aunque no hay evaluacion publicada.
- Los cambios de runtime alteran las salidas, incluido temperature=0 (greedy); no hay garantia de reproducibilidad bit a bit entre releases.
- Correcciones recientes en Gated DeltaNet implican deriva de decodificacion larga resuelta solo en esta version; versiones anteriores quedan obsoletas para contexto >32K.
- Perfiles retirados: 128k-users4, 8k-users4, 8k-users8 fallan en arranque; los perfiles MTP y varios multi-usuario no se probaron en esta release.
- La model card advierte de un 25% de abortos intermitentes en el runtime anterior (corregido en esta release); conviene fijar versiones.
- Licencia Apache-2.0 permite uso comercial, pero los pesos base y el drafter tienen sus propios terminos (ambos Apache-2.0 segun la card).
- Idiomas soportados no documentados; no se garantiza cobertura multilingue.
- El repositorio tiene 0 descargas y 2 likes en el momento de la ficha, lo que indica adopcion muy temprana.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Lottolabs/Qwen3.8-27B-TT-Mixed-BFP4-BFP8-P150-tt-model
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Pesos cuantizados: https://huggingface.co/Lottolabs/Qwen3.8-27B-TT-Mixed-BFP4-BFP8-P150
- Drafter DFlash2: https://huggingface.co/z-lab/Qwen3.8-27B-DFlash2
- Manifiesto de bundles: https://github.com/LottoLottoLotto/tt-model-bundles
- Forks tt-metal y vLLM y plugins: rama lottolabs/qwen3.8-27b-p150 en los repos de LottoLottoLotto
- Herramienta de empaquetado: https://github.com/tenstorrent/tt-model-manager
- Imagen del runtime 262K: lottolabs/qwen27b-tt-p150:ctx6-kv4-s27v10 (referencia en la model card)

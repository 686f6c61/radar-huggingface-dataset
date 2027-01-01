# hanzoai/zen8-mlx-4bit

## Resumen

Zen 8 Genesis MLX 4-bit es un checkpoint cuantizado en 4 bits del modelo multimodal Zen 8, distribuido por Hanzo AI, Inc. (San Francisco) y Zoo Labs Foundation bajo el identificador `hanzoai/zen8-mlx-4bit`. Deriva del maestro canonico `zenlm/zen8-mlx-4bit`, a su vez finetune del checkpoint de entrenamiento en BF16 `zenlm/zen8`, y esta empaquetado especificamente para Apple Silicon mediante la libreria MLX con cuantizacion afina de 4 bits y `group_size=64`.

El modelo emplea una arquitectura hibrida de mezcla de expertos (MoE) multimodal, con 256 expertos enrutados y 8 activos por token, y declara una longitud maxima de 1.048.576 posiciones en su `config.json`. Su pipeline es `image-text-to-text`, por lo que cubre generacion de texto y comprension de imagenes, y esta orientado a despliegue agentico y empresarial en Hanzo Cloud, `api.hanzo.ai` y `hanzo-engine`.

Su relevancia actual reside en el caracter experimental del proyecto: se presenta como "Public Live Research" con evolucion federada opcional sobre `zoo.network`, separacion estricta de pistas de evaluacion (HIP-0311) y artefactos criptograficos poscuanticos (`ML-DSA-65`) para los deltas compartidos. El repositorio ocupa 31,6 GB e incluye siete shards `.safetensors` indexados mas un artefacto companion de bucle de recurrencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida multimodal (256 expertos enrutados, 8 activos por token; `ple_layer_ids = [2]`) |
| Parametros totales | no disponible (el recuento de parametros del Hub figura sin verificar) |
| Parametros activos | no disponible (8 expertos activos por token, sin cifra de parametros activos publicada) |
| Longitud de contexto | 1.048.576 posiciones maximas declaradas en `config.json` |
| Tipos de cuantizacion | MLX affine 4-bit con `group_size=64` (checkpoint BF16 canonico en `zenlm/zen8`) |
| Idiomas soportados | en, zh, multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX `safetensors` (7 shards indexados) mas `extras/zen7_loop_weights.safetensors`; huella en disco de 29,43 GiB (31,6 GB de repo) |

## Arquitectura y entrenamiento

La model card describe una arquitectura hibrida MoE con 256 expertos enrutados y 8 activos por token, con una capa de enrutamiento PLE (`ple_layer_ids = [2]`) y un maximo de 1.048.576 posiciones. El linaje declarado parte de `zenlm/zen7-35b-a3b` (Zen 7 hacia Zen 8 Genesis), lo que sugiere una familia previa de tipo MoE con nomenclatura 35B-A3B, aunque la model card no publica el numero de parametros totales ni activos de Zen 8. El checkpoint incluye un artefacto companion de bucle de recurrencia (`extras/loop_manifest.json` y `extras/zen7_loop_weights.safetensors`).

No se detallan en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO. La model card menciona las etiquetas `rlvr` y `federated-evolution`, lo que apunta a aprendizaje por refuerzo con recompensas verificables y a un esquema de evolucion federada, pero sin cifras ni descripcion del proceso. Si se describen tres pistas de evaluacion no intercambiables segun HIP-0311: `weight_only` (checkpoint estatico con `HMEM=OFF`, `PLE=OFF`, `TTT=OFF`), `system_track` (pesos mas herramientas verificadas, MCP segun HIP-0300 y recuperacion) y `adaptive_zen8` (`HMEM=ON`, `PLE=ON`, `TTT=ON`, con `.plebank` mapeado en NVMe, `ML-DSA-65` y `BitDelta` de 1 bit). La participacion en `zoo.network` es opt-in mediante el stack `hanzo-evo` en Rust, con deltas firmados con NIST FIPS 204 `ML-DSA-65` y agregacion tolerante a bizantinos.

## Capacidades

- Generacion de texto conversacional en modo multiturno (`conversational`).
- Comprension de imagen y texto (`image-text-to-text`).
- Soporte multilingue declarado para ingles, chino y otros idiomas.
- Enrutamiento MoE con 256 expertos y 8 activos por token, orientado a escalar capacidad sin activar todo el modelo.
- Ventana de contexto declarada de hasta 1.048.576 posiciones.
- Modo de investigacion adaptativa opcional con `HMEM`, `PLE` y `TTT` (entrenamiento test-time) en la pista `adaptive_zen8`.
- Integracion con herramientas y MCP en la pista `system_track` (HIP-0300).
- Servicio mediante `hanzo-engine` y generacion con `mlx_lm`.
- Participacion opcional en evolucion federada sobre `zoo.network` con deltas cifrados.

## Casos de uso

- Asistente multimodal en Apple Silicon: el modelo se sirve con `mlx_lm.generate` o `hanzo-engine serve` en equipos con chip de la serie M, aprovechando el formato MLX 4-bit (`group_size=64`) para reducir la huella de memoria frente al checkpoint BF16.
- Analisis de documentos largos: la ventana declarada de 1.048.576 posiciones permite procesar libros, expedientes o repositorios completos en una sola pasada, siempre que el runtime y la memoria disponible lo soporten.
- Atencion al cliente multilingue: al cubrir ingles, chino y otros idiomas, puede gestionar conversaciones multi-turno con usuarios de distintos mercados desde un unico checkpoint.
- Flujos agenticos con herramientas: la pista `system_track` integra herramientas verificadas y MCP (HIP-0300), adecuada para automatizaciones que requieren llamadas a funciones y recuperacion de informacion.
- Procesamiento de imagenes con texto asociado: el pipeline `image-text-to-text` sirve para extraer descripciones, clasificar capturas o responder preguntas sobre imagenes combinadas con instrucciones textuales.
- Investigacion federada opt-in: operadores que ejecutan `hanzo-evo federate --network zoo.network --model zenlm/zen8 --opt-in` contribuyen deltas acotados y firmados con `ML-DSA-65` sin enviar datos crudos, util para equipos que quieren participar en la investigacion sin exponer corpus privados.
- Experimentacion con aprendizaje continuo: la pista `adaptive_zen8` activa `HMEM`, `PLE` y `TTT` con bancos `.plebank` mapeados en NVMe, pensada para entornos de investigacion que evaluan adaptacion en tiempo de inferencia.
- Despliegue en servidor Hanzo Cloud: la edicion Hanzo esta pensada para `api.hanzo.ai` y `hanzo-engine`, con arranque en un solo comando (`hanzo-engine serve -m hanzoai/zen8-mlx-4bit --port 36900`).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a `zenlm.io/benchmarks` (HIP-0311 SEI v1.0 y RSI Bench), `zenlm.io/witness` (diagnosticos `Cl(4,1)` y Cayley-Dickson) y `proofs.hanzo.ai` (pruebas formales verificadas por maquina), pero no incluye cifras concretas de MMLU, HumanEval, GSM8K ni de otras tareas en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como cifra verificada. El recuento de parametros del Hub figura sin verificar y la model card advierte de no inferir tamano de pesos ni VRAM a partir de el. El repo ocupa 31,6 GB y la huella de pesos en disco es de 29,43 GiB, incluyendo el artefacto companion.
- La model card menciona explicitamente el servicio en GPU de consumo y edge con menos de 4 GB y menos de 8 GB de VRAM mediante pesos cuantizados y `hanzo-engine` con `.plebank` mapeado en NVMe y offloading a RAM del host, con 0,0 GiB de VRAM adicional para los bancos de memoria adaptativos.
- GPUs recomendadas: no disponibles. El formato MLX y la libreria `mlx` apuntan a Apple Silicon (chips de la serie M) como plataforma nativa; la model card no detalla modelos concretos de GPU.
- Opciones de despliegue: `hanzo-engine serve -m hanzoai/zen8-mlx-4bit --port 36900` y `mlx_lm.generate --model hanzoai/zen8-mlx-4bit`. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato y cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hanzoai/zen8-mlx-4bit | no disponible (MoE, 256 expertos, 8 activos) | 1.048.576 posiciones declaradas | MLX `safetensors`, 4-bit `group_size=64` | Apache-2.0 | Hugging Face, 0 descargas y 0 likes en el momento de la ficha |
| zenlm/zen8-mlx-4bit | no disponible | no disponible | MLX `safetensors`, 4-bit | no disponible | Hugging Face (maestro canonico del que deriva esta edicion) |
| zenlm/zen8 | no disponible | no disponible | BF16 | no disponible | Hugging Face (checkpoint de entrenamiento canonico) |
| zenlm/zen7-35b-a3b | no disponible (nomenclatura 35B-A3B) | no disponible | no disponible | no disponible | Hugging Face (linaje declarado) |

No se dispone de datos de rendimiento ni de especificaciones completas de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a linaje, formato y licencia.

## Limitaciones y advertencias

- El recuento de parametros del Hub esta sin verificar y la model card advierte explicitamente de no inferir tamano de pesos ni VRAM a partir de el.
- No hay resultados de benchmarks publicados en la informacion disponible, por lo que no es posible validar el rendimiento frente a alternativas antes de desplegar.
- El modelo se distribuye en formato MLX, orientado a Apple Silicon; su uso en GPU NVIDIA o en otros runtimes no esta documentado en la model card.
- La model card no detalla sesgos conocidos, composicion del dataset de entrenamiento ni tasas de alucinacion.
- La ventana de 1.048.576 posiciones esta declarada en `config.json`, pero no se documenta el comportamiento efectivo de atencion ni el coste de memoria a esa longitud.
- El soporte multilingue se declara para ingles, chino y "multilingual" sin lista cerrada de idiomas; no hay garantia documentada para castellano.
- La licencia es Apache-2.0, permisiva para uso comercial, pero se recomienda revisar el archivo `NOTICE` por atribuciones de terceros.
- La participacion en `zoo.network` es opt-in y requiere el stack `hanzo-evo`; los nodos intercambian deltas y telemetria, no datos crudos, segun la model card.
- El modelo se presenta como "Public Live Research" y con 0 descargas y 0 likes, lo que indica un artefacto recien publicado y sin validacion comunitaria.
- La model card menciona etiquetas think y un artefacto de bucle de recurrencia; el comportamiento de razonamiento extendido y del bucle no esta cuantificado.

## Enlaces

- Ficha en Hugging Face: https://huggingface.co/hanzoai/zen8-mlx-4bit
- Maestro canonico MLX 4-bit: https://huggingface.co/zenlm/zen8-mlx-4bit
- Checkpoint BF16 canonico: https://huggingface.co/zenlm/zen8
- Linaje declarado Zen 7: https://huggingface.co/zenlm/zen7-35b-a3b
- Benchmarks: https://zenlm.io/benchmarks
- Diagnosticos Satori Witness: https://zenlm.io/witness
- Pruebas formales: https://proofs.hanzo.ai
- Sitio de Zen LM: https://zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Red de investigacion: https://zoo.network
- Hanzo Network: https://hanzo.network
- Sumas SHA256: https://huggingface.co/zenlm/zen8-mlx-4bit/raw/main/SHA256SUMS
- Historial de commits: https://huggingface.co/zenlm/zen8-mlx-4bit/commits/main
- Licencia Apache-2.0: https://huggingface.co/zenlm/zen8-mlx-4bit/raw/main/LICENSE
- NOTICE: https://huggingface.co/zenlm/zen8-mlx-4bit/raw/main/NOTICE

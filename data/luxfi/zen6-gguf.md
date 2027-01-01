# luxfi/zen6-gguf

## Resumen

Zen 6 Mini 27B · Ternary GGUF (edicion Lux Network) es una distribucion en formato GGUF de pesos ternarios del modelo Zen 6 27B, publicada por el usuario `luxfi` y derivada del maestro canonico `zenlm/zen6-gguf`. El modelo se distribuye en cuantizacion ternaria `PTQ1_0` a 1,75 bits por peso, disenada para ejecutarse en GPU de consumo con menos de 8 GB de VRAM mediante el motor `hanzo-engine`. Incluye de forma opcional un proyector de vision y un borrador especulativo DFlash2.

El paquete cubre tareas de `image-text-to-text` (multimodal) y conversacional, con soporte declarado de MCP, tool calling y flujos agenticos. Los metadatos del Hub indican 1.924.404.480 parametros de pesos completos, mientras que la model card describe el modelo como "Zen 6 Mini 27B"; esta discrepancia entre la nomenclatura comercial y el recuento reportado por el Hub debe tenerse en cuenta al planificar el despliegue.

Es relevante ahora porque combina una huella de memoria muy reducida (5,95 GB para los pesos del modelo de lenguaje) con capacidades multimodales y agenticas, empaquetadas bajo licencia Apache-2.0 y con verificacion de integridad mediante SHA256SUMS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con proyector de vision; pesos parcialmente ternarios (`PTQ1_0`) |
| Parametros totales | 1.924.404.480 segun metadatos del Hub (la model card lo denomina "Zen 6 Mini 27B") |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | `PTQ1_0` (ternario, 1,75 bpw) para el LM; `Q8_0` para el borrador DFlash2 y el proyector de vision; `BF16` para el proyector de vision alternativo |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (4 ficheros: LM, drafter especulativo y dos proyectores de vision) |

Desglose de ficheros del repositorio:

| Fichero | Rol | Tamano (bytes) |
|---|---|---:|
| `zen6-27b-PTQ1_0.gguf` | Modelo de lenguaje (`PTQ1_0`) | 5.946.649.120 |
| `zen6-27b-DFlash2-Q8_0.gguf` | Borrador especulativo (`Q8_0`) | 2.056.415.360 |
| `zen6-27b-mmproj-BF16.gguf` | Proyector de vision (`BF16`) | 931.146.048 |
| `zen6-27b-mmproj-Q8_0.gguf` | Proyector de vision (`Q8_0`) | 629.247.168 |

El fichero principal almacena 402 de sus 851 tensores en formato ternario `PTQ1_0`; los 353 restantes estan en `FP32` y 96 en `BF16`.

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna mas alla de la naturaleza multimodal (`image-text-to-text`) y el esquema de cuantizacion. El modelo de lenguaje se almacena en `PTQ1_0`, cuantizacion post-entrenamiento ternaria de 1,75 bits por peso, aplicada a 402 de los 851 tensores; el resto de tensores se conserva en `FP32` o `BF16`, presumiblemente para preservar capas sensibles a la cuantizacion. Los pesos proceden del maestro canonico `zenlm/zen6-gguf` y se ofrecen en ediciones complementarias en NVIDIA NVFP4/FP8 (`zenlm/zen6`) y Apple Silicon MLX (`zenlm/zen6-mlx`).

Se incluye un borrador especulativo DFlash2 en `Q8_0` destinado a decodificacion especulativa junto con los pesos del LM, lo que sugiere aceleracion por verificacion de borradores. No se proporcionan datos sobre volumen de tokens de entrenamiento, composicion del dataset, uso de RLHF o DPO, ni innovaciones de atencion. El empaquetado y el borrador DFlash2 se atribuyen a Hanzo AI, Inc. (San Francisco, CA) y Zoo Labs Foundation bajo licencia Apache-2.0.

## Capacidades

- Generacion de texto conversacional en un pipeline `image-text-to-text`, con soporte multimodal via proyectores de vision (`BF16` y `Q8_0`).
- Tool calling y function calling, segun los tags del modelo.
- Soporte MCP (Model Context Protocol) y flujos agenticos, segun los tags `mcp`, `agentic` y `tool-calling`.
- Decodificacion especulativa mediante el borrador DFlash2 incluido en el repositorio.
- Inferencia verificable y con certificacion post-cuantica orientada a nodos L0/L1 de Lux Network, segun la descripcion de la edicion.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Agentes locales en equipos de consumo: el modelo cabe en menos de 8 GB de VRAM segun la model card, lo que permite ejecutar un agente con tool calling y memoria persistente en un portatil o un equipo de sobremesa con GPU discreta, sin depender de la nube.
- Atencion al cliente multimodal: al aceptar entrada de imagen y texto, puede gestionar conversaciones donde el usuario adjunta capturas de error o facturas y solicita resolucion, integrandose en un backend conversacional.
- Automatizacion de herramientas via MCP: al declarar soporte MCP, se puede conectar a servidores MCP para ejecutar acciones (consultar bases de datos, abrir tickets, leer ficheros) desde un bucle agentico.
- Procesado de documentos con imagenes: extraccion y razonamiento sobre recibos, formularios o etiquetas combinando el proyector de vision (`Q8_0` o `BF16`) con la generacion de texto posterior.
- Inferencia en nodos distribuidos: la edicion esta orientada a nodos L0/L1 de Lux Network con atestacion post-cuantica y verificacion on-chain, por lo que encaja en despliegues con requisitos de trazabilidad de la inferencia.
- Asistentes de codigo con contexto de ficheros y diagramas: el soporte de tool calling permite ciclos de edicion y ejecucion, aunque la longitud de contexto no esta documentada y condiciona el tamano de fichero aconsejable.
- Prototipado rapido en entornos sin GPU dedicada de gama alta: el peso del LM (5,95 GB) y el proyector `Q8_0` (0,63 GB) permiten probar el modelo en estaciones modestas antes de migrar a ediciones NVFP4 o MLX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni comparativas cuantitativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para el modelo de lenguaje: 5,95 GB para `zen6-27b-PTQ1_0.gguf`. Sumando el proyector de vision `Q8_0` (0,63 GB) se alcanzan aproximadamente 6,58 GB; con el proyector `BF16` (0,93 GB) se sube a unos 6,88 GB. Anadiendo el borrador DFlash2 `Q8_0` (2,06 GB) el total ronda los 8,6-8,9 GB.
- La model card indica que el modelo cabe en menos de 8 GB de VRAM mediante `hanzo-engine`, lo que sugiere que esa cifra corresponde al LM sin el borrador especulativo o con gestion de memoria activa.
- GPU recomendadas: la model card menciona ejecucion en CUDA, ROCm, Metal y CPU SIMD dentro de `hanzo-engine`. No se enumeran modelos concretos de GPU; se puede asumir compatibilidad con GPUs de consumo con 8-12 GB de VRAM, aunque no es un dato confirmado en la informacion disponible.
- Opciones de despliegue: `hanzo-engine serve -m ./zen6-gguf/zen6-27b-PTQ1_0.gguf --port 36900`. El formato `PTQ1_0` requiere soporte nativo en el runtime, por lo que no se garantiza la compatibilidad con `llama.cpp`, Ollama, vLLM o TGI en la informacion proporcionada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `luxfi/zen6-gguf` | 1.924.404.480 (metadatos Hub) | No disponible | GGUF `PTQ1_0` + `Q8_0` + `BF16` | Apache-2.0 | Hub: 0 descargas, 0 likes |
| `zenlm/zen6` | No disponible | No disponible | NVIDIA NVFP4/FP8 | No disponible | Edicion complementaria |
| `zenlm/zen6-mlx` | No disponible | No disponible | Apple Silicon MLX | No disponible | Edicion complementaria |

No se dispone de modelos externos comparables con datos verificables en la informacion proporcionada; la comparativa se limita a las ediciones hermanas publicadas por `zenlm`.

## Limitaciones y advertencias

- No hay informacion sobre longitud de contexto, idiomas soportados, sesgos ni evaluaciones de seguridad; cualquier uso en produccion deberia validarse con pruebas propias.
- La cuantizacion ternaria `PTQ1_0` (1,75 bpw) es agresiva: es razonable esperar degradacion frente a la edicion NVFP4/FP8 o MLX, pero no se aportan mediciones para cuantificarla.
- El formato `PTQ1_0` solo es compatible con runtimes que lo soporten de forma nativa (`hanzo-engine` segun la model card); herramientas habituales como `llama.cpp` u Ollama pueden no cargarlo.
- Existe una discrepancia entre el nombre comercial "Zen 6 Mini 27B" y los parametros reportados por el Hub (1.924.404.480), lo que complica dimensionar despliegues y comparar cifras de terceros.
- Riesgo de alucinacion: no documentado; aplica el riesgo habitual de modelos generativos sin evaluacion publica.
- El repositorio registra 0 descargas y 0 likes, y fue creado y actualizado el mismo dia, por lo que no hay evidencia de uso comunitario o validacion externa.
- La licencia Apache-2.0 permite uso comercial, pero las atribuciones de terceros estan detalladas en el fichero NOTICE del repositorio base y conviene revisarlo antes de redistribuir.
- Los ficheros deben verificarse con `SHA256SUMS` y fijarse a una revision concreta (`--revision <full-commit-sha>`) para evitar cambios en snapshots futuros.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/luxfi/zen6-gguf
- Modelo base canonico: https://huggingface.co/zenlm/zen6-gguf
- Edicion NVIDIA NVFP4/FP8: https://huggingface.co/zenlm/zen6
- Edicion Apple Silicon MLX: https://huggingface.co/zenlm/zen6-mlx
- Sumas de verificacion SHA256: https://huggingface.co/zenlm/zen6-gguf/raw/main/SHA256SUMS
- Licencia Apache-2.0: https://huggingface.co/zenlm/zen6-gguf/raw/main/LICENSE
- Aviso legal y atribuciones: https://huggingface.co/zenlm/zen6-gguf/raw/main/NOTICE
- Sitio de Zen LM: https://zenlm.io
- Hanzo AI, Inc.: https://hanzo.ai
- Lux Network: https://lux.network
- Zoo Labs Foundation: https://zoo.ngo
- Zoo Network: https://zoo.network

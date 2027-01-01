# luxfi/zen7-35b-a3b-mlx-4bit

## Resumen

Zen 7 Base 35B-A3B en version MLX 4-bit es la edicion de servicio para memoria unificada de Apple Silicon (MLX) del modelo MoE Zen 7, distribuida por Lux Network a partir del maestro canonico `zenlm/zen7-35b-a3b-mlx-4bit` y desarrollada originalmente por Hanzo AI, Inc. y Zoo Labs Foundation. El modelo combina 35.000 millones de parametros totales con aproximadamente 3.000 millones activos por token, lo que reduce de forma significativa los FLOPs activos por token frente a un transformer denso del mismo tamano.

La arquitectura es un MoE hibrido de 40 capas con 256 expertos enrutados y 8 activos por token, `ple_layer_ids = [2]` y una ventana maxima declarada de 1.048.576 posiciones en `config.json`. Se distribuye cuantizado en 4-bit con cuantizacion afín de MLX (`group_size=64`), con 586 modulos indexados a 4 bits y 76 modulos a 8 bits, lo que da un peso total de 31.416.349.444 bytes repartidos en 8 archivos.

Su relevancia es doble: por un lado, ofrece una via de ejecucion local en Mac con chip Apple Silicon sobre una arquitectura MoE de 35B, y por otro, se publica bajo licencia Apache 2.0 con atestacion post-cuantica y verificacion de inferencia on-chain para nodos L0/L1 de Lux Network. Los tags de la model card lo orientan a `agentic-coding` y soporte MCP, aunque no se detallan las capacidades concretas implementadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrido (transformer con mezcla de expertos); 40 capas, 256 expertos enrutados, 8 activos por token, `ple_layer_ids = [2]` |
| Parametros totales | 35B (segun nombre del modelo; recuento de parametros sin verificar) |
| Parametros activos | 3B por token (segun nombre del modelo) |
| Longitud de contexto | 1.048.576 posiciones maximas en `config.json` |
| Tipos de cuantizacion | MLX affin, `group_size=64`; 586 modulos en 4-bit y 76 modulos en 8-bit |
| Idiomas soportados | Ingles (en), chino (zh), multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (MLX): 2.271 tensores en 7 shards (31.391.799.657 bytes) mas `extras/zen7_loop_weights.safetensors` (24.549.787 bytes) |

Datos adicionales de empaquetado: libreria `mlx`, tarea `text-generation`, `base_model` declarado `zenlm/zen7-35b-a3b-mlx-4bit` con relacion `finetune`. Existen ediciones hermanas en BF16 (`zenlm/zen7-35b-a3b`), NVFP4 (`zenlm/zen7-35b-a3b-nvfp4`) y GGUF ternario (`zenlm/zen7-mini-35b-a3b-GGUF`).

## Arquitectura y entrenamiento

Zen 7 Base 35B-A3B emplea una arquitectura de mezcla de expertos hibrida: 40 capas con 256 expertos enrutados, de los cuales 8 se activan por token, y una capa integrada mediante `ple_layer_ids = [2]`. Ademas del cuerpo principal, el repositorio incluye un archivo de pesos de recurrencia (`extras/zen7_loop_weights.safetensors`, 24.549.787 bytes), lo que apunta a un mecanismo de recurrencia por capas que el propio repositorio denomina "companion recurrence weights". La model card no describe el mecanismo con detalle.

La cuantizacion es especifica de MLX: cuantizacion afín con `group_size=64`, con 586 modulos en 4-bit y 76 en 8-bit, presumiblemente las capas mas sensibles mantenidas en mayor precision. No se publican datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si el modelo paso por RLHF, DPO o fases de RL. Tampoco se especifica si hubo decodificacion especulativa nativa u otras optimizaciones de inferencia. El modelo deriva del maestro `zenlm/zen7-35b-a3b-mlx-4bit`, que a su vez parte del formato BF16 `zenlm/zen7-35b-a3b`.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation`, tags `conversational`).
- Razonamiento y codigo orientado a agentes: los tags incluyen `agentic-coding` y `mcp`, lo que sugiere soporte previsto para flujos de agentes y el protocolo MCP, aunque la model card no documenta la interfaz concreta.
- Soporte multilingue declarado: ingles, chino y multilingue.
- Capacidad de contexto largo: el `config.json` declara hasta 1.048.576 posiciones maximas; no se detalla si la calidad se mantiene en todo el rango ni si se aplica atencion lineal o metodos de extension de contexto.
- Atestacion post-cuantica y verificacion de inferencia on-chain en el contexto de nodos L0/L1 de Lux Network: capacidad de infraestructura, no de la ventana de contexto del modelo.
- Modo de razonamiento extendido, vision, audio o function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de codigo en local para desarrolladores con Mac: el modelo se ejecuta en memoria unificada de Apple Silicon via MLX y `mlx_lm.generate`, lo que permite tener un MoE de 35B activando 3B por token sin depender de GPU dedicada ni de la nube.
- Agente de desarrollo integrado en pipelines MCP: los tags `agentic-coding` y `mcp` lo situan como candidato para conectarse a herramientas y servidores MCP en tareas de edicion y automatizacion de codigo, siempre que el despliegue valide el soporte real de tool calling.
- Procesamiento de documentos extensos en ingles o chino: con una ventana declarada de hasta 1.048.576 posiciones, puede recibir contratos, repositorios o informes largos en una sola pasada, aunque conviene validar la degradacion en contextos muy largos.
- Servicio de inferencia verificable en nodos Lux Network: la edicion se distribuye para nodos L0/L1 con atestacion post-cuantica y verificacion on-chain, ideal para despliegues que requieren trazabilidad criptografica de la inferencia.
- Chat de atencion al cliente multilingue: soporta conversacion multi-turno en ingles y chino sobre una ventana amplia, util para entornos con historial largo.
- Prototipado y evaluacion de arquitecturas MoE: los pesos de recurrencia y las capas `ple_layer_ids` lo convierten en un objeto de estudio para investigacion sobre expertos enrutados y recurrencia, con cuantizacion reproducible en MLX.
- Razonamiento formal asistido: la documentacion enlaza pruebas verificadas por maquina en `proofs.hanzo.ai`, por lo que encaja como capa generativa en flujos de asistencia a demostracion formal, con revision humana obligatoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a `zenlm.io/benchmarks` (HIP-0311 SEI v1.0 y RSI Bench) y a `zenlm.io/witness`, pero no incluye tablas con cifras de MMLU, HumanEval, GSM8K ni comparaciones numericas.

## Requisitos de hardware

- VRAM o memoria unificada: el repositorio ocupa 31,4 GB en disco (aprox. 29,3 GiB) en informacion de pesos cuantizados; la inferencia en MLX requiere al menos esa cifra de memoria unificada disponible, por lo que es practico en Mac con 64 GB o mas y muy ajustado con 32 GB.
- GPU recomendadas: la version MLX esta pensada para Apple Silicon (M2 Pro/Max, M3 Pro/Max, M4 Pro/Max). No esta orientada a GPU NVIDIA.
- Cabida en GPU de consumo: en Mac con memoria unificada de 64 GB o superior si cabe; en GPUs NVIDIA de consumo (por ejemplo RTX 4090 con 24 GB) no cabe esta edicion MLX, y habria que usar la edicion NVFP4 o BF16 con el formato adecuado.
- Opciones de despliegue: `mlx_lm.generate`, `mlx_lm.server`, Hanzo Engine (`hanzo-engine serve -m luxfi/zen7-35b-a3b-mlx-4bit --port 36900`) y descarga con `hf download`. No hay GGUF de esta edicion; existe un GGUF ternario separado en `zenlm/zen7-mini-35b-a3b-GGUF`.
- Latencia y throughput: no disponibles en la informacion proporcionada. Al activar solo unos 3B de parametros por token, la huella de computo esperada es mucho menor que la de un modelo denso de 35B, pero no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato y libreria | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `luxfi/zen7-35b-a3b-mlx-4bit` (esta ficha) | 35B totales, 3B activos (sin verificar) | 1.048.576 declarado | MLX 4-bit, safetensors, libreria `mlx` | Apache 2.0 | Hugging Face, edicion Lux Network |
| `zenlm/zen7-35b-a3b-mlx-4bit` | 35B totales, 3B activos (sin verificar) | 1.048.576 declarado | MLX 4-bit, safetensors | Apache 2.0 | Hugging Face (maestro canonico) |
| `zenlm/zen7-35b-a3b` | 35B totales, 3B activos (sin verificar) | 1.048.576 declarado | BF16 | Apache 2.0 | Hugging Face |
| `zenlm/zen7-35b-a3b-nvfp4` | 35B totales, 3B activos (sin verificar) | 1.048.576 declarado | NVFP4 | Apache 2.0 | Hugging Face (para NVIDIA) |
| `zenlm/zen7-mini-35b-a3b-GGUF` | 35B totales, 3B activos (sin verificar) | no disponible | GGUF ternario | Apache 2.0 | Hugging Face |

Todos los comparables son ediciones del mismo modelo base, no alternativas independientes. No se dispone de informacion sobre modelos de terceros comparables en la documentacion proporcionada.

## Limitaciones y advertencias

- Recuento de parametros sin verificar: el propio prompt de datos advierte de que el recuento no esta verificado, por lo que las cifras de 35B totales y 3B activos proceden del nombre del modelo y no de una comprobacion independiente.
- Cuantizacion agresiva: 586 modulos en 4 bits pueden degradar el rendimiento en tareas de precision (matematicas, codigo, razonamiento largo) frente a la edicion BF16; no hay benchmarks publicados que cuantifiquen la perdida.
- Dependencia de Apple Silicon: la edicion es MLX y no es portable a CUDA; para NVIDIA hay que usar la edicion NVFP4 o BF16.
- Sin datos de entrenamiento: no se conoce la composicion del dataset, ni el uso de RLHF/DPO, lo que impide evaluar sesgos de origen.
- Riesgo de alucinacion: no se publican evaluaciones de fidelidad ni de tasa de alucinacion; la ausencia de benchmarks en la model card hace imposible calificarla.
- Cobertura linguistica: solo se declaran ingles, chino y multilingue; no hay garantia de calidad en castellano.
- Contexto declarado frente a contexto efectivo: 1.048.576 posiciones figuran en `config.json`, pero no hay evidencia publicada de rendimiento mantenido en ese rango.
- Licencia: Apache 2.0 permite uso comercial, pero la model card remite al archivo `NOTICE` con atribuciones de terceros que deben respetarse en redistribuciones.
- Capacidades de agente no documentadas: los tags `agentic-coding` y `mcp` no van acompanados de especificacion de tool calling; hay que validar en pruebas propias antes de produccion.
- Repositorio recien creado: 0 descargas y 0 likes, y fechas de creacion y actualizacion del mismo dia, sin historial de mantenimiento ni verificacion comunitaria.

## Enlaces

- Hugging Face (esta edicion): https://huggingface.co/luxfi/zen7-35b-a3b-mlx-4bit
- Maestro canonico MLX: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-4bit
- Edicion BF16: https://huggingface.co/zenlm/zen7-35b-a3b
- Edicion NVFP4: https://huggingface.co/zenlm/zen7-35b-a3b-nvfp4
- Edicion GGUF ternaria: https://huggingface.co/zenlm/zen7-mini-35b-a3b-GGUF
- Comprobacion de integridad SHA256: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-4bit/raw/main/SHA256SUMS
- Licencia: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-4bit/raw/main/LICENSE
- NOTICE y atribuciones: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-4bit/raw/main/NOTICE
- Benchmarks: https://zenlm.io/benchmarks
- Satori Witness Explorer: https://zenlm.io/witness
- Pruebas formales: https://proofs.hanzo.ai
- Zen LM: https://zenlm.io
- Hanzo AI: https://hanzo.ai
- Lux Network: https://lux.network
- Zoo Labs Foundation: https://zoo.ngo
- zoo.network: https://zoo.network

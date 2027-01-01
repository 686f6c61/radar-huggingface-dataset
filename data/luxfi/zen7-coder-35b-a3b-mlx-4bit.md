# luxfi/zen7-coder-35b-a3b-mlx-4bit

## Resumen

Zen 7 Coder 35B-A3B MLX 4-bit es una distribucion derivada del modelo canonico `zenlm/zen7-coder-35b-a3b-mlx-4bit`, publicada por el usuario `luxfi` como edicion "Lux Network" orientada a nodos L0/L1 de Lux Network, atestacion post-cuantica e inferencia verificable on-chain. El modelo es un especialista en codigo dentro de la familia Zen 7, desarrollado originalmente por Zen LM, Hanzo AI y Zoo Labs Foundation, y empaquetado en formato MLX 4-bit para Apple Silicon.

La arquitectura es un MoE hibrido de 40 capas con 8 expertos enrutados por token de un total de 256, y una ventana declarada de 1.048.576 posiciones. El paquete ocupa 31,4 GB en 8 archivos con cuantizacion mixta (586 modulos a 4 bits y 76 modulos a 8 bits, todos con grupos de 64). La licencia es Apache-2.0 y el unico idioma declarado es ingles.

Su relevancia practica es limitada y debe evaluarse con cautela: la propia model card reconoce que el manifiesto de release no coincide con los checksums actuales de `config.json` y `tokenizer_config.json`, que no acompanan informes de benchmarks y que la certificacion de formato emparejado sigue sin verificar. Las metricas de descargas y likes son cero en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrido (tag `qwen4_moe`), 40 capas, 8 expertos enrutados de 256 por token, `ple_layer_ids = [2]` |
| Parametros totales | 35B-A3B segun el nombre del modelo; el recuento de parametros del repo no esta verificado |
| Parametros activos | A3B segun el nombre del modelo (aproximadamente 3B activos); no verificado |
| Longitud de contexto | 1.048.576 posiciones declaradas (la model card advierte que el limite de posiciones no garantiza calidad de recuperacion en esa longitud) |
| Tipos de cuantizacion | 4-bit y 8-bit en MLX (586 modulos a 4 bits, 76 modulos a 8 bits, tamano de grupo 64) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en MLX, 7 shards (31.391.799.519 bytes de indice), mas `extras/zen7_loop_weights.safetensors` (24.549.824 bytes) |

Datos adicionales del paquete:

| Parametro | Valor |
|---|---|
| Release declarado | `v20261222-v2g-hardortho-a085` |
| Tensores fusionados registrados | 57 |
| Nombres de tensor en el indice | 2.271 |
| Bytes de tensores | 31.391.514.864 |
| Tamano total del repo (8 archivos) | 31.416.349.343 bytes |
| Modelo base | `zenlm/zen7-coder-35b-a3b-mlx-4bit` (finetune); la card cita `zenlm/zen7-35b-a3b` como base del especialista |
| Libreria | MLX |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos (MoE) hibrida: 40 capas, enrutamiento de 8 expertos por token sobre un total de 256, y una lista `ple_layer_ids` con la capa 2 incluida. Los ficheros de pesos incluyen, ademas de los shards principales, un tensor de pesos de recurrencia (`extras/zen7_loop_weights.safetensors`, 24,5 MB) que sugiere un componente recurrente o de bucle en el calculo de estados, aunque la model card no detalla su funcion. La configuracion declara 1.048.576 posiciones de contexto, si bien la propia documentacion advierte que ese limite no implica calidad de recuperacion a esa distancia.

No hay informacion disponible sobre volumen de tokens de entrenamiento, composicion del dataset, uso de RLHF/DPO, ni sobre el proceso de cuantizacion mas alla de la asignacion de bits por modulo. La model card indica explicitamente que no acompanan informes de benchmarks al paquete. El empaquetado anade 57 tensores fusionados y una capa de governsanza orientada a atestacion post-cuantica e inferencia verificable on-chain para nodos L0/L1 de Lux Network.

## Capacidades

- Generacion de codigo y asistencia de programacion agentica (tags `code`, `agentic-coding`, `zen7-coder`).
- Generacion de texto conversacional (`text-generation`, `conversational`).
- Enrutamiento MoE con 8 expertos activos por token, lo que reduce el coste de inferencia respecto a un modelo denso del mismo tamano nominal.
- Inferencia en Apple Silicon mediante MLX, con cuantizacion mixta 4/8 bits que reduce el peso en memoria.
- Ventana de contexto declarada de 1.048.576 posiciones (calidad de recuperacion no verificada a esa longitud).
- Capacidades de tool calling, function calling, modo de razonamiento o soporte multimodal: no disponible en la informacion proporcionada.

## Casos de uso

- Autocompletado y asistencia de codigo local en equipos Apple Silicon: el formato MLX 4-bit permite cargar el modelo en estaciones de trabajo con memoria unificada amplia sin depender de GPUs dedicadas.
- Agentes de programacion en local: el tag `agentic-coding` indica orientacion a flujos multi-paso, aunque no hay datos publicados de tasa de exito en tareas agenticas que permitan validar esta idoneidad.
- Generacion de codigo en pipelines internos con requisitos de soberania de datos: la edicion Lux esta pensada para nodos propios y verifica integridad mediante `SHA256SUMS`.
- Inferencia verificable on-chain: la model card describe atestacion post-cuantica y verificacion de la inferencia como proposito de la edicion, util en escenarios de trazabilidad de auditoria.
- Prototipado de servicios de analisis de codigo en ingles: el modelo solo declara soporte de ingles, por lo que encaja en bases de codigo y documentacion en ese idioma.
- Evaluacion comparativa de cuantizacion en MLX: el paquete mezcla 4 bits y 8 bits con grupos de 64, lo que permite estudiar el impacto de la asignacion de bits por modulo frente al modelo base sin cuantizar.
- Reproduccion controlada de snapshots: la disponibilidad de `SHA256SUMS` y de un comando de descarga con `--revision` facilita replicar exactamente la version usada en un experimento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica literalmente que no acompanan informes de benchmarks al paquete de pesos.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repo ocupa 31,4 GB en disco; la carga en MLX necesita aproximadamente ese volumen mas margen para buffers de activacion y cache KV. El recuento de parametros esta sin verificar, por lo que la estimacion debe tratarse como orientativa a partir del tamano de los ficheros.
- Plataforma recomendada: Apple Silicon con memoria unificada de 48 GB o superior; en configuraciones de 32 GB el margen para cache KV con contextos largos sera muy ajustado.
- GPUs CUDA: no aplica de forma nativa; el paquete esta en formato MLX y requiere conversion a otro formato para usarse en NVIDIA.
- Cabe en GPU de consumo: solo en el ecosistema Apple Silicon (Mac Studio o MacBook Pro con memoria unificada alta). No hay pesos GGUF ni safetensors estandar en este repo.
- Opciones de despliegue: MLX (libreria declarada), `mlx-lm` para generacion local, y `huggingface-cli`/`hf download` con verificacion `shasum -a 256 -c SHA256SUMS`. vLLM, llama.cpp, Ollama y TGI no estan soportados con este formato sin conversion previa.
- Latencia y throughput: no disponible. No hay mediciones publicadas en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `luxfi/zen7-coder-35b-a3b-mlx-4bit` | 35B-A3B (sin verificar) | 1.048.576 declarado | Sin benchmarks publicados | Apache-2.0 | MLX 4/8-bit, 0 descargas |
| `zenlm/zen7-coder-35b-a3b-mlx-4bit` (canonico) | 35B-A3B | 1.048.576 declarado | No disponible | Apache-2.0 | MLX 4-bit |
| `zenlm/zen7-35b-a3b` (base generalista) | 35B-A3B | No disponible | No disponible | No disponible | Referenciado como base del especialista |

El resto de modelos comparables de la misma categoria y tamano: no disponible en la informacion proporcionada. No se aportan cifras de MMLU, HumanEval o GSM8K para ninguno de los tres, por lo que no es posible establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Integridad del paquete: la model card reconoce que el manifiesto de release (`zen_release_manifest.json`) no coincide con los checksums actuales de `config.json` y `tokenizer_config.json`, lo que impide vincular los ficheros publicados con la estampa de release declarada.
- Riesgo de fallo en carga: el indice reporta 31.391.799.519 bytes incluyendo 284.655 bytes de cabeceras de shard, mientras que los tensores ocupan 31.391.514.864 bytes; un loader que valide el indice solo contra bytes de tensores puede rechazar la revision.
- Certificacion de formato emparejado sin verificar, segun la propia documentacion.
- Ausencia de benchmarks: no hay ninguna medicion publicada de calidad de codigo, razonamiento o seguimiento de instrucciones.
- Contexto declarado de mas de un millon de posiciones sin evidencia de calidad de recuperacion a esas longitudes; la model card lo advierte explicitamente.
- Idioma: solo ingles. No hay soporte declarado de castellano ni de otros idiomas, lo que limita su uso en documentacion o bases de codigo con comentarios en espanol.
- Recuento de parametros sin verificar: las cifras 35B y A3B provienen del nombre del modelo, no de una validacion en el repo.
- Plataforma restringida a MLX/Apple Silicon; no hay pesos GGUF ni safetensors compatibles con CUDA, y la conversion a otros formatos anade trabajo de validacion.
- Reputacion del repo: 0 descargas y 0 likes; es una derivacion de terceros (`luxfi`) sobre el paquete canonico, con governance adicional cuya eficacia no esta documentada publicamente.
- Riesgo de alucinacion en codigo: al ser un modelo de generacion de texto sin benchmarks publicados, no hay garantia de correccion sintactica o semantica en tareas de programacion de produccion.
- Sesgos: no disponible. No se documenta analisis de sesgos en la informacion proporcionada.
- Licencia Apache-2.0: permite uso comercial, pero debe consultarse el fichero `NOTICE` de atribuciones del modelo canonico antes de redistribuir.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/luxfi/zen7-coder-35b-a3b-mlx-4bit
- Modelo canonico: https://huggingface.co/zenlm/zen7-coder-35b-a3b-mlx-4bit
- Modelo base generalista: https://huggingface.co/zenlm/zen7-35b-a3b
- Checksums del repositorio: https://huggingface.co/zenlm/zen7-coder-35b-a3b-mlx-4bit/raw/main/SHA256SUMS
- Licencia: https://huggingface.co/zenlm/zen7-coder-35b-a3b-mlx-4bit/raw/main/LICENSE
- Atribuciones: https://huggingface.co/zenlm/zen7-coder-35b-a3b-mlx-4bit/raw/main/NOTICE
- Zen LM: https://zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Lux Network: https://lux.network

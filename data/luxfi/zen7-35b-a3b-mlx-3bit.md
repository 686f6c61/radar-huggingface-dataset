# luxfi/zen7-35b-a3b-mlx-3bit

## Resumen

`luxfi/zen7-35b-a3b-mlx-3bit` es un paquete de cuantizacion de 3 bits en formato MLX del modelo Zen 7 Base 35B-A3B, una arquitectura hibrida MoE de 40 capas desarrollada por Zen LM (Hanzo AI, Inc., San Francisco) y distribuida por el usuario `luxfi` bajo la denominacion "Lux Network Edition". Es un derivado (finetune) de `zenlm/zen7-35b-a3b-mlx-3bit`, orientado a inferencia verificable en nodos L0/L1 de Lux Network sobre hardware Apple Silicon.

El modelo resuelve el problema de desplegar un modelo MoE grande (256 expertos, 8 enrutados por token) en equipos con memoria unificada limitada, aplicando cuantizacion de 3 bits a 586 modulos y de 8 bits a 76, todos con grupos de 64. Su relevancia actual radica en la combinacion de un contexto declarado de 1.048.576 posiciones con un formato nativo de MLX y un mecanismo de atestacion post-cuantica, aunque la propia model card advierte de que no acompanan informes de benchmark.

El repositorio ocupa 24,5 GB repartidos en 5 shards de safetensors (24.487.391.175 bytes) mas un archivo de pesos de recurrencia (`zen7_loop_weights.safetensors`, 24.549.787 bytes). El recuento de parametros no esta verificado y no debe inferirse de esa cifra.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido MoE; 40 capas; 8 expertos enrutados de 256 por token; `ple_layer_ids = [2]`; pesos de recurrencia adicionales |
| Parametros totales | No disponible (recuento sin verificar; no inferir del tamano de pesos) |
| Parametros activos | No disponible (el sufijo "A3B" sugiere ~3B activos, pero no esta confirmado en la informacion disponible) |
| Longitud de contexto | 1.048.576 posiciones declaradas en `config.json` |
| Tipos de cuantizacion | MLX en dos niveles: 3 bits en 586 modulos y 8 bits en 76 modulos, con grupos de 64 |
| Idiomas soportados | Ingles (en), chino (zh), multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), 5 shards mas un safetensors de pesos de recurrencia |

## Arquitectura y entrenamiento

Se trata de un modelo Mixture-of-Experts hibrido con 40 capas y 256 expertos, de los cuales 8 se enrutan por token. La configuracion incluye `ple_layer_ids = [2]`, un parametro especifico de la familia Qwen4 MoE, y un limite de posiciones de 1.048.576. Ademas de los shards principales, el paquete incorpora un archivo independiente de pesos de recurrencia (`extras/zen7_loop_weights.safetensors`, 24,5 MB), lo que apunta a un mecanismo de reutilizacion de capas o iteracion recurrente; la model card no describe el detalle de ese componente.

El etiquetado de arquitectura es `qwen4_moe` y el modelo se presenta como "Zen 7 Hybrid MoE". Esta publicacion es un finetune del paquete MLX `zenlm/zen7-35b-a3b-mlx-3bit` y pertenece al release `v20261215-nullspace-v2f-r3`. Existe un paquete BF16 de referencia (`zenlm/zen7-35b-a3b`, release `v20261219-v2g-enso-v2-hardortho-a085`), pero la model card indica expresamente que los registros disponibles no establecen que esta exportacion MLX derive de esa revision BF16. No se proporcionan datos sobre volumen de entrenamiento, composicion del dataset, RLHF/DPO ni proceso de cuantizacion mas alla de los parametros de bits y grupos. La certificacion de formato emparejado figura como no verificada.

## Capacidades

- Generacion de texto conversacional y completado de contexto largo (hasta 1.048.576 posiciones declaradas).
- Programacion agente ("agentic-coding" en las etiquetas): generacion y edicion de codigo orientada a tareas multi-paso.
- Integracion con MCP (`mcp` en las etiquetas): interoperabilidad con el Model Context Protocol para exponer herramientas a agentes.
- Modo "freehand" declarado en las etiquetas del repositorio; la model card no detalla en que consiste.
- Capacidad multilingue con soporte nativo de ingles y chino.
- Enrutamiento MoE que activa solo 8 de 256 expertos por token, lo que reduce el coste de inferencia frente a un modelo denso equivalente.
- Atestacion post-cuantica y trazabilidad mediante sumas SHA-256 incluidas (`SHA256SUMS`).

## Casos de uso

- Asistente de programacion agente en local sobre Apple Silicon: las etiquetas `agentic-coding` y `mcp` indican que el modelo esta pensado para flujos donde un agente invoca herramientas externas; el formato MLX evita la conversion a GGUF en Mac con chip Apple.
- Edicion y refactorizacion sobre repositorios grandes: el contexto declarado de 1.048.576 posiciones permite cargar ficheros o arboles de codigo largos, aunque la calidad de recuperacion en esa longitud no esta garantizada por el propio autor.
- Inferencia verificable en red blockchain: destinado a nodos L0/L1 de Lux Network con atestacion post-cuantica; el paquete incluye sumas SHA-256 y permite reproducir un snapshot con `--revision` y el commit ID.
- Servicio conversacional multilingue para usuarios en ingles y chino, aprovechando el enrutamiento MoE para mantener baja la latencia por token.
- Generacion de codigo en pipelines de CI/CD: se puede integrar como paso de revision automatica, con la precaucion de validar el resultado frente a los tests del proyecto.
- Prototipado de agentes con MCP en estaciones de trabajo con memoria unificada: el peso de 24,5 GB encaja en equipos de gama alta con 64 GB de memoria unificada, evitando servidores GPU dedicados.
- Investigacion sobre cuantizacion Mixta de MoE: el reparto 3 bits / 8 bits con grupos de 64 sobre 586 y 76 modulos respectivamente es un caso de estudio reproducible para medir perdida de calidad por capa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica de forma explicita que "no benchmark report for this package accompanies the weights", por lo que no hay cifras de MMLU, HumanEval, GSM8K ni de ninguna otra evaluacion para este paquete cuantizado.

## Requisitos de hardware

- VRAM o memoria unificada: el repositorio pesa 24,5 GB en disco; la carga completa requiere al menos ese espacio en memoria unificada, mas el espacio de trabajo para la KV cache.
- Hardware objetivo: Apple Silicon con libreria MLX, orientado a nodos L0/L1 de Lux Network. No se declara soporte nativo para GPU NVIDIA en este paquete.
- Equipos consumer: cabe en Mac Studio o MacBook Pro con 32 GB de memoria unificada en configuracion ajustada, y con holgura en equipos de 64 GB o superiores. No es un paquete para tarjetas de video de 24 GB.
- Despliegue: la libreria declarada es `mlx`. Otros motores (vLLM, llama.cpp, Ollama, TGI) no se mencionan como soportados para este formato; requeririan convertir desde BF16, y la correspondencia entre esta exportacion y la revision BF16 no esta establecida.
- Latencia y throughput: no disponibles.
- Contexto: cargar 1.048.576 posiciones exige memoria adicional para KV cache muy superior a la del propio modelo; no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| luxfi/zen7-35b-a3b-mlx-3bit | No disponible (recuento sin verificar) | 1.048.576 posiciones declaradas | Apache-2.0 | Hugging Face, formato MLX, 3 bits |
| zenlm/zen7-35b-a3b-mlx-3bit | No disponible | No disponible | Apache-2.0 segun el derivado | Hugging Face, modelo base de este paquete |
| zenlm/zen7-35b-a3b (BF16) | No disponible | No disponible | Apache-2.0 segun el derivado | Hugging Face, revision `v20261219-v2g-enso-v2-hardortho-a085` |

No hay datos de rendimiento publicados para ninguno de estos paquetes, de modo que la comparativa se limita a formato, licencia y procedencia. Otros modelos de la misma categoria (Qwen/MoE abiertos de uso general) no aparecen mencionados en la informacion disponible.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no existe evidencia publicada de calidad para este paquete cuantizado a 3 bits.
- La cuantizacion de 3 bits en 586 modulos puede degradar la precision, especialmente en razonamiento y codigo; debe validarse en el caso de uso concreto.
- El contexto declarado de 1.048.576 posiciones no implica calidad de recuperacion en esa longitud; la propia model card advierte que el limite de posiciones, por si solo, no lo establece.
- Trazabilidad incompleta: los registros disponibles no confirman que esta exportacion MLX provenga de la revision BF16 publicada, y la certificacion de formato emparejado figura como no verificada.
- El recuento de parametros no esta verificado; no deben extraerse conclusiones de tamano ni de memoria a partir de los ficheros.
- Sesgos: no disponibles; no se documenta analisis de sesgo ni composicion del dataset de entrenamiento.
- Riesgo de alucinacion: no cuantificado, pero aplicable al ser un modelo generativo sin evaluacion publicada.
- Idiomas: cobertura documentada de ingles y chino; el rendimiento en castellano u otras lenguas no esta evaluado.
- Licencia: Apache-2.0 permite uso comercial con atribucion; deben revisarse `LICENSE` y `NOTICE` del repositorio base `zenlm/zen7-35b-a3b-mlx-3bit` para las condiciones completas.
- Compromiso del repositorio: 0 descargas y 0 me gusta en el momento del registro, sin historial de uso que sirva como senal de calidad.
- Dependencia de ecosistema: al ser un paquete MLX, el despliegue en produccion sobre Linux o GPU NVIDIA requiere conversion previa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/luxfi/zen7-35b-a3b-mlx-3bit
- Modelo base MLX: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-3bit
- Paquete BF16 de referencia: https://huggingface.co/zenlm/zen7-35b-a3b
- Sumas de verificacion: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-3bit/raw/main/SHA256SUMS
- Kit de codigo: https://zenlm.io
- Hanzo AI, Inc.: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Lux Network: https://lux.network

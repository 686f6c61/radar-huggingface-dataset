# hanzoai/zen7-coder-35b-a3b-nvfp4

## Resumen

Zen 7 Coder 35B-A3B NVFP4 es un modelo de lenguaje especializado en ingenieria de software y programacion agentica, publicado por Hanzo AI como edicion empresarial derivada del modelo canonico `zenlm/zen7-coder-35b-a3b-nvfp4`. Pertenece a la familia Zen 7 de arquitectura MoE hibrida y esta afinado (finetune) sobre el backbone `zenlm/zen7-35b-a3b-nvfp4` para tareas de codigo y flujos de trabajo con agentes.

El modelo combina 35.000 millones de parametros totales con 3.000 millones activos por token, lo que permite una inferencia mas economica que un modelo denso equivalente. Incorpora cuantizacion NVIDIA NVFP4 (formato de 4 bits en punto flotante) que reduce el peso del checkpoint a unos 46,9 GB distribuidos en 7 shards mas un archivo de pesos de recurrencia complementario.

Resulta relevante porque ofrece un perfil de codigo especializado con soporte de entrada multimodal (image-text-to-text), etiquetas de integracion con MCP para llamadas a herramientas, y licencia Apache 2.0 permisiva para uso comercial, orientado a despliegues en produccion sobre infraestructura con GPU de ultima generacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida con atencion y recurrencia complementaria (`qwen4_moe`), 40 capas, 256 expertos enrutados con 8 activos por token |
| Parametros totales | 35B (35.000 millones) |
| Parametros activos | 3B (3.000 millones) por token |
| Longitud de contexto | 1.048.576 posiciones maximas (segun `config.json`) |
| Tipos de cuantizacion | NVFP4 (FP4 de NVIDIA), con etiqueta adicional `8-bit` y `modelopt` en metadatos; no se detalla el esquema exacto del archivo complementario |
| Idiomas soportados | ingles (`en`) y multilingue (`multilingual`, sin lista detallada) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (7 shards, 124.267 tensores; archivo `extras/zen7_loop_weights.safetensors` para pesos de recurrencia) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Mixture-of-Experts (MoE) hibrida con atencion sobre 40 capas y 256 expertos enrutados, activando 8 por token. La model card indica un parametro `ple_layer_ids = [2]` y capacidades de posicionamiento hasta 1.048.576 tokens en la configuracion. Se describe como derivado del backbone `zenlm/zen7-35b-a3b-nvfp4`, sobre el que se han fusionado 57 tensores densos especialistas (delta specialist) orientados a ingenieria de software. Ademas, el paquete incluye un archivo de pesos de recurrencia complementario (`zen7_loop_weights.safetensors`, 24,5 MB), lo que sugiere un componente recurrente o de "loop" acoplado al flujo de atencion.

La cuantizacion es NVIDIA NVFP4, un formato de 4 bits en punto flotante optimizado para aceleradores NVIDIA. El checkpoint ocupa 46.877.916.132 bytes en 7 shards (124.267 tensores) y el total con pesos complementarios asciende a 46.902.465.956 bytes en 8 archivos. No se proporciona en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF, DPO u otras fases de alineamiento. Tampoco se detalla el mecanismo exacto de la recurrencia ni de los tensores especialistas, ni la innovacion tecnica detras de las referencias a `qsa` presentes en los tags.

## Capacidades

- Generacion de texto y razonamiento especializado en codigo y ingenieria de software.
- Capacidades de programacion y desarrollo de software (tags `coding`, `software-engineering`).
- Soporte de integracion con MCP (Model Context Protocol) para llamadas a herramientas y orquestacion de agentes.
- Capacidad multimodal de entrada: pipeline `image-text-to-text` (imagen + texto a texto).
- Modo conversacional multi-turno.
- Soporte multilingue (no se especifica la lista de idiomas cubiertos).
- Razonamiento agentico y en multiples pasos, orientado a flujos de trabajo automatizados.
- No se documenta explicitamente soporte de audio, ni un "thinking mode" que la model card describa fuera de las referencias a qsa; la informacion sobre etiquetas think no esta presente en la model card.

## Casos de uso

- Asistente de programacion en IDE: autocompletado y generacion de funciones a partir de contexto de codigo, aprovechando la ventana de hasta 1.048.576 posiciones para incluir repositorios grandes sin truncar.
- Agentes autonomos de ingenieria: ejecucion de tareas multi-paso con llamadas a herramientas via MCP, como consultar repositorios, ejecutar tests y proponer parches.
- Revision de codigo automatizada en CI/CD: analisis de pull requests integrando el modelo en pipelines de integracion continua para detectar errores y proponer mejoras.
- Migracion y refactorizacion de codigo: transformacion de bases de codigo largas gracias al contexto extendido y la capacidad de razonamiento sobre software.
- Generacion de pruebas y documentacion tecnica: produccion de tests unitarios y documentacion a partir de especificaciones o del propio codigo.
- Atencion al cliente tecnica y soporte a desarrolladores: conversaciones multi-turno con contexto largo para resolver dudas de integracion de API o incidentes.
- Asistencia en entornos empresariales desplegados en Hanzo Cloud o `api.hanzo.ai`: la edicion Hanzo esta pensada para uso empresarial y agentico en esa infraestructura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a enlaces externos (`zenlm.io/benchmarks` con HIP-0311 SEI v1.0 y RSI Bench, `zenlm.io/witness` y `proofs.hanzo.ai`), pero no se proporcionan cifras numericas de MMLU, HumanEval, GSM8K ni otros conjuntos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint ocupa aproximadamente 46,9 GB en disco en formato NVFP4; no se da una estimacion oficial de VRAM de inferencia en la informacion disponible. Como orientacion general, un checkpoint FP4 de este tamano requiere al menos capacidad equivalente al peso mas activaciones y cache KV, que dependeran de la longitud de contexto utilizada.
- GPU recomendadas: por el formato NVFP4 y el soporte documentado de vLLM con `--trust-remote-code`, se orienta a aceleradores NVIDIA compatibles con FP4; no se enumeran modelos concretos en la informacion disponible.
- Viabilidad en GPU de consumo: no se confirma en la informacion disponible; el tamano del checkpoint (~46,9 GB) excede ampliamente la VRAM de GPUs consumer habituales.
- Opciones de despliegue: `hanzo-engine serve -m hanzoai/zen7-coder-35b-a3b-nvfp4 --port 36905` y `vllm serve hanzoai/zen7-coder-35b-a3b-nvfp4 --trust-remote-code`. No se documenta soporte de llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. Como referencia estructural, el propio modelo base canonico `zenlm/zen7-coder-35b-a3b-nvfp4` y el backbone `zenlm/zen7-35b-a3b-nvfp4` comparten la familia Zen 7 y la arquitectura MoE 35B-A3B, pero tampoco se ofrecen metricas comparativas en la informacion disponible.

## Limitaciones y advertencias

- No se documentan sesgos conocidos ni evaluaciones de seguridad en la informacion disponible.
- Riesgo de alucinacion en generacion de codigo no cuantificado; no hay tasas de error publicadas.
- La lista de idiomas soportados no detalla que idiomas cubre `multilingual`; el rendimiento fuera del ingles no esta verificado.
- Aunque la licencia es Apache 2.0 (permisiva para uso comercial), existen avisos y atribuciones de terceros en el archivo NOTICE que conviene revisar antes de redistribuir.
- El modelo esta cuantizado en NVFP4, lo que puede implicar perdida de precision respecto al modelo de referencia; no se documenta la degradacion.
- Requiere `--trust-remote-code` en vLLM, lo que implica ejecutar codigo del repositorio y debe evaluarse en entornos de produccion.
- Es una edicion derivada por finetune de un modelo canonico de terceros (zenlm); su mantenimiento y soporte dependen del emisor.
- El recuento de parametros indicado por el autor no esta verificado; conviene validar el tamano real de los pesos antes de dimensionar infraestructura.

## Enlaces

- Hugging Face (edicion Hanzo): https://huggingface.co/hanzoai/zen7-coder-35b-a3b-nvfp4
- Modelo canonico: https://huggingface.co/zenlm/zen7-coder-35b-a3b-nvfp4
- Backbone Zen 7: https://huggingface.co/zenlm/zen7-35b-a3b-nvfp4
- Benchmarks: https://zenlm.io/benchmarks
- Diagnostico (Satori Witness Explorer): https://zenlm.io/witness
- Pruebas formales: https://proofs.hanzo.ai
- Hanzo AI: https://hanzo.ai
- Zen LM: https://zenlm.io
- Zoo Labs Foundation: https://zoo.ngo y https://zoo.network
- Licencia Apache 2.0: https://huggingface.co/zenlm/zen7-coder-35b-a3b-nvfp4/raw/main/LICENSE
- NOTICE: https://huggingface.co/zenlm/zen7-coder-35b-a3b-nvfp4/raw/main/NOTICE
- SHA256SUMS: https://huggingface.co/zenlm/zen7-coder-35b-a3b-nvfp4/raw/main/SHA256SUMS

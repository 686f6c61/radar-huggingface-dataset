# ddh0/Qwen4-35B-A3B-GGUF

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje de arquitectura Mixture of Experts (MoE) desarrollado por el equipo Qwen de Alibaba. La nomenclatura indica 35B parámetros totales con aproximadamente 3B parámetros activos por token, lo que lo sitúa en la categoría de modelos eficientes en inferencia: alta capacidad paramétrica con un coste computacional por token reducido. El repositorio aquí descrito, publicado por el usuario ddh0, contiene cuantizaciones GGUF del modelo original pensadas para su ejecución con llama.cpp y ecosistemas compatibles.

La ficha se centra en el paquete de cuantizaciones GGUF, no en los pesos originales en BF16. El autor incluye versiones BF16, Q8_0 y una mezcla de 5.12 bits por peso (bpw), además de una capa MTP (Multi-Token Prediction) integrada en el archivo para decodificación especulativa, y una matriz de importancia (imatrix) calibrada con un dataset propio. El repositorio ocupa 419,6 GB, coherente con la inclusión de múltiples variantes de cuantización de un modelo de 56,4 mil millones de parámetros reales según safetensors.

Es relevante para desarrolladores que quieran desplegar un MoE grande en hardware local o en servidores con llama.cpp, aprovechando la capa MTP para acelerar la generación y las cuantizaciones mixtas para reducir requisitos de memoria sin degradar en exceso la calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) tipo transformer, con capa MTP (Multi-Token Prediction) |
| Parametros totales | 56.376.690.560 (56,4B) segun safetensors; la nomenclatura comercial indica 35B-A3B |
| Parametros activos | aproximadamente 3B por token (segun nomenclatura A3B); no confirmado en la informacion disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, Q8_0, mezcla 5.12 bpw (iq4_nl en `per_layer_token_embd` y `ffn_gate_up_exps`, q6_k en `ffn_down_exps`, f32 en `ple_conv1d`, `beta_alpha`, `output_hc_`) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (safetensors para el modelo base) |

## Arquitectura y entrenamiento

El modelo base es un transformer con capas MoE, donde cada token activa un subconjunto de expertos (de ahí la denominación A3B, con unos 3B parámetros activos). La cuantización GGUF incluida en este repositorio incorpora dos modificaciones técnicas destacables: por un lado, fusiona las puertas y las proyecciones up de los expertos en un único tensor `ffn_gate_up_exps`, lo que simplifica el grafo de cómputo y resulta ligeramente más eficiente en inferencia; por otro, incluye la capa MTP en el propio archivo (bloque `blk.40`), lo que permite usar decodificación especulativa con un borrador interno sin necesidad de un modelo draft separado.

El proceso de cuantización emplea una imatrix calibrada con el dataset `ddh0_imat_calibration_data_v2.txt` y aplica tipos de tensor específicos por componente: los tensores sensibles (`ple_conv1d`, `beta_alpha`, `output_hc_`) se mantienen en f32, mientras que las proyecciones de expertos se cuantizan a iq4_nl y `ffn_down_exps` a q6_k, dando como resultado una mezcla de 5.12 bpw. La model card indica que la aceptación del draft de la capa MTP fue actualizada y corregida según un commit del repositorio base. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo original.

## Capacidades

- Generación de texto conversacional: el tag `conversational` del repositorio sugiere uso en diálogo multi-turno.
- Razonamiento y generación de código: capacidades esperables en un modelo de la familia Qwen4, aunque no confirmadas en la información disponible.
- Decodificación especulativa mediante capa MTP integrada, que acelera la generación en llama.cpp.
- Compatibilidad con endpoints (`endpoints_compatible`), lo que facilita su exposición como API.
- Soporte multilingüe: no disponible en la información proporcionada.
- Tool calling y function calling: no disponible.
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Despliegue local de un MoE grande en estaciones de trabajo: la cuantización de 5.12 bpw permite cargar el modelo en configuraciones con menos VRAM que el BF16, manteniendo los tensores críticos en f32 para preservar estabilidad numérica. Adecuado para prototipado e investigación sin infraestructura de datacenter.
- Servicio de chat conversacional autoalojado: con llama.cpp o servidores compatibles, el modelo puede atender conversaciones multi-turno; la capa MTP reduce la latencia por token en decodificación especulativa.
- Generación de código en pipelines internos: si el modelo base conserva las capacidades de código de la familia Qwen, podría integrarse en asistentes de programación; conviene validar con benchmarks propios antes de producción.
- Evaluación comparativa de cuantizaciones: el repositorio incluye BF16, Q8_0 y 5.12 bpw, lo que permite medir la degradación de calidad entre variantes con el mismo imatrix y configuración de llama-quantize.
- Investigación sobre decodificación especulativa: la inclusión de la capa MTP en el archivo GGUF facilita experimentos de aceptación de draft y throughput sin gestionar un modelo borrador aparte.
- Backend de API compatible con endpoints: el tag `endpoints_compatible` permite montar un servicio HTTP sobre el modelo para aplicaciones internas de generación de texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: para la variante de 5.12 bpw, un modelo de 56,4B parámetros requiere aproximadamente 36 GB para los pesos, más overhead de contexto y caché KV; el BF16 completo supera los 110 GB.
- GPU recomendadas: A100 80 GB o H100 para BF16; RTX 4090 (24 GB) no cabe la variante de 5.12 bpw en una sola GPU, pero podría caber en configuraciones multi-GPU o con offload a CPU.
- Consumer GPU: posible con offload parcial a RAM en GPUs de 24 GB o más, a costa de latencia; no cabe íntegramente en GPUs de 16 GB o menos.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama y servidores compatibles con GGUF; vLLM y TGI requerirían los pesos originales en safetensors, no las cuantizaciones GGUF.
- Latencia y throughput: no disponibles; la capa MTP debería mejorar la velocidad de decodificación respecto a generación autoregresiva pura, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (este repo, GGUF) | 56,4B | ~3B | no disponible | no disponible | GGUF |
| Modelo base Qwen/Qwen4-35B-A3B | 56,4B | ~3B | no disponible | no disponible | safetensors |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables de la misma categoría (MoE de ~35B con ~3B activos) en la documentación proporcionada, por lo que no se puede establecer una comparativa de rendimiento fiable.

## Limitaciones y advertencias

- La licencia no está indicada en la información disponible; antes de uso comercial debe consultarse la licencia del modelo base Qwen/Qwen4-35B-A3B.
- Las cuantizaciones GGUF introducen pérdida de precisión respecto al BF16; la variante de 5.12 bpw puede degradar tareas sensibles (matemáticas, código) y conviene validarla con evaluaciones propias.
- Riesgo de alucinación inherente a los modelos de lenguaje; no hay datos específicos de mitigación en la información disponible.
- Los idiomas soportados no están documentados en este repositorio; no asumir cobertura multilingüe sin verificar el modelo base.
- El tamaño del repositorio (419,6 GB) implica requisitos de almacenamiento considerables y descargas largas.
- La capa MTP requiere versiones de llama.cpp que soporten decodificación especulativa con draft interno; versiones antiguas pueden ignorarla o fallar.
- No hay información sobre sesgos, filtros de seguridad ni moderación aplicados al modelo base.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ddh0/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Commit de corrección de aceptación del draft MTP: https://huggingface.co/Qwen/Qwen4-35B-A3B/commit/e45bb9529f2e6c3f4c2c91984926a3e1619f296d
- Dataset de calibración de imatrix: https://huggingface.co/ddh0/imatrices/raw/main/ddh0_imat_calibration_data_v2.txt

# goodmai/Raon-1-mini-PV-MACaQ-3bit-Affine-MLX

## Resumen

Raon-1-mini-PV-MACaQ-3bit-Affine-MLX es una versión cuantizada a 3 bits del modelo KRAFTON/Raon-1-mini, publicada por el usuario goodmai y orientada a ejecución en Apple Silicon mediante MLX y el runtime Basalt. Se trata de un fine-tuning cuantizado del modelo base, no de un entrenamiento desde cero: el autor aplica una técnica propia denominada PV-MACaQ (rotación Walsh-Hadamard por bloques de 64, equilibrado de canales mediante `pre_scale`, barrido de clip-ratio y ajuste por mínimos cuadrados en P/V) para reducir el error de cuantización respecto a la cuantización RTN (round-to-nearest) de 3 bits.

El modelo conserva la arquitectura híbrida del original, con atención RDA y MLA distribuida en 161 módulos 2D y una mezcla de expertos (MoE) apilada en 3D con 128 expertos por capa en las capas 1 a 24 (72 módulos `MACaQSwitchLinear`), además de 77 módulos de backbone y compartidos. El resultado ocupa 13,74 GB en cuatro shards y se distribuye en formato safetensors para la librería mlx.

Su relevancia reside en que permite desplegar un MoE de gran tamaño en hardware de consumo de Apple con cuantización agresiva, manteniendo una mejora medible de la señal frente a RTN 3 bits: +1,13 dB de SQNR medio y una reducción del 22,9% de MSE en los expertos enrutados. La información pública sobre el modelo es escasa (69 descargas, 0 likes, sin pipeline, licencia ni idiomas declarados).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con atención RDA y MLA (`Raon1RDA`, `Raon1MLA`) y MoE apilado en 3D con 128 expertos por capa (capas 1 a 24) según la model card |
| Parámetros totales | No disponible (el recuento publicado en Hugging Face está sin verificar) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | 3 bits affine PV-MACaQ en 161 módulos de atención y 72 módulos MoE; 8 bits affine en 77 módulos de backbone y compartidos; BF16/F32 en normas, mHC streams, conv1d, puertas escalares RDA, routers, `reasoning_effort_steering` y `kv_b_proj` |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (4 shards, 13,74 GB), librería mlx |

Detalles de cuantización declarados por el autor:

| Parámetro | Valor |
|---|---|
| `group_size` | 64 |
| `hadamard_block` | 64 |
| `scale_dtype` | bfloat16 |
| `per_expert_pre_scale` | true en los módulos MoE |
| Origen de los expertos MoE | Decodificados desde MXFP8 |
| Tamaño de salida | 13,74 GB en 4 shards |
| Tiempo de conversión (Colab, doble variante) | 4651,0 s |

## Arquitectura y entrenamiento

La model card indica que el modelo deriva de KRAFTON/Raon-1-mini y describe una arquitectura de atención mixta con módulos principales `Raon1RDA` y `Raon1MLA` repartidos en 161 módulos 2D, junto con una capa MoE apilada en 3D que contiene 128 expertos por capa en las capas 1 a 24, agrupados en 72 módulos `MACaQSwitchLinear`. También existen 77 módulos de backbone y compartidos (`embed_tokens`, `lm_head`, `layers.0.mlp` y los `shared_experts` de las capas 1 a 24), cuantizados en 8 bits affine. Componentes estructurales como las normas, los mHC streams, las convoluciones unidimensionales, las puertas escalares RDA, los routers y `kv_b_proj` se mantienen en BF16 o F32.

El proceso de cuantización combina rotación Walsh-Hadamard por bloques de 64, equilibrado de canales, barrido de clip-ratio y ajuste cerrado por mínimos cuadrados en P/V. Según los datos del autor, esta estrategia mejora la SQNR media de 14,30 dB (RTN 3 bits) a 15,43 dB (+1,13 dB) y reduce el error cuadrático medio un 23,7% en la atención y un 22,9% en los expertos MoE enrutados. No se aportan datos sobre el volumen de tokens de entrenamiento, composición del dataset, proceso de alineamiento (RLHF/DPO) ni si el fine-tuning modificó los pesos respecto al modelo base. No hay información disponible sobre modalidades adicionales como visión o audio.

## Capacidades

- Generación de texto autoregresiva con backbone y capa de salida cuantizados en 8 bits.
- Soporte declarado de razonamiento, evidenciado por la presencia de `reasoning_effort_steering` en la arquitectura de la model card (no se describe su funcionamiento ni si el modelo emite etiquetas think).
- Atención mixta con módulos RDA y MLA, lo que sugiere mecanismos de atención lineal y de atención multi-cabeza latente, si bien no se documentan métricas ni configuración.
- Mezcla de expertos con 128 expertos por capa y expertos compartidos en las capas 1 a 24.
- Ejecución local en Apple Silicon vía MLX.
- Servicio local mediante Basalt con API compatible con OpenAI (`/v1/*`), API de Anthropic (`/v1/messages`) y soporte MCP (`basalt serve --mcp`), lo que habilita integración con clientes y agentes existentes.
- Tool calling y razonamiento multi-paso: no disponibles en la información proporcionada.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Servicio local en Mac con GPU integrada: ejecutar el modelo con `basalt serve --model goodmai/Raon-1-mini-PV-MACaQ-3bit-Affine-MLX --rest` permite exponer un endpoint compatible con OpenAI en una máquina Apple Silicon sin GPU dedicada de datacenter, usando los 13,74 GB de pesos en safetensors MLX.
- Integración con clientes de la API de Anthropic: el soporte de `/v1/messages` en Basalt permite apuntar herramientas que hablan el protocolo de Anthropic (por ejemplo, clientes de agentes de código) al servidor local sin adaptadores propios.
- Orquestación de agentes vía MCP: al servir con MCP, el modelo puede participar en flujos donde el cliente exige un servidor de herramientas MCP; útil para prototipos de agentes en local antes de escalar a infraestructura de pago.
- Experimentación académica con cuantización de MoE: investigadores interesados en cuantización post-entrenamiento 3 bits pueden tomar esta ficha como referencia de una metodología reproducible (rotación Walsh-Hadamard, clip-ratio, mínimos cuadrados en P/V) y comparar su SQNR y MSE con RTN 3 bits.
- Despliegue en entornos con privacidad de datos: al ejecutarse íntegramente en local mediante MLX sobre Metal, el modelo apto para tareas donde los datos no pueden salir del equipo, como análisis de documentos internos o procesamiento de texto confidencial.
- Estudiante o equipo con presupuesto reducido: permite probar un MoE de 128 expertos por capa en 3 bits y 13,74 GB sin contratar instancias GPU en la nube, útil para evaluación inicial de la familia Raon-1 antes de decidir si migrar al modelo base en BF16.

Estos casos asumen que el modelo hereda las capacidades del base KRAFTON/Raon-1-mini, que no se detallan en la información disponible; el rendimiento real en cada escenario no está documentado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los únicos datos numéricos son métricas de cuantización y calidad de reconstrucción:

| Métrica | Valor |
|---|---|
| SQNR 3 bits RTN media | 14,30 dB |
| SQNR 3 bits PV-MACaQ media | 15,43 dB (+1,13 dB) |
| Reducción de MSE en atención frente a RTN 3 bits | 23,7% |
| Reducción de MSE en expertos MoE enrutados frente a RTN 3 bits | 22,9% |
| Reducción de MSE global frente a RTN 3 bits | 22,9% |
| Tamaño de salida | 13,74 GB en 4 shards |
| Tiempo de conversión de doble variante en Colab | 4651,0 s |

No hay datos de latencia, throughput, perplejidad ni evaluación de calidad de generación tras la cuantización.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 13,74 GB de pesos en disco, distribuidos en 4 shards; la memoria de trabajo necesitará adicionalmente el contexto y los buffers de activación del MoE. No disponible el pico exacto de memoria.
- Entorno objetivo: Apple Silicon con soporte MLX y Metal según los tags (`apple-silicon`, `mlx`). No se garantiza ejecución en GPUs NVIDIA o AMD con este formato de pesos.
- GPU recomendadas: no disponibles; el modelo está empaquetado para MLX, no para CUDA.
- ¿Cabe en GPU de consumo? En Apple Silicon de gama alta con memoria unificada (por ejemplo, M3/M4 Max con 64 GB o más) resultaría factible en términos de tamaño de pesos; para configuraciones de 16 o 24 GB, 13,74 GB de pesos dejan margen reducido y no hay información verificada de pruebas reales.
- Opciones de despliegue: Basalt (v0.23.0 o superior) con `basalt serve --model ... --rest`, que expone API compatible con OpenAI, API de Anthropic y MCP. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI: el formato MLX y la cuantización PV-MACaQ son específicos de este runtime.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Cuantización / formato | Tamaño en disco | MoE | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| goodmai/Raon-1-mini-PV-MACaQ-3bit-Affine-MLX | 3 bits affine PV-MACaQ + 8 bits backbone, MLX safetensors | 13,74 GB (4 shards) | Sí, 128 expertos por capa, capas 1-24 | No disponible | Hugging Face, 69 descargas, 0 likes |
| KRAFTON/Raon-1-mini (modelo base) | No disponible en esta ficha | No disponible | Sí (herencia de la arquitectura) | No disponible | Hugging Face, referenciado como base |
| Alternativas 3-bits para Apple Silicon (otras familias) | No disponible en la información proporcionada | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos verificados de otros modelos comparables de la misma categoría (tamaño y tarea) en la información proporcionada, por lo que la comparativa se limita al modelo base y a la ausencia de referencias documentadas.

## Limitaciones y advertencias

- Información incompleta: la model card no declara licencia, idiomas soportados, longitud de contexto, número de parámetros ni pipeline. Es imprescindible consultar la licencia del modelo base KRAFTON/Raon-1-mini antes de cualquier uso, ya que la propia model card advierte que cada repositorio de modelo lleva su propia licencia de pesos.
- Cuantización agresiva a 3 bits en atención y expertos: aunque las métricas de reconstrucción mejoran frente a RTN, no hay evaluación de la calidad generativa tras cuantizar (perplejidad, benchmarks de razonamiento o código). Se espera degradación respecto al modelo base, no cuantificado.
- Riesgo de alucinación: inherente a modelos de lenguaje generativos y potencialmente agravado por la cuantización 3 bits; sin datos de evaluación no puede estimarse.
- Sesgos: no se documentan sesgos ni composición del dataset de entrenamiento o alineamiento.
- Restricciones de plataforma: el paquete es MLX para Apple Silicon; su uso en servidores Linux con GPU NVIDIA exige reconversión o conversión a otros formatos, no documentada.
- Repositorio minoritario: 69 descargas y 0 likes; versión creada el 2026-12-04 y actualizada el 2026-12-22. No hay evidencia comunitaria de estabilidad en producción.
- Compatibilidad de runtime: requiere Basalt y una versión de Swift/MLX concretas (la model card menciona Swift 6.4 y MLX); otras versiones pueden no cargar los módulos `MACaQSwitchLinear` o los formatos PV-MACaQ.
- Sin datos de seguridad, filtrado de contenido ni evaluación de sesgos en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/goodmai/Raon-1-mini-PV-MACaQ-3bit-Affine-MLX
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-mini
- Repositorio Basalt: https://github.com/goodmai/basalt
- Basalt v0.23.0: https://github.com/goodmai/basalt/releases/tag/v0.23.0
- Agent Index (llms.txt): https://bas-alt.vercel.app/llms.txt
- ModelScope Index (goodmai/Basalt): https://www.modelscope.ai/models/goodmai/Basalt
- Lanzador 1-Click de Basalt: https://goodmai-run-with-basalt.static.hf.space/

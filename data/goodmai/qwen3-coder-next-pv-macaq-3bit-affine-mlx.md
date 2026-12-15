# goodmai/Qwen3-Coder-Next-PV-MACaQ-3bit-Affine-MLX

## Resumen

Qwen3-Coder-Next-PV-MACaQ-3bit-Affine-MLX es una cuantizacion de 3 bits del modelo Qwen3-Coder-Next de Alibaba Qwen, publicada por el usuario goodmai en Hugging Face. El modelo se distribuye en formato MLX (Apple Silicon) y aplica una tecnica de cuantizacion propia denominada PV-MACaQ, que combina rotacion Walsh-Hadamard por bloques de 64, normalizacion `pre_scale = std^0.5`, barrido de clipping por MSE, pulido V-step de +-1 y reajuste por minimos cuadrados del `pre_scale`.

El objetivo es reducir el peso de un modelo MoE de codigo de gran tamano a un presupuesto de bits por peso de aproximadamente 4,17 bpw, manteniendo una calidad medida de 19,54 dB de SQNR medio frente a 18,21 dB de una cuantizacion affine RTN ingenua. La cuantizacion diferencia capas: los expertos enrutados se cuantizan a 3 bits con PV-MACaQ, mientras que las capas densas, GDN y expertos compartidos usan 4 bits PV-MACaQ y los embeddings y la LM head usan 6 bits affine.

La relevancia practica es que permite ejecutar un modelo de codigo de escala grande en equipos Apple Silicon con 24-128 GB de memoria unificada, mediante streaming de expertos desde SSD en los tiers mas bajos o residencia completa en los tiers altos. No obstante, el repositorio tiene 0 descargas y 0 likes, no declara licencia ni idiomas, y la model card no documenta benchmarks de tareas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-Next (transformer MoE con capas GDN y expertos compartidos); cuantizacion PV-MACaQ sobre MLX |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3 bits PV-MACaQ en expertos enrutados (4,17 bpw medio); 4 bits PV-MACaQ en densas, GDN y expertos compartidos; 6 bits affine en embed y LM head; g64, WHT-64 |
| Idiomas soportados | no disponible |
| Licencia | no disponible en el repo; el modelo base Qwen/Qwen3-Coder-Next es Apache-2.0 |
| Formato de pesos | safetensors (libreria mlx) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del checkpoint Qwen/Qwen3-Coder-Next, un modelo de la familia Qwen3-Next orientado a codigo. La arquitectura subyacente combina capas transformer con expertos mezclados (MoE), capas GDN (Gated Delta Network) y expertos compartidos, segun se deduce de las categorias de cuantizacion documentadas. No se proporciona informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO.

La innovacion tecnica reside en el esquema de cuantizacion PV-MACaQ: rotacion Walsh-Hadamard por bloques de 64 para decorrelacionar los pesos, normalizacion previa con `pre_scale = std^0.5` para fijar una media de 1, barrido de clipping por error cuadratico medio, pulido V-step de +-1 y reajuste por minimos cuadrados del `pre_scale`. El resultado declarado es una mejora de 1,33 dB de SQNR medio respecto a affine RTN. La model card incluye una tabla de tiers de memoria que va de 24 GB a 128 GB, con modos de streaming de expertos desde SSD para los tiers bajos y residencia completa con MTP para los altos.

## Capacidades

- Generacion de codigo y tareas de programacion heredadas del modelo base Qwen3-Coder-Next.
- Razonamiento y generacion de texto general, segun la familia Qwen3.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; el modelo base Qwen3 suele ser multilingue, pero no se documenta en esta ficha.
- Capacidades especiales: no disponible; la model card no menciona modo thinking, vision ni audio.
- Ejecucion en Apple Silicon mediante MLX, con opciones de streaming de expertos desde SSD y MTP segun el tier de memoria.

## Casos de uso

- Asistente de programacion local en Mac con 24-48 GB: el modelo puede ejecutarse con streaming de expertos desde SSD y PLE en disco, ocupando 14-36 GiB de memoria, lo que permite autocompletado y generacion de codigo sin enviar datos a la nube.
- Generacion de codigo en equipos de desarrollo con 64 GB: el tier residente Q2 con MTP ocupa 44,8 GiB y permite inferencia sin acceso a disco, adecuado para entornos de desarrollo con requisitos de privacidad.
- Estaciones de trabajo con 96-128 GB: los tiers residentes de 3 y 4 bits con MTP (67,2 y 89,6 GiB) permiten ejecutar el modelo con mayor fidelidad para tareas de refactorizacion y generacion de codigo extenso.
- Evaluacion de tecnicas de cuantizacion: el modelo sirve como caso de estudio reproducible para comparar PV-MACaQ frente a affine RTN en un MoE de codigo, con metricas de SQNR documentadas.
- Prototipado de pipelines de codigo en Apple Silicon: al estar en formato MLX, se integra en flujos de trabajo con la libreria MLX de Apple para pruebas locales de generacion y analisis de codigo.
- Investigacion sobre streaming de expertos: los tiers con SSD Expert Streaming permiten estudiar el compromiso entre memoria, latencia y calidad en modelos MoE de gran tamano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas en la informacion disponible. La unica metrica documentada es de calidad de cuantizacion:

| Metrica | PV-MACaQ 3-bit | Affine RTN |
|---|---|---|
| SQNR medio | 19,54 dB | 18,21 dB |

## Requisitos de hardware

- VRAM/memoria unificada estimada segun la tabla de tiers de la model card:
  - 24 GB: streaming de expertos desde SSD y PLE en disco, 2 bits enrutados, 14,0 GiB de working set.
  - 36-48 GB: streaming de expertos desde SSD y PLE en disco, 2 bits enrutados, 27-36 GiB.
  - 64 GB: residente Q2 con MTP, 2 bits enrutados, 44,8 GiB.
  - 96 GB: residente IQ3/PV-3bit con MTP, 3 bits enrutados, 67,2 GiB.
  - 128 GB: residente 4 bits con MTP, 4 bits enrutados, 89,6 GiB.
- GPU recomendadas: Apple Silicon con memoria unificada de 24 GB o superior; no se documentan GPU NVIDIA ni AMD.
- Cabe en consumer GPU: no aplica directamente, ya que el formato es MLX para Apple Silicon; en Mac con 24 GB o mas es viable en modo streaming.
- Opciones de despliegue: libreria MLX; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-Coder-Next-PV-MACaQ-3bit-Affine-MLX | no disponible | no disponible | 3 bits PV-MACaQ (4,17 bpw) | no disponible en el repo; base Apache-2.0 | MLX, safetensors |
| Qwen/Qwen3-Coder-Next (base) | no disponible | no disponible | sin cuantizar | Apache-2.0 | Hugging Face |
| Affine RTN 3-bit (referencia citada) | no disponible | no disponible | 3 bits affine RTN | no disponible | no disponible |

No se dispone de datos suficientes para comparar parametros, contexto ni rendimiento con alternativas concretas de la misma categoria.

## Limitaciones y advertencias

- La cuantizacion a 3 bits en expertos enrutados introduce perdida de calidad respecto al modelo base; el SQNR medio de 19,54 dB es una medida de reconstruccion de pesos, no de rendimiento en tareas.
- No hay benchmarks de codigo, razonamiento ni tool calling publicados para esta cuantizacion, por lo que el impacto real en tareas no esta cuantificado.
- La licencia no esta declarada en el repositorio; aunque el modelo base es Apache-2.0, conviene verificar los terminos antes de uso comercial.
- El formato MLX limita el despliegue a Apple Silicon; no es directamente utilizable en GPU NVIDIA ni en servidores x86 sin conversion.
- Los tiers de 24-48 GB dependen de streaming de expertos desde SSD, lo que puede introducir latencia variable y requiere almacenamiento rapido.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo dia; no hay evidencia de validacion por la comunidad.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada.
- Idiomas soportados: no disponible; no se puede confirmar el soporte multilingue de esta cuantizacion.

## Enlaces

- Hugging Face: https://huggingface.co/goodmai/Qwen3-Coder-Next-PV-MACaQ-3bit-Affine-MLX
- Modelo base: https://huggingface.co/Qwen/Qwen3-Coder-Next

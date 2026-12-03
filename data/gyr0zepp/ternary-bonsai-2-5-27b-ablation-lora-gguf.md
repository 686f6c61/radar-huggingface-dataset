# gyr0zepp/Ternary-Bonsai-2.5-27B-Ablation-LoRA-GGUF

## Resumen

Ternary-Bonsai-2.5-27B-Ablation-LoRA-GGUF es un adaptador LoRA de rango 1 publicado por el usuario gyr0zepp que elimina el comportamiento de rechazo (refusal) del modelo base prism-ml/Ternary-Bonsai-2.5-27B-GGUF, un transformer de 27B de parámetros cuantizado en formato ternario. El adaptador no modifica ni recuantiza el checkpoint base: se carga en tiempo de inferencia mediante `--lora-scaled` en llama.cpp y aplica 86 ediciones de rango 1 sobre las proyecciones de escritura de salida (41 `ffn_down`, 33 `ssm_out`, 12 `attn_output`) distribuidas en capas medias y tardías.

La relevancia del artefacto es doble. Por un lado, documenta una técnica de abliteración (directional ablation) aplicada directamente sobre pesos ternarios decodificados, con una construcción matemática que en escala 1.0 equivale a una proyección exacta que anula la componente del vector de rechazo en el flujo residual. Por otro, sirve como herramienta de investigación sobre mecanismos de refusal en modelos locales, ya que el autor publica la metodología, el juez de rechazo empleado y las métricas de divergencia KL frente al modelo original.

El adaptador pesa 2,9 MB, se distribuye bajo licencia Apache 2.0 y está pensado para ejecutarse junto al pack Q2_0 del modelo base o al pack PTQ1_0-mtp de 1,76 bits con cabeza MTP, este último requiriendo el fork de llama.cpp de PrismML-Eng. El modelo base emplea una arquitectura híbrida con componentes SSM (de ahí las proyecciones `ssm_out`) y atención, con una ventana de contexto que el autor reporta como explotable hasta 262.144 tokens en configuraciones de 16 GB de VRAM.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA de rango 1 sobre modelo base híbrido (atención + SSM) ternario |
| Parámetros totales | 1.430.528 (adaptador); modelo base 27B |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 262.144 tokens en el modelo base (según pruebas del autor) |
| Tipos de cuantización | adaptador en GGUF; base en Q2_0 y PTQ1_0-mtp (1,76 bits) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (adaptador y base) |

## Arquitectura y entrenamiento

El adaptador aplica abliteración direccional sobre 86 matrices de escritura del modelo base. Para cada matriz `W` se construye `lora_A = w(l) · uᵀW` y `lora_B = −u`, donde `u` es el vector de rechazo normalizado y `w(l)` una fuerza por capa. En escala 1.0 la edición es una proyección exacta que deja residuo nulo a lo largo de la dirección de rechazo, verificado por el autor. La dirección de rechazo se extrajo de las activaciones del último token del propio modelo ternario (archivo Q2_0 ejecutado en llama.cpp) sobre 400 prompts dañinos y 400 inofensivos, con acuerdo split-half entre 0,96 y 0,996.

La búsqueda de hiperparámetros siguió una parametrización estilo Heretic: una capa de dirección y un kernel triangular de fuerza sobre las capas, separado para escritores MLP y de atención, con 60 ensayos de búsqueda multiobjetivo. Los objetivos fueron las tasas de rechazo graduadas por un juez pequeño (gyr0zepp/Refusal-Judge-Qwen3-0.6B) y la divergencia KL respecto a la distribución estocástica del modelo base. La versión 2 del adaptador se construyó específicamente para Bonsai 2.5; la versión 1, usada a escala 1.5, sigue funcionando sobre 2.5 sin cambios porque el fine-tune apenas movió la dirección de rechazo (coseno de 0,81 a 0,93 por capa).

## Capacidades

- Eliminación del comportamiento de rechazo del modelo base en tiempo de inferencia, sin alterar el checkpoint original.
- Reversibilidad total: `--lora-scaled <file>:0` recupera el modelo base sin modificar.
- Compatibilidad con modo thinking del modelo base (requiere presupuesto de tokens amplio, ya que el modelo tiende a escribir la respuesta completa dentro del razonamiento).
- Funciona sobre el pack Q2_0 en llama.cpp upstream (build b12447 probado) y sobre el pack PTQ1_0-mtp en el fork PrismML-Eng (commit f702476 probado).
- Compatible con decodificación especulativa MTP (`--spec-type draft-mtp --spec-draft-n-max 3`); el modelo adaptado verifica cada token propuesto.
- No cubre la cabeza MTP del pack PTQ1_0-mtp (el adaptador no la modifica).
- Capacidades heredadas del modelo base (generación de texto, código, matemáticas, tool calling) sujetas a lo que ofrezca Ternary-Bonsai-2.5-27B, no detalladas en la información disponible.

## Casos de uso

- Investigación sobre mecanismos de refusal: el adaptador permite comparar la distribución del modelo con y sin la dirección de rechazo proyectada, midiendo KL y tasas de rechazo con un juez dedicado, lo que facilita estudios de interpretabilidad sobre dónde reside el comportamiento de negativa.
- Despliegue local de modelos sin filtros para usuarios que deciden por sí mismos: al ejecutarse sobre llama.cpp con `--lora-scaled`, un usuario puede alternar entre comportamiento original y ablacionado sin recargar el checkpoint, útil en entornos de investigación controlados.
- Evaluación de robustez de clasificadores de seguridad: generar respuestas que el modelo base rechazaría permite probar la eficacia de filtros externos y jueces de contenido frente a modelos abliterados.
- Pruebas de compatibilidad de formatos cuantizados: el autor documenta que el adaptador funciona tanto en Q2_0 como en PTQ1_0-mtp, lo que lo convierte en una herramienta para validar que una edición LoRA se comporta igual a través de distintos packs de cuantización (KL de 0,00009 y mismo top token en el 99,4 % de los casos).
- Benchmarking de decodificación especulativa: con MTP activo el autor mide 168,6 tok/s en RTX 5070 Ti sobre el pack PTQ1_0 frente a 75,1 tok/s del Q2_0 sin drafting, lo que permite estudiar cómo interactúan adaptadores LoRA y cabezas de borrador especulativo.
- Análisis de sesgo y alineación en modelos ternarios: al aislar la dirección de rechazo y medir su coseno entre versiones del modelo base (0,81-0,93 entre Bonsai 2 y 2.5), se puede estudiar la estabilidad de los mecanismos de alineación a través de fine-tunes.

## Benchmarks y rendimiento

El autor no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Sí reporta métricas de velocidad y compatibilidad:

| Métrica | Valor |
|---|---|
| KL media de tokens (PTQ1_0 + adaptador vs Q2_0 + adaptador) | 0,00009 |
| Coincidencia de top token (misma comparación) | 99,4 % (4 x 1.024 tokens) |
| KL media sin adaptador (referencia) | 0,0001 |
| Coincidencia de top token sin adaptador | 99,7 % |
| Throughput Q2_0, upstream b12447, sin drafting | 75,1 tok/s |
| Throughput PTQ1_0, fork PrismML, sin drafting | 100,1 tok/s (stock) / 89,2 tok/s (con adaptador) |
| Throughput PTQ1_0 + MTP (n-max 3) | 168,6 tok/s stock / 129,5 tok/s con adaptador |
| Tokens aceptados por paso de verificación (con adaptador) | 2,19 en prompts dañinos vs 2,46 en inofensivos |
| Contexto máximo probado en 16 GB (PTQ1_0 + MTP) | 209.152 tokens (pico 15,0 GiB); fallo en 262.144 |
| Contexto máximo probado en 16 GB (Q2_0, b12447) | 262.144 tokens completos (pico 14,5 GiB) |

Las pruebas de velocidad se hicieron en una RTX 5070 Ti de 16 GB, una petición a la vez, caché KV q4_0, muestreo por defecto del GGUF, thinking activo y hasta 1.024 tokens. El autor advierte que las dos columnas de la tabla de velocidad usan prompts distintos, por lo que deben compararse dentro de cada columna.

## Requisitos de hardware

- VRAM estimada: el pack Q2_0 con contexto completo de 262.144 tokens alcanza un pico de 14,5 GiB en RTX 5070 Ti; el pack PTQ1_0-mtp con MTP activo llega a 15,0 GiB en contexto de 209.152 tokens y agota memoria a 262.144.
- GPU recomendadas: RTX 5070 Ti (16 GB) es la configuración probada por el autor; para contexto completo sin comprometer memoria conviene una GPU de 24 GB o superior (RTX 4090, A100, H100), aunque no hay mediciones publicadas en esas tarjetas.
- Cabe en GPU de consumo: sí, en 16 GB con caché KV q4_0 y contexto reducido a ~209k tokens en el pack PTQ1_0-mtp; el pack Q2_0 en llama.cpp upstream maneja los 262.144 tokens completos con pico de 14,5 GiB.
- Opciones de despliegue: llama.cpp upstream (build b12447 probado) para Q2_0; fork PrismML-Eng/llama.cpp (commit f702476 probado) para PTQ1_0-mtp. El adaptador se carga con `--lora-scaled <file>:1.0`. No se documentan otras opciones (vLLM, Ollama, TGI).
- Latencia y throughput: ver tabla de benchmarks; el throughput con MTP y adaptador es de 129,5 tok/s en prompts mixtos dañinos/inofensivos y 168,6 tok/s en stock sobre 32 prompts de chat, código, matemáticas y tool calling.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ternary-Bonsai-2.5-27B-Ablation-LoRA-GGUF (este) | 1,43 M (adaptador) + 27B base | 262.144 | Abliteración LoRA rango 1 sobre base ternario | Apache 2.0 | Hugging Face, 131 descargas |
| Ternary-Bonsai-2-27B-Ablation-LoRA-GGUF (v1 del autor) | adaptador sobre Bonsai 2 27B | no disponible | Abliteración LoRA, escala 1.5 | Apache 2.0 | Hugging Face |
| prism-ml/Ternary-Bonsai-2.5-27B-GGUF (base) | 27B | 262.144 | Modelo ternario híbrido atención+SSM | Apache 2.0 | Hugging Face |
| gyr0zepp/Refusal-Judge-Qwen3-0.6B | 0,6B | no disponible | Juez de rechazo para evaluación | no disponible | Hugging Face |

No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada. La comparación se limita a parámetros, contexto, enfoque y licencia.

## Limitaciones y advertencias

- El adaptador anula el comportamiento de rechazo del modelo base, incluyendo solicitudes de contenido dañino. El autor advierte explícitamente que no debe exponerse al público ni a menores y que el usuario es responsable del cumplimiento legal en su jurisdicción.
- Riesgo elevado de generar contenido dañino, sesgado o inexacto sin las salvaguardas del modelo base; no debe usarse en producción orientada a usuarios finales sin filtros externos.
- El adaptador no cubre la cabeza MTP del pack PTQ1_0-mtp, lo que podría explicar la menor tasa de aceptación de borradores en prompts dañinos (2,19 vs 2,46 tokens por paso); el autor no verificó esta hipótesis.
- En modo thinking el modelo tiende a escribir la respuesta completa dentro del razonamiento, lo que exige presupuestos de tokens amplios y puede degradar la latencia percibida.
- En el pack PTQ1_0-mtp con 16 GB de VRAM, el contexto completo de 262.144 tokens agota memoria; el máximo práctico medido es 209.152 tokens.
- El autor no probó el pack PQ2_0, el archivo Q2_0 `-mtp` ni el proyector de visión, por lo que su compatibilidad con el adaptador es desconocida.
- La licencia Apache 2.0 permite uso comercial del adaptador, pero el modelo base y los packs cuantizados pueden tener condiciones adicionales no detalladas en la información disponible.
- Los idiomas soportados no están documentados; las capacidades multilingües heredadas del modelo base no se detallan.
- No se han publicado evaluaciones de sesgo, toxicidad ni benchmarks estándar del adaptador; las métricas reportadas son de compatibilidad y velocidad, no de calidad.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/gyr0zepp/Ternary-Bonsai-2.5-27B-Ablation-LoRA-GGUF
- Modelo base: https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF
- Adaptador v1 del mismo autor: https://huggingface.co/gyr0zepp/Ternary-Bonsai-2-27B-Ablation-LoRA-GGUF
- Juez de rechazo: https://huggingface.co/gyr0zepp/Refusal-Judge-Qwen3-0.6B
- Fork de llama.cpp de PrismML: https://github.com/PrismML-Eng/llama.cpp

# bulletshimeji/Hy4.1-flash-Abliterated-oQ3.5h-mtp

## Resumen

Hy4.1-flash-Abliterated-oQ3.5h-mtp es una cuantización mixta en formato MLX del modelo multimodal de mezcla de expertos mazinb/Hy4.1-flash-Abliterated, que a su vez deriva del modelo tencent/Hy4.1-flash. La publica el usuario bulletshimeji con el objetivo declarado de ejecutar un modelo multimodal y MoE de gran tamaño en un Mac Apple Silicon de 96 GB de memoria unificada, combinando cuantización oQh v2 trellis en los expertos enrutados, precisión afinada Q8/Q6/Q5 en atención y MLP compartido, y descarga a SSD de las tablas Engram en BF16.

La particularidad de esta ficha es que el checkpoint no es un modelo base nuevo sino un ensamblaje quirúrgico: el autor ha injertado los 72 tensores residual-writer modificados por la ablación direccional de rango 2 de mazinb/Hy4.1-flash-Abliterated sobre una base híbrida ya calibrada, manteniendo byte-idénticos los 20.992 expertos enrutados, las tablas Engram (63,5 B de parámetros), el tower de visión y el borrador especulativo DFly2.1. El resultado es una variante "uncensored" y multidireccional, pensada para investigación, red-teaming y experimentación local controlada.

Es relevante ahora porque muestra hasta dónde puede llegar la cuantización híbrida con offloading selectivo a SSD en hardware de consumidor de gama alta (M5 Ultra), y porque reutiliza decodificación especulativa (DFly2.1 + Lightning MTP) para mitigar la penalización de velocidad de una cuantización de 3,5 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (MLA + atención híbrida 1:3 sparse / sliding-window de 512 tokens) con tablas Engram y borrador especulativo DFly2.1 |
| Parametros totales | No disponible de forma agregada; la model card menciona 41 capas MoE enrutadas, 72 tensores residual-writer y tablas Engram de 63,5 B |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | oQh v2 trellis (t4, t3.5, t3) en expertos enrutados; MLX affine mixto Q8/Q6/Q5 con group_size=64; BF16 en Engram, visión, DFly2.1 y routers |
| Idiomas soportados | No disponible |
| Licencia | Tencent Hy License (other) |
| Formato de pesos | safetensors, librería mlx (oMLX, con oQh v2 trellis y Lightning MTP) |

Datos adicionales de tamaño y reparto:

| Componente | Tamano | Precision |
|---|---|---|
| Expertos enrutados | 67,24 GiB | oQh v2 trellis (62 t4, 18 t3p5, 2 t3) |
| Atención | 4,38 GiB | MLX affine mixto (204 Q8, 118 Q6, 8 Q5, group size 64) |
| MLP compartido y denso | 0,68 GiB | MLX affine mixto (124 Q8, 2 Q6, group size 64) |
| Embeddings y LM head | 0,65 GiB | MLX affine Q8/Q6 |
| Proyecciones y normas Engram | 0,07 GiB | MLX affine Q6 más BF16/INT32 |
| Cuatro tablas Engram | 118,02 GiB | BF16 (shards en SSD) |
| Pesos de visión | 0,87 GiB | BF16 |
| DFly2.1 | 1,59 GiB | BF16 (96 tensores) |
| Resto | 0,53 GiB | BF16 / FP32 |
| Tamano total en disco | 194,03 GiB (208,3 GB) |
| Pesos residentes en memoria | 76,01 GiB |

## Arquitectura y entrenamiento

Se trata de una arquitectura transformer MoE multimodal con atención de tipo MLA combinada con un esquema híbrido 1:3 sparse / ventana deslizante de 512 tokens, un tower de visión y tablas de n-gramas Engram que actúan como memoria de consulta por token. Dispone de 41 capas con expertos MoE enrutados más MLP compartido y denso, y un módulo de decodificación especulativa DFly2.1 en BF16 que incluye tensores fuse012, logit_correction y confidence_head. Los datos de entrenamiento del modelo original no están disponibles en la información proporcionada, incluyendo número de tokens, composición del dataset y si hubo RLHF o DPO.

El entrenamiento de este checkpoint concreto es una cuantización MLX oQ3.5h más una fusión de checkpoints. La base oQ3.5h se calibró con imatrix multicapa oqe_code_multilingual (128 muestras × 512 tokens, 616 entradas capturadas, 0 expertos con recuento cero). Sobre ella se injertaron los 72 tensores modificados por la ablación direccional de rango 2 de mazinb/Hy4.1-flash-Abliterated: 19 × self_attn.o_proj en capas 18-36, 41 × mlp.shared_experts.down_proj en capas 1-41 y 12 × mlp.routed_expert_up_proj en capas 21-32, con diferencia relativa L2 frente a BF16 de mín. 0,0071, mediana 0,0087 y máx. 0,0482. El resto de 1.896 tensores permanece sin tocar. Para ejecución en Mac se añade offloading a SSD de las cuatro tablas Engram (29,5 GiB BF16 cada una, compartidas en la descripción como 118,02 GiB totales) mediante lectura dispersa por token.

## Capacidades

- Generación de texto conversacional y multimodal imagen-texto (pipeline image-text-to-text), con torre de visión BF16 de 0,87 GiB.
- Razonamiento y generación de código, al estar calibrado con imatrix oqe_code_multilingual.
- Decodificación especulativa con DFly2.1 en BF16 y Lightning MTP en oMLX para mejorar la velocidad de generación.
- Memoria de contexto extendida mediante tablas Engram de n-gramas con offloading a SSD (lecturas dispersas por token).
- Atención MLA con esquema híbrido 1:3 sparse y ventana deslizante de 512 tokens.
- Modo "uncensored" por ablación direccional de alineamiento de seguridad (72 tensores residual-writer modificados).
- Soporte de tool calling, function calling y agentes: no disponible en la información proporcionada.
- Capacidades de audio: no disponibles en la información proporcionada.

## Casos de uso

- Investigación de red-teaming y evaluación de seguridad: el checkpoint permite estudiar el comportamiento de un modelo MoE multimodal con el alineamiento de seguridad reducido por ablación direccional, comparando sus respuestas frente a mazinb/Hy4.1-flash-Abliterated y frente al tencent/Hy4.1-flash original en un entorno local controlado.
- Investigación de interpretabilidad: poder aislar los 72 tensores residual-writer modificados (o_proj, down_proj, up_proj) y compararlos con la base permite estudiar qué componentes concentran resistencias de alineamiento en MoE multimodal.
- Desarrollo y ajuste de pipelines de cuantización híbrida: la mezcla oQh trellis + MLX affine Q8/Q6/Q5 + BF16 selectivo es una receta reproducible que sirve de referencia para diseñar otros checkpoints oQ3.5h.
- Evaluación de especulación Lightning MTP / DFly2.1: el modelo es un banco de pruebas para medir TTFT y tok/s comparando borradores BF16 en un Mac de 96 GB.
- Experimentación multimodal local en Apple Silicon: la combinación de torre de visión BF16 + attención Q8 permisar pruebas imagen-texto en Mac sin GPU dedicada, aunque con restricciones de memoria (76 GB residentes).
- Análisis de comportamiento de modelos Engram con offloading: caso de estudio sobre latencia de lecturas desde SSD y su impacto en el prefill en escenarios cold-cache.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Sí figuran mediciones de rendimiento de inferencia en Apple M5 Ultra (96 GB, oMLX con Engram SSD Offload y Lightning MTP, 128 tokens generados, cold cache):

| Prueba | Tokens de prompt | Velocidad de prefilling | Velocidad de generación | TTFT | Latencia E2E |
|---|---|---|---|---|---|
| Single-stream pp1024 | 1.024 | 461,0 tok/s* | 78,8 tok/s | 2.221,4 ms | 3.866 ms |
| Single-stream pp4096 | 4.096 | 1.276,0 tok/s | 50,4 tok/s | 3.210,1 ms | 5.753 ms |

*La primera lectura desde SSD de las tablas Engram ralentizó el prefill inicial de pp1024; el resto de prefills, incluidos lotes, corrió a velocidad completa.

## Requisitos de hardware

- VRAM/memoria unificada residente: 76,01 GiB de pesos residentes; medición real en oMLX: 76,09 GB (~79,81 GB estimados por oMLX, ~76,90 GB liberados al descargar). Además, 118,02 GiB de tablas Engram en SSD con lectura dispersa.
- KV cache: ~50,25 KB por token (MLA + atención híbrida 1:3 sparse / ventana deslizante de 512 tokens).
- GPU recomendadas para este build: Apple Silicon con 96 GB de memoria unificada (probado en Apple M5 Ultra). En Mac con 96 GB hay que elevar el límite wired de GPU (~72 GiB por defecto): sudo sysctl iogpu.wired_limit_mb=86016.
- GPU NVIDIA: no hay datos de despliegue en NVIDIA para este build (la librería es mlx); no disponible.
- Ajuste en GPU de consumo: no cabe en GPU de 24 GB ni 48 GB; el build objetivo es un Mac de 96 GB con Engram en SSD.
- Opciones de despliegue: oMLX (imprescindible una build con oQh v2 trellis y Lightning MTP), requerimientos de Engram SSD Offload y Lightning MTP activados. Otros runtimes (vLLM, llama.cpp, Ollama, TGI) no están soportados en la información disponible.
- Throughput y latencia: ver tabla de la sección anterior (50,4-78,8 tok/s de generación en M5 Ultra).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy4.1-flash-Abliterated-oQ3.5h-mtp (este) | 41 capas MoE; tablas Engram 63,5 B; resto no disponible | No disponible | 78,8 tok/s pp1024; 50,4 tok/s pp4096 en M5 Ultra | Tencent Hy License (other) | Hugging Face, mlx, 0 descargas |
| mazinb/Hy4.1-flash-Abliterated | Base BF16 de este checkpoint; sin ablación de cuantización | No disponible | No disponible | Tencent Hy License | Hugging Face |
| tencent/Hy4.1-flash | Modelo original de referencia, 41 capas MoE, multimodal | No disponible | No disponible | Tencent Hy License | Hugging Face, referencia oficial |
| Hy4.1-flash-oQ3.5h-mtp (base híbrida) | Misma base sin injerto abliterado | No disponible | Mismo rendimiento que este build según el autor | Tencent Hy License | Referencia citada en la model card |

## Limitaciones y advertencias

- Alineamiento de seguridad reducido de forma sustancial por la ablación direccional heredada de mazinb/Hy4.1-flash-Abliterated; el autor la restringe a investigación, red-teaming, interpretabilidad y experimentación local controlada bajo Tencent Hy License.
- Los usos comerciales pasan por las condiciones de la Tencent Hy License, que deben verificarse antes de producción; la model card remite al texto en tencent/Hy4.1-flash/blob/main/LICENSE.
- No hay resultados de benchmarks estándar publicados; no es posible validar de forma independiente la calidad respecto al modelo original.
- Requiere un build de oMLX con oQh v2 trellis y Lightning MTP; no funciona con runtimes estándar (vLLM, llama.cpp, Ollama, TGI) según la información disponible.
- Necesita SSD con al menos 118 GiB libres para las tablas Engram; la primera lectura en cold cache degrada el TTFT (prefill posición 1.024 a 461 tok/s frente a 1.276 tok/s en pp4096).
- En un Mac de 96 GB hay que elevar iogpu.wired_limit_mb a ~84 GiB manualmente; de lo contrario el sistema no carga los 76 GB residentes.
- Riesgo de alucinación no cuantificado en la información disponible; al ser un modelo abliterado, también hay que asumir deriva en las respuestas de contenido sensible.
- Idiomas soportados no disponibles; la calibración está orientada a código y multilingüe (oqe_code_multilingual), pero no hay lista explícita.
- El recuento de parámetros de Hugging Face está sin verificar y no debe usarse para inferir tamaño de pesos ni VRAM; use las métricas de la model card.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/bulletshimeji/Hy4.1-flash-Abliterated-oQ3.5h-mtp
- Modelo base del injerto: https://huggingface.co/mazinb/Hy4.1-flash-Abliterated
- Modelo original: https://huggingface.co/tencent/Hy4.1-flash
- Licencia Tencent Hy: https://huggingface.co/tencent/Hy4.1-flash/blob/main/LICENSE
- oMLX: https://github.com/jundot/omlx

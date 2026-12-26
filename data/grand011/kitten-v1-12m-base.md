# Grand011/Kitten-V1-12M-Base

## Resumen

Kitten-V1-12M-Base es un modelo de lenguaje de 11,84 millones de parámetros desarrollado por Grand011, entrenado desde cero sin modelos maestros externos. Su principal innovación es una arquitectura de recurrencia latente elástica: combina un preludio de 2 capas, un núcleo compartido de 4 capas que se itera entre 1 y 4 veces (`k ∈ {1,2,3,4}`) y una coda de 2 capas, lo que permite ajustar en tiempo de inferencia la profundidad efectiva entre 8 y 20 capas.

La relevancia del modelo radica en dos técnicas: la destilación de profundidad propia (`k=4 → k=1,2`) y la decodificación especulativa propia sin pérdida (`bit_exact`), que alcanza una aceleración de 1,60× frente a la generación codiciosa con `k=4` usando `k=1` como borrador y `k=4` como verificador en una sola pasada paralela. Está entrenado con 260 millones de tokens y una ventana de contexto de 256 tokens, con un vocabulario BPE de 16.384 entradas y pesos en safetensors bajo licencia Apache 2.0. Es un artefacto de investigación orientado a demostrar estas técnicas en hardware de consumo, no una base de conocimiento factual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con recurrencia latente elástica (2 capas de preludio + 4 capas de núcleo compartido iteradas `k ∈ {1,2,3,4}` + 2 capas de coda; profundidad efectiva 8L-20L); Gated-GQA con 4 cabezas de consulta y 2 de clave/valor, QK-Norm, SwiGLU, RoPE (θ=50.000) |
| Parametros totales | 11.835.648 (11,84M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens (`CTX=256`) |
| Tipos de cuantizacion | No disponible (el modelo se distribuye en FP32; no se documentan cuantizaciones) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (`transformers`, con `custom_code`) |

Dimensión del modelo: `D=256`, dimensión de FFN `FF=896`, vocabulario `V=16.384` con BPE sensible a dígitos y pesos atados (tied). Controlador de bucle `ElasticAnchor`: mezcla residual con compuerta de rango bajo (`r=32`) entre `h_cur` y `h0`, condicionada en `(pass_idx, target_k)`, inicializada con `gain.bias=+1.5` y `forget.bias=-1.5`.

## Arquitectura y entrenamiento

El modelo separa la profundidad en tres bloques: un preludio de 2 capas que procesa la entrada, un núcleo compartido de 4 capas que se aplica repetidamente `k` veces (de 1 a 4), y una coda de 2 capas que produce la salida. El controlador `ElasticAnchor` modula cada pasada con una mezcla residual con compuerta de rango bajo (`r=32`), de modo que el modelo puede operar a cualquier profundidad `k` sin reentrenar. Esto permite intercambiar velocidad por profundidad en inferencia y habilita la decodificación especulativa propia: `k=1` genera borradores de γ=4 tokens que `k=4` verifica en una sola pasada paralela con coincidencia bit a bit (`bit_exact=True`).

El entrenamiento se realizó desde cero en FP32 puro, durante 5 horas y 39 minutos sobre una única GTX 1660 SUPER, con 260 millones de tokens en tres fases: (1) 150M tokens con `k=1` no enlazado (lr 1,0e-3), con dataset 40% FineWeb-Edu, 35% Cosmopedia-v2, 15% FineMath-4+ y 10% CodeParrot; (2) 75M tokens en modo elástico `k ∈ {1,2,3,4}` con pesos `[0.15, 0.20, 0.25, 0.40]` (lr 6,0e-4); (3) 35M tokens alternando 1/3 de pérdida de entropía cruzada con `k=4` y 2/3 de KL de autodestilación de profundidad (`stop_grad k=4 → k=1,2`) con enfriamiento coseno de 6,0e-4 a 3,0e-5 y EMA=0,995. No se documenta uso de RLHF ni DPO.

## Capacidades

- Generación de texto autoregresiva en inglés con ventana de contexto de 256 tokens.
- Profundidad de cómputo configurable en inferencia (`k_loops` de 1 a 4), equivalente a 8, 12, 16 o 20 capas efectivas.
- Decodificación especulativa propia sin pérdida mediante `generate_self_speculative` (borrador `k=1` con γ=4, verificación `k=4` en una pasada paralela).
- Autodestilación de profundidad: las predicciones de `k=4` se transfieren a `k=1` y `k=2` durante el entrenamiento, lo que acerca el rendimiento de las configuraciones superficiales a las profundas.
- Modelado de lenguaje base (no instruccional): no incluye ajuste por instrucciones ni modo de razonamiento en esta variante; existe una versión Instruct separada.
- No se documentan tool calling, function calling, capacidades de agente, visión, audio ni modo de pensamiento en esta variante.

## Casos de uso

- Investigación sobre arquitecturas recurrentes y compartición de pesos: sirve como implementación de referencia reproducible (entrenamiento completo en una GTX 1660 SUPER) para estudiar recurrencia latente elástica y destilación de profundidad.
- Evaluación de decodificación especulativa propia: permite medir en condiciones controladas la aceleración (1,60× frente a `k=4`), la tasa de aceptación (96,2%) y la equivalencia bit a bit sin depender de un modelo borrador externo.
- Ajuste fino ligero en hardware de consumo: con 11,84M de parámetros en FP32, cabe en equipos modestos y sirve de plataforma para experimentos de fine-tuning y ablaciones de profundidad `k`.
- Pruebas de degradación controlada de contexto: su ventana de 256 tokens lo hace útil para experimentar con truncado, deslizamiento de ventana y evaluaciones de perplejidad sobre corpus cortos (FineWeb-Edu, FineMath, código Python, SimpleWiki).
- Prototipado de benchmarks de comprensión cero-shot: permite reproducir suites como ARC-Easy, ARC-Challenge, PIQA, HellaSwag y WinoGrande a escala reducida y bajo costo.
- Docencia y formación en modelos de lenguaje: su tamaño y su receta de entrenamiento en tres fases documentada permiten explicar conceptos de BPE, RoPE, GQA, destilación y decodificación especulativa con un modelo ejecutable en local.

## Benchmarks y rendimiento

Perplejidad y BPB por dominio (checkpoint EMA final):

| Profundidad | Capas efectivas | FineWeb-Edu PPL (BPB) | FineMath PPL (BPB) | Python Code PPL (BPB) | SimpleWiki PPL (BPB) | V2 Avg BPB |
|---|---:|---:|---:|---:|---:|---:|
| `k=1` | 8L | 57,30 (1,479) | 23,59 (1,447) | 17,21 (1,291) | 35,11 (1,322) | 1,4058 |
| `k=2` | 12L | 55,97 (1,471) | 23,12 (1,438) | 16,95 (1,284) | 34,39 (1,314) | 1,3976 |
| `k=3` | 16L | 55,83 (1,470) | 23,10 (1,438) | 17,06 (1,287) | 34,36 (1,314) | 1,3981 |
| `k=4` | 20L | 55,68 (1,469) | 23,08 (1,437) | 16,92 (1,283) | 34,31 (1,313) | 1,3964 |

Suite cero-shot (n=500):

| Profundidad | ARC-Easy | ARC-Challenge | PIQA | HellaSwag | WinoGrande | Promedio |
|---|---:|---:|---:|---:|---:|---:|
| `k=1` | 32,4% | 20,4% | 55,2% | 31,4% | 51,0% | 38,08% |
| `k=4` | 33,0% | 19,8% | 55,2% | 31,4% | 51,4% | 38,16% |

Decodificación especulativa propia (`γ=4`): `k=1` codicioso 38,8 tok/s; `k=4` codicioso 15,3 tok/s; autospeculativo 24,6 tok/s (1,60× frente a `k=4`, 96,2% de aceptación, `bit_exact=True`). No se han publicado resultados de benchmarks en la información disponible más allá de los anteriores (MMLU, HumanEval, GSM8K, etc. no aparecen).

## Requisitos de hardware

- VRAM estimada: el checkpoint pesa aproximadamente 47 MB en FP32 (11,84M × 4 bytes), lo que permite inferencia en cualquier GPU con más de 1 GB de VRAM, y también en CPU.
- GPU recomendadas: el modelo fue entrenado en una GTX 1660 SUPER; cualquier GPU consumer (GTX 1660 SUPER, RTX 3060, RTX 4090) es suficiente para inferencia.
- Cabe en GPU consumer: sí, en cualquier GPU de gama media o baja, e incluso en CPU.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (código personalizado requerido por la arquitectura elástica). No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: en la GTX 1660 SUPER, `k=1` codicioso 38,8 tok/s, `k=4` codicioso 15,3 tok/s y autospeculativo 24,6 tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Enfoque | Disponibilidad |
|---|---:|---:|---|---|---|---|
| Kitten-V1-12M-Base | 11,84M | 256 | en | Apache 2.0 | Recurrencia latente elástica + autospeculación | Hugging Face (Grand011) |
| Kitten-V1-12M-Instruct | 11,84M | 256 | en | Apache 2.0 | Variante de chat y razonamiento con etiquetas think | Hugging Face (Grand011) |
| Modelos Pythia de 14M | ~14M | 2048 | en | Apache 2.0 | Transformer estándar de profundidad fija | EleutherAI, Hugging Face |
| Modelos GPT-2 small | 124M | 1024 | en | MIT | Transformer estándar, mucho mayor | Hugging Face |

La comparativa con otros modelos del mismo orden de magnitud (Pythia-14M, GPT-2 small) se basa únicamente en datos públicos de tamaño y licencia; no hay datos de benchmarks comparativos en la información proporcionada.

## Limitaciones y advertencias

- Capacidad factual muy limitada: con 11,84M de parámetros y contexto de 256 tokens, el autor estima una capacidad no gramatical de aproximadamente 1-2 MB; no es una base de conocimiento.
- Ventana de contexto corta (256 tokens), lo que restringe aplicaciones conversacionales o de documentos largos.
- Solo inglés; no se documenta soporte multilingüe.
- Riesgo elevado de alucinación en preguntas factuales y de incoherencia más allá de unos pocos cientos de tokens, propia de un modelo de este tamaño entrenado con 260M tokens.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código personalizado del autor al cargar el modelo; conlleva riesgo de seguridad en entornos no confiables.
- Es un modelo base no instruccional: no está alineado para seguir instrucciones ni para conversación; se recomienda la variante Instruct para esos usos.
- Licencia Apache 2.0: permite uso comercial con atribución y sin garantías; el modelo se entrega "tal cual".
- Los benchmarks cero-shot se sitúan en torno al 38% de promedio, cerca del azar en tareas como ARC-Challenge (19,8-20,4%); no debe usarse en producción para tareas de razonamiento o conocimiento.
- No se documentan cuantizaciones ni exportación a GGUF, por lo que el despliegue fuera de PyTorch/transformers no está probado.

## Enlaces

- [Hugging Face: Grand011/Kitten-V1-12M-Base](https://huggingface.co/Grand011/Kitten-V1-12M-Base)
- [Hugging Face: Grand011/Kitten-V1-12M-Instruct](https://huggingface.co/Grand011/Kitten-V1-12M-Instruct)
- No se han encontrado en la búsqueda web otros enlaces (papers, blogs, repositorios o demos) asociados al modelo.

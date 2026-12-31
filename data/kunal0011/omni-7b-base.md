# kunal0011/omni-7b-base

## Resumen

Omni-7B Base es un modelo de lenguaje de tipo decoder-only con 7,243 mil millones de parámetros totales desarrollado por el usuario kunal0011 y publicado bajo licencia Apache 2.0. Su propuesta principal es combinar tres mecanismos de eficiencia para que un modelo de más de 7B pueda entrenarse e inferirse en hardware asequible: un backbone de transformer con bucles (looped transformer), un mixture-of-experts disperso por pares (paired sparse MoE) y una memoria condicional de n-gramas (Engram) alojada en RAM de CPU.

La arquitectura emplea 24 capas físicas divididas en 6 de preludio, 12 de núcleo repetibles y 6 de coda, lo que permite ejecutar 24, 36 o 48 capas lógicas según el número de bucles (1×, 2× o 3×, este último por defecto). El checkpoint publicado corresponde a la fase 1 de preentrenamiento continuado (base), con 773,6 millones de tokens de CPT, y está pensado como punto de partida para fine-tuning, no como modelo listo para instrucciones. El autor ofrece además un checkpoint instruct en bf16 y un paquete MLX de 4 bits.

Su relevancia radica en que desacopla el coste de memoria del coste de cómputo: los expertos activados por token y las tablas Engram fuera de GPU permiten sostener un modelo grande con una huella en GPU considerablemente menor que la de un denso equivalente, a costa de complejidad operativa y de la dependencia de memoria de host.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con bucles (looped), atención híbrida local/global GQA y MoE disperso por pares; memoria Engram de n-gramas en CPU |
| Parametros totales | 7,243B (aprox., según desglose de la model card: 2.123B en GPU + 5.120B en tablas Engram; alcance sin verificar) |
| Parametros activos | 537,73M en GPU por token con 1× loop (24 capas lógicas); MoE top-(1+1) con 2 de 16 expertos activos por capa |
| Longitud de contexto | 32.768 tokens (`max_position_embeddings`), atención local con ventana deslizante de 1.024 |
| Tipos de cuantizacion | bfloat16 para los pesos GPU; MLX 4-bit e INT8 para el bundle instruct (5,9 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (incluye `engram_tables.safetensors` en bfloat16, 9,54 GiB); repo de 14,5 GB |

Datos adicionales de arquitectura: `d_model = 1024`, `vocab_size = 151.936` con embeddings y lm_head atados; 16 cabezas de consulta y 8 de clave/valor (`head_dim = 128`); RoPE con `theta = 1.000.000`; 16 expertos SwiGLU por capa con `d_exp = 1536`.

## Arquitectura y entrenamiento

El backbone organiza 24 capas físicas en tres bloques: 6 de preludio, 12 de núcleo que se ejecutan en bucle y 6 de coda. Cada pasada del núcleo se condiciona con un `loop_embed` inicializado a cero, y las pasadas adicionales se combinan con puertas residuales `loop_gate` también inicializadas a cero, de modo que el modelo arranca como identidad y solo aprende a aprovechar la profundidad extra durante el entrenamiento. La caché KV (`LogicalKVCache`) se indexa por paso lógico de profundidad, evitando que las pasadas repetidas de los mismos pesos sobreescriban claves y valores. La atención alterna atención causal global cada cuarta capa con atención local de ventana 1.024 en el resto, y aplica QK-Norm por cabeza con RMSNorm.

El MoE reparte 16 expertos SwiGLU en dos grupos (A: 0-7, B: 8-15) y activa exactamente uno de cada grupo por token mediante enrutado sigmoide con sesgo `expert_bias`. Los pesos de combinación se inicializan en 1,0 con un `gate_scale` a cero para reproducir exactamente al profesor denso en el paso 0 del «upcycling». El equilibrio de carga usa un sesgo en fp32 actualizado por regla de signo tras cada paso del optimizador, sin pérdida auxiliar, más un router z-loss con coeficiente 1e-4; las capas de núcleo mantienen ranuras separadas por pasada de bucle. La memoria Engram se inyecta en las capas físicas 1 y 5, con tablas hash de 2-gramas y 3-gramas (8 tablas por capa, 16 tamaños primos distintos, `d_mem = 128`), canonicalización NFKC más minúsculas y hashes rodantes XOR de 63 bits, y se fusiona con una convolución depthwise y una puerta `alpha` dependiente del contexto. Las tablas maestras residen en RAM de CPU en fp32 durante el entrenamiento (20,48 GB) y se exportan en bfloat16.

El checkpoint publicado es el de la etapa 1 de preentrenamiento continuado (`ckpt_step_2951`, 773,6M tokens de CPT); la model card no detalla la composición del dataset ni si hubo fases de RLHF o DPO en este checkpoint base.

## Capacidades

- Generación de texto autoregresiva en modo base, orientada a continuación de secuencia más que a seguimiento de instrucciones.
- Razonamiento de profundidad variable: el número de bucles (1×, 2× o 3×) permite gastar más cómputo lógico en inferencia sin cambiar los pesos.
- Mejora del modelado léxico y de frases mediante la memoria Engram de n-gramas, útil en dominios con vocabulario muy específico.
- Atención de contexto largo: hasta 32.768 tokens, con atención local de 1.024 en la mayoría de capas para reducir coste.
- Soporte de tool calling y function calling: no disponible (es un checkpoint base sin plantilla de chat; el autor remite al checkpoint instruct).
- Soporte de agentes y razonamiento multi-paso: no disponible de forma nativa en el checkpoint base.
- Capacidades multilingües: no disponible (no se declaran idiomas).
- Capacidades especiales: decodificación con caché KV por paso lógico, exportación a MLX 4-bit/INT8 para Apple Silicon y etiquetas de razonamiento (think) solo en el checkpoint instruct, no en el base.

## Casos de uso

- Punto de partida para fine-tuning supervisado: el checkpoint base, con 773,6M tokens de CPT adicionales, sirve como inicialización para adaptar el modelo a un dominio concreto antes de añadir una plantilla de chat.
- Modelado de lenguaje en dominios con jerga densa (biomedicina, legal, código propietario): las tablas Engram de 2-gramas y 3-gramas capturan colocaciones frecuentes sin gastar parámetros en GPU.
- Experimentación en investigación sobre transformers con bucles: permite medir el efecto de 24 frente a 36 o 48 capas lógicas con los mismos pesos.
- Prototipado en Apple Silicon: el bundle MLX de 4 bits e INT8 (5,9 GB) hace viable la inferencia local en portátiles con memoria unificada para pruebas de concepto.
- Investigación sobre enrutado MoE sin pérdida auxiliar: el sesgo `expert_bias` por pasada de bucle es un objeto de estudio replicable con el código del repositorio.
- Evaluación comparativa de «upcycling» disperso frente a profesor denso: la inicialización de las puertas a cero permite reproducir la paridad del paso 0 y medir la degradación posterior.
- Generación de datos sintéticos de dominio tras fine-tuning, aprovechando la ventana de 32.768 tokens para documentos completos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: los pesos residentes en GPU suman 2,123B parámetros en bfloat16, es decir, unos 4,25 GB; el resto (5,120B parámetros Engram en bfloat16, 9,54 GiB) se sirve desde RAM de host vía `mmap`. En la práctica se necesita RAM de sistema suficiente para las tablas, no VRAM.
- GPU recomendadas: tarjetas con al menos 8 GB de VRAM para pesos y activaciones en bfloat16; A100, H100 o L40S sobran para la parte GPU, pero el cuello de botella será la lectura de las tablas Engram desde RAM de host.
- Encaje en GPU de consumo: sí, en tarjetas con 8-12 GB (RTX 3060 12 GB, RTX 4070, RTX 4090) siempre que la memoria de sistema pueda mantener las tablas en RAM; el bundle MLX 4-bit/INT8 de 5,9 GB está preparado para Apple Silicon con memoria unificada.
- Opciones de despliegue: biblioteca `transformers` con código propio (`custom_code`), MLX para Apple Silicon y, en principio, cualquier runtime compatible con safetensors y el código del repositorio; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Omni-7B Base | 7,243B (2,123B en GPU + 5,120B Engram) | 537,73M en GPU (1× loop) | 32.768 | Apache 2.0 | Hugging Face, código en GitHub |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de modelos de la misma categoría con datos verificables para comparar; la fila de alternativas se deja como no disponible para no fabricar cifras.

## Limitaciones y advertencias

- Es un checkpoint base: no sigue instrucciones ni tiene formato de chat; para uso conversacional debe fine-tunearse o usarse el checkpoint instruct del mismo autor.
- Alcance de parámetros sin verificar: el recuento de 7,243B proviene de la model card del autor; conviene validar el tamaño real de los pesos antes de planificar infraestructura.
- Riesgo de alucinación propio de un modelo base preentrenado con datos no documentados; no se especifica la composición del corpus de entrenamiento.
- Sesgos: no se documentan evaluaciones de sesgo ni de toxicidad; al no declararse idiomas soportados, el comportamiento fuera del inglés es desconocido.
- Restricción de contexto: la atención local de 1.024 en la mayoría de capas implica que la información de largo alcance depende de las capas globales (una de cada cuatro) y de la memoria de n-gramas, con posibles pérdidas de dependencias lejanas.
- Dependencia operativa: las tablas Engram en RAM de host añaden latencia por lectura de memoria y complican el despliegue en clústeres sin acceso a la memoria de sistema del nodo correcto.
- Licencia Apache 2.0: permite uso comercial y modificación siempre que se cumplan las condiciones de atribución y se incluya el aviso de licencia.
- Estado incipiente: 0 descargas y 1 like en el momento del registro, creado y actualizado el 2026-12-31; no hay evidencia pública de validación por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kunal0011/omni-7b-base
- Checkpoint instruct (bf16): https://huggingface.co/kunal0011/omni-7b-instruct
- Bundle MLX 4-bit + INT8: https://huggingface.co/kunal0011/omni-7b-instruct-mlx-4bit
- Código fuente y configuración: https://github.com/kunal0011/omni-llm
- Papel, blog o demo adicionales: no disponible

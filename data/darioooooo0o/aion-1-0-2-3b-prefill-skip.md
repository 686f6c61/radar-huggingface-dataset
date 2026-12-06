# darioooooo0o/aion-1.0-2.3b-prefill-skip

## Resumen

Aion-1.0-2.3b-prefill-skip es un adaptador de inferencia (no un modelo nuevo) para microsoft/Aion-1.0-Instruct-2.3B, un transformer de 2.300 millones de parametros con 28 capas, QK-norm, RoPE extendido por YaRN hasta 32K y atencion de ventana deslizante de amplitud W=2048, con solo 7 capas de atencion global en las posiciones [2, 3, 4, 9, 13, 15, 16]. Lo desarrolla el usuario darioooooo0o y resuelve un problema concreto: reducir el coste del prefill en contextos largos sin reentrenar el modelo base.

La tecnica es "prefill skipping" en forma cerrada: se saltan las capas iniciales del prompt largo y se rellenan directamente las claves y valores de la cache KV de las capas superiores mediante regresion ridge calibrada sobre 72 documentos. El resultado es un incremento de velocidad en el time-to-first-token (TTFT) de entre 1,30x y 2,03x a 32K tokens, con un coste de fidelidad medido en divergencia KL. La variante recomendada (zero-s17) no necesita pesos adicionales (0 MiB) y es matematicamente exacta en el camino de cono decreciente.

Es relevante porque demuestra que se puede acelerar el prefill de un LLM abierto sin tocar sus pesos ni hacer fine-tuning, con mapas de 16-24 MiB y degradacion controlada. La decodificacion, en todos los casos, ejecuta las 28 capas sin modificar, por lo que la calidad de los tokens generados no se ve afectada por el salto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con atencion de ventana deslizante (W=2048) y 7 capas de atencion global; QK-norm y YaRN 32K |
| Parametros totales | 2.300 millones (modelo base Aion-1.0-Instruct-2.3B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32K tokens (via YaRN) |
| Tipos de cuantizacion | BF16 nativo; los mapas transferibles a hosts con pesos block-32 Q4_0 y Q8_0 (con perdida de fidelidad creciente segun profundidad saltada) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (mapas de proyeccion); el modelo base en formato PyTorch/Transformers |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de 28 capas con atencion hibrida: la mayoria de capas usan ventana deslizante de amplitud 2048 y solo 7 capas (indices [2, 3, 4, 9, 13, 15, 16]) aplican atencion global. Incorpora QK-norm y RoPE extendido mediante YaRN hasta 32K tokens. Sobre esta base, el adaptador implementa prefill skipping en forma cerrada: en lugar de calcular las capas iniciales del prompt, predice las claves y valores que esas capas habrian producido en las capas superiores.

La innovacion clave es el uso de regresion ridge (closed-form) para mapear estados intermedios de RMS unitario a las claves y valores pre-k_norm de las capas globales saltadas; despues se aplican la k_norm y el RoPE YaRN propios del modelo. El ajuste se calibra con 72 documentos y se valida sobre 30 documentos held-out de 32K tokens en 6 dominios, sin solapamiento de 50-gramas exactos. No hay entrenamiento por gradiente: es zero-training. La variante s=17 aprovecha que las 11 capas superiores son todas de ventana deslizante, de modo que los tokens de prefijo se detienen en la capa 17 y no hay KV global que predecir; con el cono SWA decreciente exacto el error es nulo en FP32 (max_abs = 0). Los tiers s=15, s=13 y s=10 anaden adaptadores pre-k_norm de 16-24 MiB que predicen las claves y valores de las capas globales saltadas. Los pesos del modelo base no se modifican y la decodificacion ejecuta siempre las 28 capas.

## Capacidades

- Generacion de texto y razonamiento sobre el modelo base Aion-1.0-Instruct-2.3B, con contexto efectivo de hasta 32K tokens.
- Aceleracion del prefill en contextos largos: TTFT de 1,30x a 2,03x segun tier, medida sobre Intel Arc Pro B70 y NVIDIA L4.
- Tres niveles de fidelidad configurables: exacto (zero-s17 con cono), zero-halo (recomendado, 1,48x, KL_all = 0,00095) y adaptadores pre-k_norm (s=15, s=13, s=10 con mayor velocidad y mayor divergencia).
- Fallback exacto bit a bit cuando el prompt tiene N <= tail_tokens.
- Compatibilidad con hosts cuantizados block-32 Q4_0 y Q8_0 sin reajuste de los mapas BF16 (con degradacion dependiente del tier).
- No incluye tool calling, function calling, vision, audio ni modo thinking propios; esas capacidades dependerian del modelo base, no documentadas en la informacion disponible.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Procesamiento de documentos largos en produccion: con prompts de 32K tokens, el tier zero-s17 zero-halo reduce el TTFT un 1,48x sin pesos adicionales, lo que abarata el arranque de tareas de resumen o extraccion sobre contratos, informes o articulos extensos.
- Servicio de chat con historial largo: al mantener la decodificacion exacta sobre las 28 capas, la calidad de las respuestas no se degrada; el ahorro se concentra en el prefill del historial acumulado, que es el cuello de botella en conversaciones multi-turno con contexto grande.
- Pipelines de RAG sobre corpus de 8K-32K: el tier s=13 ofrece 1,73x de TTFT con recuperacion de claves del 92,9%, adecuado cuando se prioriza latencia sobre fidelidad absoluta y el RULER se mantiene en torno al 49%.
- Despliegue en hardware consumer o de gama media: los mapas de 16-24 MiB y el tier zero-s17 (0 MiB) permiten acelerar el prefill en GPUs con VRAM limitada sin cargar pesos adicionales significativos.
- Inferencia sobre hosts cuantizados: los mapas BF16 se transfieren sin reajuste a pesos Q4_0/Q8_0, util para servir el modelo en entornos con cuantizacion block-32 y tier s=17 (que no se ve afectado por la deriva de cuantizacion).
- Evaluacion comparativa de tecnicas de aceleracion: el repositorio direct-kv-fill y el preprint permiten reproducir los benchmarks de TTFT, KL y RULER sobre seis LLMs abiertos, como base para experimentos de prefill skipping.
- Investigacion sobre atencion hibrida: el caso s=17 explota la estructura de capas SWA/global de Aion, por lo que sirve para estudiar como la topologia de atencion condiciona la viabilidad del salto de capas.

## Benchmarks y rendimiento

Datos medidos en bfloat16 sobre Intel Arc Pro B70 con tail=4096, fidelidad sobre 30 documentos held-out de 32K (6 dominios, 955 tokens clave dependientes del prefijo). El TTFT eager a 32K de referencia es 3,244 s (mediana de 3 ejecuciones en caliente).

| Tier | Tamano | Capas saltadas | TTFT 32K | KL_all | KL_key | Recuperacion de claves | RULER 8K-32K |
|---|---|---:|---:|---:|---:|---:|---:|
| Exacto BF16 | 0 | 0 / 28 | 1,00x | 0 | 0 | 100% | 50,9% [41,8; 59,8] |
| Block-32 Q8_0 (referencia) | — | 0 / 28 | — | 0,00141 | 0,0034 | 99,9% | — |
| s=17 cono exacto | 0 MiB | 11 / 28 | 1,30x | 0,00075 | 0,0011 | 100,1% | — |
| s=17 zero-halo (recomendado) | 0 MiB | 11 / 28 | 1,48x (1,53x a t2048) | 0,00095 | 0,0016 | 100,0% | 51,8% [42,5; 60,8] |
| s=17 halo 2048 | 0 MiB | 11 / 28 | 1,43x | 0,00076 | 0,0011 | 100,0% | 50,9% [42,0; 59,7] |
| s=15 pre-k_norm (h0 / h2048) | 16 MiB | 13 / 28 | 1,58x / 1,50x | 0,00204 / 0,00152 | 0,0284 / 0,0191 | 93,9% / 95,3% | 47,9% |
| s=13 pre-k_norm (h0 / h2048) | 24 MiB | 15 / 28 | 1,73x / 1,65x | 0,00299 / 0,00197 | 0,0374 / 0,0236 | 92,9% / 94,8% | 49,1% [40,0; 58,3] |
| s=10 pre-k_norm (h0 / h2048) | 24 MiB | 18 / 28 | 2,03x / 1,86x | 0,01395 / 0,00850 | 0,3715 / 0,2113 | 62,9% / 75,3% | 37,8% |

En L4, el tier s=17 zero-halo alcanza 1,46x a 32K y 1,21x con tail=4096. Los mapas pre-k_norm superan a la regresion directa post-k_norm: a s=15 esta ultima da KL 0,00703 (3,45x peor), a s=13 0,02711 (9,07x peor) y a s=10 0,03843 (2,75x peor) con el mismo computo. Los mapas input-space (-inraw) quedan practicamente empatados (0,00199 a s=15, 0,01338 a s=10) con el doble de FLOPs de proyeccion. Sobre hosts Q4_0, la recuperacion de claves pasa de 100,0% a 99,9% en s=17 (KL 0,00095 a 0,00093), de 94,9% a 92,4% en s=15, de 94,8% a 91,4% en s=13 y de 58,5% a 46,2% en s=10 (rompe). El RULER base del modelo es de aproximadamente el 51% en items multi-needle de 8K-32K.

## Requisitos de hardware

- VRAM para el modelo base: no disponible en la informacion proporcionada; depende del modelo Aion-1.0-Instruct-2.3B y de la cuantizacion elegida.
- VRAM adicional para los mapas: 0 MiB en tier zero-s17, 16 MiB en s=15 y 24 MiB en s=13 y s=10.
- GPUs verificadas: Intel Arc Pro B70 (BF16) y NVIDIA L4; el paper reporta mediciones en estas plataformas.
- GPU consumer: no confirmado en la informacion disponible; el modelo base de 2,3B es de tamano contenido, pero no se documentan pruebas en RTX 4090 u otras consumer.
- Despliegue: el repositorio se instala con `pip install -e ".[hub]"` y expone la clase AionPrefillSkip sobre Transformers; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia: TTFT eager a 32K de 3,244 s en B70; con s=17 zero-halo baja a aproximadamente 2,19 s (1,48x). Throughput de decodificacion no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tecnica de aceleracion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Aion-1.0-2.3b-prefill-skip (este) | 2,3B | 32K | Prefill skipping en forma cerrada, 1,30x-2,03x TTFT | Apache 2.0 | Hugging Face, 90 descargas |
| microsoft/Aion-1.0-Instruct-2.3B (base) | 2,3B | 32K | Sin skipping (referencia exacta) | no disponible en la informacion | Hugging Face |
| Block-32 Q8_0 sobre el base | 2,3B | 32K | Cuantizacion de pesos (KL 0,00141) | Apache 2.0 | Referencia interna del paper |

La comparativa con otros modelos de 2-3B de la misma categoria (Qwen, Llama, Gemma) no esta disponible en la informacion proporcionada. El punto de referencia mas directo es la cuantizacion Q8_0: el tier s=17 zero-halo logra KL_all 0,00095, mas ajustado que el 0,00141 de Q8_0, con mayor ganancia de TTFT.

## Limitaciones y advertencias

- La fidelidad depende del tier: s=10 rompe en hosts cuantizados (recuperacion de claves 46,2%) y su RULER cae al 37,8%, muy por debajo del 50,9% exacto.
- Los adaptadores pre-k_norm (s=15, s=13, s=10) degradan la recuperacion de claves al 92,9-95,3% y el RULER al 47,9-49,1%, por lo que no son aptos para tareas que exijan fidelidad estricta al prefijo.
- El RULER base del modelo es de aproximadamente el 51% en items multi-needle de 8K-32K; el skipping se evalua por cercania al exacto, no por puntuacion absoluta.
- La transferencia a hosts Q4_0 degrada la fidelidad de forma creciente con la profundidad saltada; solo s=17 queda practicamente intacto.
- El ajuste de los mapas se calibro con 72 documentos y se valido con 30; dominios fuera de esa distribucion pueden comportarse peor.
- La decodificacion es exacta, pero el prefill saltado introduce divergencia en la cache KV que puede acumularse en generaciones muy largas.
- Sesgos conocidos del modelo base: no documentados en la informacion disponible.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; heredado del modelo base.
- Idiomas soportados: no disponibles; la model card no los detalla.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base debe verificarse por separado.
- La fecha de creacion indicada (2026-11-26) y el bajo numero de descargas (90) sugieren un proyecto muy reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/darioooooo0o/aion-1.0-2.3b-prefill-skip
- Modelo base: https://huggingface.co/microsoft/Aion-1.0-Instruct-2.3B
- Repositorio de ajuste y reproducibilidad: https://github.com/riceharvest/direct-kv-fill
- Preprint: paper.pdf (referenciado en la model card, ruta relativa al repositorio de Hugging Face)

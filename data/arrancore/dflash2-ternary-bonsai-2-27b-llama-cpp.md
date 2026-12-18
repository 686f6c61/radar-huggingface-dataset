# ARRANCORE/DFlash2-Ternary-Bonsai-2-27B-llama.cpp

## Resumen

DFlash2-Ternary-Bonsai-2-27B-llama.cpp es un modelo borrador (draft model) para decodificación especulativa, publicado por el usuario ARRANCORE en Hugging Face, pensado para acelerar la inferencia del modelo objetivo Ternary Bonsai 2 27B de Prism ML sobre llama.cpp y sus forks sin necesidad de parchear el motor. El borrador se basa en el backbone Qwen3.8-27B-DFlash2 de Inco AI (1,9B parámetros) y se distribuye en formato GGUF con cuantización Q4_K_M del cuerpo, al que se añaden dos tensores opcionales en base primal (`token_embd.weight` y `output.weight`) para resolver el problema de las tablas rotadas por Hadamard del objetivo.

El problema técnico que aborda es específico: Ternary Bonsai 2 27B es un modelo "Hadamard-latent", con la tabla de embeddings rotada y la cabeza de salida plegada (`prism.hadamard`). Un borrador DFlash2 estándar no tiene embeddings ni cabeza propios y los toma prestados del objetivo tal cual, por lo que con un objetivo Hadamard-latent todos los tokens propuestos se rechazan (aceptación medida de 0 sobre 4.772 tokens en 598 rondas). La solución consiste en incluir ambas tablas en base primal dentro de la tarjeta del modelo, aprovechando que son tensores opcionales de la arquitectura DFlash.

La relevancia actual radica en que permite aplicar decodificación especulativa a un objetivo ternario de 27B en builds estándar de llama.cpp (probado en b12345, b13304 y el build de Unsloth `b12966-mix-034de92`) sobre una única RTX 4070 Ti SUPER de 16 GB, sin modificar el código del motor. El repositorio ocupa 5,0 GB y acumula 430 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash2 (draft model para decodificación especulativa) sobre backbone Qwen3.8-27B-DFlash2 de Inco AI |
| Parametros totales | 1,9B (cuerpo del borrador); el objetivo Ternary Bonsai 2 27B no se detalla |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Cuerpo en Q4_K_M; tabla de embeddings en Q2_K (398 MiB); cabeza en Q6_K (98.304 filas, 395 MiB); objetivo en Q2_0 |
| Idiomas soportados | no disponible (etiqueta "multilingual" en los tags, sin listado concreto) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un borrador DFlash2, una arquitectura de draft model para decodificación especulativa que no dispone de tabla de embeddings ni de cabeza de salida propias: las toma prestadas del modelo objetivo. El cuerpo corresponde al Qwen3.8-27B-DFlash2 de Inco AI con 1,9B parámetros, copiado byte a byte en su versión Q4_K_M original. Sobre ese cuerpo, la tarjeta añade dos tensores opcionales en base primal: `token_embd.weight` (cuantizado en Q2_K) y `output.weight` (Q6_K, con 98.304 filas de vocabulario de borrador), desplegados desde las tablas del objetivo Ternary Bonsai 2 27B.

La innovación técnica clave es el tratamiento de la rotación Hadamard. El objetivo es un modelo Hadamard-latent: llama.cpp carga su tabla de embeddings rotada y pliega (`prism.hadamard`) todo peso que lee el flujo residual, y el objetivo restaura la base primal dentro de su propio grafo justo después del lookup de embeddings. Un borrador que toma prestadas las tablas ve filas rotadas y una cabeza plegada, con lo que la aceptación cae a cero. La tarjeta clasifica los objetivos en tres casos según las claves `prism.hadamard.*` de la cabecera GGUF: versión 1 con `inverse_weight_names` conteniendo `token_embd.weight` y `output.weight` en `weight_names` (necesita ambas tablas, block size 1024); versión 2 con `tied_output = true` (necesita tabla de embeddings y cabeza propias); y objetivos con solo pesos de bloque plegados (no necesitan esta tarjeta). No se proporcionan datos sobre el dataset de entrenamiento, número de tokens ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto como modelo borrador (draft) para decodificación especulativa sobre Ternary Bonsai 2 27B.
- Propuesta de tokens candidatos que el objetivo verifica, preservando las salidas del objetivo.
- Compatibilidad con llama.cpp estándar (b12345, b13304) y builds derivados como el de Unsloth (`b12966-mix-034de92`), sin parches del motor.
- Carga de los tensores opcionales `token_embd.weight` y `output.weight` en base primal para evitar el fallo de aceptación en objetivos Hadamard-latent.
- Etiqueta multilingüe en los metadatos, sin listado de idiomas concretos.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento.

## Casos de uso

- Aceleración de inferencia en producción con llama.cpp: desplegar Ternary Bonsai 2 27B en Q2_0 junto con este borrador para reducir la latencia de decodificación, manteniendo las salidas del objetivo y sin modificar el motor.
- Ejecución en GPU de consumo: el borrador ocupa 1,88 GiB en disco (1.522 MiB en VRAM más 398 MiB en RAM de host), lo que permite montar decodificación especulativa en una RTX 4070 Ti SUPER de 16 GB junto al objetivo ternario.
- Integración en builds derivados de llama.cpp: al residir la corrección en la tarjeta y no en el motor, funciona en forks como el de Unsloth sin necesidad de aplicar parches específicos.
- Evaluación comparativa de decodificación especulativa: usar el borrador adaptado frente al no adaptado para medir tasas de aceptación (de 0 a valores positivos) y throughput en distintos objetivos Hadamard-latent.
- Servicios de chat conversacional con modelos ternarios: el pipeline text-generation y la etiqueta conversational permiten servir el objetivo con menor coste por token en entornos con presupuesto de VRAM ajustado.
- Investigación sobre cuantización ternaria y Hadamard: el repositorio documenta el comportamiento de aceptación y la necesidad de tablas en base primal, útil para estudiar la interacción entre cuantización ternaria y decodificación especulativa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La tarjeta incluye mediciones de aceptación y velocidad de decodificación para el borrador sin adaptar (aceptación 0 sobre 4.772 tokens en 598 rondas, `tau` 1,00, decodificación de 36,3 / 36,1 t/s frente a 60,5 t/s del objetivo sin borrador), pero no se aportan cifras del borrador adaptado ni resultados de benchmarks estándar (MMLU, HumanEval, GSM8K).

## Requisitos de hardware

- VRAM estimada para el borrador: 1.522 MiB en VRAM más 398 MiB en RAM de host (variante recomendada, 1,88 GiB en disco).
- GPU recomendadas: el autor probó el modelo en una RTX 4070 Ti SUPER de 16 GB; no se documentan pruebas en A100, H100 ni otras GPU.
- Cabe en GPU de consumo: sí, en la RTX 4070 Ti SUPER de 16 GB probada, aunque la tarjeta indica que la ventana disponible en esa GPU está por confirmar en el texto truncado.
- Opciones de despliegue: llama.cpp estándar (b12345, b13304) y builds derivados (Unsloth `b12966-mix-034de92`); no se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponible para el borrador adaptado; para el borrador sin adaptar se midió 36,3 / 36,1 t/s frente a 60,5 t/s del objetivo sin borrador.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DFlash2-Ternary-Bonsai-2-27B-llama.cpp (este) | 1,9B (borrador) | no disponible | aceptación 0 sin adaptar; adaptado sin cifras publicadas | Apache 2.0 | Hugging Face, GGUF |
| DFlash2 sin adaptar (mismo cuerpo) | 1,9B | no disponible | aceptación 0 sobre objetivo Hadamard-latent | Apache 2.0 | no disponible como artefacto separado |
| Borrador de vocabulario completo estándar | no disponible | no disponible | válido solo para objetivos con tablas primales | no disponible | no disponible |

No se dispone de datos suficientes para comparar con alternativas concretas de la misma categoría (draft models para llama.cpp); la información proporcionada solo describe el borrador sin adaptar y el caso de objetivos con tablas primales.

## Limitaciones y advertencias

- Solo es aplicable a objetivos Hadamard-latent de la familia Ternary Bonsai 2 27B; las tablas de Bonsai 2 no coinciden con las de Bonsai 2.5 (SHA-256 distinto), por lo que las tarjetas de un repositorio no sirven para el otro.
- Si el objetivo pertenece al primer caso de la tabla de cabecera GGUF, corregir solo el embedding no basta: la cabeza prestada sigue plegada y la aceptación permanece en cero.
- El borrador sin adaptar degrada el rendimiento (36,3 / 36,1 t/s frente a 60,5 t/s del objetivo), porque el objetivo paga cada ronda de borrador inútil.
- No se documentan sesgos conocidos, riesgo de alucinación ni limitaciones de idioma concretas.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base de Prism ML y el backbone de Inco AI tienen sus propias condiciones que deben verificarse por separado.
- El recuento de parámetros del repositorio no está verificado y no debe usarse para inferir el tamaño de los pesos ni la VRAM.
- La información sobre la ventana disponible en GPU de 16 GB aparece truncada en la tarjeta; no se puede confirmar el límite exacto de contexto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ARRANCORE/DFlash2-Ternary-Bonsai-2-27B-llama.cpp
- Modelo objetivo: https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf
- Backbone del borrador (Inco AI): https://huggingface.co/incoai
- Código de build y mediciones: https://github.com/vmfu/DFlash2-Ternary-Bonsai-2-27B-llama.cpp
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Documentación GGUF: https://huggingface.co/docs/hub/gguf

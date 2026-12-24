# ahrazzle/Nanbeige4.3-3B-DualLoop-PCWSC-DRQ-REMProjection-SchmittGuard-4bit-mlabs

## Resumen

Nanbeige4.3-3B-DualLoop-PCWSC-DRQ-REMProjection-SchmittGuard-4bit-mlabs es una copia cuantizada a 4 bits de Nanbeige4.3-3B, un transformer "en bucle" (looped transformer) que ejecuta los mismos 22 bloques decodificadores dos pasadas consecutivas, desarrollada por ahrazzle (Moissanite Labs / Foundation-0). Sobre la versión v1 cuantizada, esta release añade dos mecanismos de estabilización: un proyector de entrada REM en 88 sitios del modelo y un guardián de runtime Schmitt de múltiples bandas que vigila la frontera entre los dos bucles.

El modelo no re-cuantiza los pesos empaquetados de v1 (154 tensores `SymInt4Linear` con `qweight` y `scales` idénticos bit a bit), de modo que la comparación con la versión anterior es limpia. El checkpoint ocupa 3,7304 GB (3,4742 GiB) y está pensado para investigación sobre cómo los modelos en bucle amplifican perturbaciones fuera de manifold, así como para inferencia con poca VRAM, no como un modelo nuevo ni como referencia general de razonamiento.

Su relevancia actual radica en que documenta de forma explícita y cuantificada el compromiso de la cuantización post-entrenamiento en arquitecturas recurrentes: la perplejidad en WikiText-2 mejora (31,1992 frente a 31,7334 del modelo en 16 bits), pero C4 empeora ligeramente (49,1356 frente a 48,1813) y la suite de 16 prompts exactos cae de 9/16 a 8/16. Los pesos totales declarados por el Hub son 2.652.404.736.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer en bucle (looped transformer), 22 bloques decodificadores reutilizados en 2 pasadas (`num_loops = 2`), con proyector de entrada REM y guardián de runtime Schmitt |
| Parametros totales | 2.652.404.736 (metadatos del Hub) |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit empaquetado en lineales del decodificador (`SymInt4Linear`), embeddings, cabeza y normas en 16 bits; cuantizacion post-entrenamiento |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 (heredada de Nanbeige/Nanbeige4.3-3B) |
| Formato de pesos | Safetensors (repo de 3,8 GB; checkpoint de 3,7304 GB; 3,4742 GiB) |

## Arquitectura y entrenamiento

El modelo base Nanbeige4.3-3B es un transformer recurrente que reutiliza los mismos 22 bloques decodificadores en dos pasadas secuenciales. Esta característica implica que las direcciones no ancladas al manifold de calibración pueden acumularse entre pasadas en lugar de amortiguarse. La versión v1 resolvió el problema de cuantización cuantizando contra el Hessiano conjunto de Loop-1 y Loop-2 (técnicas etiquetadas como PC-WSC y DRQ) en lugar de solo Loop-1.

La v2 mantiene bit a bit los 154 tensores empaquetados de v1 y añade dos defensas ortogonales. Primero, un proyector de entrada factorizado REM (`eps=0,30`, `k=64`) en los 88 sitios de entrada lineal del decodificador: una matriz fija por sitio que resta un 30 % de la entrada a lo largo de 64 direcciones seleccionadas a partir de la deriva de la segunda pasada respecto a los datos calibrados. Segundo, un `SchmittMultiBandLoopGuard` sin parámetros en runtime que compara los estados de Loop-1 y Loop-2 y vigila cuatro señales (crecimiento excesivo, cambio insuficiente, ángulos repetidos, pérdida de alineación); solo actúa tras varias lecturas malas consecutivas y amortigua la segunda pasada hacia la primera. Se incluyeron controles nulos emparejados (bases de proyección aleatorias en el mismo complemento ortogonal), que empeoraron las métricas de deriva.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en los datos disponibles.

## Capacidades

- Generacion de texto conversacional (etiqueta `conversational`).
- Optimizada para inferencia con poca VRAM (3,4742 GiB de checkpoint).
- Decodificacion acelerada mediante kernel Triton (10,59 tok/s en L4) frente a PyTorch puro (1,17 tok/s).
- Estabilizacion frente a perturbaciones inyectadas: DreamAmp -9,53 %, AdvGain -17,17 % frente a v1.
- La card indica explícitamente que no es un modelo nuevo ni una referencia amplia de razonamiento; capacidades avanzadas como tool calling o agentes no están documentadas.

## Casos de uso

- Investigación sobre transformers en bucle: el modelo permite medir cómo la recurrencia amplifica perturbaciones fuera de manifold y evaluar mecanismos de amortiguación (REM, guardián Schmitt) frente a controles nulos.
- Inferencia con GPU de consumo y VRAM limitada: el checkpoint de 3,4742 GiB y la cuantización 4-bit permiten ejecutar el modelo en GPUs con menos de 8 GB de VRAM.
- Evaluación de cuantización post-entrenamiento: comparar v1, v2 y 16 bits con perplejidad en WikiText-2 y C4 y divergencia KL permite estudiar el compromiso calidad-tamaño.
- Despliegue conversacional en inglés de baja latencia: con el kernel Triton y una L4 se obtienen 10,59 tok/s, aclarando que en PyTorch puro caería a 1,17 tok/s.
- Experimentación con recarga portable: los pesos safetensors se cargan con `transformers` y `trust_remote_code=True`, lo que facilita prototipos rápidos.
- Estudio de robustez adversaria: los controles nulos y las métricas DreamAmp y AdvGain ofrecen un marco reproducible para evaluar defensas de runtime.

## Benchmarks y rendimiento

| Metrica | v2 (esta version) | v1 (4-bit) | 16-bit | Metodologia |
|---|---|---|---|---|
| Perplejidad WikiText-2 | 31,1992 | 31,8153 | 31,7334 | Menor es mejor |
| Perplejidad C4 | 49,1356 | 48,1813 | No disponible | Menor es mejor |
| Divergencia KL en WikiText-2 | 0,190704 | 0,193105 | No disponible | Menor es mejor |
| Suite de 16 prompts exactos | 8/16 | 9/16 | 9/16 | Mayor es mejor |
| DreamAmp | -9,53 % | 0 | 0 | Porcentaje de cambio frente a v1 |
| AdvPost (logit-facing) | -5,34 % | 0 | 0 | Porcentaje de cambio frente a v1 |
| AdvGain | -17,17 % | 0 | 0 | Porcentaje de cambio frente a v1 |
| Velocidad en L4 | 10,59 tok/s (Triton) | No disponible | No disponible | 1,17 tok/s en PyTorch puro para v2 |

No se han publicado resultados de benchmarks en la información disponible (no hay datos de MMLU, HumanEval, GSM8K ni similares).

## Requisitos de hardware

- Checkpoint de 3,4742 GiB; ideally GPU con 8 GB o más para cargar con `trust_remote_code=True` y margen para activaciones, aunque no hay cifra oficial de VRAM para inferencia publicada.
- GPU recomendada por la card: L4 (10,59 tok/s con kernel Triton).
- Cabe en GPUs de consumo con cuantizacion 4-bit si disponen de al menos ~8 GB de VRAM; no hay pruebas documentadas en RTX 4090 ni similares.
- Opciones de despliegue: `transformers` con `trust_remote_code=True`; se menciona un kernel Triton para decode. No se documentan vLLM, llama.cpp ni Ollama, y el formato safetensors cuantizado en 4 bits requiere el código personalizado del repo.
- Rendimiento: 10,59 tok/s en L4 con Triton, 1,17 tok/s en PyTorch puro; la latencia no está publicada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-DualLoop-PCWSC-DRQ-REMProjection-SchmittGuard-4bit-mlabs (este) | 2.652.404.736 | No disponible | 4-bit post-entrenamiento | Apache 2.0 | Perplejidad WikiText-2 31,1992, C4 49,1356 |
| ahrazzle/Nanbeige4.3-3B-DualLoop-PCWSC-DRQ-4bit-mlabs (v1) | No disponible (base del actual) | No disponible | 4-bit | Apache 2.0 | Perplejidad WikiText-2 31,8153, C4 48,1813, suite exacta 9/16 |
| Nanbeige/Nanbeige4.3-3B (base 16 bits) | No disponible | No disponible | No cuantizado | Apache 2.0 | Perplejidad WikiText-2 31,7334, suite exacta 9/16 |

No se dispone de comparativas con familias de modelos externas en la información proporcionada.

## Limitaciones y advertencias

- La ganancia no es uniforme: C4 empeora un 1,98 % (49,1356 frente a 48,1813) y la suite de prompts exactos cae de 9/16 a 8/16.
- El guardián Schmitt reacciona a perturbaciones gruesas inyectadas, pero no a perturbaciones suaves dentro del manifold.
- El control nulo demuestra que el efecto de REM depende de las direcciones elegidas, pero también deja claro que el margen de mejora es modesto.
- Solo se soporta inglés; el contexto máximo no está documentado, limitando aplicaciones de documento largo y multi-turno extendido.
- La card declara explícitamente que el modelo sirve para investigar el problema de los bucles y no como referencia general de razonamiento; no debe usarse como sustituto de modelos más grandes en tareas complejas.
- Los pesos cuantizados en 4 bits requieren `trust_remote_code=True`, lo que implica ejecutar código personalizado al cargar el modelo.
- Licencia Apache 2.0 heredada de Nanbeige compartida por el repo base: permite uso comercial, pero el modelo se ofrece tal cual y la card no documenta si los pesos base tienen restricciones adicionales aparte de esa herencia.
- No hay benchmarks publicados de tareas estándar (MMLU, HumanEval, GSM8K) ni latencias, por lo que el rendimiento en producción es incierto.

## Enlaces

- Hugging Face: https://huggingface.co/ahrazzle/Nanbeige4.3-3B-DualLoop-PCWSC-DRQ-REMProjection-SchmittGuard-4bit-mlabs
- v1 parent: https://huggingface.co/ahrazzle/Nanbeige4.3-3B-DualLoop-PCWSC-DRQ-4bit-mlabs
- Coleccion: https://huggingface.co/collections/ahrazzle/best-in-class-standard-stack-6b060e6988afd65942cd7768
- Repositorio Moissanite Quant: https://github.com/Moissanite-Labs/quant
- bi0: https://github.com/Foundation-0/bi0
- Aletheia: https://github.com/Foundation-0/aletheia
- Licencia (archivo): https://huggingface.co/ahrazzle/Nanbeige4.3-3B-DualLoop-PCWSC-DRQ-REMProjection-SchmittGuard-4bit-mlabs/blob/main/LICENSE
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B

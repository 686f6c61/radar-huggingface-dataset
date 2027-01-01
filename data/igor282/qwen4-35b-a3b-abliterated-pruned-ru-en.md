# Igor282/Qwen4-35B-A3B-Abliterated-Pruned-RU-EN

## Resumen

Qwen4-35B-A3B-Abliterated-Pruned-RU-EN es una variante derivada de Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) publicado por Qwen y modificado por el usuario Igor282. Sobre la versión ya abliterada de huihui-ai, el autor aplica un "mask-mode": no toca los pesos sino que pone a cero las filas de `token_embd.weight` y `output.weight` correspondientes a 75.498 identificadores de token ajenos al ruso, el inglés y el código, conservando el vocabulario original de 248.320 ids para no romper la tabla PLE basada en n-gramas.

El modelo mantiene la arquitectura completa de Qwen4-35B-A3B: 256 expertos con 8 activos, 41 bloques (30 SSM recurrentes y 11 de atención completa), ventana de contexto de 1.048.576 tokens y una capa MTP (nextn_predict_layers = 1) que se distribuye como borrador para decodificación especulativa. La motivación práctica es reducir el vocabulario efectivo sin reentrenar, de modo que el modelo quede orientado a bilingüe ruso/inglés y generación de código, y sin los mecanismos de rechazo de la versión abliterada.

Se distribuye exclusivamente en formato GGUF para llama.cpp, con dos cuantizaciones (Q4_K_M de 4,75 BPW y IQ3_XXS de 3,74 BPW) más un borrador MTP separado. Es relevante ahora porque demuestra una técnica poco común (pruning por máscara sobre embeddings en vez de reindexado) compatible con arquitecturas que indexan tablas auxiliares por id de token, y porque proporciona artefactos listos para desplegar con decodificación especulativa en hardware de 32-48 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida: 30 bloques SSM recurrentes + 11 bloques de atención completa; 256 expertos, 8 activos; FF por experto 512 + FF compartida 512; hidden 2048; GQA 16 cabezas / 2 KV; RoPE base 1e7; compresión KV ×4 con indexer de 4 cabezas y top_k 2048; capa PLE (n-gramas de orden 3, 8 cabezas) |
| Parametros totales | 56.376.690.560 según metadatos del Hub (~56,4 B); la tabla PLE aporta ~20,5 B |
| Parametros activos | ~3 B por token (denominación A3B) |
| Longitud de contexto | 1.048.576 tokens (1 M) |
| Tipos de cuantizacion | Q4_K_M (4,75 BPW, 31,2 GiB) e IQ3_XXS (3,74 BPW, 24,5 GiB); borrador MTP en Q4_K_M (5,38 BPW, 1,19 GiB); tabla PLE cuantizada en IQ4_NL (11,52 GB) |
| Idiomas soportados | Ruso e inglés (con código); el vocabulario conserva los 248.320 ids originales, pero las filas de tokens fuera de la máscara son cero |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); 912 tensores por target, 32 en el borrador MTP; existe un paquete alternativo para el motor Basalt en repositorio separado |

## Arquitectura y entrenamiento

La base es Qwen4-35B-A3B, una arquitectura de mezcla de expertos híbrida SSM/atención: 41 bloques en total, de los cuales 30 son recurrentes tipo SSM y 11 de atención completa (uno de cada cuatro, más el bloque MTP). El oculto es de 2048 con GQA de 16 cabezas y 2 KV, y los bloques de atención completa aplican compresión KV ×4 con un indexer de 4 cabezas y top_k 2048, lo que reduce de forma notable el coste de caché KV en contextos de un millón de tokens. La capa PLE (n-gram based parameter lookup embedding) es un bloque de n-gramas de orden 3 con 8 cabezas y una tabla de 128 × 160.003.584 (~20,5 B de parámetros), cuantizada en IQ4_NL. El modelo soporta MTP (nextn_predict_layers = 1), usado como borrador en decodificación especulativa.

Sobre esa base, huihui-ai aplicó abliteración (eliminación de direcciones de activación asociadas a rechazo) y este repositorio añadió un filtrado por máscara del vocabulario: se identifican 172.822 ids de soporte (ruso, inglés y código; merges 172.464 sobre 247.587 en modo lossless) y se ponen a cero 75.498 filas de `token_embd.weight` y `output.weight`. No hay fine-tuning ni destilación: los tensores restantes son los originales. La razón técnica del mask-mode frente a un pruning clásico es que la tabla PLE se indexa por hash del id de token; reindexar el vocabulario de 248.320 a 172.822 habría convertido esa tabla en ruido pseudoaleatorio. Se conserva también el tokenizador completo (compat-BPE, pre = qwen4, eos 248046, pad 248044) y la lista `removed-token-ids.txt` permite reforzar la exclusión en tiempo de ejecución mediante `logit_bias`. No se documenta en la información disponible el volumen de tokens de entrenamiento de la base, la composición del dataset ni si houbo RLHF/DPO.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat Qwen4 integrada en el GGUF.
- Razonamiento multi-paso y seguimiento de instrucciones complejas sobre ventanas de hasta 1.048.576 tokens.
- Generación y comprensión de código (el autor incluye el código dentro de la máscara de vocabulario de soporte).
- Uso bilingüe ruso/inglés; tokens en otros alfabetos (CJK, etc.) quedan fuera de la máscara.
- Decodificación especulativa mediante borrador MTP incluido en el repositorio (`--spec-type draft-mtp` en llama.cpp).
- Comportamiento "uncensored": la combinación de abliteración y pruning busca respuestas sin rechazos.
- Capacidad de tool calling / function calling: no documentada explícitamente en la información disponible.
- Capacidad de visión o audio: no disponible.
- Modo "thinking" con etiquetas think: no mencionado en la información disponible.

## Casos de uso

- Despliegue en llama.cpp con contexto largo: el modelo carga con `llama-server` en formato GGUF y puede aprovechar 1 M de tokens para resumir expedientes, contratos o bases de código extensas, con coste de caché KV reducido por la compresión ×4 en los bloques de atención completa.
- Procesamiento bilingüe ruso-inglés: traducción, redacción y análisis de documentos en ambos idiomas, que son los que cubre la máscara de vocabulario; cualquier token fuera de ese conjunto tiene embedding nulo y no debe aparecer en la entrada.
- Generación de código asistida: la máscara incluye tokens de programación; se puede integrar en asistentes o pipelines de desarrollo que necesiten un modelo local de ~3 B activos sobre hardware de 32-48 GB.
- Decodificación especulativa en producción: con el borrador MTP de 1,19 GiB y `--spec-type draft-mtp` se reduce la latencia de generación, útil en entornos donde el throughput importa (chat interactivo, agentes en bucle).
- Investigación en técnicas de pruning de vocabulario: `METHOD_STRATA.md` documenta el procedimiento de mask-mode y la compatibilidad con llama.cpp y Strata, sirviendo como referencia reproducible para arquitecturas con tablas indexadas por id de token.
- Evaluación de modelos "uncensored" en entornos controlados: útil para investigar comportamiento de modelos abliterados sin filtros, siempre con la advertencia de sesgos y alucinaciones asociadas.
- Conversaciones interactivas con cuantización IQ3_XXS (24,5 GiB): despliegue en GPU de 32 GB o en configuraciones con offload de parte de los expertos en hardware de 24 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única señal de calidad reportada por el autor son pruebas de sanidad con prompt y decodificación greedy en llama.cpp sobre CPU: Q4_K_M responde coherentemente en 3 de 3 pruebas e IQ3_XXS en 1 de 1. No se ha realizado un control de perplejidad (PPL-gate).

## Requisitos de hardware

- VRAM estimada: IQ3_XXS (24,5 GiB) cómodo en 32-48 GB; Q4_K_M (31,2 GiB) cómodo en 48 GB o en 2 × 24 GB. El borrador MTP añade 1,19 GiB.
- En GPU de 24 GB, IQ3_XXS solo es viable con offload parcial de pesos o expertos.
- GPU recomendadas: A6000 o A100 48 GB (o dos GPU de 24 GB) para Q4_K_M; GPU de 32 GB en adelante para IQ3_XXS.
- Cabe en GPU de consumo (por ejemplo RTX 4090 de 24 GB) solo con offload de parte de los expertos o de los pesos a RAM.
- Opciones de despliegue: llama.cpp (llama-server/llama-cli) con soporte de `logit_bias` para la lista de tokens prohibidos; motor Strata con `--ple-gguf` separado; motor Basalt mediante el repositorio alternativo.
- Latencia y throughput: no disponibles; el autor indica que las cifras de VRAM son estimaciones por tamaño de archivo y no realizó mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Rendimiento |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Abliterated-Pruned-RU-EN (este) | ~56,4 B totales / ~3 B activos; vocabulario enmascarado a 172.822 ids | 1.048.576 | Apache-2.0 | GGUF (Q4_K_M, IQ3_XXS) + borrador MTP | Sin benchmarks; sanity 3/3 (Q4) y 1/1 (IQ3) |
| huihui-ai/Huihui-Qwen4-35B-A3B-abliterated | ~56,4 B totales / ~3 B activos; vocabulario completo | 1.048.576 (heredado de la base) | Apache-2.0 | Según el repositorio de huihui-ai | No disponible en la información |
| Qwen/Qwen4-35B-A3B | ~56,4 B totales / ~3 B activos | 1.048.576 | Apache-2.0 | Según el repositorio original | No disponible en la información |

La diferencia principal entre este modelo y sus dos ancestros es únicamente el filtrado por máscara del vocabulario (ru+en+código) y la distribución en GGUF con cuantizaciones y borrador MTP listos para llama.cpp; el resto de pesos es el de la versión abliterada de huihui-ai, que a su vez parte de Qwen4-35B-A3B.

## Limitaciones y advertencias

- La abliteración elimina mecanismos de rechazo: el modelo puede generar contenido dañino, sesgado o inapropiado; en producción conviene añadir filtros externos y revisión humana.
- Riesgo de alucinación: no hay datos de benchmarks ni de evaluación sobre alucinación; el modelo hereda los riesgos típicos de Qwen4-35B-A3B.
- Sesgos conocidos: no se documentan evaluaciones de sesgo; la combinación de abliteración y máscara de vocabulario no corrige sesgos de la base.
- Vocabulario enmascarado: los 75.498 tokens fuera de soporte conservan sus ids, pero sus filas son cero; el texto fuera de ruso, inglés y código debe evitarse en el prompt (byte-fallback no funciona como en un pruning clásico con reindexado).
- Protección débil sin runtime ban: la exclusión efectiva de tokens requiere la ban-list `removed-token-ids.txt` vía `logit_bias`; sin ella, la probabilidad de generar un logit nulo es baja pero no nula.
- Contexto y memoria: aunque el contexto es de 1 M, la memoria disponible en GPU puede limitar la longitud real; la capa PLE añade unos 11,52 GB (IQ4_NL) dentro del archivo Q4_K_M.
- Sin control de perplejidad: la validación realizada es mínima (4 pruebas de sanidad sobre CPU).
- Tokenizador: el `tiktoken.model` de referencia no está reconstruido; el despliegue GGUF usa compat-BPE.
- Licencia Apache-2.0: permite uso comercial, pero los pesos son derivados de Qwen4-35B-A3B y de la versión abliterada de huihui-ai; conviene verificar el cumplimiento de sus propietarios originales.
- Forma de tensores: `token_embd.weight` y `output.weight` tienen dimensiones `[2048, 248320, 1, 1]`; herramientas de análisis puede requerir adaptaciones al formato.

## Enlaces

- Hugging Face: https://huggingface.co/Igor282/Qwen4-35B-A3B-Abliterated-Pruned-RU-EN
- Repositorio Basalt: https://huggingface.co/Igor282/Qwen4-35B-A3B-Abliterated-Pruned-RU-EN-Basalt
- Modelo abliterado de huihui-ai: https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-abliterated
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Documentación de método: `METHOD_STRATA.md` y `METHOD_BASALT.md` en los repositorios correspondientes

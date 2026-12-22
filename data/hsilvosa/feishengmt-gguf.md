# hsilvosa/feishengmt-GGUF

## Resumen

feishengmt-GGUF es la colección de cuantizaciones GGUF para llama.cpp del modelo hsilvosa/feishengmt (versión v2.5, 1.8B parámetros), desarrollado por el usuario hsilvosa. Se trata de un modelo especializado en traducción de novelas web chinas de género wuxia y xianxia hacia 12 idiomas, con el chino como lengua origen. Deriva de tencent/Hy-MT2-1.8B (licencia Apache-2.0), modificado y cuantizado para su uso en CPU y GPU de consumo.

El modelo resuelve un problema concreto: la traducción de ficción web china de gran volumen, donde los modelos generalistas suelen fallar en terminología de artes marciales, cultivación y nombres propios, además de producir fugas de caracteres CJK en la salida. Con 1.791.080.448 parámetros y un grafo de 32 capas, ofrece un equilibrio entre calidad de traducción y requisitos de hardware modestos.

Su relevancia actual radica en que las cuantizaciones IQ4_XS y Q4_K_S permiten ejecutar traducción multilingüe de alta calidad en hardware de consumo (por ejemplo, una RTX 3060 de 12 GB), con rendimientos de hasta 187 tok/s en GPU y 33,5 tok/s en CPU, y con una matriz de importancia calibrada específicamente para los 12 idiomas de destino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (32 capas, grafo de 1,79B parámetros; derivado de Hy-MT2) |
| Parametros totales | 1.791.080.448 (1,8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada; el ejemplo de servidor usa -c 16384 |
| Tipos de cuantizacion | IQ4_XS (con embeddings Q4_K), Q4_K_S, Q4_K_M; todas con imatrix |
| Idiomas soportados | zh (origen), en, es, fr, pt, id, ja, ko, de, ru, th, ar, vi (12 idiomas de destino) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es tencent/Hy-MT2-1.8B, un transformer de 32 capas y 1,79B parámetros orientado a traducción. hsilvosa lo ha modificado y cuantizado para el dominio de novelas web wuxia/xianxia, sin que la información disponible detalle el proceso de ajuste (datos, número de tokens o métodos de alineación como RLHF/DPO).

La innovación técnica destacable de esta colección está en la cuantización: las tres variantes incluidas usan una matriz de importancia (imatrix) equilibrada para los 12 idiomas, construida con 330 bloques sin fugas (110 en inglés y 220 repartidos entre los otros 11 idiomas), 96 fragmentos de 2.048 tokens y cero solapamiento de shingles de 20 caracteres en chino con cualquier conjunto de evaluación. La variante IQ4_XS emplea además embeddings de tokens en Q4_K. El modelo base mantiene el mismo grafo de 32 capas que la versión v2.0.

## Capacidades

- Traducción de chino a 12 idiomas de destino: inglés, español, francés, portugués, indonesio, japonés, coreano, alemán, ruso, tailandés, árabe y vietnamita.
- Traducción especializada en ficción web wuxia y xianxia, con terminología de artes marciales, cultivación y nombres propios.
- Traducción de capítulos completos mediante el pipeline incluido (webnovel_mt.translate).
- Control de fugas de caracteres CJK en la salida (0 fugas reportadas en las pruebas de humo y en la evaluación multilingüe).
- Soporte de etiquetas think según la model card, con modo conversacional (tag conversational).
- Compatibilidad con endpoints (tag endpoints_compatible) y servidor llama-server con ventanas de capítulo en paralelo, caché KV en Q8 y FlashAttention.
- Multilingüe en 12 idiomas de destino con una tasa de lang_ok del 99,9% en la evaluación Multilang Eval v2.

## Casos de uso

- Traducción masiva de novelas web chinas: el pipeline webnovel_mt.translate procesa capítulos completos desde chino a cualquiera de los 12 idiomas, con detección de fin de secuencia limpia (fin=stop) y sin fugas CJK, lo que permite automatizar catálogos editoriales completos.
- Servidor de traducción de alto rendimiento: con llama-server y los flags recomendados (-c 16384 -np 8 -ctk q8_0 -ctv q8_0 -fa on), se atienden 8 ventanas de capítulo en paralelo, adecuado para plataformas de lectura que traducen bajo demanda.
- Traducción en equipos sin GPU: la variante IQ4_XS (970 MB) alcanza unos 33,5 tok/s en CPU (Ryzen 7 5700X, 8 hilos), suficiente para traducir capítulos en portátiles o servidores sin acelerador.
- Localización editorial de sagas wuxia/xianxia: el ajuste al dominio y la terminología específica reducen las traducciones literales erróneas de términos de cultivación y artes marciales frente a modelos generalistas.
- Integración en pipelines de publicación: al ser GGUF y compatible con endpoints, puede conectarse a flujos de CI/CD o a gestores de contenido para traducir y publicar capítulos de forma programática.
- Traducción multilingüe simultánea de un mismo texto: la matriz de importancia equilibrada para 12 idiomas permite generar versiones en español, francés, alemán, ruso, árabe, tailandés, vietnamita, indonesio, japonés y coreano desde el mismo modelo sin degradación severa.
- Evaluación y control de calidad automatizado: las métricas reportadas (COMET, MetricX-24, COMET-QE20, lang_ok) y la ausencia de fugas CJK permiten usar el modelo como referencia en validaciones de calidad de traducción.

## Benchmarks y rendimiento

Resultados reportados en la model card para la versión bf16 de referencia (v2.5-1.8B):

| Metrica | Resultado |
|---|---|
| COMET holdout (inglés y clásico) | 78,61 (0,0% runaway, 0 CJK) |
| BWB externo | 81,62 |
| In-Domain | 77,80 |
| OOD Classical QE | -32,55 (+2,93 vs v2.0) |
| MetricX-24 (11 idiomas secundarios, 1.100 items) | 6,334 (↓ mejor) |
| COMET-QE20 (11 idiomas secundarios) | -10,02 |
| lang_ok (11 idiomas secundarios) | 99,9% |
| Fugas CJK (11 idiomas secundarios) | 0 |

Rendimiento de hardware reportado (RTX 3060 12 GB + Ryzen 7 5700X 8 hilos, mismo grafo de 32 capas y 1,79B que v2.0):

| Cuantizacion | Tamano | GPU (tok/s) | CPU (tok/s) |
|---|---|---|---|
| IQ4_XS (q4kemb) | 970,07 MB | ~152 | ~33,5 |
| Q4_K_S | 1.083,67 MB | ~187 | ~30,9 |
| Q4_K_M | 1.133,08 MB | ~183 | ~29,1 |

No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible más allá de las referencias a Index-Translate-2B (superado en 6 de 6 barridos según la model card).

## Requisitos de hardware

- VRAM estimada para inferencia: entre aproximadamente 1 GB y 1,5 GB para los pesos cuantizados (970 MB a 1.133 MB), más la caché KV; con -c 16384 y caché KV en Q8 el consumo adicional es moderado.
- GPU recomendadas: RTX 3060 12 GB es la referencia medida (152-187 tok/s); cualquier GPU con 4 GB o más de VRAM puede ejecutar las cuantizaciones Q4.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más de VRAM (GTX 1650, RTX 3050, RTX 3060, etc.).
- Opciones de despliegue: llama.cpp (llama-server), con soporte de FlashAttention, caché KV Q8 y procesamiento paralelo (-np 8); también compatible con endpoints.
- Latencia y throughput estimados: IQ4_XS ~152 tok/s en GPU y ~33,5 tok/s en CPU; Q4_K_S ~187 tok/s en GPU y ~30,9 tok/s en CPU; Q4_K_M ~183 tok/s en GPU y ~29,1 tok/s en CPU (RTX 3060 12 GB + Ryzen 7 5700X 8 hilos).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas de destino | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| feishengmt-GGUF (v2.5) | 1,8B | no disponible | 12 | Apache-2.0 | GGUF | Especializado en wuxia/xianxia; imatrix de 12 idiomas |
| tencent/Hy-MT2-1.8B | 1,8B | no disponible | no disponible | Apache-2.0 | no disponible | Modelo base original de Tencent |
| hsilvosa/feishengmt-v2-1.2B-GGUF | 1,2B | no disponible | 12 | Apache-2.0 | GGUF (643-765 MB) | Variante más pequeña y rápida del mismo autor |
| Index-Translate-2B | 2B | no disponible | no disponible | no disponible | no disponible | Referencia comparativa citada en la model card (superado 6/6 por feishengmt en MetricX-24) |

## Limitaciones y advertencias

- Es un modelo especializado en traducción de chino a otros idiomas; no está diseñado para generación de texto general, razonamiento o código.
- El dominio está sesgado hacia novelas web wuxia/xianxia; el rendimiento en otros géneros o en textos técnicos puede degradarse.
- Riesgo de alucinación y de traducciones literales en terminología muy específica no cubierta por el ajuste.
- La información disponible no detalla la longitud de contexto máxima del modelo; el ejemplo de servidor usa 16384 tokens, pero no se confirma como límite oficial.
- La model card advierte de que el modelo no está respaldado por Tencent; es una modificación de terceros del modelo original.
- Licencia Apache-2.0: permite uso comercial, pero debe conservarse la atribución a Tencent (Hy-MT2) y el aviso NOTICE.
- Las cuantizaciones Q4 pueden introducir pérdida de calidad frente al bf16 de referencia; la model card recomienda Q4_K_M como equilibrio de calidad y IQ4_XS como opción compacta.
- El pipeline de traducción incluido (webnovel_mt) es necesario para el flujo de capítulos completos; el uso directo del GGUF requiere gestionar el formato de entrada y las etiquetas think.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/hsilvosa/feishengmt-GGUF
- Modelo base: https://huggingface.co/hsilvosa/feishengmt
- Variante 1.2B: https://huggingface.co/hsilvosa/feishengmt-v2-1.2B-GGUF
- Modelo original de Tencent: https://huggingface.co/tencent/Hy-MT2-1.8B

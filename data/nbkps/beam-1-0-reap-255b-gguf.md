# nbKPS/Beam-1.0-REAP-255B-GGUF

## Resumen

Beam-1.0-REAP-255B-GGUF es una familia de cuantizaciones GGUF para llama.cpp de una versión podada por expertos del modelo Beam-1.0-501B-A23B de Reflection. El modelo base es un transformer de mezcla de expertos (MoE) con 501 mil millones de parámetros totales y aproximadamente 23 mil millones activos por token; el autor, nbKPS (bajo la firma Kith Precision Services), aplica REAP (expert pruning) para reducir los parámetros totales a 254.610.418.240, manteniendo el mismo régimen de activación de ~23B por token. El resultado es un MoE de 255B totales que conserva la calidad del original con la mitad del peso en disco.

La relevancia de esta ficha es doble. Por un lado, demuestra una técnica de compresión estructural (poda de expertos enrutados) complementaria a la cuantización, que reduce el coste de almacenamiento y de memoria sin tocar la arquitectura ni el número de parámetros activos. Por otro, ofrece builds listos para llama.cpp con imatrix calculada sobre el propio modelo podado, incluyendo un drafter DFlash2 para decodificación especulativa y un contexto declarado de 262.144 tokens en la línea de ejecución de ejemplo.

El repo ocupa 343,4 GB e incluye tres builds de archivo único de unos 61 GiB cada uno (IQ1_M/IQ2_XXS y IQ2_XXS/IQ2_S en expertos enrutados, Q8_0 en el resto) y un build MXFP4 dividido en tres shards de unos 130 GiB. La licencia es Apache-2.0, heredada del modelo base, y el autor advierte explícitamente de que no es una release oficial de Reflection.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con expertos enrutados, podado con REAP (expert pruning) |
| Parametros totales | 254.610.418.240 (modelo podado); 501B en el modelo base original |
| Parametros activos | ~23B por token (el mismo régimen que el base 501B-A23B) |
| Longitud de contexto | 262.144 tokens en la línea de ejecución de ejemplo de la model card (llama-server con `-c 262144`) |
| Tipos de cuantizacion | IQ1_M/IQ2_XXS (bonsai), IQ2_XXS/IQ2_S (bonsai-c), MXFP4; resto de capas en Q8_0; drafter en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); drafter DFlash2 en GGUF BF16; imatrix en GGUF |

## Arquitectura y entrenamiento

El modelo base, Beam-1.0-501B-A23B de Reflection, es un transformer de mezcla de expertos con 501B parámetros totales y ~23B activos por token. Sobre él, el autor aplica REAP (Lasby et al., 2025), una técnica de poda de expertos enrutados que elimina expertos completos en lugar de recortar neuronas, de modo que el modelo podado mantiene la estructura MoE y el mismo número de parámetros activos por token (~23B), pero reduce los parámetros totales a 254,6B. La model card no detalla cuántos expertos se eliminaron ni qué criterio de selección se usó más allá de la referencia al paper de REAP.

Las cuantizaciones se generaron con imatrix calculada sobre el propio modelo podado, no sobre el 501B original. El autor publica tres variantes de imatrix: una fresca del modelo podado (`fresh-beam-reap-255b`), y dos mezclas (`phi-e` y `sqrt2-3`) que combinan la imatrix del podado con la del 501B recortada a los expertos conservados, generadas con `imatrix/blend_imatrix.py`. Además se incluye la imatrix del 501B completo como referencia. El repo incorpora un drafter DFlash2 en BF16 para decodificación especulativa, que requiere un parche en `serve/patches/` para funcionar en llama.cpp.

## Capacidades

- Generación de texto conversacional: el tag `conversational` y el uso de `--jinja --reasoning-format auto` indican soporte de plantillas de chat y formato de razonamiento.
- Razonamiento multi-paso: el flag `--reasoning-format auto` sugiere que el modelo emite etiquetas think en su salida de razonamiento.
- Contexto largo: la configuración de ejemplo usa 262.144 tokens con caché KV cuantizada en q8_0.
- Decodificación especulativa: soportada mediante el drafter DFlash2 incluido, con parámetros `--spec-draft-n-max 4` y `--spec-draft-p-min 0.5`.
- Compatibilidad con endpoints: el tag `endpoints_compatible` indica que puede servirse a través de la infraestructura de endpoints de Hugging Face.
- Capacidades multilingües: no disponible (la model card no declara idiomas).
- Tool calling / function calling: no disponible (no se menciona en la model card).
- Visión, audio u otras modalidades: no disponible.

## Casos de uso

- Despliegue en servidor con llama.cpp: el build de archivo único de ~61 GiB permite servir el modelo con `llama-server`, `-ngl 999` y flash attention activada, adecuado para entornos donde no se quiere depender de vLLM o TGI.
- Conversaciones de contexto largo: con 262.144 tokens de ventana y caché KV en q8_0, el modelo puede mantener conversaciones multi-turno o procesar documentos extensos sin truncar.
- Generación asistida con decodificación especulativa: el drafter DFlash2 incluido acelera la generación en producción, útil en servicios interactivos donde la latencia importa.
- Evaluación de técnicas de poda: el repo publica las imatrices y el script de mezcla, lo que lo convierte en un banco de pruebas para estudiar el impacto de REAP y de las imatrices mezcladas en la calidad final.
- Investigación sobre MoE comprimidos: comparar el 255B podado con el 501B original permite medir la pérdida de calidad por poda de expertos a igualdad de parámetros activos.
- Despliegue en hardware con menos VRAM que el 501B: al reducir los parámetros totales a la mitad, el modelo cabe en configuraciones de memoria que el original no permite, manteniendo el mismo coste de cómputo por token.
- Pipelines de razonamiento con formato estructurado: el soporte de `--reasoning-format auto` y plantillas Jinja facilita integrar la salida de razonamiento en aplicaciones que separan el pensamiento de la respuesta final.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: los builds de archivo único ocupan unos 61 GiB, por lo que necesitan al menos ~64 GB de memoria para cargar los pesos; el build MXFP4 dividido ocupa unos 130 GiB y requiere ~130 GB o más.
- GPU recomendadas: para los builds de 61 GiB, una o varias GPU con 80 GB (A100, H100) o configuraciones multi-GPU; el build MXFP4 de 130 GiB exige varias GPU de 80 GB o memoria unificada de mayor capacidad.
- GPU de consumo: los builds de 61 GiB no caben en una RTX 4090 (24 GB) ni en una RTX 3090 (24 GB) sin descarga parcial a RAM, lo que degrada fuertemente el throughput; el build MXFP4 tampoco cabe.
- Opciones de despliegue: llama.cpp (`llama-server`), con `-ngl 999`, `-fa on`, caché KV en q8_0 y plantillas Jinja. El drafter DFlash2 requiere aplicar el parche de `serve/patches/`.
- Latencia y throughput: no disponibles; la model card no publica cifras.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Beam-1.0-REAP-255B (este) | 254,6B | ~23B | 262.144 (config. de ejemplo) | Apache-2.0 | GGUF |
| Beam-1.0-501B-A23B (base) | 501B | ~23B | no disponible | Apache-2.0 | safetensors / GGUF |
| Alternativas MoE de ~200-300B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con otros modelos de la misma categoría no está disponible en la información proporcionada; el único punto de referencia directo es el modelo base del que se poda.

## Limitaciones y advertencias

- No es una release oficial de Reflection: el autor lo indica explícitamente; para producción conviene validar la calidad frente al 501B original.
- La poda de expertos con REAP puede degradar capacidades específicas que residían en los expertos eliminados; la model card no publica evaluaciones de calidad tras la poda.
- Las imatrices mezcladas (`phi-e`, `sqrt2-3`) son heurísticas del autor; no hay evidencia publicada de que superen a la imatrix fresca del modelo podado.
- El drafter DFlash2 requiere un parche no upstream en llama.cpp; sin él, la decodificación especulativa no está disponible.
- Los builds de 61 GiB no caben en GPU de consumo de 24 GB; el uso en esas GPUs implica descarga parcial a RAM y latencia elevada.
- Idiomas soportados no declarados: no hay garantía de calidad multilingüe más allá de lo que herede del modelo base.
- Riesgo de alucinación y sesgos: no documentados en la model card; aplican los del modelo base, que tampoco se detallan aquí.
- La licencia Apache-2.0 permite uso comercial, pero al ser un derivado no oficial, la responsabilidad de validación recae en el usuario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nbKPS/Beam-1.0-REAP-255B-GGUF
- Modelo base: https://huggingface.co/reflection/Beam-1.0-501B-A23B
- Paper de REAP (Lasby et al., 2025): https://arxiv.org/abs/2510.13999
- Implementación de referencia de REAP: https://github.com/CerebrasResearch/reap
- Contacto del autor: info@kithps.com

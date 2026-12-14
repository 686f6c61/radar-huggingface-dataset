# imodels/ilogs-lm-long

## Resumen

`ilogs-lm-long` es un modelo de lenguaje de 470 millones de parámetros desarrollado por imodels, derivado de Qwen3-0.6B-Base, diseñado específicamente para compresión sin pérdida de logs y texto mediante codificación aritmética. No es un modelo de generación de texto convencional: su función es estimar distribuciones de probabilidad sobre tokens para que el motor `ilogs` codifique la información con aritmética entera y garantice descompresión bit-exacta en cualquier máquina.

El modelo conserva 20 de las 28 capas originales de Qwen3-0.6B-Base, con hidden size de 1024, 16 cabezas de consulta y 8 de clave-valor, MLP de 3072 y embeddings atados. Se ha entrenado con quantización consciente (QAT) para operar en un formato entero propio (`ilogs-int-v3`), con pesos y activaciones int8 sobre escalas estáticas de potencias de dos y un flujo residual Q16.

Su relevancia actual radica en que logra ratios de compresión de 14,6x por defecto (hasta 15,0x con segmentos de 32K tokens) sobre una mezcla de logs de agentes de código y Wikipedia, superando ampliamente a compresores clásicos como xz -9e (5,3x) o zstd -19 (5,2x), aunque con tiempos de compresión y descompresión mucho mayores. El archivo de pesos ocupa 508 MB y no se carga en `transformers`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3-0.6B-Base (20 de 28 capas) |
| Parámetros totales | 487.399.856 (aproximadamente 470M según la model card) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 32.768 tokens (segmentos configurables de 8K, 16K o 32K) |
| Tipos de cuantización | int8 con escalas fijas de potencias de dos (formato `ilogs-int-v3`) |
| Idiomas soportados | multilingüe (15 idiomas en el corpus de entrenamiento) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en formato entero `ilogs-int-v3` (no compatible con transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-0.6B-Base y conserva 20 capas concretas (0-6, 10, 11, 16-22, 24-27). Dos capas atienden al contexto completo y el resto emplea ventanas deslizantes de 256, 1.024 o 2.048 tokens más 4 tokens de anclaje (sink tokens). Incluye un token extra de entrada (id 151669) que marca repeticiones largas, las cuales el motor copia en lugar de codificarlas. La inferencia es completamente entera: pesos y activaciones int8 con escalas estáticas, claves y valores int8, y flujo residual Q16. Esto garantiza que los bits codificados no dependan de la GPU, el tamaño de lote ni el particionado de kernels, de modo que un archivo comprimido en una máquina se descomprime en cualquier otra.

El entrenamiento consistió en un ajuste completo de 15.000 pasos (11,9B tokens) sobre 16 H100, con 50 H100-horas totales. Se usó AdamW con learning rate 6e-5, 100 pasos de calentamiento y decaimiento coseno hasta el 10%, filas de 16.512 tokens divididas en unidades de 512 a 32.768 tokens. Se aplicó destilación de conocimiento desde un modelo `ilogs` anterior con peso 0,5 y QAT coincidente con el formato entero a lo largo de todo el proceso. El mix de datos v7 comprende 11,7B tokens de 131 fuentes públicas: 50% logs de agentes de código, 20% logs de sistema, 11% prosa (FineWeb-Edu), 8% código (Stack v2 con licencias permisivas), 6% datos estructurados y 6% prosa multilingüe (FineWeb-2). Todas las fuentes tienen licencias permisivas y se excluyeron fuentes copyleft, no comerciales y con marcas canary.

## Capacidades

- Compresión sin pérdida de logs y texto mediante codificación aritmética con estimación de probabilidades por token.
- Modelado de secuencias largas con ventanas deslizantes y tokens de anclaje, hasta 32.768 tokens por segmento.
- Manejo de repeticiones largas mediante un token especial que el motor copia sin codificar.
- Inferencia entera determinista y bit-exacta entre máquinas.
- Soporte multilingüe (15 idiomas en el corpus de entrenamiento).
- No está diseñado para generación de texto, tool calling, razonamiento ni agentes.

## Casos de uso

- Compresión de logs de agentes de código en producción: el modelo está entrenado con un 50% de su corpus en trazas de agentes (OpenCode, Claude Code, Codex), lo que permite ratios de 22,4x en logs reales, muy por encima de compresores genéricos.
- Archivado de logs de sistema (aplicación, cloud, CI, seguridad): con un 20% del entrenamiento dedicado a estas fuentes, es adecuado para reducir el almacenamiento de telemetría operativa manteniendo descompresión exacta.
- Compresión de código fuente y datos estructurados (JSON, YAML, XML, CSV): ratios medidos de 18,1x en código, 15,9x en JSON y 11,2x en CSV sobre archivos de evaluación.
- Almacenamiento de transcripciones de chat y documentación: ratios de 15,1x en transcripciones y 13,3x en documentación, útil para archivar conversaciones o manuales.
- Compresión de prosa multilingüe: 8,8x en prosa multilingüe, ventajoso frente a compresores generalistas cuando se necesita preservar texto en varios idiomas.
- Verificación de integridad y reproducibilidad: al ser la descompresión bit-exacta independiente de la máquina, sirve para archivos que deben recuperarse idénticos en entornos heterogéneos.

## Benchmarks y rendimiento

| Compresor | Ratio | Zip por GB | Unzip por GB |
|---|---:|---:|---:|
| ilogs-lm-long, segmentos de 32K tokens | 15,0 | 32 min | 2,4 h |
| ilogs-lm-long, segmentos de 16K (por defecto) | 14,6 | 27 min | 1,7 h |
| ilogs-lm-long, segmentos de 8K | 14,1 | 25 min | 1,3 h |
| ilogs-lm (modelo por defecto, 16K) | 12,7 | 8 min | 12 min |
| llama-zip (Llama-3.1-8B) | 15,0 | 19 días | no disponible |
| cmix v21 | 9,4 | 18,6 h | 17,6 h |
| paq8px -8 | 8,7 | 4,1 h | 3,9 h |
| xz -9e | 5,3 | 33 s | no disponible |
| zstd -19 --long | 5,2 | 23 s | no disponible |

Ratios adicionales sobre archivos fuera de entrenamiento: logs 22,4; código 18,1; JSON 15,9; transcripciones de chat 15,1; documentación 13,3; código minificado 12,1; CSV 11,2; prosa multilingüe 8,8. Tiempos medidos en una H100 con 8 núcleos de CPU.

## Requisitos de hardware

- VRAM estimada: aproximadamente 12 GB libres en GPU NVIDIA para ejecutar el motor `ilogs`.
- GPU recomendadas: H100 (referencia de los benchmarks); no se han publicado mediciones en otras GPU.
- GPU de consumo: no disponible; el requisito de 12 GB libres es compatible con GPUs de gama alta como RTX 4090, pero no hay datos publicados.
- Despliegue: motor `ilogs` (paquete `pip install --pre ilogs`), con CLI `ilogs --long` y API Python `ilogs.compress`/`ilogs.decompress`. No se carga en `transformers`.
- Requisitos del sistema: Linux, compilador de C y GPU NVIDIA.
- Latencia y throughput: 27 min por GB para comprimir y 1,7 h por GB para descomprimir con segmentos de 16K en una H100.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Ratio de compresión | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ilogs-lm-long | 470M | hasta 32K tokens | 14,6x (16K) / 15,0x (32K) | Apache-2.0 | Hugging Face y pip |
| ilogs-lm | no disponible | 16K tokens | 12,7x | Apache-2.0 | Hugging Face |
| llama-zip (Llama-3.1-8B) | 8B | no disponible | 15,0x | licencia de Llama 3.1 | no disponible |
| cmix v21 | no aplica (compresor clásico) | no aplica | 9,4x | no disponible | no disponible |
| xz -9e | no aplica | no aplica | 5,3x | dominio público | disponible |

## Limitaciones y advertencias

- No es un modelo de generación de texto: no debe usarse para chat, razonamiento ni tool calling.
- No se carga en `transformers`; requiere el motor `ilogs` y su formato entero propietario.
- Los tiempos de compresión y descompresión son elevados (27 min y 1,7 h por GB en una H100), lo que lo hace inadecuado para compresión en línea o de baja latencia.
- Requiere Linux, GPU NVIDIA con unos 12 GB libres y compilador de C.
- El ratio de compresión varía notablemente según el tipo de archivo (de 22,4x en logs a 8,8x en prosa multilingüe).
- El corpus de entrenamiento excluyó fuentes copyleft, no comerciales y con marcas canary; el comportamiento sobre ese tipo de contenido no está caracterizado.
- Riesgo de sesgos heredados de Qwen3-0.6B-Base y de los datasets públicos empleados (FineWeb-Edu, FineWeb-2, Stack v2).
- La licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen3-0.6B-Base tiene su propia licencia que conviene revisar.
- Solo hay 12 descargas y 1 like en el Hub; el ecosistema y la validación comunitaria son muy limitados.

## Enlaces

- Hugging Face: https://huggingface.co/imodels/ilogs-lm-long
- Modelo por defecto: https://huggingface.co/imodels/ilogs-lm
- Repositorio ilogs: https://github.com/voyage-ai/ilogs
- Datos de evaluación: https://github.com/voyage-ai/ilogs/blob/main/research/compress_v1/data/benchmarks/eval_data/README.md
- Dataset PairLogs: https://huggingface.co/datasets/zanwenfu/PairLogs
- enwik8: https://mattmahoney.net/dc/textdata.html
- enwik9: https://mattmahoney.net/dc/textdata.html
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B-Base

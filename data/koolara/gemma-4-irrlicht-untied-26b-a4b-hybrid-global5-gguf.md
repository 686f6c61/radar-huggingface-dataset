# koolara/Gemma-4-Irrlicht-Untied-26B-A4B-Hybrid-Global5-GGUF

## Resumen

Gemma-4-Irrlicht-Untied-26B-A4B-Hybrid-Global5-GGUF es una cuantización GGUF híbrida del modelo Irrlicht, un derivado de Gemma 4 de 26B de parámetros totales con arquitectura MoE (Mezcla de Expertos) y unos 4B de parámetros activos, producido por el usuario koolara a partir del modelo base Nimbz/Gemma-4-Irrlicht-Untied-26B-A4B. El archivo aplica el método de "splicing" de tensores Hybrid-Global5 —desarrollado por Sunny— combinando byte a byte dos cuantizaciones existentes del mismo modelo: una de alta precisión (Q6_K de QuantaPlanta) y otra de baja precisión (i1-IQ4_XS de mradermacher).

El resultado es un único archivo GGUF de 15,61 GiB (16.759.746.304 bytes) diseñado para ejecutarse en portátiles con GPU de 8 GB de VRAM, manteniendo en 6/8 bits todas las capas críticas de calidad (embeddings, lm_head, atención, capas globales y FFN compartida) y degradando a 4 bits solo los expertos enrutados de las 25 capas de ventana deslizante. Según el autor, esta configuración logra aproximadamente 2,3 veces más velocidad de decodificación que el Q6_K completo en el mismo hardware (52,6–53,2 tok/s frente a 22,9 tok/s), con contexto de 64K y caché KV en f16.

Es relevante porque rompe la disyuntiva habitual entre calidad y tamaño en modelos MoE: permite usar un modelo de 26B totales en GPU de consumo con contexto largo sin cuantizar la caché KV, y sin pérdida por re-cuantización al copiar los bloques directamente de los archivos fuente. El modelo está orientado a roleplay, escritura creativa y conversación con baja tasa de rechazo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido (25 capas sliding-window + 5 capas globales full-attention), derivado de Gemma 4 |
| Parametros totales | 25.971.339.550 (~26B) |
| Parametros activos | ~4B (denominación A4B) |
| Longitud de contexto | 64K (con caché KV en f16) |
| Tipos de cuantizacion | Híbrida: Q6_K (embeddings, lm_head), Q8_0 (atención, FFN compartida), Q6_K/Q8_0 (expertos enrutados de capas globales), IQ4_XS/IQ4_NL (expertos enrutados de las 25 capas sliding-window), F32 (normas, routers, sesgos) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF v3 (llama.cpp), 659 tensores, alineación 32 |

## Arquitectura y entrenamiento

El modelo base es un MoE derivado de Gemma 4 con 26B de parámetros totales y ~4B activos, pero con un detalle estructural poco habitual: el lm_head está desacoplado ("Untied"), es decir, no comparte pesos con los embeddings, y además fue objeto de ajuste específico (lm_head-tuning). La arquitectura de Gemma 4 aquí emplea atención híbrida con 25 capas de ventana deslizante (que atienden solo los últimos ~1024 tokens) y 5 capas globales de atención completa (bloques 5, 11, 17, 23 y 29), encargadas de mantener la memoria de largo alcance más allá de la ventana.

El GGUF no es un entrenamiento ni un fine-tuning nuevo: es un empalme byte a byte de dos cuantizaciones GGUF de los mismos pesos (QuantaPlanta Q6_K para tensores de alta precisión y mradermacher i1-IQ4_XS para los expertos enrutados de las capas sliding-window), de modo que no hay pérdida por una segunda pasada de cuantización. Cada uno de los 659 tensores fue verificado por SHA-256 en cabecera y cola (64 KiB) contra los bytes de origen, y el tamaño de cada bloque de tensor se copia literalmente. Los metadatos (tokenizador, plantilla de chat) se copian íntegros del Q6_K original. No se dispone de datos sobre datos de entrenamiento, número de tokens o técnicas de alineación (RLHF/DPO) en la información proporcionada.

## Capacidades

- Generación de texto conversacional orientada a roleplay (character-RP) y escritura creativa.
- Sesiones largas de story-telling gracias a 64K de contexto efectivo con 5 capas de atención global.
- Razonamiento multi-turno moderado (el modelo base es un instructivo conversacional).
- Reducción de rechazos ("low-refusal") y contenido NSFW / not-for-all-audiences.
- Capacidad multilingüe: no disponible (los idiomas no están documentados).
- Tool calling / function calling: no disponible específicamente, aunque hereda las capacidades del base Gemma 4 sin detalladas aquí.
- Soporte de agentes: no documentado.
- Capacidad de "thinking mode": no documentada.

## Casos de uso

- Roleplay conversacional en un portátil con GPU de 8 GB: el archivo de 15,61 GiB encaja con una partición MoE adecuada (algunos expertos en RAM del sistema y los calientes en VRAM mediante `--moe-cache-mib`), permitiendo sesiones de personaje con 64K de contexto a ~53 tok/s en un RTX 3070 Laptop.
- Generación creativa y narrativa larga: las 5 capas globales evitan pérdidas de coherencia por ventana deslizante, lo que es útil para escribir capítulos extensos manteniendo trazas de personaje, trama y referencias pasadas.
- Prototipado de aplicaciones de chat en local: con llama.cpp y su servidor compatible con OpenAI endpoints, permite sustituir APIs en desarrollo sin coste por token y sin envío de datos a terceros.
- Evaluación comparativa de cuantizaciones: el repo documenta una configuración concreta (Q6Dense + IQ4MoE) que sirve como referencia reproducible para medir el compromiso calidad/velocidad frente a un Q6_K completo (22,9 vs 52,6 tok/s de decodificación).
- Investigación sobre arquitecturas híbridas MoE + attention híbrida (sliding vs global): útil para experimentos que comparan tasas de recuperación en contexto largo con distintos niveles de cuantización de los expertos enrutados.
- Despliegue en entornos sin conectividad o con requisitos de privacidad: un único GGUF de ~16 GB con licencia Apache-2.0 permite ejecutar localmente un modelo de 26B sin depender de servicios externos.
- Fine-tuning posterior del lm_head: al estar desacoplado, el modelo base Untied facilita ajustes de la cabeza de salida sin tocar el resto del cuerpo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

El único dato de rendimiento medido que aparece en la model card es la velocidad de decodificación en un portátil con RTX 3070 Laptop (8 GB): ~52,6–53,2 tok/s con este GGUF frente a ~22,9 tok/s del Q6_K completo, sobre generaciones de 512 tokens con contexto de 64K y caché KV en f16.

## Requisitos de hardware

- Tamaño del archivo: 15,61 GiB (16.759.746.304 bytes). Requiere espacio libre en disco equivalente y más RAM del sistema si se descargan expertos no calientes.
- VRAM mínima práctica: ~8 GB para usar `--moe-cache-mib` y mantener los tensores críticos calientes; el resto de pesos se cargan en RAM del sistema. Conviene un sistema con 32 GB de RAM o más para sesiones cómodas a 64K de contexto.
- GPU recomendadas: RTX 3070 Laptop 8 GB (configuración medida por el autor), RTX 4060/4070 Laptop, RTX 3090/4090, A100/H100 para despliegue en servidor.
- Cabe en GPU de consumo: sí, en GPUs de 8 GB como la del benchmark, usando el reparto MoE entre VRAM y RAM; en 12 GB o superior no hace falta tanto offload.
- Opciones de despliegue: llama.cpp (recomendado por el formato y los flags documentados), Ollama (compatible con GGUF v3), vLLM no está confirmado para este tipo de GGUF híbrido, TGI no se documenta.
- Latencia y throughput estimados: ~52,6–53,2 tok/s en RTX 3070 Laptop 8 GB con KV en f16 a 64K; el autor recomienda explícitamente no cuantizar la caché KV a q8_0 porque "borra la mayor parte de la ganancia de los 6 bits".
- Flags recomendados por el autor: `--cache-type-k f16 --cache-type-v f16` y `--moe-cache-mib` configurable.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Tamaño |
|---|---|---|---|---|---|
| Este GGUF (Hybrid-Global5 Q6Dense + IQ4MoE) | 26B totales / ~4B activos | 64K | GGUF v3 | Apache-2.0 | 15,61 GiB |
| Gemma-4-Irrlicht Untied (Q6_K de QuantaPlanta) | 26B totales / ~4B activos | 64K (con KV f16) | GGUF | Apache-2.0 | 21,98 GiB |
| Gemma-4-Irrlicht Untied (Q8_0) | 26B totales / ~4B activos | 64K | GGUF | Apache-2.0 | 25,75 GiB |
| Gemma-4-Irrlicht Untied (i1-IQ4_XS de mradermacher) | 26B totales / ~4B activos | 64K | GGUF | Apache-2.0 | ~9,6 GiB (fuente parcial) |
| Boulesis-v2.1-26B-A4B-Hybrid-GGUF (Sunny6938) | 26B totales / ~4B activos | no disponible | GGUF híbrido | no disponible (repo de método) | no disponible |

Nota: la comparativa con modelos externos a la familia Gemma 4 (por ejemplo Qwen MoE de 30B o Mixtral) no está cubierta por la información disponible; los modelos listados son las cuantizaciones del mismo backbone que sirven de referencia directa. La cifra de 9,6 GiB de i1-IQ4_XS corresponde al conjunto de sus 50 tensores de expertos enrutados citados en la model card, no al archivo completo.

## Limitaciones y advertencias

- Orientado a roleplay y NSFW con reducción de rechazos: si se despliega en entornos corporativos o educativos conviene revisar las políticas de contenido antes de usarlo.
- Capacidad de razonamiento y matemáticas no documentada; no hay benchmarks que respalden el comportamiento en tareas de código o cálculo.
- Idioma: no se documenta lista de idiomas soportados; el comportamiento multilingüe (incluido el castellano) no está verificado oficialmente.
- Riesgo de alucinación: no hay datos de evaluación de fidelidad; como todo modelo generativo de este tamaño, puede inventar hechos o detalles narrativos.
- La cuantización a 4 bits de los expertos enrutados de las 25 capas sliding-window implica una pérdida no nula de calidad respecto al Q6_K completo; el autor la describe como el mejor compromiso, pero no se reportan benchmarks que lo cuantifiquen.
- El uso de KV en f16 a 64K consume memoria relativamente alta; cuantizar el KV a q8_0 degrada la calidad según el autor y no se recomienda.
- Licencia Apache-2.0 del GGUF: la licencia de los modelos base subyacentes (Gemma 4) puede añadir restricciones de uso; conviene revisar la model card de los modelos de origen antes de uso comercial.
- Este GGUF es un empalme híbrido no oficial, no validado por Google DeepMind ni por Sunny (solo aplica su método). Los binarios y hashes no disponen de auditoría independiente.
- Proyecto de autor único (koolara) con 2 likes y 918 descargas a la fecha; madurez de mantenimiento y soporte limitados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/koolara/Gemma-4-Irrlicht-Untied-26B-A4B-Hybrid-Global5-GGUF
- Modelo base original: https://huggingface.co/Nimbz/Gemma-4-Irrlicht-Untied-26B-A4B
- Cuantización Q6_K fuente: https://huggingface.co/QuantaPlanta/Gemma-4-Irrlicht-Untied-26B-A4B-GGUF
- Cuantización i1-IQ4_XS fuente: https://huggingface.co/mradermacher/Gemma-4-Irrlicht-Untied-26B-A4B-i1-GGUF
- Método Hybrid-Global5 (repositorio de Sunny): https://github.com/Sunny6938/boulesis-gemma4-moe-hybrid
- Perfil de autor del método: https://huggingface.co/Sunny6938
- Hybrid de referencia de Sunny: https://huggingface.co/Sunny6938/Boulesis-v2.1-26B-A4B-Hybrid-GGUF

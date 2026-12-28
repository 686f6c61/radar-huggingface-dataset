# mmarreir/Qwen4-35B-A3B-Uncensored-NVFP4-Basalt-Ampere

## Resumen

Qwen4-35B-A3B-Uncensored-NVFP4-Basalt-Ampere es un paquete `.basalt` autocontenido que empaqueta una versión sin filtros de seguridad del modelo Qwen4-35B-A3B (arquitectura `qwen4exp`, 35.000 millones de parámetros totales con 3.000 millones activos, MoE con capacidad de visión) cuantizada en NVFP4. Lo publica el usuario mmarreir a partir de la conversión de un checkpoint sin censura de AtomicChat (`AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF`, subcarpeta `nvfp4/`) mediante las herramientas de conversión del runtime Basalt, e incluye además el drafter especulativo DFlash 2 de RadixArk (`RadixArk/Qwen4-35B-A3B-Dflash2`).

El formato `.basalt` agrupa en un único archivo de 33,11 GiB los pesos, el tokenizador, el protocolo de chat, la torre de visión y el drafter, de modo que el despliegue no requiere gestionar varios artefactos. Está orientado a hardware Ampere (sm_86, por ejemplo una RTX 3090) y arquitecturas posteriores, y expone un servidor con API compatible con OpenAI y Anthropic. Su relevancia radica en que permite ejecutar en GPU de consumo un MoE grande con visión y decodificación especulativa integrada, en un formato cuantizado específico para arquitecturas amperinas.

Conviene señalar que se trata de una publicación muy reciente (creada el 27 de diciembre de 2026) con 0 descargas y 0 likes, sin resultados de benchmarks publicados en la información disponible, y que la propia model card indica que el contexto solo está verificado a 1.024 tokens, pese a que el ejemplo de despliegue solicita 400.000.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen4exp` (transformer MoE de Qwen4-35B-A3B), con torre de visión |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) |
| Longitud de contexto | Verificada a 1.024 tokens; el comando de ejemplo solicita 400.000 (`--max-context 400000`), no verificado |
| Tipos de cuantizacion | NVFP4 para los pesos; tabla PLE / n-gram en `iq4_nl`; KV cache en `int8` (opción `--kv int8`); drafter DFlash 2 en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.basalt` (archivo único de 33,11 GiB que contiene pesos, tokenizador, protocolo de chat, torre de visión y drafter); origen en 33 shards safetensors NVFP4 |

## Arquitectura y entrenamiento

El modelo se basa en Qwen4-35B-A3B, un transformer con mezcla de expertos (MoE) que activa aproximadamente 3.000 millones de parámetros de 35.000 millones totales, identificado en el paquete con la arquitectura `qwen4exp`. Incluye una torre de visión separada que el paquete `.basalt` embebe junto a los pesos y el tokenizador. La model card no detalla la composición del dataset de entrenamiento del modelo base, el número de tokens, ni si se emplearon técnicas de RLHF o DPO; no hay información disponible sobre esos extremos.

La aportación técnica de este paquete es la combinación de cuantización NVFP4 (formato de tensor float de 4 bits con escalas por bloque), una tabla PLE / n-gram cuantizada mediante `--ple-q iq4_nl`, y la inclusión del drafter especulativo DFlash 2 de RadixArk (790.326.352 bytes en BF16) como sección `dflash2` del archivo. La conversión se realizó con `tools/convert/convert.py` de Basalt usando 16 workers en diciembre de 2026, partiendo del subcarpeta `nvfp4/` del checkpoint `AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF` (33 shards, 46.895.876.072 bytes). La componente "Uncensored" se hereda del checkpoint de AtomicChat. El runtime Basalt es el encargado de ejecutar el modelo con soporte de decodificación especulativa DFlash 2 en una sola tarjeta, según indica la model card.

## Capacidades

- Generación de texto con el modelo lingüístico Qwen4-35B-A3B cuantizado a NVFP4.
- Razonamiento multi-paso y generación de código, heredados del modelo base Qwen4-35B-A3B (Qwen suele ser competente en código y matemáticas, aunque no hay benchmarks publicados para esta ficha).
- Capacidad de visión mediante la torre de visión embebida, activada con la opción `--vision dynamic`.
- Decodificación especulativa con DFlash 2 por defecto en una solo tarjeta; en configuraciones multi-GPU el drafter puede conmutar a MTP, según advierte la model card.
- Respuesta a comandos bajo el pretexto de "sin censura" (el checkpoint origen es "Uncensored" de AtomicChat), lo que implica ausencia o reducción de filtros de moderación.
- Idiomas soportados: no disponible.
- Exposición de una API compatible con OpenAI y Anthropic (`/v1/chat/completions`) con identificador de modelo `Qwen4-35B-A3B Uncensored NVFP4`.
- Soporte de tool calling / function calling: no disponible (no se menciona en la model card).
- Soporte de agentes y pensamiento extendido (etiquetas think): no disponible explícitamente en la model card.

## Casos de uso

- Despliegue local de un MoE de 35B en una RTX 3090: el paquete NVFP4 está pensado para Ampere sm_86 y arquitecturas posteriores; en una tarjeta de 24 GB el modelo cabe comprimido a 4 bits, y la decodificación especulativa DFlash 2 acelera la generación en un solo operador.
- Aplicaciones con visión en local: la torre de visión embebida permite consultas sobre imágenes (por ejemplo, análisis de capturas, documentos o gráficas) dentro de la misma API de chat, con `--vision dynamic` para gestión dinámica de memoria.
- Asistentes de código sin filtros: el origen "Uncensored" y la capacidad de generación de código permiten integrar el servidor OpenAI-compatible en pipelines de autocompletado o revisión, con la advertencia de licencia Apache-2.0 y de contenido generado no moderado.
- Servidores privados de chat con contexto largo: si se valida el funcionamiento a gran ventana (el ejemplo usa 400.000 tokens, aunque solo está verificado a 1.024), el modelo puede gestionar conversaciones muy largas con `--kv int8` para reducir el coste de la caché KV.
- Experimentación en investigación: como formato autocontenido, convenientes para reproducir la conversión y comparar cuantización NVFP4 frente a BF16 o GGUF en tareas de razonamiento y visión.
- Prototipado con compatibilidad OpenAI/Anthropic: el servidor en el puerto 8080 permite reutilizar clientes existentes sin adaptadores, útil para evaluar el modelo frente a APIs comerciales.
- Procesamiento de documentos e imágenes en flujos internos donde no se puede enviar datos a terceros, aprovechando la inferencia local y el único archivo para distribución.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card no include cifras de MMLU, HumanEval, GSM8K ni de rendimiento (tokens/s, latencia) para esta cuantización, y tampoco las cifras del modelo base Qwen4-35B-A3B o del checkpoint sin censura de AtomicChat.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo pesa 33,11 GiB; con KV cache en int8 y sin contar overhead del runtime, se necesitan al menos unos 34-36 GB de VRAM en un solo dispositivo, lo que excede 24 GB si se cargan todos los pesos; la model card no indica la distribución de memoria real ni recomienda tarjetas concretas.
- La model card cita Ampere (sm_86, por ejemplo RTX 3090) y arquitecturas posteriores como plataformas soportadas, y recomienda una compilación de Basalt con soporte Ampere (`Basalt-Ampere`, fork sm_86 independiente).
- Configuración multi-GPU: la model card menciona ejecuciones con `--gpu 0,1` y `--gpu-mode` (por ejemplo, `peer`) para más margen de VRAM, pero advierte de que el drafter puede migrar a MTP y que esto no está verificado en esta build.
- Opciones de despliegue: runtime Basalt (`bin\basalt.exe serve ...`), con API OpenAI/Anthropic en el puerto 8080; en Windows, `basalt-launcher` de MarcelodeFreitas es opcional para gestionar el proceso, la comprobación `/health` y la parada.
- Parámetros de despliegue recomendados en la model card: `--gpu`, `--kv int8`, `--ple-io direct`, `--max-context 400000`, `--vision dynamic`, `--port 8080`.
- Latencia y throughput estimados: no disponibles; la model card no ofrece cifras y solo comenta que la aceptación del drafter debe comprobarse en las líneas de arranque.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| mmarreir/Qwen4-35B-A3B-Uncensored-NVFP4-Basalt-Ampere | 35B (MoE) | 3B | Verificado a 1.024; ejemplo a 400.000 | Apache-2.0 | `.basalt` (NVFP4, con visión y DFlash 2) | Paquete autocontenido para Basalt en Ampere |
| AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF (`nvfp4/`) | 35B | 3B | no disponible | Apache-2.0 | Safetensors NVFP4 en 33 shards | Checkpoint origen sin censura; no trae drafter ni runtime |
| RadixArk/Qwen4-35B-A3B-Dflash2 | no disponible (drafter: 790.326.352 bytes en BF16) | no disponible | no disponible | Apache-2.0 (según fuentes listadas por el autor) | BF16 | Drafter especulativo incluido en el paquete |
| Qwen/Qwen4-35B-A3B | 35B (MoE) | 3B | no disponible | no disponible en la ficha | safetensors | Modelo base; sin datos de rendimiento en la información disponible |

Las cuatro referencias son el propio paquete, sus dos fuentes y el modelo base, por lo que no es posible comparar con alternativas externas de otros proveedores: no disponible.

## Limitaciones y advertencias

- El modelo proviene de un checkpoint "Uncensored"; puede producir contenido sensible o no moderado, lo que requiere filtros o revisión propia en producción.
- No hay benchmarks publicados: la calidad real de esta cuantización NVFP4 frente al modelo base no está verificada en la información disponible.
- La longitud de contexto solo está verificada a 1.024 tokens; el uso de 400.000 en el ejemplo de la model card no está comprobado.
- La propia model card advierte de que el despliegue multi-GPU no está verificado en esta build y que el drafter puede cambiar a MTP, por lo que la aceleración de decodificación especulativa debe medirse antes de confiar en ella.
- La cuantización NVFP4 es específica de hardware; en GPUs sin soporte adecuado podría no ejecutarse o hacerlo con rendimiento degradado. En RTX 30-series se recomienda una build de Basalt con soporte Ampere (`Basalt-Ampere`).
- El repositorio tiene 0 descargas y 0 likes, lo que indica ausencia de validación comunitaria; procede desconfiar de la reproducibilidad hasta verificarlo por cuenta propia.
- Licencia Apache-2.0 declarada: permite uso comercial con las condiciones estándar de atribución, aunque no se detallan avisos legales sobre el origen "Uncensored".
- Idiomas e idiosincrasia lingüística del modelo no están documentados; el castellano no está confirmado como idioma soportado.
- La conversión embebe el tokenizador y el protocolo de chat propios del checkpoint; pueden aportar sesgos o fallos en tareas sensibles, no descritos en la model card.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mmarreir/Qwen4-35B-A3B-Uncensored-NVFP4-Basalt-Ampere
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint sin censura origen: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Drafter DFlash 2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Runtime Basalt: https://github.com/jesdga95/basalt
- Fork Basalt-Ampere (sm_86): https://github.com/dunkman/Basalt-Ampere
- Lanzador para Windows (opcional): https://github.com/MarcelodeFreitas/basalt-launcher

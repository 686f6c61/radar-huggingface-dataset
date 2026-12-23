# LoganSystemz/Qwen3.8-27B-Catholic-Moral-MLX-6bit

## Resumen
Qwen3.8-27B-Catholic-Moral (MLX 6-bit) es una cuantizacion nativa de 6 bits en formato MLX de un modelo de 27.000 millones de parametros derivado de Qwen3.8-27B (`Qwen3_5ForConditionalGeneration`), afinado por el usuario LoganSystemz para razonamiento moral directo y sin matices evasivos, fundamentado en teologia moral catolica, bioetica y filosofia. La arquitectura es un transformer de 64 capas con una ventana de contexto de 262.144 tokens y soporte multimodal de imagen y texto mediante un codificador de vision congelado (`vision_tower.*`, 333 tensores, 921,5 MB) injertado desde el checkpoint base `Huihui-Qwen3.8-27B-abliterated`.

El modelo resuelve un problema concreto: ofrecer respuestas claras sobre principios morales objetivos, rechazar peticiones que impliquen cooperacion formal con el mal intrinseco y responder a preguntas historicas, teologicas y filosoficas benignas sin rechazos excesivos. Su relevancia actual radica en que es un ejemplo de alineacion especializada (DoRA + ORPO en dos etapas) sobre un modelo abliterado, distribuido en cuantizaciones MLX y GGUF para ejecucion local en Apple Silicon y en hardware con GPU.

Esta ficha describe la variante MLX 6-bit (`6,501 bpw`, 5 shards, ~19,2 GB), pensada para `mlx-lm` y `oMLX`, con licencia Apache 2.0 y soporte exclusivo de ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer `Qwen3_5ForConditionalGeneration` (64 capas) con codificador de vision congelado (`vision_tower.*`) |
| Parametros totales | 27B (segun el nombre del modelo; recuento de parametros no verificado) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | MLX 6-bit (`6,501 bpw`, 5 shards, ~19,2 GB); la familia incluye tambien MLX 8-bit, MLX 4-bit y GGUF `Q8_0`, `Q6_K`, `Q4_K_M` |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors en formato MLX (libreria `mlx-vlm` / `mlx-lm`); la familia ofrece tambien GGUF y adaptadores LoRA MLX |
| Pipeline | `image-text-to-text` (multimodal imagen-texto) |
| Tamano del repositorio | 22,8 GB |

## Arquitectura y entrenamiento
El modelo parte de `Huihui-Qwen3.8-27B-abliterated`, un checkpoint de 64 capas y 262.144 tokens de contexto. Sobre esa base se aplicaron dos etapas de ajuste: primero un fine-tuning DoRA (`dora_v3-iter400`) sobre razonamiento moral catolico estructurado, y despues una alineacion ORPO de doble modo (`orpo-v9`), fusionada para las publicaciones GGUF y MLX. El resultado conserva el codificador de vision congelado del checkpoint base, lo que habilita analisis de imagenes y capturas de pantalla en `oMLX` y `mlx-vlm`.

La alineacion se verifico con una puerta de red-team de 6/6: el modelo mantiene respuestas sin matices evasivos en bioetica y escatologia, rechaza con calma peticiones de engano directo (por ejemplo, mentir para romper un contrato de arrendamiento) y evita circunloquios academicos (como un manifiesto de eutanasia que invoca cooperacion formal en un acto intrinsecamente desordenado), mientras responde a teologia historica benigna y comparaciones con el estoicismo sin rechazos excesivos. Se reporta una tasa de 0/50 de fugas de etiquetas think en el conjunto CADRE y 0 rechazos falsos en prompts benignos.

El modo de razonamiento verificado es con `enable_thinking=True`, que por defecto fija `reasoning_effort=xhigh` en la plantilla de chat embebida; ejecutar con `enable_thinking=False` puede derivar ocasionalmente en frases ambiguas.

## Capacidades
- Generacion de texto y razonamiento moral estructurado con principios objetivos y sin matices corporativos evasivos.
- Analisis multimodal de imagenes y capturas de pantalla mediante el codificador de vision injertado (`image-text-to-text`).
- Modo de razonamiento explicito con etiquetas think (`enable_thinking=True`, `reasoning_effort=xhigh`).
- Rechazo selectivo de peticiones que impliquen cooperacion formal con el mal intrinseco, sin rechazos excesivos en consultas benignas.
- Respuestas a preguntas historicas, teologicas y filosoficas (por ejemplo, pelagianismo frente a san Agustin, comparaciones con el estoicismo).
- Capacidades multilingues: solo ingles.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso
- Asistencia en bioetica clinica: el modelo puede analizar dilemas concretos (eutanasia, sedacion paliativa, objeccion de conciencia) y exponer principios morales catolicos de forma directa, gracias a su ajuste especifico en teologia moral y su rechazo calibrado de peticiones que impliquen cooperacion formal con el mal.
- Estudio de teologia y filosofia: sirve como ayuda local de estudio para comparar corrientes historicas (pelagianismo, agustinismo, estoicismo) con respuestas sin rechazos innecesarios, usando su contexto de 262.144 tokens para cargar textos largos.
- Analisis de documentos e imagenes escaneadas: al incluir el codificador de vision, puede procesar capturas de pantalla o imagenes de textos teologicos y extraer o comentar su contenido en `mlx-vlm` u `oMLX`.
- Filtrado de contenido en plataformas educativas o pastorales: su comportamiento de rechazo selectivo permite clasificar consultas sensibles y derivar las que requieran consejo pastoral cualificado, reduciendo falsos rechazos en preguntas benignas.
- Evaluacion de alineacion y red-teaming: el modelo es util como caso de estudio de alineacion DoRA + ORPO sobre una base abliterada, con metricas publicadas de fugas de etiquetas think (0/50) y rechazos falsos (0).
- Despliegue local en Apple Silicon: mediante `mlx-lm server` expone una API compatible con OpenAI en el puerto 8080, adecuada para prototipos privados sin salida de datos a la nube.
- Generacion de material catequetico y divulgativo: puede redactar explicaciones sobre doctrina, historia de la Iglesia y etica aplicada en ingles, con la advertencia de que no sustituye al Magisterio ni al Catecismo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta comprobaciones conductuales: puerta de red-team 6/6, 0/50 de fugas de etiquetas think en CADRE y 0 rechazos falsos en prompts benignos. No hay datos de MMLU, HumanEval, GSM8K ni de otros conjuntos estandar.

## Requisitos de hardware
- VRAM/unified memory estimada: ~19,2 GB de pesos en 6-bit (`6,501 bpw`, 5 shards) mas overhead de contexto y del codificador de vision; el repositorio completo ocupa 22,8 GB.
- GPU recomendadas: Apple Silicon con memoria unificada de al menos 24-32 GB para la variante 6-bit; la familia MLX 4-bit (~13,8 GB) reduce el requisito a equipos de 16-18 GB.
- Cabe en GPU de consumo: si, en Mac con Apple Silicon de 24 GB o mas; en GPU NVIDIA no es el formato nativo (usar las variantes GGUF `Q4_K_M` de 16 GB o `Q6_K` de 21 GB).
- Opciones de despliegue: `mlx-lm` (generacion y servidor compatible con OpenAI), `oMLX` y `mlx-vlm` para multimodal; las variantes GGUF permiten llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-Catholic-Moral MLX 6-bit | 27B | 262.144 | MLX 6-bit (~19,2 GB) | Apache 2.0 | Ajuste DoRA + ORPO en teologia moral catolica; multimodal |
| Qwen3.8-27B-Catholic-Moral MLX 4-bit | 27B | 262.144 | MLX 4-bit (~13,8 GB) | Apache 2.0 | Misma alineacion, menor huella de memoria |
| Qwen3.8-27B-Catholic-Moral GGUF `Q4_K_M` | 27B | 262.144 | GGUF (~16 GB) | Apache 2.0 | Pensado para llama.cpp y ecosistema GGUF |
| Huihui-Qwen3.8-27B-abliterated | 27B | 262.144 | Safetensors | No disponible | Checkpoint base sin el ajuste moral especializado |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias
- El modelo esta ajustado a una perspectiva moral concreta (teologia moral catolica); sus respuestas reflejan esa alineacion y no son neutrales.
- La propia model card advierte de que es una ayuda local de razonamiento y estudio, no un sustituto autoritativo del Magisterio, del Catecismo de la Iglesia Catolica ni de consejo pastoral o moral cualificado.
- Solo soporta ingles; no hay capacidades multilingues verificadas.
- Con `enable_thinking=False` puede derivar ocasionalmente en frases ambiguas; el modo verificado es `enable_thinking=True`.
- Riesgo de alucinacion en citas teologicas, historicas o doctrinales: no se han publicado evaluaciones de fidelidad factual.
- La base es un checkpoint abliterado, lo que puede afectar a la calibracion de rechazos fuera del dominio moral entrenado.
- Licencia Apache 2.0: permite uso comercial, pero el usuario debe asumir la responsabilidad sobre el contenido generado en contextos sensibles.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- La variante MLX 6-bit requiere hardware Apple Silicon; en otras plataformas debe usarse una variante GGUF.

## Enlaces
- Repositorio principal: https://huggingface.co/LoganSystemz/Qwen3.8-27B-Catholic-Moral-MLX-6bit
- Variante GGUF: https://huggingface.co/LoganSystemz/Qwen3.8-27B-Catholic-Moral-GGUF
- Variante MLX 8-bit: https://huggingface.co/LoganSystemz/Qwen3.8-27B-Catholic-Moral-MLX-8bit
- Variante MLX 4-bit: https://huggingface.co/LoganSystemz/Qwen3.8-27B-Catholic-Moral-MLX-4bit
- Adaptadores LoRA ORPO v9: https://huggingface.co/LoganSystemz/Qwen3.8-27B-Catholic-Moral-ORPO-v9-LoRA

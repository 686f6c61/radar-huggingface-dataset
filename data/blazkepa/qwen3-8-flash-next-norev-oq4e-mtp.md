# blazkepa/Qwen3.8-Flash-Next-norev-oQ4e-MTP

## Resumen

Qwen3.8-Flash-Next-norev-oQ4e-MTP es una edición de pesos del modelo Qwen3.8-Flash-Next, publicada por el usuario blazkepa sobre una build intermedia de GBP-DE. No se trata de un reentrenamiento ni de un fine-tuning clásico: el autor ha aplicado una edición lineal sobre 149 matrices de pesos para eliminar un subespacio de 6 dimensiones asociado a la "auto-revisión" (el hábito del modelo de escribir "espera, déjame reconsiderar" y reiniciar la respuesta hasta agotar el límite de tokens). La operación es W' = W − 0,5·U(UᵀW), sin entrenamiento adicional.

El modelo subyacente es un transformer híbrido de 180 000 millones de parámetros totales con arquitectura `qwen4_exp`: 48 capas, de las cuales 36 son Gated DeltaNet y 12 son Qwen Sparse Attention, con 4 ramas residuales mediante hyper-connections, embeddings n-gram PLE y una torre de visión. Es un MoE con 512 expertos por capa y 10 activos por token más un experto compartido. La ventana de contexto nativa es de 262 144 tokens y el vocabulario de 248 320 entradas.

La relevancia práctica está en el empaquetado: cuantización oQ4e (expertos enrutados a 4 bits y 6 bits, resto a 8 bits), cabeza MTP de decodificación especulativa incluida y editada, y formato MLX para Apple Silicon. Ocupa 118 GB en disco y unos 86 GB en memoria en oMLX sobre un Mac de 128 GB, con velocidades de decodificación de 96-107 tok/s en un M5 Max. La licencia es qwen-community-1.0 y el único idioma declarado es el inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.8-Flash-Next (`qwen4_exp`): híbrida de 48 capas (36 Gated DeltaNet + 12 Qwen Sparse Attention), 4 ramas residuales con hyper-connections, embeddings n-gram PLE, torre de visión |
| Parametros totales | 179 999 981 459 (≈180 B), incluida una tabla n-gram de 51 B parámetros |
| Parametros activos | 10 expertos enrutados + 1 compartido por token, sobre 512 expertos por capa (número exacto de parámetros activos no disponible) |
| Longitud de contexto | 262 144 tokens nativos |
| Tipos de cuantizacion | oQ4e affine: expertos enrutados 4 bits g64 (gate/up) y 6 bits g64 (down_proj); atención, Gated DeltaNet, embeddings, LM head y hyper-connections 8 bits g64; experto compartido 8 bits g128; tabla n-gram 4 bits g32 |
| Idiomas soportados | Inglés (único idioma declarado) |
| Licencia | qwen-community-1.0 (etiquetada como `other` en Hugging Face) |
| Formato de pesos | safetensors (21 shards), librería MLX |
| Dimension oculta | 2 560 |
| Vocabulario | 248 320 |
| Tamano en disco | 118 GB |
| Memoria en inferencia | ≈86 GB en oMLX (80 GiB reportados); tabla n-gram mapeada desde SSD |

## Arquitectura y entrenamiento

La arquitectura base combina atención lineal y atención dispersa: 36 de las 48 capas usan Gated DeltaNet (un mecanismo de estado recurrente con compuertas) y 12 usan Qwen Sparse Attention, marcadas como `full_attention` en la configuración. Las cuatro ramas residuales con hyper-connections sustituyen la conexión residual convencional. El modelo incorpora además embeddings n-gram PLE (una tabla de 51 000 millones de parámetros que se puede mantener mapeada en disco) y una cabeza MTP (multi-token prediction) para decodificación especulativa.

No hay información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el material proporcionado. Lo que sí está documentado es la intervención de este repositorio: se editaron 149 matrices de pesos restando a media intensidad la proyección sobre 6 direcciones de un subespacio de "auto-revisión" del residual stream, y se recuantizó el `down_proj` de los expertos de 4 a 6 bits (lo que añade unos 10 GB). La cabeza MTP se editó igual que el backbone y sus expertos enrutados quedan a 4 bits con `down_proj` a 6 bits. La torre de visión no se modificó.

## Capacidades

- Generación de texto y conversación multi-turno con contexto de hasta 262 144 tokens.
- Generación de código: el autor la valida con LiveCodeBench y la usa a diario para programar.
- Razonamiento en modo thinking, con muestreo recomendado distinto (temperatura 1,0 / top_p 0,95 / top_k 20 frente a 0,7 / 0,8 / 20 en modo no-thinking).
- Decodificación especulativa mediante cabeza MTP, funcional en oMLX sin configuración adicional.
- Capacidad de visión presente en la arquitectura (torre intacta), aunque el autor indica que no la ha probado.
- Reducción de respuestas truncadas por bucle de auto-revisión: según el autor, un 40 % menos de impactos contra el límite de tokens en su benchmark de código.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente multi-paso: no disponible en la información proporcionada.
- Multilingüismo: limitado al inglés según los metadatos.

## Casos de uso

- Asistencia de programación en local sobre Apple Silicon: el modelo se integra en oMLX con servidor compatible con la API de OpenAI en `http://localhost:8000/v1`, de modo que editores y plugins que hablen ese protocolo pueden apuntar a él sin cambios. La edición norev reduce las respuestas que se alargan reiniciándose, algo especialmente molesto en autocompletado y refactorización.
- Generación de código en pipelines por lotes: con 96-107 tok/s en un M5 Max y una mediana de 2 935 tokens por respuesta en LiveCodeBench, es viable procesar conjuntos de tareas de programación de forma desatendida en una estación de trabajo.
- Análisis de repositorios con contexto largo: la ventana de 262 144 tokens permite cargar varios ficheros o un módulo completo en una sola petición para tareas de revisión, explicación o búsqueda de bugs entre archivos.
- Prototipado de agentes con decodificación especulativa: la cabeza MTP incluida acelera la generación en bucles de agente donde la latencia por paso importa, sin necesidad de configurar un modelo draft aparte.
- Investigación sobre edición de pesos: el repositorio documenta las direcciones medidas, los resultados por tarea y lo que no funcionó, lo que lo convierte en un caso de estudio reproducible para quien investigue weight editing y subespacios de comportamiento.
- Evaluación de cuantización mixta: la combinación de 4, 6 y 8 bits según el tensor permite estudiar el compromiso entre calidad y memoria en modelos MoE grandes sobre hardware de consumo, comparando contra la build base de GBP-DE.
- Experimentación con arquitecturas híbridas: al ser un híbrido Gated DeltaNet + atención dispersa, sirve para probar cargas de trabajo de contexto largo donde la atención cuadrática resultaría prohibitiva.

## Benchmarks y rendimiento

Los datos provienen del autor y se midieron contra la build base exacta (`GBP-DE/Qwen3.8-Flash-Next-oQ4e-WLSRefit-MTP`, revisión `8a284d64`) en una única máquina. No son comparables con la model card oficial de Qwen: se trata de un subconjunto fijo de 100 tareas de LiveCodeBench release_v6, con tareas anteriores al modelo (posible contaminación), mayoritariamente en modo no-thinking y en 4 bits.

LiveCodeBench, subconjunto de 100 tareas (23 fáciles / 31 medias / 46 difíciles, concursos del 2025-02-15 al 2025-04-06), no-thinking, greedy, 8 192 tokens:

| Modelo | pass@1 | Difíciles | Impactos en límite de tokens | Tokens mediana | Tokens totales |
|---|---|---|---|---|---|
| Base | 51 | 8 / 46 | 38 | 3 863 | 445 k |
| Este modelo | 53 | 12 / 46 | 23 | 2 935 | 373 k |

Con muestreo (temperatura 0,7 / top_p 0,8 / top_k 20, 3 muestras por modelo): base 50,7 de media (rango 46-54), este modelo 52,0 (rango 51-54), con test de signos p = 1,0. Añadiendo presence_penalty 1,5 recomendado por Qwen (2 muestras por modelo): base 49 y 52; este modelo 60 y 51, con 69 frente a 43 respuestas de 200 cortadas por el límite y mediana de 5 196 frente a 2 940 tokens.

En modo thinking, una ejecución con temperatura 0,6: 69 frente a 63. El autor indica que HumanEval, GSM8K, MMLU, la aceptación del draft MTP y la velocidad de decodificación se mantienen dentro del ruido. No se han publicado resultados de benchmarks oficiales del modelo base en la información disponible.

## Requisitos de hardware

- Memoria: unos 86 GB residentes en oMLX sobre un Mac de 128 GB; el autor recomienda 128 GB. En una máquina de 128 GB el modelo no cabe entero y oMLX fuerza la tabla PLE a SSD, con un aviso de "aproximadamente 2,5 veces más lento que una carga residente", aunque en caliente el autor no observó esa penalización.
- Disco: 118 GB para los pesos (21 shards); conviene SSD rápido porque la tabla n-gram de 51 B parámetros se mapea desde disco.
- GPU: el formato es MLX, así que el hardware objetivo es Apple Silicon. En un MacBook Pro M5 Max de 128 GB se midieron 96-107 tok/s en decodificación en caliente con MTP activo y un solo stream; el primer pase tras la carga bajó a 74-82 tok/s.
- GPU de consumo: no aplica en el sentido habitual (RTX 4090, etc.); el modelo está empaquetado para memoria unificada de Apple, no para VRAM de tarjetas discretas.
- Despliegue: oMLX (versión probada 0.7.4.dev1, instalable vía Homebrew o app de macOS) y `mlx_vlm` 0.7.11 o superior en proceso, usando `prepare_external_ple_model` de `mlx_vlm.models.qwen4_exp.ple_storage` para mantener la tabla n-gram en disco.
- vLLM, llama.cpp, Ollama y TGI: no disponibles para este formato según la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / cuantización | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-norev-oQ4e-MTP (este) | ≈180 B totales, MoE 10+1 activos | 262 144 | MLX safetensors, oQ4e mixta (4/6/8 bits) | qwen-community-1.0 | Edición de pesos anti-auto-revisión, MTP incluida |
| GBP-DE/Qwen3.8-Flash-Next-oQ4e-WLSRefit-MTP (base) | ≈180 B totales | 262 144 | MLX safetensors, oQ4e | qwen-community-1.0 | Sin edición; 10 GB menos en disco; 38/100 respuestas truncadas en el benchmark del autor |
| Qwen3.8-Flash-Next (original) | ≈180 B totales | 262 144 | safetensors (BF16 y otras) | qwen-community-1.0 | Pesos sin cuantizar; requisitos de memoria muy superiores |

No se dispone de datos de benchmarks de los modelos originales en la información proporcionada, por lo que la comparación cuantitativa solo puede hacerse contra la build base de GBP-DE con las cifras del propio autor.

## Limitaciones y advertencias

- La edición de pesos es una intervención no validada por el equipo de Qwen: los resultados provienen de un único benchmark de 100 tareas con posible contaminación y de una sola máquina, y el propio autor reconoce que las diferencias en varias métricas están dentro del ruido estadístico (test de signos p = 0,75 y p = 1,0 en las comparaciones pareadas).
- Solo inglés declarado: no hay soporte multilingüe documentado, lo que descarta su uso en castellano sin evaluación previa.
- La torre de visión está intacta pero no probada; no hay garantías de que las capacidades multimodales funcionen correctamente en este empaquetado.
- Riesgo de alucinación: no evaluado en la información disponible. La eliminación de la auto-revisión podría, en principio, reducir la autocorrección espontánea; el autor afirma que la precisión no baja en su benchmark, pero no hay estudio independiente.
- Licencia qwen-community-1.0: conviene revisar sus términos antes de uso comercial; el repositorio la etiqueta como `other`, así que no debe asumirse permisividad tipo Apache 2.0.
- Requisitos de hardware muy restrictivos: 128 GB de memoria unificada en Apple Silicon y 118 GB de disco; no hay ruta de despliegue documentada para GPU NVIDIA ni para servidores convencionales.
- La tabla n-gram en SSD introduce una penalización de velocidad en el primer pase tras la carga (74-82 tok/s frente a 96-107 en caliente) y un aviso de oMLX que el autor califica de esperado pero que puede afectar a cargas de trabajo con arranques frecuentes.
- Dependencia de versiones concretas: oMLX 0.7.4.dev1 y `mlx_vlm` 0.7.11; versiones anteriores pueden no cargar el modelo o no soportar la vista PLE externa.

## Enlaces

- Hugging Face: https://huggingface.co/blazkepa/Qwen3.8-Flash-Next-norev-oQ4e-MTP
- Modelo base en Hugging Face: https://huggingface.co/GBP-DE/Qwen3.8-Flash-Next-oQ4e-WLSRefit-MTP
- Repositorio con código, direcciones medidas y resultados: https://github.com/blazkepa/flash-next-norev
- oMLX: https://github.com/jundot/omlx
- Licencia Qwen Community 1.0: https://huggingface.co/Qwen/Qwen3.8-Flash-Next/blob/main/LICENSE
- Papers referenciados en los tags: arXiv 2406.11717, arXiv 2403.07974, arXiv 2409.19606

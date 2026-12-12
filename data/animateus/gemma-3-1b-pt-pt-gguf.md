# Animateus/gemma-3-1b-pt-pt-GGUF

## Resumen

`Animateus/gemma-3-1b-pt-pt-GGUF` es una conversión a GGUF del checkpoint base `google/gemma-3-1b-pt`, publicada por el usuario Animateus y optimizada para autocompletado de texto en portugués en dispositivos locales mediante llama.cpp. No es una versión oficial de Google ni un modelo nuevo entrenado desde cero: se trata del checkpoint original de Gemma 3 de 1B parámetros (760.153.600 parámetros reales en safetensors) con el vocabulario recortado de 262.144 tokens a 54.043, eliminando las filas de `token_embd` asociadas a tokens poco frecuentes en portugués e inglés.

La motivación del recorte es el tamaño: en el modelo original aproximadamente un tercio de los parámetros corresponde a la tabla de embeddings, una fila por token. Al conservar solo los tokens que aparecen al menos 3 veces en unos 40 millones de caracteres de texto web por idioma (FineWeb y FineWeb-2), más los tokens necesarios para construir esos tokens, los de control, los de byte y el ASCII imprimible, el archivo Q6_K pasa de 1,01 GB a 0,75 GB. El modelo está pensado para el motor TypeSeer de sugerencias de texto en el dispositivo.

Es relevante ahora porque demuestra una técnica práctica de compresión de vocabulario para modelos pequeños en producción: reduce memoria y tiempo de CPU en inferencia local (de 339 MB a 242 MB de pico y de 0,7 s a 0,4 s de CPU en la prueba de 120 pulsaciones) manteniendo prácticamente intacta la calidad en el idioma objetivo, a costa de degradar otros idiomas. La arquitectura subyacente es la de Gemma 3 1B, un transformer decoder-only de Google con ventana de contexto de 32.000 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3 1B) |
| Parametros totales | 760.153.600 (checkpoint base); el GGUF recortado reduce las filas de `token_embd` |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.000 tokens (heredada de Gemma 3 1B) |
| Tipos de cuantizacion | Q6_K con importance matrix (imatrix); unico archivo publicado |
| Idiomas soportados | Portugues (optimizado); ingles y otros idiomas funcionan con peor calidad |
| Licencia | Gemma Terms of Use |
| Formato de pesos | GGUF (llama.cpp); el base original en safetensors/bf16 |
| Vocabulario | 54.043 tokens (frente a 262.144 del original) |
| Tamano del archivo | 0,75 GB (Q6_K) |
| SHA-256 | `29db1767a285b56e8d6bdcfca21567165a58c5ee8b8ebcac0d16ebf51e0f7a03` |

## Arquitectura y entrenamiento

La arquitectura es la del checkpoint base `google/gemma-3-1b-pt` de Google: un transformer decoder-only denso de 1B parámetros con contexto de 32.000 tokens, en su variante preentrenada (no instruction-tuned). Este repositorio no entrena ni afina el modelo: parte del checkpoint original, lo convierte a bf16 con `convert_hf_to_gguf.py` de llama.cpp (build b11115), recorta el vocabulario y cuantiza a Q6_K usando la misma importance matrix que `Animateus/gemma-3-1b-pt-GGUF`.

La innovación técnica es el recorte de vocabulario. Se conservan los tokens que aparecen al menos 3 veces en unos 40 millones de caracteres de texto web por idioma (FineWeb y FineWeb-2), los tokens que el tokenizer necesita para construirlos y todos los tokens de control, byte y ASCII imprimible. Se eliminan el resto de filas de `token_embd` y las entradas correspondientes del tokenizer (y los merges, cuando existen), renumerando los ids de token y remapeando los ids de tokens especiales. Las capas y el resto de pesos quedan sin cambios. El recorte se realizó con scripts propios de TypeSeer. No se documentan datos de entrenamiento adicionales, RLHF ni DPO, ya que se trata de un checkpoint base.

## Capacidades

- Generación de texto por continuación de texto sin formato (modelo base, no instrucciones): no debe usarse con formato de chat.
- Autocompletado y sugerencia de texto en tiempo real, el caso de uso declarado (TypeSeer).
- Predicción de la siguiente palabra y continuación de frases en portugués con calidad prácticamente idéntica al modelo completo (93,1 % de sugerencias idénticas en la prueba del autor).
- Manejo de texto en inglés y otros idiomas mediante tokens más cortos o bytes, con degradación medible de calidad.
- Compatible con llama.cpp y con endpoints compatibles (tag `endpoints_compatible` del repo).
- No hay soporte documentado de tool calling, function calling, agentes, visión, audio ni modo de razonamiento; el checkpoint base de Gemma 3 1B no incluye visión (esa capacidad está en las variantes multimodales superiores de la familia).
- Capacidades multilingües limitadas por el vocabulario recortado: el autor advierte que el modelo predice peor las palabras ausentes del vocabulario.

## Casos de uso

- Autocompletado en el dispositivo: integrar el GGUF en un teclado o editor para sugerir continuaciones de texto en portugués con llama.cpp, aprovechando el bajo consumo de memoria (242 MB de pico en la prueba del autor) y el tamaño de 0,75 GB.
- Sugerencias de escritura de bajo consumo en CPU: usar la versión recortada frente a la completa cuando el presupuesto de CPU sea crítico (0,4 s frente a 0,7 s de CPU por 120 pulsaciones).
- Aplicaciones móviles o de escritorio sin GPU: desplegar con llama.cpp en equipos con poca RAM, ya que el modelo cabe holgadamente en memoria de sistemas consumer.
- Generación de texto en portugués para tareas de continuación y borradores: promptear con texto en bruto para obtener continuaciones coherentes en dicho idioma.
- Prototipado rápido de pipelines de NLP en portugués: usar el modelo como baseline ligero antes de escalar a modelos mayores, con la ventaja de su reducido tamaño de descarga (0,8 GB de repo).
- Investigación sobre compresión de vocabulario: emplear este checkpoint como referencia para estudiar el impacto del recorte de embeddings en la calidad por idioma (los datos de "same tokens" y "chars saved" del autor sirven de punto de partida).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí publica mediciones propias de la prueba de continuación de texto de TypeSeer (longitud media, temperatura 0) comparando el modelo completo `Animateus/gemma-3-1b-pt-GGUF` con el recortado:

| Idioma | Recortado para | Mismos tokens | Misma sugerencia | Caracteres ahorrados (completo → recortado) | Primera palabra correcta (completo → recortado) |
|---|---|---|---|---|---|
| pt | sí | 100,0 % | 93,1 % | 1,47 → 1,50 | 37,5 % → 37,6 % |
| en | no | 27,7 % | 53,3 % | 2,26 → 2,13 | 55,3 % → 52,5 % |

Mediciones de rendimiento en 120 pulsaciones: modelo completo 2,1 s (0,7 s de CPU, 339 MB de pico); modelo recortado 2,2 s (0,4 s de CPU, 242 MB de pico).

## Requisitos de hardware

- VRAM/RAM estimada: el archivo Q6_K ocupa 0,75 GB; la prueba del autor reporta un pico de 242 MB de RAM en inferencia de 120 pulsaciones, por lo que cabe en equipos con 1-2 GB de memoria libre.
- GPU recomendadas: no se especifican; al ser un modelo de 1B en Q6_K, cualquier GPU consumer moderna (por ejemplo, RTX 3060 en adelante) lo ejecuta con holgura, aunque el caso de uso declarado es CPU.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 1-2 GB de VRAM; también funciona enteramente en CPU.
- Opciones de despliegue: llama.cpp (`llama-cli`, y por extensión servidores compatibles con endpoints); el tag `endpoints_compatible` sugiere compatibilidad con servidores de inferencia estándar.
- Latencia y throughput: 2,2 s para 120 pulsaciones con 0,4 s de CPU según el autor; no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Vocabulario | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Animateus/gemma-3-1b-pt-pt-GGUF | 760 M (embeddings recortados) | 32.000 | 54.043 | Gemma Terms of Use | GGUF Q6_K, 0,75 GB |
| Animateus/gemma-3-1b-pt-GGUF | 760 M | 32.000 | 262.144 | Gemma Terms of Use | GGUF, 1,01 GB |
| google/gemma-3-1b-pt | 760 M | 32.000 | 262.144 | Gemma Terms of Use | safetensors/bf16 |

La comparativa se limita a las variantes del mismo checkpoint base, ya que no se dispone de datos de benchmarks frente a otros modelos de 1B en la información proporcionada. La diferencia clave entre las tres es el tamaño del vocabulario y del archivo, con calidad en portugués prácticamente equivalente según las mediciones del autor.

## Limitaciones y advertencias

- Es un checkpoint base, no instruction-tuned: no responde bien a instrucciones en formato de chat; debe promptearse con texto en bruto.
- El recorte de vocabulario degrada el rendimiento en idiomas distintos del portugués: en inglés solo el 27,7 % de las líneas se tokenizan igual y la primera palabra correcta cae del 55,3 % al 52,5 %.
- Riesgo de alucinación inherente a un modelo base de 1B parámetros entrenado sin alineación adicional.
- Sesgos: no documentados por el autor; el modelo hereda los sesgos del preentrenamiento de Gemma 3 1B.
- Licencia Gemma Terms of Use: el uso comercial está permitido bajo dichos términos, pero sujeto a las restricciones de la Sección 3.2 y a la Gemma Prohibited Use Policy.
- No es una versión oficial de Google; "Gemma" es una marca de Google LLC y el repositorio no está afiliado ni patrocinado por Google.
- Los ids de token están renumerados y los ids especiales remapeados: herramientas que asuman el vocabulario original de Gemma 3 fallarán al cargar el archivo.
- No hay datos publicados de rendimiento en tareas estándar ni de throughput en GPU.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Animateus/gemma-3-1b-pt-pt-GGUF
- Modelo base: https://huggingface.co/google/gemma-3-1b-pt
- Variante completa sin recorte: https://huggingface.co/Animateus/gemma-3-1b-pt-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- TypeSeer: https://typeseer.com
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy

# FloorIsAwake/Flo-SR3

## Resumen

Flo-SR3 es un tokenizador BPE de nivel de byte con un vocabulario de 49.152 tokens, desarrollado por el usuario FloorIsAwake y publicado bajo licencia MIT. No es un modelo de lenguaje: es la pieza de tokenización pensada para el preentrenamiento desde cero de modelos pequeños y medianos en inglés, matemáticas, código y uso de herramientas. Su rasgo distintivo es la agrupación decimal alineada a la derecha en bloques de 1 a 3 dígitos (`right3`), que preserva las fronteras de valor posicional y facilita el razonamiento aritmético.

El vocabulario de 49.152 entradas (384 × 128) encaja limpiamente en almacenamiento `uint16` al ser inferior a 65.535, y coincide exactamente con el tamaño de vocabulario de SmolLM2, lo que facilita comparaciones controladas. El autor reporta 48.894 merges BPE aprendidos, todos ellos con testigo de codificación UTF-8 verificable, sin superpalabras multi-palabra y sin discrepancias en 52 pruebas de frontera entre el backend crudo y `AutoTokenizer`.

La relevancia actual reside en que la mayoría de tokenizadores de propósito general no tratan los números de forma consistente, lo que penaliza tareas matemáticas y de código. Flo-SR3 aborda ese problema con un pipeline de pre-tokenización de tres etapas sin normalización, preservación exacta de UTF-8 y una plantilla de chat compacta incluida. Está pensado para quien entrena modelos desde cero y quiere controlar el empaquetado, la decontaminación y la evaluación en bits por byte (BPB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador BPE de nivel de byte (librería `tokenizers` / `transformers`) |
| Parametros totales | No aplica (no es un modelo de lenguaje; 49.152 entradas de vocabulario) |
| Parametros activos | No aplica |
| Longitud de contexto | `model_max_length` = 131.072 tokens (límite del tokenizador, no del modelo) |
| Tipos de cuantizacion | No aplica (artefacto de tokenización, no pesos) |
| Idiomas soportados | Inglés (`en`) declarado; el alfabeto de bytes cubre UTF-8 completo |
| Licencia | MIT |
| Formato de pesos | `tokenizer.json`, `tokenizer_config.json` y artefactos auxiliares (`verification.json`); sin safetensors ni GGUF |

## Arquitectura y entrenamiento

El tokenizador aplica tres etapas de `tokenizers` en secuencia, sin normalizador (`None`), lo que garantiza preservación exacta de UTF-8. La primera etapa es un split decimal aislado con el patrón `\p{Nd}{1,3}(?=(?:\p{Nd}{3})*(?!\p{Nd}))`, que agrupa las secuencias de dígitos Unicode desde la derecha en bloques de 1 a 3 (`1234567` → `1 | 234 | 567`). La segunda es el split estándar de palabra, puntuación y espacio en blanco (` ?\p{L}+| ?[^\s\p{L}\p{N}]+|\s+(?!\S)|\s+`). La tercera es la codificación a nivel de byte con `ByteLevel(add_prefix_space=False, trim_offsets=False, use_regex=False)`.

El vocabulario se organiza en tres tramos: IDs 0 y 1 para los tokens especiales `endoftext` (BOS/EOS) y `pad`; IDs 2–257 para el alfabeto de 256 símbolos ByteLevel (243 bytes válidos de inicio/continuación UTF-8 y 13 bytes de reserva sin uso); e IDs 258–49.151 para los 48.894 merges BPE aprendidos. No hay post-procesador: BOS y EOS deben añadirse explícitamente durante el empaquetado o el formateo de chat.

El ajuste se realizó sobre un corpus multdominio decontaminado de 50 MB (22.606 documentos completos, sin coincidencias exactas ni de 8 palabras contra 29 paneles de evaluación protegidos). El autor reporta que supera a SmolLM2 en 13 de 15 paneles retenidos, con un 14,20 % menos de tokens en matemáticas/STEM y un 5,27 % menos en web general. La verificación se hizo con `transformers==5.24.1` y `tokenizers==0.23.3`: 48.894 de 48.894 IDs aprendidos con testigo constructivo, 52 de 52 pruebas de frontera coincidentes y reproducción byte a byte del `tokenizer.json` (SHA-256 `7c8c809f9c5ae6e18e91cc54b229728ba257ddce83bdcc5fad2de9d74e32f285`).

## Capacidades

- Tokenización BPE de nivel de byte con preservación exacta de UTF-8 y round-trip sin pérdida (`clean_up_tokenization_spaces=false`).
- Agrupación decimal alineada a la derecha en bloques de 1 a 3 dígitos, orientada a aritmética y razonamiento numérico.
- Vocabulario `uint16`-safe de 49.152 entradas, compatible con empaquetado en shards de 16 bits.
- Plantilla de chat Jinja compacta incluida en `tokenizer_config.json`, con roles `system`, `user`, `assistant` y `tool`; los frames de herramienta usan `<results>...</results>` o bloques ` ```output `.
- Rechazo de tokens especiales reservados dentro del contenido de los mensajes y cierre limpio de prompts de generación con `Assistant:\n`.
- Modo `split_special_tokens=True` para tratar cadenas como `endoftext` o `pad` como texto ordinario al tokenizar entradas no confiables.
- Soporte de tokens especiales BOS/EOS (`endoftext`, ID 0) y PAD (`pad`, ID 1) para empaquetado y formateo.
- No incluye capacidades de generación, visión, audio ni tool calling por sí mismo: es un componente de tokenización.

## Casos de uso

- Preentrenamiento desde cero de modelos pequeños y medianos en inglés: el vocabulario de 49.152 entradas y el empaquetado `uint16` reducen el coste de almacenamiento de shards y facilitan la comparación con arquitecturas de referencia como SmolLM2.
- Modelos especializados en matemáticas y STEM: la agrupación `right3` mantiene las fronteras de valor posicional, lo que reduce la fragmentación de números y favorece el aprendizaje de operaciones aritméticas durante el preentrenamiento.
- Modelos de código: el split estándar de palabra/puntuación/espacio combinado con la preservación exacta de UTF-8 evita la normalización destructiva en identificadores, operadores y literales de cadena.
- Pipelines de uso de herramientas y agentes: la plantilla de chat incluida con roles `system`, `user`, `assistant` y `tool`, junto con los frames de resultado, permite formatear conversaciones multi-turno y llamadas a herramientas sin definir un formato propio.
- Preparación de corpus para preentrenamiento: el CLI complementario `flo-sr3-data-prep` genera shards `uint16` verificados con deduplicación, decontaminación exacta y de 8 palabras, longitudes de byte por token, offsets de documento y verificación SHA-256.
- Evaluación en bits por byte (BPB): las recetas de evaluación incluidas en `USAGE_RECIPE.md` permiten medir la eficiencia de compresión del tokenizador frente a alternativas sobre paneles retenidos.
- Tokenización de entradas no confiables en producción: con `split_special_tokens=True` se evita que cadenas literales como `endoftext` se interpreten como tokens de control, lo que es relevante en formularios y texto generado por usuarios.

## Benchmarks y rendimiento

| Panel retenido | Resultado frente a SmolLM2 |
|---|---|
| Matemáticas / STEM | 14,20 % menos tokens |
| Web general | 5,27 % menos tokens |
| Paneles superados | 13 de 15 |
| Pruebas de frontera (raw vs. `AutoTokenizer`) | 52 de 52 coincidentes, 0 discrepancias |
| IDs aprendidos con testigo UTF-8 | 48.894 de 48.894 (0 inalcanzables) |
| Superpalabras multi-palabra | 0 |
| Reproducción byte a byte del `tokenizer.json` | Verificada (SHA-256 `7c8c809f...`) |

No se han publicado resultados de benchmarks de modelos de lenguaje (MMLU, HumanEval, GSM8K) en la información disponible, ya que se trata de un tokenizador y no de un modelo entrenado.

## Requisitos de hardware

- VRAM para inferencia: no aplica; el tokenizador se ejecuta en CPU y su huella en memoria es de unos pocos megabytes (vocabulario de 49.152 entradas más tabla de merges).
- GPU recomendadas: ninguna específica; cualquier CPU moderna es suficiente para tokenizar. La GPU solo es relevante para el modelo que se entrene o ejecute con este tokenizador.
- Cabe en cualquier GPU de consumo y en entornos sin GPU, ya que no requiere aceleración por hardware.
- Opciones de despliegue: `transformers` (`AutoTokenizer`), librería `tokenizers` directamente y el CLI `flo-sr3-data-prep` para preparación de shards. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que operan sobre pesos de modelos y no sobre tokenizadores aislados.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Tokenizador | Vocabulario | Contexto declarado | Agrupación numérica | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Flo-SR3 | 49.152 (`uint16`-safe) | 131.072 | `right3` (1–3 dígitos, alineada a la derecha) | MIT | Hugging Face |
| SmolLM2 (tokenizador) | 49.152 | No disponible en la información | No documentada | No disponible en la información | Hugging Face |
| Tokenizadores BPE genéricos de propósito general | Variable | Variable | Habitualmente sin agrupación consistente | Variable | Hugging Face |

La comparación directa con SmolLM2 se limita al tamaño de vocabulario y a la eficiencia de compresión reportada por el autor (13 de 15 paneles retenidos superados). No se dispone de datos de otros tokenizadores comparables en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona ni responde preguntas por sí mismo; solo tokeniza.
- No es intercambiable directamente con los pesos de un checkpoint ya entrenado. Sustituir el tokenizador de un modelo existente, incluso con el mismo tamaño de vocabulario que SmolLM2, exige reentrenar o remapear la matriz de embeddings.
- El idioma declarado es únicamente inglés; aunque el alfabeto de bytes cubre UTF-8 completo, no se han publicado evaluaciones de compresión en otros idiomas.
- Por defecto (`split_special_tokens=False`), las apariciones literales de `endoftext` y `pad` se interpretan como tokens de control (IDs 0 y 1); es necesario activar `split_special_tokens=True` al tokenizar texto no confiable.
- No hay post-procesador: BOS y EOS deben añadirse explícitamente, lo que puede provocar errores si se asume un comportamiento automático.
- El corpus de ajuste es de 50 MB, un tamaño modesto; el comportamiento en dominios muy alejados del corpus (por ejemplo, jurídico, biomédico o multilingüe) no está documentado.
- No se han publicado resultados de benchmarks de modelos de lenguaje ni métricas de latencia, por lo que no es posible estimar el impacto real en el rendimiento final del modelo entrenado.
- La licencia MIT permite uso comercial, pero el autor no ofrece garantías sobre la idoneidad para producción ni sobre la ausencia de sesgos en los datos de ajuste.

## Enlaces

- Hugging Face: https://huggingface.co/FloorIsAwake/Flo-SR3
- CLI de preparación de datos: https://github.com/FloorIsGround/flo-sr3-data-prep
- Recetas de uso (`USAGE_RECIPE.md`): https://huggingface.co/FloorIsAwake/Flo-SR3/blob/main/USAGE_RECIPE.md
- Verificación (`verification.json`): https://huggingface.co/FloorIsAwake/Flo-SR3/blob/main/verification.json

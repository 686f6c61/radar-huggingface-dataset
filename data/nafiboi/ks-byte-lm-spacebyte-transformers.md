# nafiboi/ks-byte-lm-spacebyte-transformers

## Resumen
`ks-byte-lm-spacebyte-transformers` es un modelo de lenguaje causal a nivel de byte (byte-level LM) para cachemir (`ks`), publicado por el usuario `nafiboi` y empaquetado para su carga directa con Hugging Face Transformers mediante código personalizado. Implementa una variante de arquitectura SpaceByte: un transformer con capas locales de entrada y salida y capas globales intermedias, que opera sobre bytes UTF-8 en lugar de tokens subword. Tiene 15.837.440 parámetros y una ventana de contexto de 2048 tokens de byte.

El modelo resuelve el problema de modelar un idioma de bajos recursos como el cachemir sin depender de un tokenizador subword entrenado específicamente: al trabajar con bytes, la cobertura del vocabulario es total (259 entradas: 256 valores de byte más BOS/EOS/PAD), lo que evita problemas de tokens fuera de vocabulario y facilita el entrenamiento con corpus pequeños. Se entrenó sobre el corpus `Omarrran/KS-PRET-5M_5_million_kashmiri_Pretrainning_LLM_dataset_12M_tokens_2026`, con 45.362.173 tokens de byte de entrenamiento.

Su relevancia es fundamentalmente de investigación: es un caso práctico de modelado byte-level con arquitectura SpaceByte aplicado a una lengua de bajos recursos, con métricas de validación publicadas (BPB y precisión top-1 por byte) y pesos en safetensors. No es un modelo de propósito general ni compite en calidad con LLM de miles de millones de parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal byte-level, variante SpaceByte (2 capas locales de entrada + 6 capas globales + 2 capas locales de salida) |
| Parametros totales | 15.837.440 (15,84 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens de byte |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan cuantizaciones preconvertidas) |
| Idiomas soportados | Cachemir (`ks`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`), convertible desde el checkpoint original `best.pt` |

Otros hiperparámetros declarados: `hidden_size` 384, 6 cabezas de atención, 2 cabezas KV (atención con KV compartido), tamaño de vocabulario 259.

## Arquitectura y entrenamiento
El modelo sigue el diseño SpaceByte: en lugar de aplicar atención completa uniforme sobre toda la secuencia, combina capas locales que procesan bloques de bytes consecutivos con capas globales que operan sobre representaciones agregadas de esos bloques. En esta implementación concreta se declaran 2 capas locales de entrada, 6 capas globales y 2 capas locales de salida, con `hidden_size` de 384, 6 cabezas de atención y 2 cabezas KV. El vocabulario es puramente de bytes (259 entradas), y la salida se decodifica desde bytes UTF-8.

El entrenamiento se realizó sobre el corpus de preentrenamiento en cachemir `Omarrran/KS-PRET-5M_5_million_kashmiri_Pretrainning_LLM_dataset_12M_tokens_2026`, con 45.362.173 tokens de byte de entrenamiento, 1.622.371 de validación y 3.074.698 de test. El entrenamiento se detuvo por *early stopping* en el paso 4.751 de 5.000. No se documenta en la información disponible el uso de RLHF, DPO u otras fases de alineación, ni la composición detallada del dataset.

La innovación técnica destacable es el empaquetado del modelo como módulo compatible con Transformers (`configuration_ksbyte.py`, `modeling_ksbyte.py`, `tokenization_ksbyte.py`) para poder cargarlo con `AutoModelForCausalLM` y `AutoTokenizer` usando `trust_remote_code=True`, además de incluir un helper de generación (`generation_ksbyte.py`) que replica el bucle original de generación byte-level.

## Capacidades
- Generación de texto en cachemir a nivel de byte, con decodificación UTF-8.
- Modelado causal de secuencias de hasta 2048 tokens de byte.
- Continuación de texto a partir de un prefijo en escritura cachemir (por ejemplo, el prompt `کشمیر` que aparece en la model card).
- Generación con muestreo configurable (`do_sample`, `temperature`, `top_k`) tanto vía `pipeline` como vía `model.generate`.
- Uso del helper de generación propio del repositorio (`generate_text`) con el bucle original byte-LM.
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso, visión, audio, modo de razonamiento extendido ni capacidades multilingües más allá del cachemir.
- No se documenta soporte de agentes.

## Casos de uso
- Investigación en modelado byte-level para lenguas de bajos recursos: el modelo sirve como línea base reproducible para comparar arquitecturas SpaceByte frente a transformers estándar sobre cachemir, con métricas BPB y precisión top-1 por byte ya publicadas.
- Experimentos de tokenización libre de vocabulario: al operar sobre bytes UTF-8, permite estudiar el comportamiento de modelos causales sin tokenizador subword en un idioma con escritura propia, evitando el coste de entrenar un tokenizador específico.
- Generación de texto exploratoria en cachemir: continuación de prefijos y frases cortas para analizar cualitativamente qué ha aprendido el modelo con 45,36 M de tokens de byte de entrenamiento.
- Evaluación de técnicas de atención eficiente: la combinación de capas locales y globales de SpaceByte permite medir el impacto de la agregación por bloques en la perplejidad (BPB) frente a atención completa, con 2048 tokens de byte de contexto.
- Prototipado educativo de modelos de lenguaje: con 15,84 M de parámetros y pesos en safetensors de 0,1 GB, es adecuado para demostrar el ciclo completo de carga con `trust_remote_code=True`, generación y decodificación de bytes en entornos de laboratorio o aulas.
- Pruebas de integración de código personalizado en Transformers: el repositorio incluye `configuration_ksbyte.py`, `modeling_ksbyte.py` y `tokenization_ksbyte.py`, por lo que sirve para validar flujos de trabajo con modelos de arquitectura no nativa en `pipeline` y `AutoModelForCausalLM`.
- Análisis de corpus y detección de calidad de datos: las métricas de BPB por validación pueden usarse como señal para comparar variantes del corpus de preentrenamiento en cachemir.

## Benchmarks y rendimiento
Datos declarados por el autor en el `model-index` de la model card (no verificados, `verified: false`), evaluados sobre el split de validación del corpus de preentrenamiento en cachemir:

| Metrica | Valor | Conjunto |
|---|---|---|
| Mejor bits-per-byte (BPB) de validación | 0,9593 | Split validation |
| BPB final de validación | 0,9862 | Split validation |
| Entropía cruzada final de validación | 0,6836 | Split validation |
| Precisión top-1 por byte (mejor checkpoint) | 0,7642 (76,42 %) | Split validation |

Nota del autor: el 76,42 % corresponde a precisión top-1 a nivel de token de byte, no a precisión a nivel de palabra. No se publican resultados de benchmarks estándar como MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explícita. Con 15,84 M de parámetros en FP32 los pesos ocupan aproximadamente 63 MB, y en FP16/BF16 unos 32 MB; a ello hay que sumar el estado de la caché KV para 2048 tokens de byte con 2 cabezas KV y `hidden_size` 384, cuyo coste exacto no se documenta.
- GPU recomendadas: no se especifican. Por tamaño, el modelo cabe en cualquier GPU consumer actual (por ejemplo RTX 3060, RTX 4060, RTX 4090) e incluso en CPU; no requiere A100 ni H100.
- Cabe en GPU consumer: sí, con margen amplio, dado el tamaño del repositorio (0,1 GB) y los 15,84 M de parámetros.
- Opciones de despliegue: carga mediante `transformers` con `trust_remote_code=True` (`AutoModelForCausalLM`, `AutoTokenizer`, `pipeline`) y el helper `generation_ksbyte.py` incluido en el repositorio. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y al ser una arquitectura personalizada no es esperable que funcionen sin adaptación.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares
No se han proporcionado datos de modelos comparables en la información disponible. Como referencia estructural, el propio repositorio indica que no se trata de una arquitectura GPT-2, LLaMA o Mistral nativa, sino de una arquitectura SpaceByte personalizada compatible con Transformers vía código remoto; no se dispone de cifras de parámetros, contexto, rendimiento ni licencia de alternativas byte-level para cachemir con las que establecer una comparación cuantitativa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `nafiboi/ks-byte-lm-spacebyte-transformers` | 15,84 M | 2048 tokens de byte | Apache 2.0 | Hugging Face, requiere `trust_remote_code=True` |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Arquitectura personalizada: es obligatorio usar `trust_remote_code=True`; sin ese flag la carga con `AutoModelForCausalLM` o `AutoTokenizer` falla.
- Calidad de generación limitada: el autor advierte explícitamente de que las generaciones pueden ser semánticamente débiles o incompletas y recomienda revisión humana antes de extraer conclusiones.
- Riesgo de alucinación: al ser un modelo pequeño (15,84 M de parámetros) entrenado con 45,36 M de tokens de byte, la coherencia factual no está garantizada y no se documenta ningún mecanismo de alineación.
- Sesgos: no se documentan análisis de sesgos; el corpus de entrenamiento procede de un único dataset de cachemir, por lo que los sesgos de esa fuente se trasladan al modelo.
- Limitaciones de idioma: solo se declara soporte de cachemir (`ks`); no hay evidencia de capacidades multilingües.
- Limitación de contexto: 2048 tokens de byte equivalen a una cantidad de caracteres mucho menor que en un modelo subword, por lo que las secuencias efectivas en texto son cortas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el código personalizado del repositorio debe revisarse y el dataset de entrenamiento tiene su propia licencia y condiciones de cita.
- Problemas de entorno: la model card advierte de errores en Google Colab por incompatibilidad de `torchvision` (`RuntimeError: operator torchvision::nms does not exist`), que se resuelven desinstalando `torchvision`/`torchaudio` y reinstalando `transformers`, `safetensors` y `regex`.
- Métricas no verificadas: los resultados del `model-index` figuran con `verified: false`, por lo que proceden únicamente del autor.
- Uso en producción: no se documentan pruebas de robustez, seguridad, latencia ni despliegue en servidores de inferencia, por lo que no se recomienda su uso en producción sin evaluación adicional.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/nafiboi/ks-byte-lm-spacebyte-transformers
- Dataset de preentrenamiento: https://huggingface.co/datasets/Omarrran/KS-PRET-5M_5_million_kashmiri_Pretrainning_LLM_dataset_12M_tokens_2026
- Paper SpaceByte (referenciado en los tags, arXiv:2404.14408): https://arxiv.org/abs/2404.14408
- Paper referenciado en los tags (arXiv:2604.11066): https://arxiv.org/abs/2604.11066

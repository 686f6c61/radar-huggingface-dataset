# darrellbest/Qwen3.8-Flash-Next-Coder-iQ-GGUF

## Resumen

Qwen3.8-Flash-Next-Coder-iQ-GGUF es una cuantización comunitaria no oficial del modelo Qwen/Qwen3.8-Flash-Next, publicada por el usuario darrellbest bajo la familia de builds "Magma-Coder". El modelo base es un transformer de tipo Mixture-of-Experts (MoE) de 176.943.899.520 parámetros totales, del que se conservan las 48 capas y los 512 expertos enrutados por capa, además de la cabeza MTP (multi-token prediction). La cuantización está calibrada específicamente para uso en programación y agentes mediante una importance matrix (imatrix) construida sobre texto de código, tool-calling, razonamiento y trayectorias de agentes, en lugar de texto web genérico.

El resultado es un GGUF de 130,9 GB (121,9 GiB) con expertos enrutados en Q4_K (gate/up) e IQ4_NL (down) y el resto de pesos en Q8_0, pensado para ejecutarse en llama.cpp estándar (LM Studio, Ollama) con soporte de `qwen4exp`. Según el autor, requiere unos 72 GB de VRAM con la tabla n-gram de 54 GB en CPU, y ofrece velocidades de decodificación de 55-57 tok/s en una RTX PRO 6000 en las pruebas de humo publicadas.

La relevancia de esta ficha radica en que documenta una de las pocas cuantizaciones públicas de un modelo MoE de gran tamaño orientada a cargas agénticas y de código, con métricas de divergencia KL publicadas frente a la referencia Q8_0, lo que permite evaluar la pérdida de calidad introducida por la cuantización a 4 bits de los expertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con 48 capas, 512 expertos enrutados por capa y cabeza MTP (multi-token prediction) |
| Parametros totales | 176.943.899.520 |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens en la invocación de ejemplo (`-c 32768`); máximo nativo no disponible |
| Tipos de cuantizacion | GGUF Q4-uniform (expertos gate/up Q4_K, down IQ4_NL con imatrix; resto Q8_0); cabeza MTP en Q8_0; proyector de visión en F16; variante experimental PerExpert con anchos de 2 a 8 bits por proyección |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (Qwen Community License 1.0) |
| Formato de pesos | GGUF (6 shards para el modelo principal, más `mtp-...-Q8_0.gguf` y `mmproj-F16.gguf`) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next es un transformer MoE con 48 capas y 512 expertos enrutados por capa. La cuantización conserva la totalidad de los pesos originales: no hay fine-tuning ni poda, y se mantienen los 73.728 proyectores de experto (512 expertos × 3 proyecciones × 48 capas) junto con la cabeza MTP. La build Q4-uniform asigna Q4_K a las proyecciones gate/up de los expertos e IQ4_NL a las down, mientras que el resto de pesos (atención, embeddings, normas, router) permanece en Q8_0. La cabeza MTP se distribuye por separado en Q8_0 (proveniente de Unsloth) y el proyector de visión en F16.

La calibración de la imatrix se realizó sobre aproximadamente 1,5 millones de tokens, todos renderizados con la plantilla de chat de Qwen3.8 (tool calls en XML, bloques `<tool_response>` y etiquetas think). La composición del corpus es: 40% agentes (60% transcripciones privadas de sesiones de coding-agent del autor, filtradas de secretos y no distribuidas, y 40% trayectorias del benchmark de agentes KannaCode), 25% código (issues de SWE-bench Lite con sus parches gold, más ficheros fuente de Magma y KannaCode), 15% tool calling (hermes-function-calling-v1 de NousResearch), 15% razonamiento (MATH-500 y GSM8K) y 5% general (ultrachat_200k). Se reservó un 10% held-out por categoría solo para evaluación. Ni el corpus de calibración ni la imatrix se distribuyen públicamente.

La innovación técnica destacable es la variante experimental PerExpert, que asigna a cada proyección de experto enrutado un ancho de bits propio entre 2 y 8, derivado de un proxy de imatrix basado en error de reconstrucción ponderado por routing, manteniendo el mismo tamaño total que Q4-uniform. Según el autor, en su test de KL no superó al 4 bits uniforme, por lo que se publica como característica de Magma y para experimentación, no como reivindicación de calidad.

## Capacidades

- Generación de texto conversacional multi-turno, con soporte de plantilla de chat Qwen3.8 y bloques de razonamiento mediante etiquetas think.
- Generación y edición de código, incluyendo tareas de reparación de bugs del estilo SWE-bench (el corpus de calibración incluye issues y parches gold).
- Tool calling y function calling estructurado en formato XML, con soporte de `--jinja` en llama.cpp; el autor reporta una llamada `get_weather` estructurada correcta en las pruebas de humo.
- Razonamiento matemático (calibrado con MATH-500 y GSM8K).
- Capacidades de agente y razonamiento multi-paso (calibrado con trayectorias de KannaCode y sesiones reales de coding-agent).
- Decodificación especulativa mediante la cabeza MTP incluida como fichero separado.
- Capacidades de visión a través del proyector `mmproj-F16.gguf` (el modelo base es multimodal; la cuantización incluye el proyector).
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Reparación automática de bugs en producción: el modelo puede recibir un issue y el contexto del repositorio y proponer un parche, ya que su imatrix se calibró con issues de SWE-bench Lite y sus parches gold, lo que sesga la cuantización hacia preservar precisión en ese tipo de tareas.
- Asistentes de código en IDE o CLI: con 32.768 tokens de contexto en la configuración recomendada y decodificación de 55-57 tok/s en una RTX PRO 6000, es viable para autocompletado y generación de funciones en sesiones interactivas.
- Agentes autónomos con tool calling: la plantilla XML de Qwen3.8 y el soporte de `--jinja` en llama-server permiten integrarlo en pipelines de agentes que invocan funciones externas (APIs, shell, bases de datos) con razonamiento multi-paso.
- Automatización de pipelines CI/CD: puede generar tests y parches en un paso de revisión automatizada, aprovechando la calibración en código y tool calling para producir salidas estructuradas verificables.
- Despliegue local en estación de trabajo con GPU profesional: con ~72 GB de VRAM (por ejemplo, una RTX PRO 6000) y la tabla n-gram en CPU, se puede servir como asistente privado de código sin enviar datos a la nube.
- Evaluación y experimentación con cuantización MoE: la publicación de métricas KL frente a Q8_0 y la variante PerExpert lo convierten en un banco de pruebas para estudiar el impacto de la cuantización en modelos de 512 expertos.
- Procesamiento de documentación técnica con imágenes: gracias al proyector de visión F16 incluido, puede emplearse para tareas que combinan capturas de pantalla, diagramas y texto técnico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor publica métricas de divergencia KL de la cuantización frente a la referencia Q8_0 (con su propia tabla n-gram Q8_0, de modo que solo difiere la cuantización de expertos), sobre texto mixto held-out de código, tool-call, razonamiento, agente y chat, con 2 chunks de 4.096 tokens (~4K posiciones puntuadas) y `--parse-special` activado:

| Build | KLD mean | KLD median | KLD p99 | Top-1 same | RMS Δp | PPL ratio |
|---|---|---|---|---|---|---|
| Q4-uniform | 0,207 ± 0,011 | 0,0085 | 3,24 | 86,83 ± 0,53% | 12,23% | 0,965 |
| PerExpert (experimental) | 0,221 ± 0,012 | 0,0089 | 3,49 | 86,37 ± 0,54% | 12,72% | 1,112 |
| Per-layer mix (no publicado) | 0,262 ± 0,012 | 0,0108 | 3,82 | 85,83 ± 0,55% | 14,37% | 1,082 |

El autor advierte que la muestra de dos chunks es pequeña y que diferencias de aproximadamente una sigma son ruido; la ruta de referencia es determinista (Q8_0 contra sí mismo da KLD 0,000000 y 100% top-1). Además, señala que la tabla n-gram (PLE) Q8_0 por sí sola, frente a la tabla BF16 sin pérdida, cuesta KLD 0,171 y 13 puntos de top-1, un efecto mayor que cualquier cuantización de expertos probada.

Pruebas de humo en llama-server con `--jinja` sobre una RTX PRO 6000:

| Build | Tarea | Resultado | Velocidad |
|---|---|---|---|
| Q4-uniform | `merge_intervals` con asserts de test | Correcto | 57 tok/s |
| Q4-uniform | Tool call estructurado `get_weather` | Correcto | 55 tok/s |
| PerExpert (contenedor Q8_0, expertos parcialmente en CPU) | Mismas tareas | Correcto | 6-9 tok/s |

En Mac con MLX Q4-uniform (magma-mlx): prefill ~1.300 tok/s, decode 37-57 tok/s; el mismo Mac con llama.cpp Metal sobre el GGUF: prefill 140 tok/s, decode 11,4 tok/s.

## Requisitos de hardware

- VRAM estimada: unos 72 GB para la build Q4-uniform con la tabla n-gram de 54 GB en CPU (cifra reportada por el autor).
- GPU recomendadas: RTX PRO 6000 (probada por el autor); por capacidad de VRAM, también encajan A100 80 GB, H100 80 GB y H200. En GPUs menores hay que añadir `--n-cpu-moe N` para descargar expertos a CPU.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en GPUs de 24-48 GB sin descarga masiva de expertos a CPU, lo que degrada fuertemente el throughput (el propio autor reporta 6-9 tok/s en la variante PerExpert con expertos parcialmente en CPU).
- Opciones de despliegue: llama.cpp (llama-server, LM Studio, Ollama) con una build que incluya `qwen4exp`; variantes alternativas del mismo autor para MLX (mlx-lm, mlx-serve, Magma) y para vLLM (W4A16 con compressed-tensors).
- Comando de referencia: `llama-server -m Qwen3.8-Flash-Next-Magma-Coder-Q4-uniform-00001-of-00006.gguf -ngl 999 -ot 'per_layer_token_embd\.weight=CPU' -fa on --jinja -c 32768`.
- Latencia y throughput: 55-57 tok/s de decodificación en RTX PRO 6000 con Q4-uniform; 37-57 tok/s en Mac vía MLX; 11,4 tok/s en Mac vía llama.cpp Metal.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-Coder-iQ-GGUF (esta ficha) | 176,9 B totales (MoE, 512 expertos/capa) | 32.768 en config. de ejemplo | GGUF Q4-uniform 130,9 GB | qwen-community-1.0 | Hugging Face, 649 descargas |
| Qwen3.8-Flash-Next-Base-GGUF (mismo autor) | 176,9 B totales | no disponible | GGUF Q8_0 (original sin tocar, de Unsloth) | qwen-community-1.0 | Hugging Face |
| Qwen3.8-Flash-Next-Magma-Coder-W4A16 (mismo autor) | 176,9 B totales | no disponible | W4A16 compressed-tensors para vLLM | qwen-community-1.0 | Hugging Face |
| Qwen3.8-Flash-Next-Magma-Coder-MLX (mismo autor) | 176,9 B totales | no disponible | MLX Q4-uniform | qwen-community-1.0 | Hugging Face |

No se dispone en la información proporcionada de datos de benchmarks del modelo base frente a alternativas de otros fabricantes, por lo que la comparación de rendimiento con modelos de la misma categoría queda como no disponible.

## Limitaciones y advertencias

- Cuantización no oficial: no está afiliada ni respaldada por Qwen ni Alibaba; el soporte y la responsabilidad recaen en el autor comunitario.
- Pérdida de calidad medible: KLD media de 0,207 y top-1 coincidente del 86,83% frente a la referencia Q8_0; el p99 de KLD de 3,24 indica colas de divergencia en posiciones concretas.
- La tabla n-gram (PLE) Q8_0 introduce por sí sola KLD 0,171 y pierde 13 puntos de top-1 frente a BF16, un efecto mayor que la cuantización de expertos; el autor lo señala como próximo objetivo.
- Muestra de evaluación pequeña (2 chunks, ~4K posiciones): las diferencias de aproximadamente una sigma no son significativas.
- La variante PerExpert no superó al 4 bits uniforme en el test KL del autor; no debe interpretarse como una mejora de calidad.
- Requiere una build de llama.cpp con soporte `qwen4exp`; las builds estándar sin ese soporte no cargarán el modelo.
- El corpus de calibración y la imatrix no se distribuyen, lo que limita la reproducibilidad y la auditoría de sesgos de calibración.
- Riesgo de alucinación: no cuantificado en la información disponible; como todo modelo generativo, puede producir código o llamadas a herramientas sintácticamente válidas pero semánticamente incorrectas.
- Idiomas soportados no documentados; el comportamiento multilingüe más allá del inglés y el chino no está verificado.
- Licencia Qwen Community License 1.0: obliga a mantener avisos de copyright y licencia en todas las copias; el texto proporcionado se trunca en la cláusula sobre productos o servicios comerciales con más de 100 millones de usuarios activos mensuales, por lo que debe consultarse el fichero LICENSE completo antes de un uso comercial a gran escala.
- El despliegue en GPUs de consumo requiere descarga de expertos a CPU con caídas severas de throughput (6-9 tok/s reportados).
- El contexto de 32.768 tokens es la configuración del ejemplo, no necesariamente el máximo nativo; no se documenta el máximo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/darrellbest/Qwen3.8-Flash-Next-Coder-iQ-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Variante MLX Q4-uniform: https://huggingface.co/darrellbest/Qwen3.8-Flash-Next-Magma-Coder-MLX
- Variante W4A16 para vLLM: https://huggingface.co/darrellbest/Qwen3.8-Flash-Next-Magma-Coder-W4A16
- Variante GGUF PerExpert experimental: https://huggingface.co/darrellbest/Qwen3.8-Flash-Next-Magma-Coder-GGUF-PerExpert
- Variante MLX PerExpert (solo Magma): https://huggingface.co/darrellbest/Qwen3.8-Flash-Next-Magma-Coder-MLX-PerExpert
- Original Q8_0 sin tocar (Unsloth): https://huggingface.co/darrellbest/Qwen3.8-Flash-Next-Base-GGUF

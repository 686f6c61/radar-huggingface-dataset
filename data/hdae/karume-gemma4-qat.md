# hdae/karume-gemma4-qat

## Resumen

Karume-gemma4-qat es una conversión no oficial de los checkpoints Gemma 4 de Google (en sus variantes E2B, E4B, 12B y 26B-A4B, todas en versión instruct y con cuantización QAT q4_0) al formato de contenedor `.krm` del runtime de inferencia WebGPU Karume. No es un modelo nuevo: es una distribución empaquetada para ejecutarse en navegador, Node y Deno, manteniendo la rejilla de cuantización de 4 bits del checkpoint original. Lo publica el usuario `hdae` bajo licencia Apache 2.0, sin afiliación con Google.

El paquete incluye el decodificador de texto de las cuatro variantes y, en el caso de la variante 12B, también el embedder de visión (encoder-free). El tokenizador y la plantilla de chat viajan con los pesos, de modo que la API `chat()` renderiza turnos, codifica, muestrea y decodifica de forma incremental. El repositorio ocupa 30,1 GB y contiene todos los tamaños en un único contenedor por partes.

Su relevancia ahora es que permite ejecutar Gemma 4 cuantizado en WebGPU sin dependencia de PyTorch ni de transformers, con soporte de decodificación especulativa mediante el drafter QAT multi-token de Google y, en el modelo 26B-A4B, gestión selectiva de expertos en GPU. Está pensado para despliegues ligeros en cliente y prototipos en navegador más que para servir en producción con vLLM.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 4); variante 26B-A4B con mezcla de expertos enrutados |
| Parametros totales | Cuatro variantes: E2B, E4B, 12B y 26B-A4B (no se detalla el desglose por variante en la información disponible) |
| Parametros activos | 26B-A4B: 8 de 128 expertos por capa y token (no se indica el total de parámetros activos) |
| Longitud de contexto | 131.072 tokens en E2B/E4B; 262.144 tokens en 12B/26B; capacidad por defecto del loader: 4.096 |
| Tipos de cuantizacion | Q4_0 (QAT), un paso por grupo de 32 valores, int4 empaquetado; pesos de expertos en f16 por paso; visión en bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (enlace a la licencia de Gemma 4 de Google) |
| Formato de pesos | Contenedor Karume `.krm` (secuencia de partes, primera parte con grafo y descriptores); no legible por transformers |

## Arquitectura y entrenamiento

El modelo subyacente es la familia Gemma 4 de Google en versión instruct, con variantes densas (E2B, E4B, 12B) y una variante con mezcla de expertos (26B-A4B). La variante 26B-A4B enruta cada token por 8 de sus 128 expertos en cada capa. Los checkpoints de origen son los QAT q4_0 de Google, entrenados con cuantización consciente para 4 bits; esta distribución conserva la rejilla original sin recuantizar: pesos lineales, tabla de embeddings (también la cabeza de salida) y embeddings por capa de E2B/E4B se almacenan como códigos q4_0 empaquetados en int4.

La conversión la realiza el exportador `karume/0.24.0` y el manifiesto es `karume.json` (`karume/6`). El runtime implementa el pipeline `gemma4/1` con grafo embebido. Entre las innovaciones destacables: decodificación especulativa mediante el drafter QAT multi-token de Google, que reutiliza los estados clave/valor y la tabla de embeddings del modelo principal; embeddings por capa de E2B/E4B tratados como activos del contenedor (recolectados en host, fuera del conjunto residente en GPU, con lectura solo de los rangos de vocabulario que toca la conversación); y prefill en trozos de 768 filas por defecto, con cos/sin rotatorios generados en host por trozo a partir de los parámetros `rope` declarados.

## Capacidades

- Generación de texto conversacional multi-turno con tokenizador y plantilla de chat incluidas en el paquete.
- Decodificación incremental: la API `chat()` devuelve fragmentos de texto a medida que se deciden.
- Decodificación especulativa opcional (`speculative: {}`) en E2B, E4B, 12B y 26B mediante el drafter QAT de Google.
- Entrada de imágenes en la variante 12B a través del embedder de visión encoder-free en bf16, cargado solo cuando se solicita.
- Gestión selectiva de expertos en 26B-A4B mediante `expertCache: { slots: 64 }`, que mantiene 64 expertos por capa en GPU y carga bajo demanda; los tokens cuyo experto no estaba cargado se recalculan tras cargarlo.
- Ejecución en navegador (WebGPU), Node (con implementación WebGPU provista) y Deno.
- Contexto configurable entre la longitud de trozo en uso y el límite posicional declarado (131.072 o 262.144 tokens según variante).
- No soporta audio en ninguna variante; E2B, E4B y 26B no aceptan imágenes en esta distribución.
- No se documentan capacidades de tool calling, function calling ni razonamiento multi-paso en la información disponible.

## Casos de uso

- Asistentes conversacionales en navegador: el paquete corre sobre WebGPU sin backend Python, con tokenizador y plantilla de chat embebidos, lo que permite desplegar un chat directamente en el cliente sin servidor intermedio.
- Procesamiento de documentos con imágenes en cliente: la variante 12B acepta imágenes mediante su embedder de visión bf16, adecuada para tareas de descripción o extracción sobre capturas y fotos sin enviar datos a un servidor.
- Prototipado de pipelines de IA en Node y Deno: la API `chat()` con decodificación incremental facilita integrar generación de texto en herramientas de línea de comandos y servicios edge.
- Evaluación de Gemma 4 cuantizado sin infraestructura GPU dedicada: al conservar la rejilla q4_0 original, sirve para medir el impacto real de la cuantización QAT en calidad frente a los checkpoints de referencia.
- Despliegue con memoria GPU limitada en la variante 26B-A4B: `expertCache: { slots: 64 }` permite mantener solo parte de los expertos residentes, a cambio de velocidad de decodificación, para caber en GPUs de gama media.
- Aceleración de latencia en aplicaciones interactivas: la decodificación especulativa con el drafter QAT reduce el número de pasos de decodificación en E2B, E4B, 12B y 26B, útil en asistentes con requisitos de respuesta rápida.
- Conversaciones de contexto largo: el loader admite capacidades de hasta 131.072 o 262.144 tokens según variante, lo que habilita resúmenes de documentos extensos o historiales largos sin truncar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio completo ocupa 30,1 GB y cada variante se carga por separado. Los pesos lineales y de embeddings están en int4 empaquetado (q4_0), los expertos del 26B-A4B en f16 por paso y el embedder de visión del 12B en bf16.
- GPU recomendadas: no disponibles en la información proporcionada. El runtime requiere una implementación de WebGPU, por lo que es aplicable a GPUs con soporte WebGPU en navegador o en Node/Deno.
- Viabilidad en GPU de consumo: no se especifica; la variante 26B-A4B admite reducir la residencia de expertos en GPU mediante `expertCache`, lo que sugiere que sin esa opción no cabe en GPUs de gama baja.
- Despliegue: exclusivamente mediante el runtime Karume (librería `karume`, pipeline `gemma4/1`); no es compatible con transformers, vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El prefill se ejecuta en trozos de 768 filas por defecto, ampliable hasta 768 (límite superior del símbolo de trozo en el grafo).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Runtime | Licencia |
|---|---|---|---|---|---|
| hdae/karume-gemma4-qat | E2B, E4B, 12B, 26B-A4B | 131.072 / 262.144 | `.krm` (q4_0 QAT) | Karume (WebGPU) | Apache 2.0 |
| google/gemma-4-12B-it-qat-q4_0-unquantized | 12B | no disponible | safetensors QAT | transformers y afines | Gemma 4 |
| google/gemma-4-26B-A4B-it-qat-q4_0-unquantized | 26B-A4B (MoE) | no disponible | safetensors QAT | transformers y afines | Gemma 4 |
| google/gemma-4-E4B-it-qat-q4_0-unquantized | E4B | no disponible | safetensors QAT | transformers y afines | Gemma 4 |

La comparación se limita a los checkpoints de origen, ya que no se dispone de datos de rendimiento ni de otros modelos comparables en la información proporcionada. La diferencia principal es el formato y el runtime: Karume exige su propio lector y no es interoperable con el ecosistema transformers.

## Limitaciones y advertencias

- Conversión no oficial: no está afiliada ni respaldada por Google; la licencia declarada es Apache 2.0, pero el enlace de licencia apunta a la licencia de Gemma 4 de Google, lo que conviene verificar antes de uso comercial.
- No es legible por transformers: usa un contenedor propio con grafo embebido; requiere el runtime Karume y su pipeline `gemma4/1`.
- Solo texto en E2B, E4B y 26B-A4B: no aceptan imágenes ni audio en esta distribución, aunque los checkpoints originales incluyan torres de visión y audio.
- Audio no soportado en ninguna variante: el embedder de audio no fue leído durante la conversión.
- `speculative` no puede combinarse con `expertCache` en 26B-A4B: el drafter solo funciona con todos los expertos residentes en GPU.
- La caché de expertos introduce recálculo: los tokens cuyo experto no estaba cargado se repiten tras la carga, lo que reduce la velocidad de decodificación.
- Capacidad de contexto por defecto de 4.096 tokens: para aprovechar los 131.072 o 262.144 tokens declarados hay que configurar el loader explícitamente.
- Sesgos y alucinaciones: no se documentan en la información disponible; al derivar de Gemma 4 instruct, hereda las características del modelo base, no evaluadas aquí.
- Idiomas soportados: no disponibles; no se puede confirmar cobertura multilingüe.
- Sin datos de benchmarks ni de rendimiento publicados: no es posible validar la calidad tras la conversión frente a los checkpoints originales.

## Enlaces

- [Hugging Face: hdae/karume-gemma4-qat](https://huggingface.co/hdae/karume-gemma4-qat)
- [google/gemma-4-E2B-it-qat-q4_0-unquantized](https://huggingface.co/google/gemma-4-E2B-it-qat-q4_0-unquantized)
- [google/gemma-4-E4B-it-qat-q4_0-unquantized](https://huggingface.co/google/gemma-4-E4B-it-qat-q4_0-unquantized)
- [google/gemma-4-12B-it-qat-q4_0-unquantized](https://huggingface.co/google/gemma-4-12B-it-qat-q4_0-unquantized)
- [google/gemma-4-26B-A4B-it-qat-q4_0-unquantized](https://huggingface.co/google/gemma-4-26B-A4B-it-qat-q4_0-unquantized)
- [google/gemma-4-E2B-it](https://huggingface.co/google/gemma-4-E2B-it)
- [Licencia de Gemma 4](https://ai.google.dev/gemma/docs/gemma_4_license)
- [Pull request #51 de google/gemma-4-E2B-it (corrección de tokens glitch)](https://huggingface.co/google/gemma-4-E2B-it/discussions/51)

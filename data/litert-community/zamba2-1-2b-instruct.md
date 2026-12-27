# litert-community/Zamba2-1.2B-instruct

## Resumen

Zamba2-1.2B-instruct en formato LiteRT-LM es la conversión de Zyphra/Zamba2-1.2B-instruct al formato `.litertlm` de Google, pensado para inferencia en dispositivo (on-device). El modelo original lo desarrolla Zyphra y emplea una arquitectura híbrida poco habitual: un backbone Mamba2 de 32 capas (selective scan) combinado con un único bloque transformer compartido que se aplica en 6 posiciones intercaladas, cada una especializada mediante adaptadores LoRA. El resultado es un modelo de 1.200 millones de parámetros con atención compartida, lo que reduce drásticamente el coste de memoria y cómputo frente a un transformer denso equivalente.

La conversión a LiteRT-LM permite ejecutar el modelo en móviles Android, iOS y placas como Raspberry Pi 5 mediante el runtime `litert-lm`, con una cuantización int8 dinámica en capas lineales y embeddings que deja las convoluciones y el scan en coma flotante, ocupando 1,33 GB. Es relevante ahora porque, según el autor de la conversión, es la primera vez que un Zamba2 se porta a un runtime móvil, y permite desplegar un modelo conversacional de 1,2B con contexto de 4.096 tokens en hardware de consumo sin GPU dedicada ni servidor.

El repo pesa 5,7 GB (incluye variantes y artefactos), tiene 381 descargas y licencia Apache-2.0, lo que facilita su uso comercial. La model card documenta numerosas mediciones en dispositivo y pruebas de corrección frente a la referencia en PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Mamba2 (selective scan) + bloque transformer compartido con LoRA por posición (6 posiciones intercaladas) |
| Parametros totales | 1.200 millones (1.2B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (según nota de KV cache a 4096 contexto); firmas de prefill exportadas de 1 a 1.024 tokens |
| Tipos de cuantizacion | int8 dinámica en lineales y embedding; convoluciones y scan en float; activaciones fp32 declaradas para GPU |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM); fichero `Zamba2-1.2B-instruct_int8.litertlm` de 1,33 GB |
| Runtime | LiteRT-LM >= 0.15 (chat template actualizada para 0.18; corrección de bug de motor en v0.20.0) |
| Chat template | ChatML de Zamba2 estándar (incluida en el fichero) |

## Arquitectura y entrenamiento

Zamba2 emplea un diseño híbrido: un backbone Mamba2 de 32 capas que usa selective scan como mecanismo recurrente, y un único bloque transformer (atención + MLP) compartido que se aplica en 6 posiciones intercaladas entre las capas de Mamba2. Cada posición reutiliza los mismos pesos de atención y MLP, pero está especializada mediante un adaptador LoRA propio. La atención opera sobre la concatenación del estado oculto en curso y los embeddings originales, lo que aporta capacidad de "recuerdo" del input inicial. Esta configuración reduce el número de parámetros de atención y memoria KV comparada con un transformer clásico.

El fichero LiteRT-LM exporta firmas de prefill de múltiples longitudes (de 1 a 1.024 tokens) para que el runtime seleccione bloques ajustados y minimice desperdicio. Existe una nota sobre el tamaño de las cachés KV: los 6 puntos de atención comparten 32 cabezas KV de dimensión 128 a 4.096 de contexto, en fp32 en el path de GPU. No se dispone en la información proporcionada de detalles sobre el dataset de entrenamiento (tokens, composición, si hubo RLHF/DPO) del modelo base Zyphra; la model card del repo de conversión no los detalla.

## Capacidades

- Generación de texto conversacional e instruct (pipeline `text-generation`, chat template ChatML de Zamba2).
- Razonamiento básico y matemáticas elementales: la prueba de 8 preguntas acierta 7/8 de forma consistente en CPU y GPU (las cuatro combinaciones probadas); el fallo es siempre el mismo ("¿Cuál es mayor: 0.9 o 0.11?").
- Capacidad multilingüe: no disponible (no se documentan idiomas soportados).
- Inferencia en dispositivo (edge) con LiteRT-LM, en CPU y GPU (Metal en iOS, GPU Android).
- Compatible con prompts de distintas longitudes (barrido de chunk de prefill limpio entre 12–51 en CPU y 12–31 en GPU).
- Soporte de tool calling, agentes o multi-step reasoning: no documentado en la información disponible.
- Capacidades especiales (thinking mode, visión, audio): no disponibles.

## Casos de uso

- **Asistente conversacional sin conexión en móviles**: con 1,33 GB en int8 y prefill 88–116 tok/s en Galaxy S26, el modelo puede atender un chatbot local en un teléfono de gama alta sin enviar datos a la nube, útil en escenarios de privacidad o entornos sin conectividad.
- **Aplicaciones de iOS con GPU Metal**: en iPhone 17 Pro alcanza 12,8 tok/s de decodificación y 1,63 s de TTFT en GPU, suficiente para un chat interactivo con respuestas cortas y visibles en streaming sin penalizar la experiencia de usuario.
- **Prototipado de agentes en Raspberry Pi 5**: con 24 tok/s de prefill y 1,8 tok/s de decode en CPU a 4 hilos, encaja en proyectos educativos o domóticos donde el coste de hardware es el factor limitante y se aceptan respuestas de pocas frases.
- **Clasificación y extracción de información en formularios**: las capacidades instruct y la plantilla ChatML permiten usar prompts cortos (menos de 1.024 tokens) para tareas de etiquetado, resumen breve o extracción de campos sobre texto en el propio dispositivo.
- **Generación de respuestas en asistentes de borde integrados en automoción o dispositivos empotrados**: el modelo cabe en 12 GB de RAM ampliamente y soporta las 12 firmas de prefill sin presión de memoria, ofreciendo respuestas deterministas verificadas por la propia model card.
- **Punto de partida para experimentación con arquitecturas híbridas Mamba2**: investigadores pueden usar el modelo y el runtime para medir el impacto de los 6 bloques de atención compartida y de las cachés KV en hardware real, con logs de correctness (match logit con PyTorch: correlación 1.0000, KL ≈ 0).
- **Prototipado rápido de conversaciones en macOS (Apple M4 Max)**: 74 tok/s de decode en GPU y 0,26 s de TTFT permiten iterar sobre prompts y plantillas antes de desplegar en un dispositivo físico.

## Benchmarks y rendimiento

El repo no publica benchmarks clásicos (MMLU, HumanEval, GSM8K, etc.). Los datos disponibles son mediciones de rendimiento en dispositivo y verificaciones de corrección.

Verificación de corrección:

| Prueba | Resultado |
|---|---|
| Match logit con PyTorch (48 posiciones) | top-1 y top-5 idénticos; correlación logit 1,0000; KL ≈ 0 |
| Prueba de 8 preguntas (CPU y GPU, litert-lm 0.15 y 0.16) | 7/8 en las cuatro ejecuciones; fallo consistente en "¿Qué es mayor: 0.9 o 0.11?" |
| Composite 8-items iPhone 17 Pro | CPU 8/8; GPU 6/8 (los dos fallos coinciden con fallos del propio modelo fp32 de referencia) |
| Robustez de prefill por chunks | CPU chunks 12–51 y GPU chunks 12–31 sin problemas |

Rendimiento en Apple M4 Max (`litert-lm benchmark -p 256 -d 256 --runs 3 --cache no`):

| Backend | Prefill (256) | Decode | TTFT |
|---|---|---|---|
| GPU | 1.033 tok/s | 74,0 tok/s | 0,26 s |
| CPU | 450 tok/s | 22,7 tok/s | 0,61 s |

Rendimiento en dispositivo (arranque en frío, ejecución única, prompt compuesto):

| Dispositivo | Backend | Prefill | Decode | TTFT | Memoria pico |
|---|---|---|---|---|---|
| Galaxy S26 | GPU | 116 tok/s | 11,7 tok/s | 1,94 s | no disponible (4990 ops delegadas) |
| Galaxy S26 | CPU | 88 tok/s | 12,2 tok/s | 2,51 s | no disponible |
| iPhone 17 Pro | GPU (Metal) | 96,6 tok/s | 12,8 tok/s | 1,63 s | 5,43 GB |
| iPhone 17 Pro | CPU | 87,3 tok/s | 7,4 tok/s | 1,73 s | 1,82 GB |
| Raspberry Pi 5 | CPU, 4 hilos | 24 tok/s | 1,8 tok/s | 11,10 s | no disponible |

## Requisitos de hardware

- **VRAM/RAM**: fichero de pesos de 1,33 GB en int8. En CPU iPhone 17 Pro el pico real medido es de 1,82 GB; en GPU con activaciones fp32 y cachés KV de 32 cabezas × 128 dim a 4.096 de contexto el pico sube a 5,43 GB.
- **GPU recomendadas/no aplicables**: es un modelo diseñado para edge, no requiere A100 ni H100. Se ejecuta en Apple M4 Max (GPU y CPU), Galaxy S26 (GPU y CPU), iPhone 17 Pro (Metal) y Raspberry Pi 5 (CPU).
- **¿Cabe en consumer GPU?** No hay datos de ejecución con GPU de escritorio en la información disponible; el uso previsto es móvil/edge. En Mac con Apple Silicon y M4 Max funciona a 74 tok/s en GPU.
- **Memoria recomendada**: 2 GB para CPU en iPhone, 6 GB para GPU con contexto completo; la model card indica que un teléfono de 12 GB ejecuta las 12 firmas sin presión de memoria.
- **Opciones de despliegue**: LiteRT-LM >= 0.15 (obligatorio), disponible en Android, iOS y Linux/CPU. No está soportado en vLLM, llama.cpp, Ollama ni TGI en el formato `.litertlm` según la información disponible.
- **Latencia y throughput**: TTFT 0,26 s (M4 Max GPU) a 11,10 s (Raspberry Pi 5 CPU). Throughput de 74 tok/s (M4 Max GPU) a 1,8 tok/s (Raspberry Pi 5 CPU).
- **Nota de ingeniería**: la model card advierte que en litert-lm 0.18.0, al reutilizar un mismo Engine para dos conversaciones, el runtime reutiliza estado recurrente de la conversación anterior sin resetearlo. Se recomienda crear un Engine por conversación; el arreglo está incluido en v0.20.0, pero el modelo no se ha probado con Engine compartido en esa versión.

## Comparativa con modelos similares

No hay datos de benchmarks publicados en la información proporcionada que permitan una comparación de rendimiento numérica con modelos alternativos de tamaño similar. A continuación se ofrece una comparación cualitativa de disponibilidad y formato.

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad en runtime móvil |
|---|---|---|---|---|---|
| Zamba2-1.2B-instruct (LiteRT-LM) | 1,2B | 4.096 | `.litertlm` (int8) | Apache-2.0 | Sí (LiteRT-LM) |
| Zyphra/Zamba2-1.2B-instruct (original) | 1,2B | 4.096 | safetensors PyTorch | Apache-2.0 | No directamente; requiere conversión |
| Otros modelos ~1B en formato LiteRT-LM | no disponible | no disponible | `.litertlm` | variable | Sí, según catálogo de litert-community |

Los rendimientos exactos de cada alternativa no están disponibles en la información proporcionada, por lo que no se incluyen cifras.

## Limitaciones y advertencias

- **Fallo consistente en razonamiento numérico básico**: en todas las ejecuciones probadas falla en "¿Cuál es mayor: 0.9 o 0.11?"; conviene evitar el modelo para tareas de comparación numérica sensible.
- **Riesgo de alucinación**: no cuantificado en la información disponible, pero es un modelo de 1,2B; la model card reporta un fallo en el test compuesto de 8 ítems relativo al propio modelo fp32 de referencia, lo que indica límites en tareas de razonamiento compuesto.
- **Bug del runtime en conversaciones múltiples**: en litert-lm 0.18.0, reutilizar un Engine filtra estado recurrente entre conversaciones. Corregido en v0.20.0, pero no verificado con este modelo en esa versión; usar un Engine por conversación.
- **Idiomas**: no se documentan idiomas soportados; no se recomienda usarlo en producción multilingüe sin validar antes.
- **Memoria en GPU**: las activaciones fp32 declaradas en el fichero incrementan el consumo en GPU; la decisión de usar GPU o CPU debe pesar el rendimiento frente al pico de 5,43 GB en iPhone 17 Pro.
- **Restricciones de licencia**: Apache-2.0, permite uso comercial sin restricciones significativas, pero la model card no aclara las condiciones del modelo base más allá de la licencia heredada.
- **Sesgos**: no hay información disponible sobre sesgos evaluados.
- **Caveat de producción**: la prueba de correction "8-question sanity check" pasó de 8/8 a 7/8 en la actualización del 14-11-2026 (se corrigió un falso positivo de conteo); los resultados de GPU en iPhone 17 Pro con ese test compuesto no se han re-verificado tras la corrección.
- **Chat template**: actualizada el 21-09-2026 para aceptar la forma "content-parts" de litert-lm 0.18; pesos, tokenizador y metadatos del ejecutor son byte-idénticos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/litert-community/Zamba2-1.2B-instruct
- Modelo base Zyphra/Zamba2-1.2B-instruct: https://huggingface.co/Zyphra/Zamba2-1.2B-instruct
- Runtime LiteRT-LM (Google AI Edge): https://github.com/google-ai-edge/litert-lm
- Registro de la conversión (edge-compat): https://github.com/john-rocky/edge-compat/blob/main/cards/zamba2-1.2b-instruct-int8/CARD.md
- Issue abierto sobre reutilización de Engine: https://github.com/google-ai-edge/LiteRT-LM/issues/3165
- Commit con la corrección del bug del Engine (2026-11-03): https://github.com/google-ai-edge/LiteRT-LM/commit/e1f86b05bf8a731331622a2622440e9f93d9a9f5
- Release LiteRT-LM v0.20.0: https://github.com/google-ai-edge/LiteRT-LM/releases/tag/v0.20.0

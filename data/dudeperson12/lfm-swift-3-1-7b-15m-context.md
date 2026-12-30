# DudePerson12/LFM-Swift-3-1.7B-15M-Context

## Resumen
LFM-Swift-3-1.7B-15M-Context es un derivado post-entrenado de LiquidAI/LFM3-1.7B, publicado por el usuario DudePerson12 el 27 de diciembre de 2026. Empaqueta los pesos en el formato propietario SwiftBlood (`.sfw`, Q8 por fila con escalas fp32, 1.750.073.470 bytes) junto con un sistema de contexto "buscable" de memoria indexada orientado a corpus de hasta 15 millones de tokens y un mecanismo de control de acceso por clave (Ed25519 + SHA-256) que restringe las operaciones de reentrenamiento, exportación y modificación.

La arquitectura subyacente es la del modelo base LFM3-1.7B: un transformer híbrido triple (convoluciones cortas con compuerta, atención por ventana deslizante y atención global), 24 capas y unos 1,73 mil millones de parámetros. La ventana nativa del modelo base es de 262.144 tokens (verificada de forma fragmentada hasta 131.072 en una T4), mientras que los "15M" anunciados corresponden a un índice de recuperación externo que entrega ventanas de aproximadamente 8k tokens al modelo, no a atención nativa sobre 15M.

Su relevancia actual es experimental: es el primer lanzamiento del formato SwiftBlood con clave de entrenamiento pública (deliberadamente publicada para esta versión de demostración), e incluye el motor SwiftBlood-Open v0.7.1 embebido en el repositorio. La ausencia de descargas y el carácter de versión demo lo sitúan como un artefacto de investigación más que como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido triple (convoluciones cortas con compuerta + atención por ventana deslizante + atención global), 24 capas |
| Parametros totales | ~1,73B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Nativa del base: 262.144 tokens en configuración (131.072 probada en T4 con fragmentación). Sistema de contexto buscable: objetivo de diseño de 15M tokens con ventanas de ~8k tokens |
| Tipos de cuantizacion | Q8 (empaquetado por defecto: códigos int8 por fila + escalas fp32); el motor soporta Q4/Q5/Q6/Q8/Q16 no restringidos por clave e int8 con torchao en CUDA |
| Idiomas soportados | No disponible |
| Licencia | `other` / lfm1.0 (terminos LFM 1.0); modificaciones SwiftBlood sujetas a términos adicionales |
| Formato de pesos | `.sfw` (SwiftBlood, firmado, con config, tokenizer y plantilla de chat embebidos); también exportable a otros formatos del pipeline |

## Arquitectura y entrenamiento
El modelo parte de LiquidAI/LFM3-1.7B, un transformer híbrido de 24 capas y ~1,73B parámetros que combina capas de convolución corta con compuerta, atención local de ventana deslizante y atención global, lo que reduce el coste computacional frente a un transformer denso con atención completa. No consta el número de tokens de entrenamiento ni la composición del dataset del modelo base en la información disponible.

Sobre esa base se aplica un post-entrenamiento y portado al formato SwiftBlood: pesos empaquetados en Q8 por fila con escalas fp32, manifiesto firmado con Ed25519 y verificación SHA-256 (key_id `61923f1c8f192a00`, huella `7d7ca776...`). Las acciones de reentrenamiento SFT, full fine-tuning, preentrenamiento continuado, instrucción/currículo y LoRA requieren prueba de clave en el pipeline oficial. El sistema de contexto de 15M es una capa de recuperación: un índice de memoria empaquetado busca fragmentos relevantes con recuperación multi-lote, registro de evidencias y trazabilidad de procedencia (actualización, olvido y filtrado de envenenamiento), y presenta al modelo ventanas de unos 8k tokens. La recuperación se validó sobre un corpus sintético de 15,67M tokens con needles al 1-99% de profundidad (7/7 recall@3, primer acierto exacto, ~107 MB de RAM en las consultas), pero la respuesta de extremo a extremo del modelo sobre el corpus completo de 15M está pendiente de validación en GPU.

## Capacidades
- Generación de texto conversacional en formato de chat, con identidad declarada "Swift Mini" (prompt de sistema `You are Swift Mini.`).
- Recuperación sobre corpus largos mediante índice buscable de hasta 15M tokens de objetivo, con ventanas de contexto de ~8k tokens, evidencia enlazada y citas de procedencia.
- Recuperación multi-lote: si la primera ventana presentada no contiene la evidencia, carga más lotes y mantiene un registro de evidencias.
- Actualización, olvido y filtrado de envenenamiento dentro del índice de memoria.
- Contexto nativo largo del modelo base (configuración de 262.144 tokens; 131.072 probados en T4).
- Empaquetado firmado y verificación de integridad mediante `swiftblood inspect` y comprobación de firma en tiempo de carga.
- Reentrenamiento con clave (SFT, full fine-tuning, preentrenamiento continuado, instrucción/currículo, LoRA) a través del pipeline oficial.
- No se documentan capacidades de visión, audio, tool calling, razonamiento multi-paso con agentes ni modo de pensamiento en la información disponible.

## Casos de uso
- Preguntas y respuestas sobre documentación interna extensa: el índice de memoria permite buscar en corpus de hasta 15M tokens y presentar ventanas de 8k al modelo con citas de procedencia, adecuado para bases de conocimiento mantenidas con operaciones de actualización y olvido.
- Atención al cliente con historial de conversación largo: la ventana nativa de 262.144 tokens del base (131.072 probados en T4) permite mantener sesiones de varios turnos sin truncar el historial.
- Asistentes de búsqueda sobre normativa o contratos: la recuperación multi-lote y el registro de evidencias facilitan respuestas con trazabilidad documental, útil cuando se exige auditoría de fuentes.
- Inferencia de bajo coste en GPU de consumo: con 1,73B parámetros en Q8, el modelo cabe en una T4 (57,5 tok/s en decodificación; 5.436-5.540 tok/s de prefill a 8k), viable para despliegues pequeños o prototipos.
- Entorno de investigación para experimentos de recuperación y post-entrenamiento: al publicarse la clave de entrenamiento de esta versión, cualquier investigador puede reproducir finetuning LoRA/SFT y comparar contra el base en el mismo harness.
- Filtrado de corpus contaminados: el diseño del índice incluye filtrado de envenenamiento y gestión de olvido, aplicable a pipelines que ingieren documentos no verificados.
- Portado y experimentación con formatos firmados: útil para evaluar integridad y control de acceso de artefactos en pipelines internos de modelos.

## Benchmarks y rendimiento

| Metrica | Medido (Colab T4, batch 1, harness HF) |
|---|---|
| Decodificacion, int8 + cache estatica | 57,5 tok/s |
| Decodificacion, especulativa con copia de sufijo | 65,0 tok/s (texto tipo copia/RAG) |
| Decodificacion, baseline LFM3-1.7B Q8/int8 (mismo harness) | 16,4 tok/s |
| Prefill 8k | 5.436-5.540 tok/s |
| Prefill 8k, baseline stock | 3.574 tok/s |
| Arranque/validacion+inspeccion en caliente | ~1,05-1,94 s |
| Perplejidad (conjunto de evaluacion) | base 6,20; post-entrenado 5,91; Q8 5,90 |
| Recuperacion, corpus sintetico de 15,67M tokens | 7/7 recall@3, primer acierto exacto, ~107 MB RAM de consulta |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 1,75 GB para los pesos Q8 en `.sfw`, más la memoria del contexto activo (la ventana presentada es de unos 8k tokens en el modo de contexto buscable); la ventana nativa de 131.072-262.144 tokens exige mucha más memoria, hasta el punto de que 262.144 provoca OOM en una T4.
- GPU recomendadas: T4 (mediciones oficiales), cualquier GPU con más de 2 GB de VRAM para el modo Q8 con ventanas cortas; para contexto nativo muy largo se requiere VRAM considerablemente superior.
- GPU de consumo: cabe en tarjetas con 4 GB o más (p. ej. RTX 3050/3060/4060) para Q8 con ventanas de 8k; no se han medido velocidades en estas GPUs.
- Opciones de despliegue: motor SwiftBlood-Open v0.7.1 embebido en el repo (`pip install "./engine/python[hf]"`), backend HF con `device="auto"` o `"cuda"`, `static_cache=True` e `int8=True` (torchao). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks (T4, batch 1). La especulación con copia de sufijo solo es aplicable a texto de tipo copia/RAG.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| LFM-Swift-3-1.7B-15M-Context | ~1,73B | 262.144 nativos (131.072 probados); índice buscable de 15M | lfm1.0 / SwiftBlood | HF, formato `.sfw`, 0 descargas |
| LiquidAI/LFM3-1.7B | ~1,73B | 262.144 | LFM 1.0 | Disponible en HF; base de este modelo |
| Qwen3-1.7B | ~1,7B | No disponible | Licencia propia (familia Qwen) | Ampliamente disponible en HF |
| Llama-3.2-1B | ~1,23B | No disponible | Licencia Llama | Ampliamente disponible en HF |

No se dispone de datos comparativos de benchmarks estándar para establecer comparaciones de rendimiento entre estos modelos.

## Limitaciones y advertencias
- Los "15M Context" no son atención nativa de 15M tokens: la respuesta de extremo a extremo sobre un corpus completo de 15M está pendiente de validación en GPU. La única prueba publicada es de recuperación sobre corpus sintético.
- La clave de fine-tuning de esta versión es pública por diseño; cualquiera puede reentrenar, exportar y modificar el modelo con ella, y no puede revocarse en copias ya descargadas.
- El gating de clave no es DRM: el autor reconoce que los pesos legibles en cliente pueden modificarse fuera del pipeline oficial.
- La licencia combina `lfm1.0` con términos de modificación SwiftBlood; la abliteración, la eliminación de rechazos y las acciones equivalentes requieren clave en el pipeline oficial y están restringidas en los términos. Revisar términos antes de uso comercial.
- Riesgo de alucinación inherente a un modelo de 1,7B; en el modo de contexto buscable, una recuperación fallida o una ventana que no contiene la evidencia puede producir respuestas incorrectas pese al registro de evidencias.
- Idiomas soportados no declarados; no se garantiza calidad en castellano.
- Formatos de herramientas y ecosistema limitados: no hay soporte documentado para vLLM, llama.cpp ni Ollama, solo el motor SwiftBlood-Open y el backend HF.
- Modelo experimental con 0 descargas y 1 like; sin evaluación por terceros.

## Enlaces
- Hugging Face: https://huggingface.co/DudePerson12/LFM-Swift-3-1.7B-15M-Context
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Repositorio del motor SwiftBlood-Open: https://github.com/virusdeflect21/SwiftBlood-Open
- README del motor embebido en el repo: https://huggingface.co/DudePerson12/LFM-Swift-3-1.7B-15M-Context/tree/main/engine/README.md
- Licencia LFM 1.0: archivo `LICENSE` del repositorio; información de la licencia en la model card.

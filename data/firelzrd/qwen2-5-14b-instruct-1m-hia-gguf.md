# firelzrd/Qwen2.5-14B-Instruct-1M-HIA-GGUF

## Resumen
Qwen2.5-14B-Instruct-1M-HIA-GGUF es una redistribución en formato GGUF del modelo Qwen2.5-14B-Instruct-1M de Alibaba Qwen, cuantizado en IQ4_NL y publicado por el usuario firelzrd para su uso con HIA (Hierarchical Indexed Attention), una técnica de atención dispersa sin entrenamiento que acelera la inferencia en contextos largos. El modelo base es un transformer de 14.770.033.664 parámetros con una ventana de contexto nativa de 1 millón de tokens y ajuste por instrucciones.

La relevancia de esta ficha reside en que HIA no modifica los pesos: la aceleración se implementa en el motor llama.cpp (rama hia-llama del repositorio hiattn) y el archivo IQ4_NL es una copia exacta del publicado por bartowski. En un llama.cpp convencional el modelo funciona con atención completa. Con HIA activado y decodificación de caché KV a q8_0, la generación a 131k tokens alcanza 33,0 tokens/s en GPU única (RTX 3090), frente a 14,5 tokens/s con atención completa en dos GPU, y a 256k mantiene 28,7 tokens/s donde la atención completa ya no cabe en memoria.

El objetivo es facilitar despliegues de contexto largo (hasta 262.144 tokens en la configuración documentada) en GPU de consumo o de gama media, sin reentrenamiento y manteniendo la licencia Apache 2.0 del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con atención completa (Qwen2.5); HIA es una atención dispersa jerárquica aplicada en el motor, no en los pesos |
| Parametros totales | 14.770.033.664 (14,77 mil millones) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 1.048.576 tokens nativos (1M); configuración documentada con HIA: 262.144 tokens (`-c 262144`) |
| Tipos de cuantizacion | IQ4_NL (archivo GGUF IQ4_NL); caché KV en q8_0 en la configuración recomendada; el motor soporta decodificación de KV a q8_0/f16 |
| Idiomas soportados | Inglés (etiqueta `en` en la model card); el modelo base Qwen2.5 tiene capacidades multilingües, pero esta ficha solo acredita inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento
El modelo subyacente es Qwen2.5-14B-Instruct-1M, un transformer denso de 14,77 mil millones de parámetros ajustado por instrucciones y ampliado a 1M de tokens de contexto. Esta publicación no entrena ni modifica los pesos: `Qwen2.5-14B-Instruct-1M-IQ4_NL.gguf` es una copia exacta de la revisión `f9f8282` del repositorio `bartowski/Qwen2.5-14B-Instruct-1M-GGUF`, por lo que los datos de entrenamiento, el proceso de ajuste (SFT y preferencias) y el número de tokens de entrenamiento corresponden al modelo original de Qwen y no se detallan en la model card disponible.

La innovación técnica es HIA (Hierarchical Indexed Attention), una atención dispersa jerárquica sin entrenamiento que indexa el contexto en planos y grupos (`HIATTN_PLANES`, `HIATTN_READ_GROUPS`, `HIATTN_ALIKE`, `HIATTN_SUBS`) para reducir el coste computacional de la atención a medida que crece el contexto. Se activa mediante variables de entorno en la rama `hia-llama` de llama.cpp y requiere `-np 1` (un único texto en caché) junto con Flash Attention (`-fa on`). En la evaluación con 256k tokens, HIA y atención completa encontraron ambos 118 de 120 códigos ocultos, con un consumo de 23,6 GB de VRAM y unos 12 GB de RAM en HIA.

## Capacidades
- Generación de texto conversacional multi-turno con ventana de hasta 1M de tokens nativos (262.144 tokens en la configuración HIA documentada).
- Ajuste por instrucciones (modelo `Instruct`), orientado a seguir instrucciones complejas.
- Razonamiento de contexto largo: recuperación de información oculta y seguimiento de dependencias a larga distancia, validado con la prueba de los 120 códigos ocultos (118 encontrados a 256k).
- Generación de código y matemáticas: capacidades heredadas de Qwen2.5-14B-Instruct-1M; no se aportan métricas en esta ficha.
- Capacidades multilingües: la model card solo etiqueta inglés; no se documenta el rendimiento en otros idiomas para este empaquetado.
- Compatibilidad con `llama-server` y endpoints compatibles (etiqueta `endpoints_compatible`).
- No se documenta soporte específico de tool calling, agentes, visión o modo de razonamiento en la información disponible para esta publicación.

## Casos de uso
- Análisis de repositorios completos: cargar cientos de miles de tokens de código en una única ventana y formular preguntas de arquitectura o refactorización. HIA mantiene la velocidad de generación por encima de 28 tokens/s a 256k en una RTX 3090, lo que hace viable la exploración interactiva.
- Revisión de contratos y documentación legal extensa: el modelo puede razonar sobre documentos de cientos de páginas en una sola pasada, evitando pipelines de chunking y recuperación. La prueba de los 120 códigos ocultos indica que la atención dispersa conserva la capacidad de recuperar información distribuida en el contexto.
- Asistentes sobre bases de conocimiento internas: indexar manuales técnicos, RFCs o wikis completas en el contexto y responder consultas multi-turno con hasta 262.144 tokens en una sola GPU, reduciendo la necesidad de RAG.
- Análisis de trazas y logs largos: procesar ficheros de log de cientos de miles de tokens para localizar correlaciones entre eventos, con generación a 28,7 tokens/s a 256k.
- Evaluación de agentes y flujos multi-paso sobre contexto acumulado: mantener el historial completo de una tarea larga sin truncar, aunque esta publicación no documenta integración con herramientas; el uso sería como generador base en el bucle del agente.
- Despliegue en GPU de consumo: cuantización IQ4_NL de 8,5 GB de repo y 23,6 GB de VRAM a 256k con caché KV en q8_0, lo que permite ejecutar contexto largo en hardware de gama alta de consumo (RTX 3090) en lugar de requerir dos GPU como la atención completa.
- Investigación sobre atención dispersa: comparar la calidad y el rendimiento de HIA frente a atención completa variando los hiperparámetros `HIATTN_PP`, `HIATTN_REST`, `HIATTN_ALIKE` y `HIATTN_SUBS`.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor sí publica mediciones de generación en tokens/s en RTX 3090:

| Contexto | Atención completa, q8_0 | Atención completa, f16 | HIA, q8_0 |
|---|---|---|---|
| 65k | 25,7 (2 GPU) | 38,1 (2 GPU) | 34,6 |
| 131k | 14,5 (2 GPU) | 24,5 (2 GPU) | 33,0 |
| 256k | 7,0 (2 GPU) | no cabe en memoria | 28,7 |

Prueba de recuperación a 256k: HIA y atención completa encontraron 118 de 120 códigos ocultos. HIA consumió 23,6 GB de VRAM y unos 12 GB de RAM.

## Requisitos de hardware
- VRAM estimada: el archivo GGUF IQ4_NL ocupa parte de los 8,5 GB del repositorio; con contexto de 262.144 tokens y caché KV en q8_0, HIA midió 23,6 GB de VRAM en RTX 3090.
- RAM: unos 12 GB de RAM del sistema en la configuración de 256k con HIA.
- GPU recomendadas: RTX 3090 (hardware donde se hicieron las mediciones). Con atención completa a 256k no cabe en una RTX 3090 y requirió dos GPU; a 131k, atención completa necesita dos GPU, mientras HIA funciona en una.
- GPU de consumo: sí cabe en RTX 3090; el modelo base cuantizado en IQ4_NL es de aproximadamente 8-9 GB, por lo que contextos cortos podrían caber en GPU de 12-16 GB, aunque no hay mediciones para esos tamaños.
- Soporte de plataformas: NVIDIA (CUDA) y AMD (HIP) en la rama hia-llama de llama.cpp; en AMD, HIA solo se midió con Qwen2.5-7B-Instruct-1M, no con este modelo de 14B.
- Opciones de despliegue: llama.cpp (rama `hia-llama` de `firelzrd/hiattn`) con `llama-server`; en un llama.cpp sin HIA funciona con atención completa como un GGUF estándar (compatible con Ollama, llama.cpp upstream y TGI en la medida en que acepten GGUF).
- Latencia y throughput: 34,6 tokens/s a 65k, 33,0 a 131k y 28,7 a 256k con HIA y q8_0 en una RTX 3090, según mediciones del autor.
- Restricción de configuración: `-np 1` obligatorio (un solo texto en caché), `-fa on` para Flash Attention y caché KV en q8_0 en la configuración documentada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| firelzrd/Qwen2.5-14B-Instruct-1M-HIA-GGUF | 14,77B | 1M nativo; 262.144 en la configuración HIA | 28,7 tok/s a 256k con HIA en una RTX 3090 | Apache 2.0 | GGUF en Hugging Face; requiere llama.cpp con HIA para las ventajas |
| bartowski/Qwen2.5-14B-Instruct-1M-GGUF (origen de los pesos) | 14,77B | 1M nativo | Atención completa; 7,0 tok/s a 256k con q8_0 en 2 GPU | Apache 2.0 | Múltiples cuantizaciones GGUF; sin aceleración dispersa |
| Qwen/Qwen2.5-14B-Instruct-1M (original) | 14,77B | 1M nativo | Pesos originales safetensors; requiere motores con atención lineal/FlashAttention | Apache 2.0 | Hugging Face, vLLM, TGI |
| firelzrd/Qwen2.5-7B-Instruct-1M-HIA-GGUF (hermano menor, según la model card) | 7,6B aprox. | 1M nativo | Medido por el autor en AMD; menor coste de memoria | Apache 2.0 | GGUF en la misma cuenta de autor |

## Limitaciones y advertencias
- El modelo solo está etiquetado para inglés; no se documenta rendimiento multilingüe en esta publicación, aunque el modelo base Qwen2.5 sea multilingüe.
- HIA es una atención dispersa: aunque la prueba de recuperación a 256k muestra 118/120, no hay evaluación exhaustiva de degradación de calidad en otras tareas de contexto largo.
- Riesgo de alucinación: inherente a modelos generativos de esta familia; no hay datos específicos de este empaquetado.
- HIA requiere la rama `hia-llama` del repositorio del autor; en llama.cpp estándar el modelo funciona pero sin las mejoras de throughput en contexto largo.
- Requisito `-np 1`: no admite batching de varios textos simultáneos en caché, lo que limita su uso en servidores con alta concurrencia.
- En AMD (HIP) la técnica solo se ha medido con el modelo de 7B, por lo que el rendimiento en AMD para este 14B no está verificado.
- La licencia Apache 2.0 del modelo original cubre los pesos; el código de HIA en `firelzrd/hiattn` debe verificarse por separado antes de uso comercial.
- El repositorio tiene 699 descargas y 0 likes, con creación el 20 de diciembre de 2026: es una publicación muy reciente con poca validación comunitaria.
- Sin soporte documentado de tool calling, visión o modo de razonamiento explícito para este empaquetado.

## Enlaces
- Hugging Face: https://huggingface.co/firelzrd/Qwen2.5-14B-Instruct-1M-HIA-GGUF
- Repositorio de código hiattn: https://github.com/firelzrd/hiattn
- Rama hia-llama: https://github.com/firelzrd/hiattn/tree/hia-llama
- Documentación de configuración de HIA: https://github.com/firelzrd/hiattn/blob/hia-llama/docs/hiattn.md
- Paper (inglés): https://github.com/firelzrd/hiattn/releases/latest/download/hia_en.pdf
- Paper (japonés): https://github.com/firelzrd/hiattn/releases/latest/download/hia_ja.pdf
- Modelo original: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct-1M
- GGUF de origen (bartowski): https://huggingface.co/bartowski/Qwen2.5-14B-Instruct-1M-GGUF

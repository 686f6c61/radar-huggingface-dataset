# mosesman/DeepSeek-V4.1-Flash-1017-Distill-Qwen-9B-Abliterated-NF4-onw

## Resumen

DeepSeek-V4.1-Flash-1017-Distill-Qwen-9B-Abliterated-NF4-onw es un paquete de inferencia derivado del checkpoint abliterado `mosesman/DeepSeek-V4.1-Flash-1017-Distill-Qwen-9B-Abliterated`, publicado por el usuario mosesman. No se trata de un modelo entrenado desde cero ni de un checkpoint estándar de Transformers: es una conversión al formato propietario `onw` (OpenVINO) con cuantización NF4, orientada a ejecución sobre la NPU Intel Lunar Lake (arquitectura NPU4000). El nombre sugiere una destilación de un hipotético DeepSeek V4.1 Flash sobre una base Qwen 9B, aunque la model card no documenta el proceso de destilación original.

El paquete incluye grafos XML segmentados para tamaños de secuencia 1, 4, 16 y 64, una torre de visión en INT8, tabla de embeddings INT4 con grupo 32 y artefactos MTP (multi-token prediction) en Q8 para decodificación especulativa. La arquitectura declarada en `engine.json` es `qwen3_5`, con `T = 1024` y requisito `needs = nf4`. El tamaño total del repositorio es de 5,54 GiB repartidos en 45 ficheros.

La relevancia de este paquete es acotada: demuestra un flujo de conversión y empaquetado para aceleradores Intel, con validación estructural y pruebas de humo en CPU, pero no aporta benchmarks de razonamiento o código más allá de un subconjunto MMLU de 228 preguntas medido sobre el checkpoint padre. La abliteración reduce el comportamiento de rechazo, lo que introduce riesgos de seguridad explícitamente advertidos por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5 (transformer denso con torre de visión y MTP), según `engine.json` |
| Parametros totales | no disponible (nombre sugiere 9B, no confirmado en la model card) |
| Parametros activos | no aplica (no se declara MoE) |
| Longitud de contexto | T = 1024 (declarado en `engine.json`); tamaños de secuencia soportados: 1, 4, 16, 64 |
| Tipos de cuantizacion | NF4 en pesos principales, INT4 grupo 32 en embeddings, INT8 en torre de visión, Q8 en artefactos MTP |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | grafos XML de OpenVINO + bins compactados (`onw`), no safetensors ni GGUF |
| Tamano del paquete | 5.945.277.860 bytes (5,54 GiB), 45 ficheros |
| Runtime requerido | `onw==3.8.0`, OpenVINO 2026.5.0b1 |
| Modelo base | mosesman/DeepSeek-V4.1-Flash-1017-Distill-Qwen-9B-Abliterated |

## Arquitectura y entrenamiento

La model card no documenta el entrenamiento del modelo original. Lo que sí describe es el proceso de conversión: se partió del checkpoint HF abliterado con MTP intacto y se ejecutó `onw convert 1017-hf-heretic 1017-heretic-nf4-onw --sizes 1,4,16,64 --fmt nf4 --compact` bajo `onw==3.8.0`, OpenVINO `2026.5.0b1`, `torch==2.15.0+cpu`, `transformers==5.5.4` y `nncf==3.5.0` sobre un host Linux sin NPU física. El paso `compact` redujo los pesos de segmento de aproximadamente 12,95 GB a 3,24 GB mediante compartición y deduplicación entre variantes de grafo; la tabla de embeddings pasó de 0,95 GB a 0,53 GB y la torre de visión de 0,85 GB a 0,43 GB.

El paquete contiene 20 grafos XML de segmento principal distribuidos entre los tamaños de secuencia 1, 4, 16 y 64, con 800 nodos constantes NF4 en los grafos principales y cero nodos INT4 inesperados. Se conservan los 15 tensores MTP del checkpoint padre de forma bit a bit, lo que habilita decodificación especulativa mediante borradores MTP (`mtp_S16.xml`, `mtp_head_S1.xml`, `mtp_norm.npy`, `mtp_vocab.npy`). La abliteración del checkpoint padre se midió con 5 rechazos sobre 100 y una divergencia KL de 0,03237224370241165.

## Capacidades

- Generación de texto en inglés, verificada en pruebas de humo con prompts de tipo STEM y conversacionales.
- Razonamiento básico: respondió correctamente a una petición de explicar la búsqueda binaria en una frase.
- Visión: la torre INT8 procesó una imagen sintética con círculo azul sobre fondo rojo e identificó ambos colores correctamente.
- Decodificación especulativa mediante MTP en Q8, con enrutado `[4, 64]` previsto en sistemas NPU4000.
- Comportamiento cooperativo en prompts benignos propensos a rechazo (por ejemplo, quedarse fuera de casa), respondiendo con sugerencias seguras y legales.
- Ejecución vía API compatible con OpenAI a través de `onw serve`.
- Soporte de chat template, tokenizer, processor y preprocessor idénticos byte a byte al checkpoint HF.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso ni multilingüismo más allá de lo anterior.

## Casos de uso

- Despliegue en portátiles con Intel Lunar Lake: el paquete está empaquetado específicamente para NPU4000, de modo que un portátil con esa plataforma puede ejecutar inferencia local sin GPU dedicada, usando el enrutado `[4, 64]` con borradores MTP.
- Asistente conversacional de baja latencia en local: la decodificación especulativa MTP y los grafos segmentados por tamaño de secuencia permiten servir respuestas cortas con menor coste por token en hardware Intel.
- Procesamiento de imágenes sencillas en el borde: la torre de visión INT8 (0,43 GB tras compactado) permite clasificar o describir imágenes básicas en un dispositivo sin acelerador gráfico.
- Pruebas de integración de pipelines OpenVINO: el paquete sirve como referencia para validar `onw serve`, la API compatible con OpenAI y la carga de grafos compactados en entornos CI.
- Investigación sobre abliteración: al conservar el checkpoint padre y medir rechazos y KL, permite estudiar el efecto de la abliteración sobre capacidades y alineamiento en un modelo destilado de 9B.
- Evaluación de decodificación especulativa MTP: los artefactos Q8 permiten medir tasas de aceptación de borradores en distintos tamaños de secuencia y compararlas con decodificación autoregresiva estándar.
- Prototipado de asistentes con filtrado de contenido: dado el aviso de seguridad del autor, encaja en entornos controlados donde se añadan capas de moderación y revisión humana.

## Benchmarks y rendimiento

La model card solo aporta una evaluación del checkpoint padre sobre un subconjunto determinista de 228 preguntas de MMLU, ejecutado en una Tesla T4 con ajustes NF4 idénticos:

| Modelo | Precision en subconjunto MMLU |
|---|---:|
| Checkpoint convertido original | 175/228 = 76,75 % |
| Checkpoint abliterado | 174/228 = 76,32 % |

La diferencia es de 1 pregunta (0,44 puntos porcentuales), con una coincidencia de predicciones del 95,2 %. El autor lo presenta como evidencia de preservación amplia de capacidades, no como benchmark completo de razonamiento o código. No se han publicado resultados de HumanEval, GSM8K ni otros benchmarks estándar en la información disponible. La velocidad de decodificación medida en CPU fue de aproximadamente 2,1 tokens/s, valor no representativo del rendimiento en NPU.

## Requisitos de hardware

- VRAM o memoria unificada: el paquete completo ocupa 5,54 GiB en disco; en ejecución, los pesos compactados de segmento suman unos 3,24 GB, más embeddings (0,53 GB), visión (0,43 GB) y artefactos MTP Q8, por lo que se estima un consumo de memoria en el rango de 5 a 6 GB, aunque no se documenta una cifra medida.
- GPU recomendadas: no se documentan; la validación se hizo en CPU y el destino es la NPU Intel Lunar Lake (NPU4000).
- Compatibilidad con GPU de consumo: no confirmada; el formato `onw` no es un checkpoint de Transformers estándar y no se puede cargar directamente con llama.cpp, vLLM u Ollama.
- Opciones de despliegue: `onw serve` con `onw==3.8.0` y OpenVINO 2026.5.0b1; se requiere el kit opcional `onw` para NPU y los drivers y runtime de NPU4000.
- Latencia y throughput: solo se midió 2,1 tokens/s en CPU en la VM de conversión; no hay mediciones en NPU física, por lo que el rendimiento real en Lunar Lake no está disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este paquete (DeepSeek-V4.1-Flash-1017-Distill-Qwen-9B-Abliterated-NF4-onw) | no disponible (nombre sugiere 9B) | T = 1024, secuencias 1/4/16/64 | `onw` / OpenVINO NF4 | no disponible | Hugging Face, 0 descargas |
| mosesman/DeepSeek-V4.1-Flash-1017-Distill-Qwen-9B-Abliterated (padre) | no disponible (nombre sugiere 9B) | no disponible | safetensors HF | no disponible | Hugging Face |
| ryugyosoft/Qwen3.5-9B-nf4-onw (referencia de layout) | 9B (por nombre) | no disponible | `onw` / OpenVINO NF4 | no disponible | Hugging Face |

La comparación con alternativas de la misma categoría (modelos densos de ~9B en formato estándar) no está disponible en la información proporcionada, ya que no se aportan datos de parámetros, contexto ni rendimiento de esos modelos.

## Limitaciones y advertencias

- La abliteración reduce el comportamiento de rechazo: el autor advierte que el modelo puede producir salidas dañinas, incorrectas, ilegales o que invaden la privacidad, y que solo debe usarse en entornos controlados con revisión, filtrado, monitorización y controles de cumplimiento.
- El editor no afirma que el modelo sea seguro para producción ni para despliegue de propósito general.
- No se validó en una NPU Intel Lunar Lake física: no hay mediciones reales de throughput, latencia, uso de memoria ni tasas de aceptación MTP en NPU4000.
- Las pruebas de humo en CPU son lentas (unos 2,1 tokens/s) y no representativas del rendimiento objetivo.
- Las métricas estrictas de rechazo y KL de Heretic se midieron sobre el checkpoint padre antes de la cuantización NF4 final; el paquete final solo se verificó por muestreo, no con la evaluación completa de rechazos.
- El contexto declarado es T = 1024, muy inferior al de modelos contemporáneos, y los grafos solo cubren secuencias de 1, 4, 16 y 64 tokens.
- El formato `onw` no es un checkpoint de Transformers: no se puede cargar con `from_pretrained`, llama.cpp, vLLM ni Ollama, lo que limita la portabilidad.
- No se especifican licencia ni idiomas soportados, lo que impide evaluar restricciones de uso comercial.
- El repositorio no tiene descargas ni likes, y el autor no documenta el proceso de destilación ni el entrenamiento del modelo base.
- La model card está truncada en la sección de limitaciones, por lo que puede haber advertencias adicionales no recogidas aquí.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mosesman/DeepSeek-V4.1-Flash-1017-Distill-Qwen-9B-Abliterated-NF4-onw
- Checkpoint padre: https://huggingface.co/mosesman/DeepSeek-V4.1-Flash-1017-Distill-Qwen-9B-Abliterated
- Repositorio `onw`: https://github.com/ryugyosoft/onw
- Referencia de layout: https://huggingface.co/ryugyosoft/Qwen3.5-9B-nf4-onw

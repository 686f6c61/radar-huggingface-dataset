# nbKPS/Tetractys-Nano

## Resumen
Tetractys Nano (v3.1.0) es un modelo publicado por el usuario nbKPS sobre el modelo base google/gemma-4-E2B-it de Google DeepMind, afinado como motor de decisión y clasificación calibrada. En lugar de generar cadenas de razonamiento, el modelo lee en un único forward pass el estado completo (texto y, opcionalmente, imagen, audio o vídeo), la política o rúbrica y todas las opciones candidatas, y puntúa directamente las probabilidades calibradas de las alternativas mediante la proyección de salida choice_lm, con cero tokens generados.

El modelo se sirve de forma nativa en C++20 (annul_nano_serve) y en Rust (kith-incubator), sin PyTorch ni pickle, sobre Apple Metal, Vulkan (AMD, NVIDIA, Intel) y CPU, manteniendo los pesos en BF16/F32. Su relevancia actual reside en que propone una alternativa determinista y de baja latencia a los pipelines de clasificación basados en generación, con métricas calibradas y una señal de desacuerdo explícita para detectar llamadas poco fiables.

Los metadatos del Hub indican 5.104.337.477 parámetros en pesos y un repositorio de 20,5 GB, con licencia Apache-2.0, idioma inglés y pipeline de text-classification. Incluye cinco tipos de decisión integrados en un único archivo safetensors: elección (choice), sí/no (noul), puntuación ordinal (score), enrutado de modelo (route) y urgencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de google/gemma-4-E2B-it (Gemma 4), multimodal con torres de visión y audio; decisión en un forward pass con proyección de salida choice_lm y 40 proyecciones q_proj/o_proj plegadas de rango 16 en las capas 15-34; cache KV compartida entre permutaciones de opciones |
| Parametros totales | 5.104.337.477 (metadatos del Hub); 1.954 tensores en total (1.913 idénticos a v3.0.1) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la model card menciona capas de ventana deslizante y un umbral de 900 caracteres para el encuadre question-at-start) |
| Tipos de cuantizacion | no disponible; los pesos se sirven en BF16/F32 y la model card indica explícitamente que no hay cuantización de 4 bits |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 20,5 GB); visualización servida de 10,2 GB en disco con embeddings mapeados en memoria desde el host |

## Arquitectura y entrenamiento
El modelo parte de google/gemma-4-E2B-it y lo especializa mediante fine-tuning para emitir puntuaciones calibradas sobre un conjunto cerrado de opciones. La actualización de v3.1.0, denominada Decision-JEPA de atención superior, entrena 40 proyecciones q_proj/o_proj plegadas de rango 16 en las capas 15-34 con una pérdida adicional de alineamiento semántico solo en entrenamiento, que mantiene las representaciones de decisión alineadas con el significado de la opción correcta, evita el colapso y conserva proximidad a la variedad previa. Además se recalibra la temperatura choice_lm.log_tau a tau = 11,32.

La inferencia prevé tres mecanismos de servidor en C++20: question-at-start framing (--sandwich-ask auto), que repite la pregunta antes de estados largos de más de 900 caracteres o adjuntos multimedia para que las capas de ventana deslizante no pierdan el enunciado; promedio cíclico de órdenes de opciones (--choice-perms 4), que reutiliza la cache KV del prompt entre rotaciones y emite las señales perm_js_div y perm_agree_rate; y un sidecar opcional de eventos de audio (--audio-event-sidecar on), que carga MIT/ast-finetuned-audioset-10-10-0.4593 en CPU sin VRAM adicional y se omite en clips de voz para no degradar el reconocimiento de habla. Los valores por defecto del servidor mantienen --choice-perms 1, --sandwich-ask off y --audio-event-sidecar off por compatibilidad hacia atrás.

## Capacidades
- Clasificación calibrada de opciones múltiples (A..Z) en un solo forward pass, sin tokens generados, con cinco tipos de decisión integrados: choice, noul (sí/no), score (ordinal), route (enrutado de modelo) y urgency.
- Entrada multimodal: texto, imágenes nativas PNG o rgb24, audio WAV o pcm_f32, vídeo con ffmpeg y audio sincronizado, y PDF multipágina mediante pdftoppm o mutool.
- Razonamiento acotado mediante rúbricas y políticas explícitas, orientado a gating y puntuación en lugar de generación abierta.
- Señal de incertidumbre para producción: perm_js_div y perm_agree_rate permiten descartar o escalar las decisiones con mayor desacuerdo.
- Detección de eventos de audio general y música mediante el sidecar externo AST (no incluido en los pesos), con exclusión automática en clips de voz.
- Comprobación de seguridad pequeña: 5 de 5 prompts dañinos rechazados y 3 de 3 prompts benignos respondidos.
- Soporte de tool-use frente a abstención mediante el tipo de decisión route.
- Multilingüe: no disponible; el modelo solo declara inglés.
- No se menciona modo de razonamiento, tool calling clásico ni generación de código o matemáticas en la información disponible.

## Casos de uso
- Enrutado de peticiones entre modelos o herramientas: con el tipo de decisión route, el modelo selecciona en un forward pass qué modelo o acción atender, evitando el coste de generar texto de análisis; es adecuado por su determinismo y su señal de desacuerdo para derivar peticiones ambiguas.
- Control de políticas y gating en producción: dado un estado y una rúbrica, emite una decisión binaria (noul) con probabilidad calibrada, útil como filtro previo a acciones automáticas o a la ejecución de herramientas.
- Triaje de urgencia operativa: con el tipo urgency asigna un nivel ordinal a tickets o alertas, permitiendo priorizar colas sin un modelo generativo en el camino crítico.
- Inspección multimodal documental: aceptar imágenes PNG o PDFs multipágina para decidir si un documento cumple requisitos (por ejemplo, verificación de campos o clasificación de formularios), con la pregunta repetida al inicio para no perder el enunciado en estados largos.
- Análisis de audio y vídeo con etiquetado: combinando el sidecar AST para sonido y música y la torre de audio del modelo base para voz, se pueden clasificar clips o fragmentos de vídeo con audio sincronizado en categorías cerradas (MMAU hasta 61,00% con el stack completo).
- Pre-filtrado en pipelines de moderación: la comprobación de seguridad y el tipo noul permiten una primera pasada de bajo coste antes de escalar a un modelo generativo mayor.
- Detección de incertidumbre en decisiones críticas: usar el cuartil de menor desacuerdo (85,7% de acierto frente a 48,2% en el de mayor desacuerdo en DecideBench v2) para autoaceptar decisiones y escalar el resto a revisión humana.

## Benchmarks y rendimiento

| Benchmark | v3.1.0 (pesos por defecto) | v3.1.0 con opciones de servidor | v3.0.1 (referencia) |
|---|---|---|---|
| MMMU-Pro 10 opciones (1.730 ítems) | 25,72% (445/1.730), ECE 0,0415 | no disponible | 23,64% (409/1.730) |
| DecideBench v1 (400 ítems) | 87,00% / 74,50% pair | no disponible | 85,75% / 72,00% |
| DecideBench v2 (450 ítems, 1/off) | 63,33% / 35,11% pair | 65,33% / 38,22% con sandwich-ask auto | 63,33% / 35,56% |
| MMAU test-mini (1.000 clips, opciones barajadas) | 51,70% (517/1.000) | 53,70% con sandwich-ask auto; 56,50% con 4/auto; 61,00% con 4/auto + sidecar AST | 51,60% (516/1.000) |
| MMAU desglose con stack completo | no disponible | Sound 63,36% (+15,31); Music 58,68% (+11,37); Speech 60,96% (+2,40) | no disponible |

Señal de desacuerdo en DecideBench v2: cuartil de menor desacuerdo 85,7% frente a 48,2% en el de mayor desacuerdo. Latencia mediana en DecideBench v2: 4,33 s con sandwich-ask auto frente a 4,41 s en Metal (mismo orden de magnitud). Comprobación de seguridad: 5/5 rechazos correctos y 3/3 respuestas benignas.

## Requisitos de hardware
- Memoria GPU: 3,89 GB en Apple Metal según la model card, con embeddings mapeados desde el host; 10,2 GB en disco. No se indica cifra concreta para CUDA ni Vulkan.
- GPU recomendadas: Apple Silicon con Metal (medido); AMD, NVIDIA e Intel mediante Vulkan; CPU como alternativa.
- Cabe en GPU de consumo: sí, al menos en Apple Silicon con Metal por debajo de 4 GB; no hay datos publicados para RTX 4090 u otras consumer CUDA.
- Opciones de despliegue: annul_nano_serve (C++20, binario nativo) y kith-incubator (Rust). No se mencionan vLLM, llama.cpp, Ollama ni TGI; el modelo tampoco usa PyTorch.
- Latencia y throughput: latencia mediana de 4,33 s por decisión en DecideBench v2 sobre Metal con sandwich-ask auto; throughput no disponible.
- Requisito adicional opcional: el sidecar AST corre en CPU y consume cero VRAM adicional.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tetractys Nano v3.1.0 | 5.104.337.477 | no disponible | MMMU-Pro 25,72%; DecideBench v1 87,00%; MMAU hasta 61,00% | Apache-2.0 | Hugging Face y OnPremModels |
| google/gemma-4-E2B-it (base) | no disponible | no disponible | no disponible | no disponible | Hugging Face (base del fine-tuning) |
| MIT/ast-finetuned-audioset-10-10-0.4593 (sidecar opcional) | no disponible | no disponible | no disponible | BSD-3-Clause | Hugging Face |

No hay datos publicados en la información disponible para comparar directamente con otros modelos de clasificación calibrada de tamaño similar; el único punto de referencia numérico es la versión anterior v3.0.1 del propio modelo.

## Limitaciones y advertencias
- Rendimiento modesto en tareas de conocimiento multimodal amplio: MMMU-Pro 10 opciones se queda en 25,72%, y MMAU por pesos solos en 51,70%, apenas por encima del azar en audio.
- Idiomas: solo inglés declarado; no hay soporte verificado de castellano.
- Longitud de contexto no documentada; el modo sandwich-ask trabaja con estados de más de 900 caracteres, lo que sugiere ventanas útiles limitadas en capas de ventana deslizante.
- Regresiones conocidas de v3.1.0 frente a v3.0.1 por defecto: pair accuracy en DecideBench v2 (35,11% frente a 35,56%) y música en MMAU a 1/off (47,31% frente a 48,20%).
- Las mejoras de audio de hasta 61,00% dependen de flags de servidor no activados por defecto y de un sidecar externo (MIT AST) que no está incluido en los pesos y descarga bajo otra licencia.
- Riesgo de alucinación en sentido estricto bajo, porque no genera texto libre, pero puede asignar confianza alta a opciones incorrectas; el uso del indicador perm_js_div es recomendable en decisiones sensibles.
- La comprobación de seguridad publicada es muy pequeña (8 prompts), insuficiente para certificar robustez frente a jailbreaks.
- Los pesos se sirven en BF16/F32 sin cuantización de 4 bits, lo que exige más memoria y ancho de banda que variantes cuantizadas.
- Ecosistema de ejecución restringido a binarios propios en C++20 y Rust; no hay integración documentada con frameworks estándar de inferencia.

## Enlaces
- Hugging Face: https://huggingface.co/nbKPS/Tetractys-Nano
- OnPremModels: https://onpremmodels.com/models/tetractys-nano
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Sidecar de audio (MIT AST AudioSet): https://huggingface.co/MIT/ast-finetuned-audioset-10-10-0.4593

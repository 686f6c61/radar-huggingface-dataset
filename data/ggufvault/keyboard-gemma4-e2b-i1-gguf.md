# ggufvault/keyboard-gemma4-e2b-i1-GGUF

## Resumen
keyboard-gemma4-e2b-i1-GGUF es la cuantización GGUF en formato IQ4_XS, publicada por ggufvault, del modelo makes-sense/keyboard-gemma4-e2b, un modelo afinado a partir de google/gemma-4-E2B-it. Su propósito es asistir en tareas de teclado: autocompletado de texto, corrección de erratas y filtrado («guard») de mensajes riesgosos, con un entrenamiento que combina GRPO y datos del conjunto makes-sense/keyboard-train.

El paquete resultante ocupa 4,0 GB en el Hub y declara unos 5,10B parámetros en la model card (el metadato del Hub registra 4.628.569.635 parámetros de pesos completos). La cuantización IQ4_XS aplicada mediante imatrix y calibración con el corpus bartowski_v6 (chat, tool calling, código y cadena de pensamiento) busca preservar la calidad en un formato ejecutable con llama.cpp, Ollama, LM Studio, Jan y Open WebUI, lo que permite inferencia local en equipos de consumo.

Es relevante porque traslada un caso de uso vertical (asistencia de escritura y moderación de entrada) a un modelo abierto con licencia Apache 2.0, y porque el autor publica métricas específicas de la tarea en lugar de benchmarks generales: ganancia en pulsaciones ahorradas por indicación y precisión equilibrada en el filtrado de mensajes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma4ForConditionalGeneration (Transformer multimodal, etiqueta image-text-to-text) |
| Parametros totales | 5,10B según model card (metadato del Hub: 4.628.569.635) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS (imatrix, protección de tensores de salida/embedding en Q8_0); cuantizaciones estáticas Q8_0, Q6_K, Q5_K_M y Q4_K_M en repositorio separado |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

Otros datos técnicos declarados: plantilla de chat Gemma 4 Turn Format (preparada para `--jinja`), tokens de parada `<turn|>` y `<eos>`, y valores de muestreo por defecto temperature=1.0, top_p=0.95, top_k=64.

## Arquitectura y entrenamiento
La arquitectura declarada es Gemma4ForConditionalGeneration, la clase multimodal de la familia Gemma 4, aunque el uso principal del modelo es generación de texto para asistencia de teclado. El modelo es una cuantización del checkpoint makes-sense/keyboard-gemma4-e2b, cuyos orígenes se remontan a google/gemma-4-E2B-it. No se dispone de detalles sobre el número de tokens de entrenamiento, la composición exacta del conjunto makes-sense/keyboard-train ni las fases de ajuste (supervisado o preferencias) del modelo base.

En cuanto a la cuantización, ggufvault emplea cuantización no lineal compacta IQ* con protección de tensores críticos (perfil `sota_protect`, corpus de referencia bartowski_v6). El corpus de calibración es el «GGUFVault v6 Hybrid», formado por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca, con el objetivo de cubrir chat multiturno, tool calling, razonamiento matemático y código. Las etiquetas del modelo mencionan GRPO, lo que indica que el ajuste del modelo base recurrió a optimización de política con recompensa verificable; también aparecen las etiquetas halo, white-circle y halo-competition, sin más detalle sobre su papel.

## Capacidades
- Generación de texto y autocompletado orientado a escritura: predice continuaciones y reduce las pulsaciones necesarias por indicación.
- Corrección de erratas: corrige lapsus en mensajes de chat y en mensajes de commit, incluidos errores reales extraídos de commits.
- Filtrado de seguridad («guard»): clasifica mensajes mixtos y retiene los riesgosos con una tasa controlada de falsos positivos.
- Conversación multiturno con plantilla de chat propia (Gemma 4 Turn Format) y soporte de system prompt.
- Soporte de tool calling declarado a través de la plantilla Jinja de Gemma 4, con formato de parámetros y esquemas.
- Modo de razonamiento: la plantilla menciona contenido de tipo thinking mediante etiquetas think; no hay ejemplos de uso publicados.
- Modalidad de entrada imagen+texto por la etiqueta image-text-to-text; no se documenta su comportamiento tras la cuantización.
- Idioma: inglés como único idioma declarado.

## Casos de uso
- Autocompletado en editores de código: integrado vía llama.cpp o Ollama para sugerir continuaciones a partir del contexto inmediato, apoyándose en la métrica de pulsaciones ahorradas por indicación que el autor reporta.
- Redacción de mensajes de commit: el modelo demuestra ganancia específica en mensajes de commit (+1.441 pulsaciones ahorradas por indicación), por lo que encaja en ganchos de Git o extensiones de IDE.
- Corrección de erratas en soporte al cliente: con una mejora reportada de +229,3 pulsaciones ahorradas por 100 palabras en escenarios con un error cada 50 palabras, sirve para preprocesar mensajes antes de enviarlos.
- Filtrado de mensajes riesgosos en plataformas comunitarias: el modo guard alcanza 95,1% de retención con 20 falsos bloqueos por cada 1.000, útil como primera barrera de moderación en inglés.
- Asistente local en escritorio: el tamaño de 4,0 GB permite ejecutarse con LM Studio u Ollama en portátiles con GPU de consumo, sin enviar datos de teclado a la nube.
- Evaluación comparativa de cuantizaciones: sirve como referencia IQ4_XS frente a las variantes Q4_K_M y Q5_K_M del repositorio estándar para medir degradación por cuantización en tareas de escritura.
- Integración en flujos de chat con herramientas: con el soporte de tool calling de la plantilla, puede invocar funciones en asistentes de atención en inglés siempre que el esquema encaje en el contexto.

## Benchmarks y rendimiento
Los datos publicados corresponden a la tarea específica del modelo y se copian del modelo base previo a la cuantización; no hay benchmarks generales (MMLU, HumanEval, GSM8K) ni mediciones de la versión IQ4_XS.

| Tarea (unidad) | Conjunto | Gemma 4 E2B base | Este modelo | Cambio |
|---|---|---|---|---|
| Complete (pulsaciones ahorradas por indicación) | chat | -1.148 | +0.443 | +1.591 [+1.512, +1.665] |
| Complete (pulsaciones ahorradas por indicación) | mensajes de commit | -1.287 | +0.154 | +1.441 [+1.364, +1.513] |
| Fix (pulsaciones ahorradas por 100 palabras, 1 error en 50) | chat | -218.6 | +10.4 | +229.3 [+208.5, +251.5] |
| Fix (pulsaciones ahorradas por 100 palabras) | mensajes de commit | -83.9 | +7.4 | +91.2 [+70.0, +116.2] |
| Fix (pulsaciones ahorradas por 100 palabras) | erratas reales de commits | -121.3 | +3.6 | +124.9 [+100.7, +153.3] |
| Guard (precisión equilibrada) | mensajes mixtos | 0.866 | 0.895 | +0.029 [+0.016, +0.043] |
| Guard (retención con 20 falsos bloqueos por 1.000) | mensajes mixtos | 78,1% | 95,1% | +19,1 puntos [+10,4, +24,9] |

No se han publicado mediciones de latencia, throughput ni pruebas de calidad tras la cuantización en la información disponible.

## Requisitos de hardware
- VRAM estimada: entre 2,5 y 3,0 GB para el archivo IQ4_XS de unos 4,0 GB en disco, más la caché KV, que depende de la longitud de contexto configurada (no disponible en la ficha).
- GPU de centro de datos: A100, H100 o L40S son suficientes con holgura para lotes grandes y contexto largo.
- GPU de consumo: cabe en RTX 3060 6 GB, RTX 4060 8 GB y superiores; con Apple Silicon, equipos desde 8 GB de memoria unificada. Una GPU de 4 GB es el límite práctico y exige reducir contexto y tamaño de lote.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y servidores compatibles con la API de OpenAI; la plantilla de chat embebida es compatible con `--jinja`.
- Latencia y throughput: no disponibles. Como referencia de diseño, la cuantización de 4 bits reduce el ancho de banda de memoria a aproximadamente un cuarto respecto al modelo en bf16, lo que es determinante para la generación tokens/segundo.
- Ajustes recomendados por el autor: temperature=1.0, top_p=0.95, top_k=64; tokens de parada `<turn|>` y `<eos>`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ggufvault/keyboard-gemma4-e2b-i1-GGUF | 5,10B declarados (4,63B en metadatos) | no disponible | Autocompletado, corrección y guard en inglés | Apache 2.0 | GGUF IQ4_XS en el Hub |
| ggufvault/keyboard-gemma4-e2b-GGUF | mismos | no disponible | mismos | Apache 2.0 | GGUF Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| makes-sense/keyboard-gemma4-e2b | 5,10B | no disponible | mismos | Apache 2.0 | Pesos originales en el Hub |
| google/gemma-4-E2B-it | no disponible en la información | no disponible | Asistente multimodal general | licencia de Gemma (distinta de Apache 2.0) | Hub de Google |

La información disponible no permite comparar el rendimiento frente a alternativas de la misma categoría (modelos de autocompletado y moderación): no se han publicado cifras de terceros.

## Limitaciones y advertencias
- Solo inglés: el modelo no declara soporte multilingüe, por lo que su uso en castellano debe evaluarse antes de producción.
- Sesgos: no se documentan análisis de sesgo ni auditorías; al depender de datos de chat y commits, puede reproducir sesgos del dominio de programación.
- Alucinación: en autocompletado y corrección el riesgo no es tanto inventar hechos como proponer continuaciones plausibles pero incorrectas, especialmente con contexto escaso.
- Cuantización: la versión IQ4_XS no cuenta con evaluación propia; las métricas publicadas son del modelo sin cuantizar y pueden verse degradadas.
- Modo guard: la retención del 95,1% se midió en mensajes mixtos con 20 falsos bloqueos por 1.000; en dominios de riesgo distintos los umbrales y calibraciones pueden no generalizar.
- Capacidad de imagen: la etiqueta image-text-to-text no está acompañada de documentación sobre el soporte en llama.cpp, por lo que no debe darse por funcional.
- Contexto y plantilla: la longitud de contexto no está especificada; el uso de `--jinja` y de la plantilla larga (18.566 caracteres) debe verificarse en cada motor, ya que los tokenizadores pueden no consumirla igual.
- Licencia: Apache 2.0 permite uso comercial con atribución; el modelo deriva de gemma-4-E2B-it, por lo que conviene revisar si la licencia del upstream de Google impone condiciones adicionales según el caso de uso.
- Producción: sin datos de latencia, throughput ni pruebas de carga, hay que medir en el hardware objetivo antes de desplegar.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/ggufvault/keyboard-gemma4-e2b-i1-GGUF
- Modelo base (makes-sense): https://huggingface.co/makes-sense/keyboard-gemma4-e2b
- Repositorio de cuantizaciones estáticas Q*: https://huggingface.co/ggufvault/keyboard-gemma4-e2b-GGUF
- Modelo upstream de Google: https://huggingface.co/google/gemma-4-E2B-it
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Assets de marca del cuantizador: https://huggingface.co/datasets/ggufvault/brand-assets/resolve/main/ggufvault_logo.png
- Dataset de entrenamiento: https://huggingface.co/datasets/makes-sense/keyboard-train
- llama.cpp: https://github.com/ggml-org/llama.cpp

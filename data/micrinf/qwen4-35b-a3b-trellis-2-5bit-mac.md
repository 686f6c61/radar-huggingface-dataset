# Micrinf/Qwen4-35B-A3B-Trellis-2.5bit-Mac

## Resumen

Qwen4-35B-A3B-Trellis-2.5bit-Mac es una cuantización extrema del modelo Qwen/Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) desarrollado por Alibaba Qwen. La quantización la firma Micrinf (autor guswns531), un proyecto centrado en inferencia optimizada para Apple Silicon, y reduce los pesos de los expertos a aproximadamente 2,5 bits por peso mediante un formato de registro "trellis" diseñado específicamente para Macs con chip M5, mientras mantiene el resto de capas en INT8. El objetivo es hacer viable un modelo de 35B parámetros totales en equipos de consumo con 24-32 GB de memoria unificada, algo imposible con los pesos originales en BF16.

La relevancia de esta ficha es doble: por un lado documenta una técnica de cuantización agresiva (trellis a 2,5 bits) que va más allá de los esquemas habituales de 4 bits; por otro, ilustra el ecosistema emergente de motores de inferencia propietarios para Apple Silicon (Micrinf), que no son compatibles con las herramientas estándar como llama.cpp, Ollama o LM Studio. El modelo es exclusivamente de texto, soporta coreano e inglés, y requiere Micrinf v0.2.6 o superior para abrirse.

El modelo base Qwen4-35B-A3B es un MoE con 35B parámetros totales y 3B activos por token, aunque los detalles arquitectónicos del original no están disponibles en la información proporcionada. La versión cuantizada ocupa unos 29,8 GB de descarga total y unos 15,3 GB de memoria en contexto de 64K con MTP activado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base Qwen4-35B-A3B); cuantización trellis para expertos, INT8 en resto de capas |
| Parametros totales | 35B (modelo base) |
| Parametros activos | 3B (modelo base, segun nomenclatura A3B) |
| Longitud de contexto | 64K por defecto; hasta ~800K en Mac de 32 GB (estimado por el autor) |
| Tipos de cuantizacion | Expertos ~2,5 bits trellis; resto de capas INT8; embeddings INT8; cabeza MTP 4 bits trellis; tabla n-gram 6 bits |
| Idiomas soportados | Coreano (ko), ingles (en); tokens de chino y japones bloqueados en salida |
| Licencia | Apache 2.0 |
| Formato de pesos | Formato trellis propietario de Micrinf (no safetensors, no GGUF) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35B parámetros totales y 3B activos por token, lo que permite un coste computacional por token comparable a un modelo denso de 3B. La información proporcionada no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO en el modelo original.

La innovación técnica de esta ficha reside en la cuantización: los expertos se codifican en un formato de registro trellis a ~2,5 bits por peso, con un almacén de expertos de 10,00 GB (frente a 16,55 GB en la variante de 3,8 bits). El resto de capas y los embeddings se mantienen en INT8. Se incluye una cabeza MTP (multi-token prediction) de 0,46 GB en 4 bits trellis, con la misma tasa de aceptación que la versión INT8, y una tabla n-gram de 16,0 GB en 6 bits (con 0,33 GB residentes en RAM, reducida a 3,1 millones de filas para Mac). El modelo completo sin tabla n-gram, con MTP, pesa 13,40 GB. La decodificación especulativa vía MTP explica parte de la ganancia de velocidad (61 tok/s en inglés, 58 tok/s en coreano en un M5 MacBook Air de 32 GB, frente a 53/51 tok/s de la variante 3,8 bits).

## Capacidades

- Generación de texto en coreano e inglés, con bloqueo explícito de tokens en chino y japonés en la salida.
- Razonamiento y respuesta a preguntas de conocimiento (con cierto deterioro respecto a BF16, ver benchmarks).
- Generación de código (evaluada vía KL divergence en documentos de código: 0,036 en la versión 2.5 bits).
- Modo de pensamiento (thinking) desactivable; los benchmarks reportados se midieron con "thinking off".
- Decodificación especulativa mediante cabeza MTP integrada.
- No se menciona soporte de tool calling, function calling, agentes multi-paso, visión ni audio en la información disponible.
- Modelo exclusivamente de texto.

## Casos de uso

- Asistente local en Mac para desarrolladores: un MacBook Air M5 de 32 GB puede ejecutar el modelo con 64K de contexto y ~15,3 GB de memoria, permitiendo asistentes de código y redacción sin conexión a la nube. Adecuado por su bajo consumo de memoria y velocidad de 58-61 tok/s.
- Responder preguntas sobre documentación técnica en coreano e inglés: el modelo mantiene un KL de 0,107 en coreano y 0,070 en inglés respecto a BF16, suficiente para tareas de recuperación y síntesis donde no se exige precisión factual absoluta.
- Generación de código en entornos con restricciones de privacidad: al ejecutarse localmente en Apple Silicon, evita enviar código propietario a APIs externas; el KL en código (0,033-0,036) es el más bajo de los dominios evaluados.
- Prototipado de chatbots bilingües coreano-inglés: el bloqueo de tokens chinos y japoneses simplifica el control de idioma en producción, aunque limita el alcance multilingüe.
- Evaluación de técnicas de cuantización extrema: investigadores pueden comparar el comportamiento de 2,5 bits trellis frente a 3,8 bits y BF16 usando las métricas KL y perplexity publicadas.
- Despliegue en estaciones de trabajo Mac con memoria unificada grande: con 32 GB se alcanzan contextos de hasta ~800K (estimado), útil para análisis de documentos largos en coreano o inglés.
- Inferencia de bajo consumo en portátiles: 15 GB de huella de memoria permiten mantener el modelo cargado junto a otras aplicaciones en un equipo de 32 GB.

## Benchmarks y rendimiento

Datos publicados por el autor (build CUDA, thinking off, primeros 100 de conjuntos de 500 preguntas, con margen de error de ±9 puntos al 95 %):

| Benchmark | BF16 original | 3.8bit | 2.5bit |
|---|---|---|---|
| KMMLU-Pro | 71 | 62 | 68 |
| MMLU-Pro | 89 | 86 | 83 |
| WikiText-2 perplexity | 7,176 | 7,212 | 7,353 |
| KL coreano | – | 0,048 | 0,102 |
| KL ingles | – | 0,028 | 0,072 |
| KL codigo | – | 0,012 | 0,036 |
| KL WikiText-2 | – | 0,044 | 0,100 |

En el build para Mac, el autor reporta KL igual o ligeramente inferior al build CUDA en la medición rápida: coreano 0,113 → 0,107, inglés 0,072 → 0,070, código 0,036 → 0,033.

Rendimiento en M5 MacBook Air 32 GB (mediciones cortas en frío):

| Metrica | 3.8bit | 2.5bit |
|---|---|---|
| Decode ingles / coreano | 53 / 51 tok/s | 61 / 58 tok/s |
| Primer token (prompt 2K / 20K) | 2,0 s / 20 s | 2,0 s / 20 s |
| Memoria en uso | 22 GB | 15 GB |

## Requisitos de hardware

- VRAM/memoria unificada estimada: ~15,3 GB a 64K de contexto con MTP activado; ~16,2 GB a 128K. Huella medida de 15 GB en M5 MacBook Air de 32 GB.
- GPU recomendadas: Apple M5 (verificado en MacBook Air de 32 GB). El autor estima que un Mac de 24 GB cabría por cálculo de memoria a 64K (hasta ~340K), pero Micrinf actualmente no arranca en equipos con menos de 32 GB.
- No cabe en GPUs de consumo tipo RTX 4090 en su formato nativo, ya que el formato trellis es propietario de Micrinf y no se ejecuta en CUDA a través de este repo (el autor menciona un build CUDA separado para las mediciones de calidad, pero no se distribuye aquí).
- Opciones de despliegue: exclusivamente Micrinf v0.2.6 o superior. No es compatible con LM Studio, Ollama, llama.cpp, vLLM ni TGI.
- Latencia y throughput: primer token ~2,0 s con prompt de 2K y ~20 s con prompt de 20K; decode de 58-61 tok/s en M5 MacBook Air 32 GB.
- Descarga total: ~29,8 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Trellis-2.5bit-Mac | 35B totales / 3B activos | 64K por defecto, ~800K max en 32 GB | Trellis ~2,5 bits + INT8 | Apache 2.0 | Solo Micrinf en Apple Silicon |
| Qwen4-35B-A3B-Trellis-3.8bit-Mac | 35B totales / 3B activos | Igual | Trellis ~3,8 bits + INT8 | Apache 2.0 | Solo Micrinf en Apple Silicon |
| Qwen/Qwen4-35B-A3B (BF16) | 35B totales / 3B activos | No disponible | BF16 | Apache 2.0 | Ecosistema estandar (safetensors) |

La comparativa con alternativas de otros fabricantes no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Dependencia total de un motor propietario: el formato trellis solo lo lee Micrinf v0.2.6 o superior; versiones anteriores no pueden abrirlo y ninguna herramienta estándar (Ollama, LM Studio, llama.cpp, vLLM) es compatible.
- Deterioro de calidad respecto a BF16: KL de 0,102 en coreano y 0,100 en WikiText-2, aproximadamente el doble que la variante de 3,8 bits. El autor advierte de "más errores factuales" en preguntas de conocimiento.
- Caída en benchmarks: KMMLU-Pro baja de 71 (BF16) a 68, y MMLU-Pro de 89 a 83, con margen de error de ±9 puntos, por lo que las diferencias deben interpretarse con cautela.
- Sesgos: no se documentan sesgos específicos en la información disponible; al derivar de Qwen4, hereda los del modelo base, no evaluados aquí.
- Riesgo de alucinación: elevado en tareas factuales por la cuantización agresiva; no recomendado para dominios donde la precisión sea crítica sin verificación externa.
- Limitación idiomática severa: solo coreano e inglés; los tokens de chino y japonés se bloquean explícitamente en la salida, lo que impide usos multilingües más amplios.
- Solo texto: sin visión, audio ni otras modalidades.
- Restricción de hardware: no arranca en Macs con menos de 32 GB según el estado actual de Micrinf.
- Licencia Apache 2.0 permite uso comercial, pero la dependencia del motor Micrinf puede condicionar el despliegue en producción.
- Modelo con 0 descargas y 0 likes en el momento de la ficha: ecosistema muy incipiente, sin validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Micrinf/Qwen4-35B-A3B-Trellis-2.5bit-Mac
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio del motor Micrinf: https://github.com/Micrinf/micrinf
- Perfil del autor: https://github.com/guswns531
- Variante 3.8bit (referenciada en la model card): https://huggingface.co/Micrinf/Qwen4-35B-A3B-Trellis-3.8bit-Mac

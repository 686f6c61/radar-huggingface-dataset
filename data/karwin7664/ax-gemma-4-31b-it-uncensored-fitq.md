# karwin7664/AX-Gemma-4-31B-it-Uncensored-FITQ

## Resumen
AX-Gemma-4-31B-it-Uncensored-FITQ es una conversión cuantizada en formato GGUF del modelo llmfan46/gemma-4-31B-it-uncensored-heretic-v1, una variante sin censura (heretic) de Gemma 4 31B IT de Google. El repositorio lo publica karwin7664 y va dirigido al motor de inferencia AmpereXceed-Dense (axd), parte del ecosistema CUDAXceed, con soporte nativo para GPUs Ampere (sm_80/86) e inactivo en otras arquitecturas mediante forks compatibles.

El modelo tiene 30.697.345.340 parámetros totales en formato denso, y se distribuye en tres artefactos: dos pesos principales con cuantización FITQ (12,05 GiB en T3 y 13,75 GiB en T3P5/T4) y un drafter especulativo DFlash de 5 capas y bloque 16 (756 MiB, FITQ_T4, SQNR 21,59 dB). La ventana de contexto declarada en el ejemplo de arranque es de 32.768 tokens.

Su relevancia radica en combinar pesos de 31B en un perfil de memoria apto para GPUs de 12-24 GB mediante cuantización propietaria FITQ, junto con decodificación especulativa DFlash que, según el autor, mantiene verificación sin pérdida y alcanza 151,88 tok/s en V100 sobre el conjunto sparkDash EN Code.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Densa (transformer, familia Gemma 4), formato amperexceed-dense |
| Parametros totales | 30.697.345.340 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (según ejemplo de arranque; no se detallan configuraciones mayores) |
| Tipos de cuantizacion | FITQ_T3 (LocalFFN) + FITQ_T3P5 (Atención/GlobFFN); FITQ_T3P5 + FITQ_T4 (Atención/GlobFFN/Head); DFlash FITQ_T4 (SQNR 21,59 dB) |
| Idiomas soportados | No disponible (la verificación citada menciona generación coherente en inglés y coreano) |
| Licencia | gemma (términos de licencia de Gemma de Google) |
| Formato de pesos | GGUF (cuantizado FITQ), más drarter especulativo DFlash en GGUF |

## Arquitectura y entrenamiento
El modelo base es un transformer denso de la familia Gemma 4 (31B, variante instruct) modificado por el autor del base model (llmfan46) para eliminar restricciones de censura ("heretic"/uncensored). Sobre ese base, karwin7664 aplica la cuantización FITQ, un esquema de cuantización en trellis (FITQ 1.0 / FITQ-128, según la referencia a fitq-Volta) con asignación diferenciada por componente: capas FFN locales en T3 o T3P5, y atención, FFN global y cabeza de salida en T3P5 o T4.

La distribución incluye un drafter especulativo DFlash de 5 capas con bloque 16 (z-lab/gemma-4-31B-it-DFlash), empaquetado como artefacto independiente para aceleración por decodificación especulativa con verificación sin pérdida. El autor declara verificación end-to-end en hardware físico con sumas SHA256. No hay datos disponibles sobre el número de tokens de entrenamiento, composición del dataset, ni si hubo RLHF/DPO o procesos de desalineación en la variante uncensored.

## Capacidades
- Generación de texto y, por la variante instruct (IT), seguimiento de instrucciones y diálogo.
- Pesos sin censura (heretic), pensados para reducir rechazos en temas sensibles; no se documentan garantías de calidad ni de seguridad.
- Verificación de generación en inglés y coreano según las pruebas del autor; el resto de idiomas soportados no está documentado.
- Ejecución con decodificación especulativa mediante el drafter DFlash incluido (E[τ]=9,81 en código EN; E[τ]=2,28 en prosa KO).
- Servicio local vía `axd serve` con ventana de contexto de 32.768 tokens y puerto configurable.
- No se documentan tool calling, function calling, capacidades agénticas, visión, audio ni modo de razonamiento explícito.

## Casos de uso
- Servicio de generación de código local en GPUs de 24 GB: el paquete T3P5/T4 + drafter DFlash destaca en el conjunto de código sparkDash EN Code (151,88 tok/s en V100), lo que permite autocompletado y generación en bucle dentro de entornos de desarrollo sin conexión.
- Despliegue en estaciones con RTX 3060 12 GB: el artefacto T3 (12,05 GiB) permite cargar un modelo de 31B en memoria de GPU con cuantización mínima documentada; útil para laboratorios y desarrolladores individuales.
- Investigación sobre cuantización en trellis: los artefactos FITQ (con SQNR reportado) y el verificador fitq-Volta permiten reproducir y comparar pérdida de calidad frente a formatos como GGUF Q4_K_M o EXL2.
- Generación creativa multilingüe EN/KO: los pesos sin censura y el rendimiento medido en sparkDash-KO Prose (34,70 tok/s) hacen del modelo una opción para redacción de textos en inglés y coreano.
- Evaluación de decodificación especulativa: el drafter DFlash de 5 capas y bloque 16, empaquetado aparte, sirve como banco de pruebas para medir E[τ] y latencia en distintas cargas.
- Estudios de sesgo y alineación: una variante "uncensored" de un modelo instruct de Google proporciona un punto de partida para medir el efecto de la desalineación en respuestas a temas restringidos.
- Portabilidad entre arquitecturas GPU: el ecosistema CUDAXceed y sus forks (Volta, Turing, Ada, Blackwell) permiten probar el mismo artefacto en distintas generaciones de GPU con capas de ejecución nativa o portátil.

## Benchmarks y rendimiento

| Configuracion | Conjunto | Temp | Throughput (tok/s) | Notas |
|---|---|---|---|---|
| V100 · FITQ_T3P5_T4 + DFlash | sparkDash EN Code | 0,0 | 151,88 | E[τ]=9,81, lossless |
| V100 · FITQ_T3P5_T4 + DFlash | sparkDash-KO Prose | 0,0 | 34,70 | E[τ]=2,28, lossless |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- VRAM para inferencia: 12,05 GiB (T3) y 13,75 GiB (T3P5/T4) para los pesos principales, más 756 MiB para el drafter DFlash.
- GPUs recomendadas según el autor: RTX 3060 12 GB (configuración híbrida de 3 vías) o 16 GB para carga completa con T3; RTX 3090 24 GB y A100 para carga completa con T3P5/T4 + DFlash.
- Cabe en GPU de consumo: sí, en tarjetas de 12 GB o más (RTX 3060 12 GB) con el artefacto T3; en 24 GB (RTX 3090) con el artefacto T3P5/T4.
- Opciones de despliegue: motor `axd` (AmpereXceed-Dense) y el ecosistema CUDAXceed con forks por arquitectura (Volta, Turing, Ampere, Ada, Blackwell). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia/throughput: 151,88 tok/s en código EN y 34,70 tok/s en prosa KO sobre V100 con decodificación especulativa, según mediciones del autor (best-of-3, temperatura 0).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AX-Gemma-4-31B-it-Uncensored-FITQ | 30,7B densos | 32.768 | 151,88 tok/s (EN Code, V100) | gemma | Hugging Face (GGUF, FITQ) |
| llmfan46/gemma-4-31B-it-uncensored-heretic-v1 | 31B (base) | No disponible | No disponible | No disponible | Hugging Face |
| z-lab/gemma-4-31B-it-DFlash | Drafter 5L | No disponible | No disponible (drarter del modelo) | No disponible | Hugging Face |
| Gemma 4 31B IT (original) | 31B | No disponible | No disponible | gemma | No disponible |

## Limitaciones y advertencias
- La condición "uncensored/heretic" implica que el modelo puede producir contenido sin las salvaguardas del Gemma original; conviene aplicar filtros externos en producción.
- Cuantización FITQ_T3/T3P5/T4 en trellis: hay pérdida de calidad respecto al modelo en precisión completa, aunque el autor reporta SQNR de 21,59 dB en el drafter.
- El motor de ejecución es específico del ecosistema CUDAXceed (axd); no hay soporte documentado para vLLM, llama.cpp, Ollama o TGI, lo que limita la integración estándar.
- Verificación lingüística limitada a inglés y coreano; no hay datos sobre el rendimiento en castellano ni en otros idiomas.
- No se documentan capacidades de tool calling, agentes, visión ni modo de razonamiento; no procede asumirlas.
- Licencia gemma: se heredan los términos de uso de Google para Gemma, que incluyen restricciones de uso y obligaciones de atribución; hay que revisar su aplicación a modelos derivados sin censura.
- El modelo base procede de un autor de terceros (llmfan46) y las pruebas de integridad se atribuyen al autor del repositorio, no a auditorías independientes.
- No hay resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) que permitan comparar capacidades con modelos de referencia.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/karwin7664/AX-Gemma-4-31B-it-Uncensored-FITQ
- Modelo base: https://huggingface.co/llmfan46/gemma-4-31B-it-uncensored-heretic-v1
- Drafter especulativo DFlash: https://huggingface.co/z-lab/gemma-4-31B-it-DFlash
- Hub CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Simulador de configuración GPU de CUDAXceed: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks de CUDAXceed: https://github.com/wjsghk7664/CUDAXceed/discussions
- Cuenta de X: https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
- AmpereXceed-Dense: https://github.com/wjsghk7664/AmpereXceed-Dense
- VoltaXceed-Dense: https://github.com/wjsghk7664/VoltaXceed-Dense
- TuringXceed-Dense: https://github.com/wjsghk7664/TuringXceed-Dense
- AdaXceed-Dense: https://github.com/wjsghk7664/AdaXceed-Dense
- BlackwellXceed-Dense: https://github.com/wjsghk7664/BlackwellXceed-Dense
- Cuantizador fitq-Volta: https://github.com/wjsghk7664/fitq-Volta

# karwin7664/AX-Qwen3-32B-FITQ

## Resumen

AX-Qwen3-32B-FITQ es una conversión cuantizada del modelo denso Qwen3-32B de Qwen (Alibaba), publicada por el usuario karwin7664 bajo la librería propietaria `amperexceed-dense` (comando `axd`). El paquete incluye pesos GGUF cuantizados con el esquema FITQ (niveles T3, T3P5 y T4) y dos modelos auxiliares para decodificación especulativa: un drafter DFlash de 5 capas con bloque de 16 y un compañero Qwen3-0.6B. El objetivo es ejecutar un modelo de 32 mil millones de parámetros en GPUs de gama consumer y profesional con Tensor Cores nativos, reduciendo el peso de 12,46 GiB a 14,28 GiB según variante.

El modelo resuelve el problema de servir un LLM denso de 32B en hardware con VRAM limitada (RTX 3060 12 GB, RTX 3090 24 GB, A100, V100 32 GB) manteniendo verificación sin pérdida de la decodificación especulativa. Su relevancia radica en que combina cuantización nativa optimizada para arquitecturas NVIDIA concretas (Ampere, Ada, Turing, Volta, Blackwell) con una pipeline de decodificación especulativa que acelera la generación.

Al estar construido sobre Qwen3-32B, hereda la arquitectura transformer densa y la ventana de contexto de 32.768 tokens del original. La información disponible no detalla la composición del dataset de entrenamiento ni los idiomas oficialmente soportados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (base: Qwen/Qwen3-32B) cuantizado en GGUF; drafter especulativo DFlash de 5 capas con bloque B=16 |
| Parámetros totales | 32 mil millones (heredados de Qwen3-32B; sin verificar en el recuento) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (según ejemplo de ejecución con `--ctx 32768`) |
| Tipos de cuantización | FITQ_T3, FITQ_T3P5, FITQ_T4 (esquema propietario FITQ 1.0 / FITQ-128 trellis del autor) |
| Idiomas soportados | No disponible (la model card menciona generación verificada en inglés y coreano, sin listado oficial) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors no disponible en este repositorio) |

## Arquitectura y entrenamiento

El modelo es una conversión cuantizada, no un entrenamiento nuevo, de `Qwen/Qwen3-32B`, un transformer denso de aproximadamente 32 mil millones de parámetros. La cuantización emplea el esquema FITQ del proyecto AmpereXceed-Dense (herramienta `fitq-Volta`, que implementa FITQ 1.0 y FITQ-128 trellis), con asignación diferenciada por bloques: niveles T3/T3P5 para las capas FFN y de atención, y T4 para la cabeza de salida. Los archivos incluidos ocupan entre 12,46 GiB (T3) y 14,28 GiB (T3P5/T4).

Además del modelo principal, el paquete incorpora un drafter especulativo `qwen3_32b_dflash_fitq_t4.gguf` (5 capas, bloque de 16, FITQ_T4, 1,23 GiB) basado en `AICP-Labs/qwen3-32b-dflash-en-zh`, y un compañero autoregresivo `qwen3_0.6b_fitq_t4.gguf` (Qwen3-0.6B cuantizado T4, 299 MiB). La decodificación especulativa se verifica sin pérdida (lossless), y todos los artefactos cuentan con checksums en `SHA256SUMS.txt` validados en GPU física. No hay información sobre los datos de entrenamiento originales de Qwen3-32B, el número de tokens, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generación de texto en inglés y coreano verificada end-to-end en GPU física (la model card cita pruebas EN + KO).
- Decodificación especulativa sin pérdida con el drafter DFlash incluido, con factor de aceptación E[τ] de 7,97 en código en inglés y 2,43 en prosa en coreano.
- Compatibilidad con los motores `axd` (AmpereXceed-Dense) y los forks CUDAXceed para arquitecturas Volta, Turing, Ampere, Ada y Blackwell.
- Aprovechamiento nativo de Tensor Cores CUDA en GPUs NVIDIA `sm_70` a `sm_121a`.
- Capacidades heredadas de Qwen3-32B (razonamiento, código, matemáticas, uso de herramientas) no documentadas explícitamente en la información disponible.
- Etiquetas think: la model card disponible no las menciona; se desconoce si el formato Qwen3 se conserva tras la cuantización.

## Casos de uso

- Servicio de inferencia en RTX 3090 o A100: con la variante `qwen3_32b_fitq_t3p5_t4.gguf` (14,28 GiB) y el drafter DFlash, el modelo cabe completo en VRAM de 24 GB o 40 GB y ofrece generación acelerada con decodificación especulativa verificada sin pérdida.
- Despliegue en RTX 3060 12 GB en modo híbrido: la variante T3 (12,46 GiB) está recomendada para GPUs de 12 GB en configuración híbrida (reparto entre VRAM y memoria del sistema), permitiendo probar un 32B denso en un equipo consumer.
- Generación de código en pipelines de CI/CD: la benchmark de la model card reporta 139,85 tok/s en código (temperatura 0.0) sobre V100 32 GB con DFlash, un rendimiento adecuado para tareas de autocompletado y generación de código en servidores con GPU Volta.
- Servicio de chat o asistencia en coreano: con 42,22 tok/s en prosa coreana sobre V100 32 GB, resulta viable para atención al cliente o asistencia documental en ese idioma con latencia interactiva.
- Investigación en cuantización: el paquete sirve como caso de estudio reproducible para comparar los esquemas FITQ T3, T3P5 y T4 (tamaño, calidad y throughput) sobre un modelo denso de 32B, con checksums verificables.
- Evaluación de decodificación especulativa: los dos drafter incluidos (DFlash de 5 capas y Qwen3-0.6B) permiten medir el impacto de la longitud de bloque y del modelo borrador en la tasa de aceptación y la latencia efectiva en distintas cargas (código frente a prosa).
- Despliegue en infraestructura legacy Volta: el fork VoltaXceed-Dense da soporte nativo a V100 y Titan V (`sm_70`), lo que permite reutilizar servidores Volta existentes para servir un modelo de 32B cuantizado.

## Benchmarks y rendimiento

La model card proporciona únicamente benchmarks de throughput (no de calidad tipo MMLU o HumanEval), medidos en hardware real con `sparkDash` (inglés) y `sparkDash-KO` (coreano), mejor de 3 ejecuciones, temperatura 0.0:

| Configuración | Suite | Throughput (tok/s) | E[τ] / Notas |
|---|---|---:|---|
| V100 32 GB · FITQ_T3P5_T4 + DFlash | sparkDash EN Code | 139,85 | E[τ]=7,97, sin pérdida |
| V100 32 GB · FITQ_T3P5_T4 + DFlash | sparkDash-KO Prose | 42,22 | E[τ]=2,43, sin pérdida |

No se han publicado en la información disponible resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) para esta cuantización concreta.

## Requisitos de hardware

- VRAM estimada para el modelo principal: 12,46 GiB para la variante FITQ_T3 y 14,28 GiB para FITQ_T3P5_T4; añadir 1,23 GiB si se usa el drafter DFlash y 299 MiB si se usa el compañero Qwen3-0.6B. El espacio adicional para KV cache y activaciones depende del contexto (hasta 32.768 tokens).
- GPUs recomendadas según la model card: RTX 3060 12 GB en modo híbrido o GPU de 16 GB en VRAM completa para T3; RTX 3090 24 GB o A100 en VRAM completa con DFlash para T3P5_T4.
- GPUs verificadas: V100 32 GB (`sm_70`) con resultados end-to-end de throughput; la familia de forks CUDAXceed cubre Volta (`sm_70`), Turing (`sm_75`), Ampere (`sm_80/86`), Ada (`sm_89`) y Blackwell (`sm_120a/121a`).
- Cabe en GPU consumer: sí, en RTX 3060 12 GB (híbrido para T3), RTX 3090 24 GB (VRAM completa en todas las variantes), RTX 4090 y tarjetas de 16 GB o más en VRAM completa para la variante compacta.
- Opciones de despliegue: el motor oficial es `axd` de AmpereXceed-Dense (comando de ejemplo `axd serve --model qwen3_32b_fitq_t3p5_t4.gguf --drafter qwen3_32b_dflash_fitq_t4.gguf --ctx 32768 --port 8080`). No hay información sobre compatibilidad con vLLM, llama.cpp, Ollama o TGI; el formato GGUF propietario FITQ sugiere que las herramientas estándar no pueden ejecutarlo sin conversión.
- Latencia y throughput medidos: 139,85 tok/s en código y 42,22 tok/s en prosa coreana sobre V100 32 GB con DFlash y T3P5_T4. No hay datos de latencia ni throughput en A100, RTX 3090 o Blackwell.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AX-Qwen3-32B-FITQ (este) | 32B denso (sin verificar) | 32.768 tokens | Hasta 139,85 tok/s en V100 con DFlash | Apache 2.0 | HF, motor `axd` / CUDAXceed |
| Qwen/Qwen3-32B (original) | 32B denso | 32.768 tokens (según info heredada) | No disponible en este análisis | Apache 2.0 | HF, transformers, vLLM, llama.cpp |
| Qwen/Qwen3-0.6B (compañero incluido) | 0,6B denso | No disponible | No disponible | Apache 2.0 | HF |
| AICP-Labs/qwen3-32b-dflash-en-zh | Drafter especulativo | No disponible | No disponible | No disponible | HF |

Los benchmarks de calidad del cuantizado no están publicados, por lo que no es posible asegurar que el rendimiento de tareas sea equivalente al de Qwen3-32B original; la model card solo acredita que las conversiones pasan verificación de coherencia y que la decodificación especulativa es sin pérdida respecto al cuantizado.

## Limitaciones y advertencias

- La cuantización FITQ (T3, T3P5, T4) es propietaria y su formato GGUF no está documentado como compatible con llama.cpp, vLLM u otros motores estándar; requiere el motor `axd` o los forks CUDAXceed.
- No existen benchmarks de calidad (MMLU, HumanEval, GSM8K) publicados en la información disponible, por lo que se desconoce la degradación exacta frente al Qwen3-32B original.
- El soporte de idiomas no está listado oficialmente; las verificaciones end-to-end documentadas solo cubren inglés y coreano. El uso en otros idiomas, incluido el español, no ha sido validado.
- El autor (karwin7664) no tiene un historial documentado en la información disponible (0 likes en el repositorio); conviene revisar los checksums `SHA256SUMS.txt` y reproducir la verificación antes de usar en producción.
- La model card no declara compatibilidad con herramientas estándar de inferencia ni con APIs OpenAI-like pese a la etiqueta `endpoints_compatible`; el despliegue productivo requiere validar el ecosistema `axd`.
- El licenciamiento Apache 2.0 heredado de Qwen3-32B permite uso comercial, pero los artefactos de cuantización y el motor asociado tienen su propia documentación en los repositorios de GitHub del autor, que deberían revisarse por separado.
- Riesgo de alucinación y sesgos: no hay información específica sobre mitigaciones aplicadas al modelo original ni sobre evaluación de sesgos tras la cuantización.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/AX-Qwen3-32B-FITQ
- Repositorio del motor AmpereXceed-Dense: https://github.com/wjsghk7664/AmpereXceed-Dense
- Hub unificado CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Forks CUDAXceed: https://github.com/wjsghk7664/VoltaXceed-Dense · https://github.com/wjsghk7664/TuringXceed-Dense · https://github.com/wjsghk7664/AdaXceed-Dense · https://github.com/wjsghk7664/BlackwellXceed-Dense
- Cuantizador FITQ: https://github.com/wjsghk7664/fitq-Volta
- Setup y simulador interactivo: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- X (@CudaXceed): https://x.com/CudaXceed
- Sponsor: https://github.com/sponsors/wjsghk7664
- Modelo base: https://huggingface.co/Qwen/Qwen3-32B
- Drafter DFlash: https://huggingface.co/AICP-Labs/qwen3-32b-dflash-en-zh
- Compañero Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B

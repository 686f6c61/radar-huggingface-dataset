# karwin7664/AX-Gemma-4-31B-it-FITQ

## Resumen
AX-Gemma-4-31B-it-FITQ es una conversión a formato GGUF cuantizado del modelo google/gemma-4-31B-it, publicada por el usuario karwin7664 dentro del ecosistema AmpereXceed-Dense / CUDAXceed. El artefacto cuantiza los pesos del modelo base con el esquema propietario FITQ (FITQ_T3, FITQ_T3P5 y FITQ_T4 según el fichero) y añade un drafter de decodificación especulativa de z-lab/gemma-4-31B-it-DFlash (5 capas, bloque 16) empaquetado junto a los pesos.
El modelo ocupa el nicho de inferencia de Gemma 4 31B en GPU NVIDIA de gama Ampere y anteriores (A100, RTX 30, V100) sin necesidad de conversión adicional, ofreciendo ficheros de entre 12,05 GiB y 13,75 GiB que reducen significativamente la huella de VRAM frente a los pesos de punto flotante. Los parámetros de pesos completos registrados en el Hub ascienden a 30.697.345.340 (aproximadamente 30,7 mil millones).
Su relevancia actual reside en que permite ejecutar un modelo de 31B en GPUs consumer de 12-24 GB y en aceleradores de centro de datos mediante cuantización nativa integrada con decodificación especulativa verificada sin pérdida, algo poco habitual en cuantizaciones comunitarias de modelos de este tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (arquitectura base Gemma 4, tipo denominado "amperexceed-dense") |
| Parametros totales | 30.697.345.340 (aprox. 30,7B, según metadatos del Hub) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (valor indicado en el ejemplo de arranque `--ctx 32768`) |
| Tipos de cuantizacion | FITQ: FITQ_T3, FITQ_T3P5 y FITQ_T4 (esquema propietario del ecosistema Xceed) |
| Idiomas soportados | No disponibles en los metadatos; la verificación del autor menciona generación coherente en inglés y coreano |
| Licencia | Gemma (licencia de la familia Gemma, heredada del modelo base) |
| Formato de pesos | GGUF (ficheros `gemma4_31b_it_fitq_t3.gguf`, `gemma4_31b_it_fitq_t3p5_t4.gguf` y el drafter `gemma4_31b_it_dflash_fitq_t4.gguf`) |

## Arquitectura y entrenamiento
El modelo base es google/gemma-4-31B-it, un transformer denso de la familia Gemma 4 de Google, afinado para instrucciones (variante "it"). Esta publicación no entrena el modelo desde cero: convierte los pesos oficiales a GGUF con el cuantizador FITQ 1.0 / FITQ-128 (herramienta fitq-Volta) y asigna precisiones distintas por tipo de tensor. En el fichero `t3`, los bloques LocalFFN usan FITQ_T3 y los bloques de atención y GlobFFN usan FITQ_T3P5; en el fichero `t3p5_t4`, los LocalFFN usan FITQ_T3P5 y atención, GlobFFN y cabeza usan FITQ_T4.

Como innovación técnica destacada, el repositorio incluye un drafter de decodificación especulativa de 5 capas y bloque 16 (DFlash, de z-lab) cuantizado a FITQ_T4 con un SQNR medido de 21,59 dB. El autor afirma verificación sin pérdida ("lossless speculative verification") y coherencia end-to-end sobre GPU física, con sumas de comprobación en `SHA256SUMS.txt`. No se dispone de información sobre tokens de entrenamiento, composición del dataset ni etapas de RLHF/DPO del modelo base en la documentación proporcionada.

## Capacidades
- Generación de texto en inglés y coreano verificada por el autor (el resto de idiomas no está documentado).
- Inferencia con decodificación especulativa de bloque 16 mediante el drafter DFlash empaquetado, con verificación sin pérdida.
- Ejecución nativa en GPU NVIDIA Ampere (sm_80/86: A100, CMP 170HX, RTX 30), Volta (sm_70: V100), Turing (sm_75), Ada (sm_89), Hopper (sm_90a) y Blackwell (sm_100a/103a/120a/121a).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible` del Hub).
- Capacidades de instrucción heredadas del modelo base "it" (razonamiento, ayuda general, código) no detalladas explícitamente en la model card.
- Tool calling, función de agentes y vision: no disponibles en la documentación proporcionada.

## Casos de uso
- **Servicio de inferencia de Gemma 4 en GPUs Ampere**: desplegar Gemma 4 31B en A100 o RTX 3090 con el fichero `t3p5_t4` (13,75 GiB) y DFlash, logrando la máxima fidelidad de cuantización con decodificación especulativa activada.
- **Inferencia en GPUs de 12 GB**: el fichero `t3` (12,05 GiB) permite ejecutar el 31B en RTX 3060 12 GB con el modo híbrido de 3 vías recomendado por el autor, o en 16 GB completamente en VRAM.
- **Optimización de latencia en generación de código**: los 151,52 tok/s medidos en la suite sparkDash EN Code (temperatura 0,0, E[tau]=9,81) lo hacen adecuado para autocompletado y asistencia de código determinista.
- **Procesamiento de prosa en coreano**: 33,75 tok/s en sparkDash-KO con E[tau]=2,22, suficiente para asistentes conversacionales y resumen de documentación en ese idioma.
- **Pipelines de CI/CD y evaluación automatizada**: la verificación sin pérdida y las sumas SHA-256 permiten integrar el modelo en pruebas reproducibles de generación sobre hardware fijo (V100 o A100).
- **Investigación sobre cuantización FITQ**: el repositorio sirve como referencia y banco de pruebas para comparar precisiones FITQ_T3, T3P5 y T4 y el impacto de la decodificación especulativa.
- **Despliegue en centros de datos con Hopper/Blackwell**: mediante los forks compatibles (HopperXceed-Dense, BlackwellXceed-Dense) se mantiene ejecución nativa en H100, H200, B200 y RTX PRO 6000.

## Benchmarks y rendimiento

| Configuracion | Suite | Temp. | Throughput | Notas |
|---|---|---|---|---|
| V100 · FITQ_T3P5_T4 + DFlash (verificado E2E) | sparkDash EN Code | 0,0 | 151,52 tok/s | E[tau]=9,81, sin pérdida |
| V100 · FITQ_T3P5_T4 + DFlash (verificado E2E) | sparkDash-KO Prose | 0,0 | 33,75 tok/s | E[tau]=2,22, sin pérdida |

Estos son los únicos resultados publicados en la información disponible; son mediciones del autor con "best-of-3" en una V100. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware
- **VRAM estimada**: 12,05 GiB para el fichero `t3`; 13,75 GiB para `t3p5_t4`; 756 MiB adicionales para el drafter DFlash. El repositorio completo ocupa 28,5 GB.
- **GPU recomendadas por el autor**: RTX 3060 12 GB (modo híbrido de 3 vías o 16 GB full-VRAM) para `t3`; RTX 3090 24 GB o A100 full-VRAM + DFlash para `t3p5_t4`.
- **Cabe en GPU consumer**: sí, en RTX 3060 12 GB (modo híbrido) y en cualquier GPU con 16 GB o más en modo full-VRAM.
- **Opciones de despliegue**: motor propietario `axd` de AmpereXceed-Dense o el hub unificado CUDAXceed (comando de ejemplo: `axd serve --model gemma4_31b_it_fitq_t3p5_t4.gguf --drafter gemma4_31b_it_dflash_fitq_t4.gguf --ctx 32768`). Compatibilidad con vLLM, llama.cpp, Ollama o TGI: no disponible (se trata de GGUF con cuantización FITQ propietaria, no estándar).
- **Latencia y throughput**: 151,52 tok/s en código EN y 33,75 tok/s en prosa KO sobre V100 según las mediciones del autor; no hay datos para otras GPUs.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AX-Gemma-4-31B-it-FITQ | 30,7B | 32.768 | 151,52 tok/s (EN Code, V100) / 33,75 tok/s (KO, V100) | Gemma | Hugging Face, motor `axd`/CUDAXceed |
| google/gemma-4-31B-it | 31B (aprox.) | No disponible | No disponible en esta ficha | Gemma | Hugging Face, pesos oficiales |
| z-lab/gemma-4-31B-it-DFlash | Drafter 5L B=16 | No disponible | No disponible (drafter auxiliar) | No disponible | Hugging Face |

No se dispone de datos de cuantizaciones alternativas de Gemma 4 31B (por ejemplo, formatos GGUF estándar de llama.cpp) dentro de la información proporcionada para realizar una comparación cuantitativa adicional.

## Limitaciones y advertencias
- Cuantización propietaria FITQ: no es un formato GGUF estándar, por lo que no funciona en llama.cpp, Ollama ni vLLM sin el motor para el que fue construido (`axd` / CUDAXceed y sus forks).
- Los benchmarks publicados son del autor, solo en V100, con parámetros "best-of-3" y dos suites propias (sparkDash): no hay validación independiente.
- Idiomas: solo hay verificación explícita de inglés y coreano; el comportamiento en castellano u otros idiomas no está documentado.
- Licencia Gemma: sujeta a las condiciones de uso de Google (Gemma Terms of Use), que incluyen obligaciones y restricciones de uso comercial que deben revisarse antes de desplegar.
- Riesgo de alucinación inherente a un modelo de 31B de generación libre; la documentación no aporta tasas de alucinación medidas.
- El autor no documenta sesgos conocidos; dado que no se publican datos de entrenamiento ni evaluación de seguridad, deberá realizarse una evaluación propia antes de uso en producción.
- El repositorio indica 0 "likes" y madurez baja (creado el 21-12-2026, actualizado el 28-12-2026): conviene verificar los checksums SHA-256 y comprobar la integridad antes de usarlo en entornos productivos.
- La longitud de contexto de 32.768 tokens proviene del ejemplo de arranque del autor, no de una especificación formal del modelo base.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/karwin7664/AX-Gemma-4-31B-it-FITQ
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Drafter DFlash: https://huggingface.co/z-lab/gemma-4-31B-it-DFlash
- Hub unificado CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Motor AmpereXceed-Dense: https://github.com/wjsghk7664/AmpereXceed-Dense
- Cuantizador FITQ: https://github.com/wjsghk7664/fitq-Volta
- Simulador y guía GPU interactiva: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- X (Twitter) del autor: https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664

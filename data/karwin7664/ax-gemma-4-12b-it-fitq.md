# karwin7664/AX-Gemma-4-12B-it-FITQ

## Resumen

AX-Gemma-4-12B-it-FITQ es un repositorio de pesos cuantizados en formato GGUF del modelo google/gemma-4-12B-it, publicado por el usuario karwin7664 y adaptado específicamente para el runtime AmpereXceed-Dense (axd). No se trata de un modelo entrenado desde cero, sino de una conversión cuantizada del modelo oficial de Google, empaquetada junto con un drafter de decodificación especulativa (z-lab/gemma4-12B-it-DFlash, 5 capas, bloque 16) para acelerar la inferencia.

El modelo base tiene 11.907.350.320 parámetros (aproximadamente 11,9 mil millones) y arquitectura densa. La cuantización propietaria FITQ (FITQ_T4 y FITQ_T5) reduce el peso a 5,73 GiB y 7,12 GiB respectivamente, permitiendo ejecutar el modelo completo en VRAM de una única GPU de consumo como una RTX 3060 de 12 GB. El repositorio ocupa 14,2 GB.

Su relevancia radica en el enfoque de despliegue: combina cuantización agresiva (4,13 y 5,13 bits por peso) con decodificación especulativa verificada sin pérdida, lo que permite obtener velocidades de hasta 277 tok/s en una V100 16GB en código y 74 tok/s en prosa coreana. La licencia es la Gemma License de Google, con las restricciones de uso comercial asociadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base google/gemma-4-12B-it) |
| Parametros totales | 11.907.350.320 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (según el ejemplo de arranque con `--ctx 32768`) |
| Tipos de cuantizacion | FITQ_T4 (~4,13 bpw, SQNR 21,59 dB) y FITQ_T5 (~5,13 bpw, SQNR 26,92 dB); drafter DFlash en FITQ_T4 |
| Idiomas soportados | no disponible en metadatos; la model card menciona generación verificada en inglés y coreano |
| Licencia | gemma (Gemma License) |
| Formato de pesos | GGUF (runtime amperexceed-dense / axd) |

## Arquitectura y entrenamiento

El modelo es una conversión cuantizada del modelo oficial google/gemma-4-12B-it, de arquitectura transformer densa con aproximadamente 11,9 mil millones de parámetros. El autor no ha entrenado el modelo: los pesos provienen directamente del checkpoint original de Google y se han cuantizado mediante el esquema FITQ (FITQ_T4 y FITQ_T5) propietario del runtime AmpereXceed-Dense.

La innovación técnica principal del repositorio es el empaquetado de un drafter de decodificación especulativa: z-lab/gemma4-12B-it-DFlash, un modelo de 5 capas con tamaño de bloque 16, también cuantizado en FITQ_T4 (358 MiB). Según la model card, la verificación especulativa es sin pérdida (lossless) y se ha validado en hardware físico con generación coherente en inglés y coreano. El autor publica checksums en SHA256SUMS.txt para verificar la integridad de los artefactos. No se dispone de información sobre datos de entrenamiento del modelo base, composición del dataset ni procesos de RLHF o DPO.

## Capacidades

- Generación de texto en inglés y coreano (verificada en hardware físico según la model card).
- Razonamiento y generación de código: el benchmark sparkDash EN Code reporta 277,06 tok/s con E[τ]=7,08.
- Decodificación especulativa con drafter DFlash incluido, con verificación sin pérdida.
- Compatibilidad con endpoints (tag endpoints_compatible).
- Ejecución en CUDA (tag cuda).
- Capacidades multilingües adicionales: no disponibles en la información proporcionada.
- Soporte de tool calling, agentes o modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Inferencia de código en GPU de consumo: el modelo completo en FITQ_T4 (5,73 GiB) cabe en una RTX 3060 12GB junto con el drafter, permitiendo generar código a velocidades superiores a 250 tok/s en hardware de gama media según los benchmarks del autor.
- Servicio de chat en local con contexto de 32.768 tokens: adecuado para aplicaciones de asistente personal o desarrollo en entornos sin acceso a la nube, gracias a que la cuantización T5 mantiene SQNR de 26,92 dB con solo 7,12 GiB.
- Evaluación de decodificación especulativa: el repositorio sirve como caso de estudio reproducible para medir el impacto del drafter DFlash en throughput y tasa de aceptación (E[τ]) en distintos tipos de tarea (código frente a prosa).
- Despliegue en infraestructura con GPUs Ampere o Volta: los benchmarks en V100 16GB y el soporte CUDA lo hacen apto para clústeres con GPUs de generación anterior donde otros runtimes no ofrecen cuantización nativa.
- Generación de texto en coreano: la verificación de coherencia en coreano (sparkDash-KO) lo hace utilizable en aplicaciones de procesamiento de lenguaje natural para ese idioma, aunque con menor throughput (74,32 tok/s).
- Integración vía endpoints: el tag endpoints_compatible permite exponer el modelo como servicio HTTP (el ejemplo de arranque usa el puerto 8080) para integrarlo en pipelines de aplicaciones existentes.

## Benchmarks y rendimiento

Los únicos datos publicados por el autor son mediciones en hardware físico (V100 16GB, best-of-3, temperatura 0,0):

| Configuracion | Suite | Throughput (tok/s) | E[tau] / Notas |
|---|---|---:|---|
| V100 16GB · FITQ_T4 + DFlash | sparkDash EN Code | 277,06 | E[τ]=7,08, lossless |
| V100 16GB · FITQ_T4 + DFlash | sparkDash-KO Prose | 74,32 | E[τ]=1,90, lossless |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 5,73 GiB para FITQ_T4 y 7,12 GiB para FITQ_T5; el drafter DFlash añade 358 MiB (aproximadamente 597 MiB de VRAM total según la model card).
- GPU recomendadas por el autor: 1× RTX 3060 12GB o 1× RTX 3090 24GB para ajuste completo en VRAM con DFlash; también validado en V100 16GB.
- Cabe en GPU de consumo: sí, en RTX 3060 12GB y superiores.
- Opciones de despliegue: runtime AmpereXceed-Dense (axd) con CUDA; el ejemplo de arranque es `axd serve --model gemma4_12b_it_fitq_t4.gguf --drafter gemma4_12b_it_dflash_fitq_t4.gguf --ctx 32768 --port 8080`. Compatibilidad con vLLM, llama.cpp, Ollama o TGI: no disponible en la información proporcionada.
- Latencia y throughput: 277,06 tok/s en código y 74,32 tok/s en prosa coreana sobre V100 16GB con FITQ_T4 y DFlash.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| AX-Gemma-4-12B-it-FITQ | 11,9B | 32.768 | FITQ_T4 / FITQ_T5 (GGUF) | gemma | Incluye drafter DFlash; runtime axd |
| google/gemma-4-12B-it | 11,9B | no disponible | pesos originales | gemma | Modelo base oficial de Google |
| z-lab/gemma4-12B-it-DFlash | no disponible | no disponible | FITQ_T4 (358 MiB) | no disponible | Drafter especulativo de 5 capas, bloque 16 |

No se dispone de datos de rendimiento de los modelos comparables en la información proporcionada, por lo que la comparativa se limita a parámetros, formato y licencia.

## Limitaciones y advertencias

- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validación de la comunidad ni evidencia independiente de calidad.
- El runtime AmpereXceed-Dense es propietario y poco extendido; no se documenta compatibilidad con ecosistemas estándar como llama.cpp, vLLM u Ollama.
- La cuantización FITQ_T4 (SQNR 21,59 dB) implica pérdida de precisión apreciable frente a los pesos originales; FITQ_T5 (26,92 dB) es más fiel pero requiere más VRAM.
- Los benchmarks publicados son del propio autor y en un único tipo de hardware (V100 16GB); no hay comparación con mediciones independientes.
- La licencia Gemma impone restricciones de uso comercial y obligaciones de atribución que deben revisarse antes de producción.
- Los idiomas verificados son inglés y coreano; el soporte de otros idiomas no está documentado.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada, aunque son inherentes al modelo base Gemma.
- El contexto de 32.768 tokens aparece solo en el ejemplo de arranque; no se confirma como límite máximo oficial del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/karwin7664/AX-Gemma-4-12B-it-FITQ
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Drafter especulativo: https://huggingface.co/z-lab/gemma4-12B-it-DFlash
- Runtime AmpereXceed-Dense: https://github.com/karwin7664/AmpereXceed-Dense

# karwin7664/AX-Qwen3-32B-FITQ

## Resumen

AX-Qwen3-32B-FITQ es una conversión cuantizada en formato GGUF del modelo denso Qwen3-32B de Qwen, publicada por el usuario karwin7664 y diseñada específicamente para el runtime AmpereXceed-Dense (`axd`). El repositorio no contiene un modelo nuevo entrenado desde cero, sino pesos derivados del Qwen3-32B original con un esquema de cuantización propio denominado FITQ, con distintos niveles de precisión (T3, T3P5 y T4) aplicados de forma diferenciada a las capas FFN, de atención y de cabeza de salida.

La propuesta destaca por empaquetar, junto a los pesos principales, dos modelos auxiliares para decodificación especulativa: un drafter DFlash de 5 capas con bloque 16 y un modelo acompañante basado en Qwen3-0.6B. El autor reporta verificación en GPU física (V100 32GB) con generación coherente en inglés y coreano y verificación especulativa sin pérdida, además de checksums SHA256 para integridad.

Su relevancia práctica radica en que permite ejecutar un modelo de 32B parámetros en GPUs de 12-24 GB de VRAM gracias a la cuantización agresiva, y acelera la inferencia mediante decodificación especulativa. La licencia Apache 2.0 heredada del modelo base facilita el uso comercial, aunque el ecosistema de ejecución (`amperexceed-dense`) es poco común y muy específico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen/Qwen3-32B) |
| Parametros totales | 32B (modelo base Qwen3-32B; el recuento del repo no está verificado) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (según el ejemplo de arranque con `--ctx 32768`) |
| Tipos de cuantizacion | FITQ_T3, FITQ_T3P5 y FITQ_T4 (esquema propietario FITQ, con niveles distintos por FFN, atención y cabeza) |
| Idiomas soportados | Inglés y coreano verificados en la model card; el resto no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado, para runtime `axd`) |

## Arquitectura y entrenamiento

El modelo base es Qwen3-32B, un transformer denso de aproximadamente 32.000 millones de parámetros. Sobre él, el autor aplica una cuantización nativa GGUF denominada FITQ con niveles de precisión diferenciados: los archivos `qwen3_32b_fitq_t3.gguf` (12,46 GiB) y `qwen3_32b_fitq_t3p5_t4.gguf` (14,28 GiB) combinan cuantizaciones T3, T3P5 y T4 según el bloque (FFN, atención o cabeza). No se documenta en la información disponible ningún reentrenamiento, ajuste fino, RLHF o DPO adicional: los pesos proceden directamente de la conversión del modelo oficial.

La innovación técnica principal es el empaquetado de decodificación especulativa. Se incluyen dos drafters: `qwen3_32b_dflash_fitq_t4.gguf` (1,23 GiB, drafter DFlash de 5 capas con bloque 16, derivado de AICP-Labs/qwen3-32b-dflash-en-zh) y `qwen3_0.6b_fitq_t4.gguf` (299 MiB, acompañante autorregresivo basado en Qwen3-0.6B). El autor afirma haber verificado end-to-end en hardware físico la coherencia de generación en inglés y coreano y la naturaleza sin pérdida de la verificación especulativa, con checksums en `SHA256SUMS.txt`. No se detalla la composición del dataset de entrenamiento del modelo base en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento heredados de Qwen3-32B (capacidades de razonamiento, código y matemáticas propias de la familia Qwen3).
- Decodificación especulativa integrada mediante drafter DFlash y modelo acompañante Qwen3-0.6B, con verificación sin pérdida según el autor.
- Generación coherente verificada en inglés y coreano (EN + KO) según la model card.
- Ejecución en VRAM reducida gracias a la cuantización FITQ (desde 12 GB en configuración híbrida).
- Compatibilidad con endpoints (`endpoints_compatible` en los tags del repositorio).
- Soporte de tool calling, function calling, agentes, visión o modo de razonamiento explícito: no disponible en la información proporcionada (se heredaría del modelo base, pero no se documenta aquí).

## Casos de uso

- Inferencia local en GPU de gama media: el archivo `qwen3_32b_fitq_t3.gguf` (12,46 GiB) permite ejecutar un modelo de 32B en una RTX 3060 de 12 GB en modo híbrido o en GPUs de 16 GB con carga completa en VRAM, algo inviable con los pesos originales en BF16.
- Servicio de generación de código acelerado: con el drafter DFlash y el perfil FITQ_T3P5_T4, el autor reporta 139,85 tok/s en V100 32GB sobre el suite `sparkDash EN Code`, adecuado para asistentes de código con baja latencia.
- Generación de texto en coreano e inglés: el repositorio verifica coherencia en ambos idiomas, útil para aplicaciones bilingües EN/KO con requisitos de despliegue en hardware modesto.
- Despliegue en servidores con A100 o RTX 3090: el archivo `qwen3_32b_fitq_t3p5_t4.gguf` (14,28 GiB) está recomendado para carga completa en VRAM más decodificación especulativa con DFlash.
- Experimentación con decodificación especulativa: el repositorio incluye drafters listos para usar (`qwen3_32b_dflash_fitq_t4.gguf` y `qwen3_0.6b_fitq_t4.gguf`), lo que facilita probar técnicas de aceleración sin entrenar drafters propios.
- Contexto largo en tareas de análisis: el ejemplo de arranque configura 32.768 tokens de contexto, adecuado para resúmenes de documentos extensos o conversaciones multi-turno largas en entornos con VRAM limitada.
- Integración en pipelines compatibles con endpoints: el tag `endpoints_compatible` sugiere su uso tras una API HTTP (`axd serve --port 8080`), integrable en servicios backend.

## Benchmarks y rendimiento

| Configuracion | Suite | Temp | Throughput (tok/s) | Notas |
|---|---|---:|---:|---|
| V100 32GB · FITQ_T3P5_T4 + DFlash (verificado E2E) | sparkDash EN Code | 0.0 | 139,85 | E[τ]=7,97, sin pérdida |
| V100 32GB · FITQ_T3P5_T4 + DFlash (verificado E2E) | sparkDash-KO Prose | 0.0 | 42,22 | E[τ]=2,43, sin pérdida |

Los datos proceden de la model card del autor, con medición best-of-3 en hardware físico (V100 32GB). No se publican resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 12,46 GiB para `qwen3_32b_fitq_t3.gguf` y 14,28 GiB para `qwen3_32b_fitq_t3p5_t4.gguf`, más el drafter DFlash (1,23 GiB) o el acompañante Qwen3-0.6B (299 MiB) si se usa decodificación especulativa.
- GPU recomendadas según el autor: RTX 3060 12GB (modo híbrido con T3) o GPU de 16 GB para carga completa; RTX 3090 24GB o A100 para T3P5_T4 con DFlash; V100 32GB verificado en las pruebas del autor.
- Cabe en GPU de consumo: sí, en RTX 3060 12GB (híbrido) y en GPUs de 16 GB o superiores con carga completa.
- Opciones de despliegue: runtime `axd` (AmpereXceed-Dense), con el comando `axd serve --model qwen3_32b_fitq_t3p5_t4.gguf --drafter qwen3_32b_dflash_fitq_t4.gguf --ctx 32768 --port 8080`. Compatibilidad con vLLM, llama.cpp, Ollama o TGI: no disponible en la información proporcionada (el formato es GGUF, pero el esquema FITQ es propietario).
- Latencia y throughput: 139,85 tok/s en código EN y 42,22 tok/s en prosa KO sobre V100 32GB con decodificación especulativa (temperatura 0,0, best-of-3).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AX-Qwen3-32B-FITQ | 32B (base Qwen3-32B) | 32.768 tokens | 139,85 tok/s (EN Code, V100 32GB) | Apache 2.0 | GGUF, runtime `axd` |
| Qwen/Qwen3-32B (original) | 32B | No disponible en esta ficha | No disponible | Apache 2.0 | Safetensors, ecosistema estándar |
| AICP-Labs/qwen3-32b-dflash-en-zh | Drafter DFlash (5 capas, bloque 16) | No disponible | No disponible | No disponible | GGUF, incluido como drafter |
| Qwen/Qwen3-0.6B | 0,6B | No disponible en esta ficha | No disponible | Apache 2.0 | Safetensors/GGUF, incluido como acompañante |

La comparativa se limita a los artefactos mencionados en la información disponible; no se dispone de datos de rendimiento de los modelos alternativos para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Es una conversión cuantizada, no un modelo nuevo: hereda las limitaciones, sesgos y riesgos de alucinación de Qwen3-32B, y la cuantización FITQ puede introducir degradaciones adicionales no cuantificadas en la información disponible.
- El ecosistema de ejecución (`amperexceed-dense` / `axd`) es propietario y poco extendido; no se confirma compatibilidad con runtimes estándar como llama.cpp, vLLM u Ollama, lo que limita la portabilidad.
- El esquema FITQ no está documentado en detalle en la información proporcionada (solo niveles T3, T3P5 y T4), por lo que la reproducibilidad y la comparabilidad con cuantizaciones estándar (Q4_K_M, Q8_0, etc.) no están garantizadas.
- Los benchmarks reportados son del propio autor, en un único hardware (V100 32GB) y con un suite propio (`sparkDash`), no validados de forma independiente.
- Idiomas verificados limitados a inglés y coreano; el comportamiento en castellano u otros idiomas no está documentado.
- El recuento de parámetros del repositorio no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3-32B y de los drafters incluidos (licencia de `AICP-Labs/qwen3-32b-dflash-en-zh` no disponible).
- El repositorio tiene 0 likes y 1470 descargas en el momento de la consulta, lo que indica una validación comunitaria muy escasa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/karwin7664/AX-Qwen3-32B-FITQ
- Modelo base: https://huggingface.co/Qwen/Qwen3-32B
- Drafter DFlash: https://huggingface.co/AICP-Labs/qwen3-32b-dflash-en-zh
- Modelo acompañante: https://huggingface.co/Qwen/Qwen3-0.6B
- Runtime AmpereXceed-Dense: https://github.com/wjsghk7664/AmpereXceed-Dense

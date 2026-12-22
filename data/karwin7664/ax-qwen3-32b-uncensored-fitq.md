# karwin7664/AX-Qwen3-32B-Uncensored-FITQ

## Resumen

AX-Qwen3-32B-Uncensored-FITQ es un repositorio de pesos GGUF cuantizados de forma nativa para el motor de inferencia AmpereXceed-Dense (`axd`), derivado directamente del modelo base `roslein/Qwen3-32B-abliterated`, una variante "abliterated" (sin mecanismos de rechazo) de Qwen3-32B en arquitectura densa. Lo publica el usuario karwin7664 y se distribuye bajo licencia Apache 2.0.

El repositorio no contiene un modelo nuevo entrenado desde cero, sino una conversión cuantizada en formatos propietarios FITQ (FITQ_T3, FITQ_T3P5, FITQ_T4) orientada a reducir el peso en VRAM de un modelo de 32B paramétros hasta 12,46 GiB, permitiendo su ejecución en GPUs de consumo como una RTX 3060 de 12 GB o una RTX 3090 de 24 GB. Incluye además dos borradores para decodificación especulativa: un drafter DFlash de 5 capas con bloque 16 (1,23 GiB) y un companion Qwen3-0.6B (299 MiB).

Su relevancia radica en la combinación de tres factores poco habituales: cuantización nativa con precisión mixta por componente (FFN, atención y cabeza de salida con niveles distintos), decodificación especulativa sin pérdida verificada en hardware real (V100 16 GB) y eliminación del filtrado de contenido del modelo original. El contexto declarado en el ejemplo de arranque es de 32 768 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-32B), cuantizacion FITQ con precision mixta por componente |
| Parametros totales | 32B (segun nombre del modelo base Qwen3-32B; recuento no verificado) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32 768 tokens (valor usado en el comando de ejemplo `--ctx 32768`) |
| Tipos de cuantizacion | FITQ_T3 (FFN T3 + atencion T3P5 + cabeza T4), FITQ_T3P5_T4 (FFN T3P5 + atencion/cabeza T4), FITQ_T4 |
| Idiomas soportados | No disponible (la model card menciona generacion coherente en ingles y coreano; no se declara lista oficial de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizacion nativa FITQ para el motor `axd`) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-32B en su variante densa, sobre la que se ha aplicado una técnica de "abliteration" (ablación de direcciones de rechazo en los pesos) para eliminar los mecanismos de negativa del modelo original. No se dispone de información sobre el proceso de entrenamiento, número de tokens, composición del dataset ni si hubo etapas de RLHF o DPO en el modelo base, y la model card no documenta el procedimiento de abliteration empleado.

La innovación técnica del repositorio está en la cuantización FITQ: asignación de niveles de precisión distintos por bloque funcional (FFN, atención y cabeza de salida), lo que permite reducir el tamaño a 12,46 GiB en la variante T3 o 14,28 GiB en la T3P5_T4. Se acompaña de decodificación especulativa con un drafter DFlash de 5 capas y tamaño de bloque 16, más un companion Qwen3-0.6B como borrador autorregresivo. La model card declara verificación sin pérdida ("lossless") de la verificación especulativa y coherencia de generación en inglés y coreano sobre GPU física, con sumas de comprobación en `SHA256SUMS.txt`.

## Capacidades

- Generación de texto en inglés y coreano (según verificación declarada por el autor).
- Generación de código: el benchmark principal se ejecuta sobre un conjunto de prompts de código en inglés (`sparkDash EN Code`).
- Razonamiento y matemáticas: capacidades heredadas de Qwen3-32B; no se documentan resultados específicos en la model card.
- Decodificación especulativa integrada mediante drafter DFlash y companion Qwen3-0.6B, con verificación sin pérdida declarada.
- Ejecución en modo híbrido (parte de los pesos en VRAM y parte en RAM/CPU) o en VRAM completa según la variante.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Modo "uncensored": ausencia de mecanismos de rechazo tras la abliteration.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Inferencia local en GPU de consumo: la variante T3 (12,46 GiB) cabe en una RTX 3060 de 12 GB en modo híbrido o en 16 GB en VRAM completa, lo que permite ejecutar un modelo de 32B en equipos domésticos sin servidor dedicado.
- Generación de código asistida en estación de trabajo: con 112,14 tok/s en prompts de código (V100 16 GB, FITQ_T3 + DFlash) y decodificación especulativa sin pérdida, es adecuado para autocompletado interactivo y generación de funciones en un IDE local.
- Servicio de inferencia con API compatible: `axd serve` expone un endpoint HTTP en el puerto 8080 con contexto de 32 768 tokens, utilizable como backend de aplicaciones internas o prototipos.
- Procesamiento de documentos largos: la ventana de 32 768 tokens permite resumir, extraer información o responder preguntas sobre contratos, informes técnicos o código fuente extenso en una sola pasada.
- Investigación sobre alineación y seguridad: al tratarse de una variante abliterated, sirve como objeto de estudio para medir el efecto de la ablación de direcciones de rechazo sobre el comportamiento del modelo.
- Evaluación de cuantización de precisión mixta: comparar FITQ_T3 frente a FITQ_T3P5_T4 sobre el mismo modelo base permite analizar el compromiso entre tamaño (12,46 vs 14,28 GiB) y calidad de salida.
- Despliegue en servidores con GPU de datacenter antiguas: la verificación en V100 16 GB demuestra funcionamiento en hardware sin soporte de tipos de dato modernos, relevante para infraestructura heredada.
- Generación de prosa en coreano: el benchmark `sparkDash-KO Prose` (32,85 tok/s en V100) indica uso viable para contenido en coreano, aunque con menor throughput que en código.

## Benchmarks y rendimiento

Datos declarados por el autor, medidos en hardware real (V100 16 GB), mejor de 3 ejecuciones, temperatura 0.0:

| Configuracion | Suite de prompts | Throughput (tok/s) | E[tau] / Notas |
|---|---|---:|---|
| V100 16GB · FITQ_T3 + DFlash (VRAM completa) | sparkDash EN Code | 112,14 | E[τ]=7,50, sin pérdida |
| V100 16GB · FITQ_T3 + DFlash (VRAM completa) | sparkDash-KO Prose | 32,85 | E[τ]=2,22, sin pérdida |
| V100 16GB · FITQ_T3P5_T4 + DFlash (hibrido 3 vias) | sparkDash EN Code | 38,88 | E[τ]=7,50, sin pérdida |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la información disponible. Las cifras anteriores miden throughput de inferencia, no calidad de respuesta.

## Requisitos de hardware

- VRAM para inferencia: 12,46 GiB (FITQ_T3), 14,28 GiB (FITQ_T3P5_T4), más 1,23 GiB del drafter DFlash y 299 MiB del companion Qwen3-0.6B si se usan decodificación especulativa.
- GPU recomendadas según el autor: RTX 3060 12 GB (modo híbrido con T3), 16 GB en VRAM completa, RTX 3090 24 GB, A100, y V100 16 GB (verificado).
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB (híbrido) y cualquier GPU de 16 GB o más en VRAM completa.
- Opciones de despliegue: motor `axd` (AmpereXceed-Dense) mediante `axd serve --model ... --drafter ... --ctx 32768 --port 8080`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, dado que el formato FITQ es específico del motor.
- Latencia y throughput: 112,14 tok/s en código y 32,85 tok/s en prosa coreana sobre V100 16 GB con FITQ_T3 + DFlash; 38,88 tok/s en código con FITQ_T3P5_T4 en modo híbrido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / motor | Licencia | Notas |
|---|---|---|---|---|---|
| AX-Qwen3-32B-Uncensored-FITQ | 32B denso | 32 768 | GGUF FITQ / `axd` | Apache 2.0 | Cuantizacion propietaria, decodificacion especulativa incluida |
| roslein/Qwen3-32B-abliterated | 32B denso | No disponible | Pesos originales | No disponible | Modelo base del que deriva este repositorio |
| Qwen/Qwen3-32B | 32B denso | No disponible en la informacion | Safetensors, GGUF (comunidad) | Apache 2.0 | Modelo original con filtrado de contenido activo |
| Qwen/Qwen3-0.6B | 0,6B denso | No disponible en la informacion | Safetensors, GGUF | Apache 2.0 | Usado aqui como companion drafter |

No se dispone de datos comparativos de rendimiento frente a alternativas cuantizadas estándar (por ejemplo, cuantizaciones GGUF convencionales de Qwen3-32B) en la información proporcionada.

## Limitaciones y advertencias

- Modelo "uncensored": la abliteration elimina los mecanismos de rechazo, por lo que puede generar contenido dañino, ilegal o sesgado sin filtros; no es adecuado para aplicaciones orientadas al público sin una capa de moderación externa.
- Riesgo de alucinación: inherente a los modelos de 32B; no se han publicado evaluaciones de fidelidad factual.
- Idiomas: solo se declara verificación en inglés y coreano; el rendimiento en castellano u otros idiomas no está documentado.
- Formato propietario: los pesos FITQ requieren el motor `axd`; no hay constancia de compatibilidad con llama.cpp, vLLM u otros runners, lo que limita la portabilidad.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base abliterated puede arrastrar obligaciones o restricciones no documentadas en este repositorio.
- Recuento de parámetros no verificado: el tamaño de 32B procede del nombre del modelo base, no de un recuento comprobado.
- Repositorio con 0 likes y 1389 descargas: proyecto de autor individual sin revisión comunitaria extensa; la verificación de integridad depende de `SHA256SUMS.txt` publicado por el propio autor.
- Fecha de creación declarada en 2026-12-21: conviene verificar la procedencia y el estado del repositorio antes de usarlo en producción.
- El modo híbrido reduce el throughput de forma significativa (38,88 frente a 112,14 tok/s en el benchmark de código).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/karwin7664/AX-Qwen3-32B-Uncensored-FITQ
- Modelo base: https://huggingface.co/roslein/Qwen3-32B-abliterated
- Motor AmpereXceed-Dense: https://github.com/wjsghk7664/AmpereXceed-Dense
- Drafter DFlash: https://huggingface.co/AICP-Labs/qwen3-32b-dflash-en-zh
- Companion Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B

# karwin7664/VX-Gemma-4-12B-it-Uncensored-VTQ

## Resumen

VX-Gemma-4-12B-it-Uncensored-VTQ es una cuantización GGUF del modelo huihui-ai/Huihui-gemma-4-12B-it-abliterated, una versión "abliterada" (sin mecanismos de rechazo) de Gemma 4 12B IT, realizada por el usuario karwin7664 con la herramienta VTQ 1.0 y orientada al runtime propio VoltaXceed-Dense. Se trata, por tanto, de una distribución derivada de tercera parte: no es un modelo entrenado desde cero, sino una conversión cuantizada de pesos ya existentes.

El interés de la publicación radica en el ecosistema que la acompaña: pesos GGUF con cuantización vectorial-calibrada sin calibración (VTQ), con dos niveles de precisión publicados (VTQ_T4 a ~4,13 bpw y VTQ_T5 a ~5,13 bpw) y un drafter de decodificación especulativa incluido (z-lab/gemma4-12B-it-DFlash, 5 capas y bloque de 16). El conjunto está pensado para ejecutarse a máxima velocidad en GPUs Volta y arquitecturas posteriores mediante los repositorios CUDAXceed y sus forks.

Los metadatos del Hub indican 11.907.350.320 parámetros de pesos y un tamaño de repositorio de 14,2 GB, con 3.530 descargas y actualización el 28 de diciembre de 2026. La licencia declarada es `gemma`, heredada del modelo base, y la información sobre idiomas y pipeline no está disponible en los metadatos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (según etiqueta `voltaxceed-dense`; arquitectura interna de Gemma 4 no detallada) |
| Parámetros totales | 11.907.350.320 (11,9 B) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la información proporcionada (la model card menciona KV de 32K como escenario de ajuste en V100) |
| Tipos de cuantización | VTQ_T4 (~4,13 bpw, SQNR 22,31 dB) y VTQ_T5 (~5,13 bpw, SQNR 28,37 dB); drafter DFlash en VTQ_T4 |
| Idiomas soportados | No disponibles en los metadatos; la verificación del autor cita generación coherente en inglés y coreano |
| Licencia | gemma |
| Formato de pesos | GGUF (v3, cuantización vectorial/lattice VTQ 1.0) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer denso de aproximadamente 11,9 mil millones de parámetros, derivado de Gemma 4 12B IT. El autor de la model card original, huihui-ai, aplicó la técnica de "abliteration" sobre la versión instruct para eliminar las direcciones de activación asociadas al rechazo de peticiones, produciendo una variante sin filtros de contenido. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni el uso de RLHF, DPO u otros métodos de alineamiento posteriores al entrenamiento.

La contribución propia de este repositorio es la conversión a GGUF mediante VTQ 1.0, un cuantizador vectorial-calibrado sin calibración que produce dos niveles de precisión (T4 y T5) con valores de SQNR medidos de 22,31 dB y 28,37 dB respectivamente. Además, se empaqueta un drafter de decodificación especulativa DFlash de 5 capas con tamaño de bloque 16, entrenado por z-lab para el modelo Gemma 4 12B, que permite verificación sin pérdida durante la generación. El autor declara verificación de integridad extremo a extremo en GPU física con sumas de comprobación en `SHA256SUMS.txt`.

## Capacidades

- Generación de texto y conversación multi-turno en modo instruct.
- Respuestas sin mecanismos de rechazo (modelo "abliterado"), pensado para contenido que los modelos alineados estándar filtran.
- Decodificación especulativa con el drafter DFlash incluido, con verificación sin pérdida de la salida del modelo objetivo.
- Ejecución cuantizada en VRAM completa en GPUs de 12 GB o más, en el ecosistema VoltaXceed-Dense / CUDAXceed.
- Generación verificada en inglés y coreano según la model card; cobertura completa de idiomas no disponible.
- Compatibilidad con endpoints HTTP del Hub (etiqueta `endpoints_compatible`).
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni matemáticas avanzadas en la información proporcionada.

## Casos de uso

- Despliegue en GPUs Volta o Turing con 12-16 GB de VRAM: la variante VTQ_T4 (5,73 GiB) permite ejecutar el modelo completo en VRAM con drafter DFlash y caché KV de 32K en una única V100 16 GB, algo viable para laboratorios con hardware de generación anterior.
- Investigación sobre alineamiento y censura: la versión abliterada permite estudiar qué comportamientos se eliminan al intervenir direcciones de activación, comparando respuestas frente a Gemma 4 12B IT estándar.
- Evaluación de cuantización: los dos niveles VTQ con SQNR documentado (22,31 dB y 28,37 dB) sirven para medir la degradación de calidad frente a bpw en tareas de generación, con el drafter como control de verificación sin pérdida.
- Generación de código asistida por decodificación especulativa: el drafter DFlash de bloque 16 reduce el número de pasos de decodificación en tareas de código estructurado, un escenario que la model card incluye en sus benchmarks (`sparkDash EN Structured`).
- Aplicaciones de escritura creativa sin filtros editoriales: el modelo puede emplearse en escenarios donde los filtros de contenido de un modelo alineado bloquean solicitudes legítimas de ficción o análisis sensible, siempre bajo responsabilidad del operador.
- Integración como backend HTTP mediante la etiqueta `endpoints_compatible`, exponiendo el modelo en un servicio interno compatible con la API del Hub, aunque con las precauciones de licencia y contenido que se detallan más abajo.

## Benchmarks y rendimiento

La model card incluye mediciones en GPU real (V100 16 GB, suite `sparkDash` EN y `sparkDash-KO`, mejor de tres ejecuciones). Los datos completos aparecen truncados en la información proporcionada:

| Configuración | Suite | Temp | Throughput | Notas |
|---|---|---:|---:|---|
| V100 16 GB, VTQ_T4, AR puro | sparkDash EN Code | 0,0 | 73,18 tok/s | E[tau] 1,00 (línea base) |
| V100 16 GB, VTQ_T4 + DFlash | sparkDash EN Structured (1→200) | No disponible | No disponible (dato truncado) | Resultado incompleto en la fuente |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni benchmarks académicos estándar. No se han inventado cifras.

## Requisitos de hardware

- VRAM estimada: 5,73 GiB para VTQ_T4 y 7,12 GiB para VTQ_T5 en pesos, más el drafter DFlash (358 MiB de pesos, unos 597 MiB de VRAM totales según la model card) y la caché KV, que la card contabiliza como 32K de longitud de contexto en el caso de 12 GB.
- GPU de referencia verificada: 1× NVIDIA V100 16 GB (arquitectura Volta, sm_70), target primario de VoltaXceed-Dense.
- GPUs compatibles declaradas por el ecosistema CUDAXceed: Volta (V100, Titan V), Turing (Quadro RTX 6000/8000, 2080 Ti, T4), Ampere (A100, CMP 170HX, RTX 30), Ada (RTX 40, L40S, RTX 6000 Ada), Hopper (H100, H200, GH200) y Blackwell (B200, RTX PRO 6000, RTX 50, DGX Spark).
- Cabe en GPU de consumo: sí, el paquete VTQ_T4 está dimensionado para GPUs de 12 GB o más; la V100 es un caso de prueba, por lo que RTX 3080/3090 y RTX 4090 son compatibles según el rango declarado.
- Opciones de despliegue: runtime propio VoltaXceed-Dense o el hub CUDAXceed y sus forks por arquitectura; con exportadores GGUF adicionales (llama.cpp, Ollama, vLLM) la compatibilidad no está documentada, ya que la cuantización VTQ es específica del ecosistema del autor.
- Throughput medido: 73,18 tok/s en V100 16 GB con VTQ_T4 en autoregresión pura sobre el prompt de código; el rendimiento con DFlash aparece truncado en la fuente. Latencia no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VX-Gemma-4-12B-it-Uncensored-VTQ | 11,9 B denso | No disponible | VTQ_T4 / VTQ_T5 (GGUF) | gemma | Hugging Face (3.530 descargas) |
| huihui-ai/Huihui-gemma-4-12B-it-abliterated | ~12 B denso | No disponible | Pesos completos (formato no confirmado) | gemma | Hugging Face, modelo base de este repositorio |
| Gemma 4 12B IT (referencia) | ~12 B denso | No disponible | Varios (GGUF, safetensors) | gemma | Google / Hugging Face |
| z-lab/gemma4-12B-it-DFlash | Drafter 5L, bloque 16 | No aplica | Pesos del drafter | No disponible | Hugging Face |

No se dispone de benchmarks comparativos publicados entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La licencia `gemma` impone las condiciones de uso del modelo Gemma original (política de uso prohibido de Google); aunque técnicamente el modelo esté "abliterado", las restricciones de licencia se heredan del modelo base y deben revisarse antes de cualquier uso comercial.
- El proceso de abliteración elimina el rechazo de peticiones, lo que aumenta el riesgo de generar contenido dañino, ilegal o inexacto sin advertencia al usuario; no debe exponerse al público sin capas de moderación propias.
- El repositorio es de terceros (karwin7664) y la ejecución depende de un runtime propio (VoltaXceed-Dense / CUDAXceed) con compatibilidad no verificada fuera de ese ecosistema; la resolución de problemas y el soporte son limitados.
- Riesgo de alucinación inherente a un modelo de ~12 B sin datos de evaluación estándar publicados (sin MMLU, HumanEval ni GSM8K) para cuantificar su fiabilidad.
- La información sobre idiomas y longitud de contexto no está disponible en los metadatos; la verificación del autor solo cita inglés y coreano.
- Los benchmarks publicados son de rendimiento (hardware), no de calidad, y están parcialmente truncados en la fuente; la única cifra completa es 73,18 tok/s en AR puro.
- La cuantización VTQ a ~4,13 bpw implica pérdida de precisión medible (SQNR 22,31 dB); para tareas sensibles conviene usar VTQ_T5 (28,37 dB).
- Los identificadores de la búsqueda web no guardan relación con el modelo y no se han utilizado como fuente.

## Enlaces

- [Modelo en Hugging Face: karwin7664/VX-Gemma-4-12B-it-Uncensored-VTQ](https://huggingface.co/karwin7664/VX-Gemma-4-12B-it-Uncensored-VTQ)
- [Modelo base: huihui-ai/Huihui-gemma-4-12B-it-abliterated](https://huggingface.co/huihui-ai/Huihui-gemma-4-12B-it-abliterated)
- [Drafter especulativo: z-lab/gemma4-12B-it-DFlash](https://huggingface.co/z-lab/gemma4-12B-it-DFlash)
- [Runtime VoltaXceed-Dense](https://github.com/wjsghk7664/VoltaXceed-Dense)
- [Hub CUDAXceed](https://github.com/wjsghk7664/CUDAXceed)
- [Simulador interactivo de configuración GPU](https://wjsghk7664.github.io/CUDAXceed/)
- [Discussions y benchmarks de CUDAXceed](https://github.com/wjsghk7664/CUDAXceed/discussions)
- [Herramienta VTQ (cuantizador GGUF v3)](https://github.com/wjsghk7664/VTQ)
- [X: @CudaXceed](https://x.com/CudaXceed)
- [Patrocinio del autor](https://github.com/sponsors/wjsghk7664)

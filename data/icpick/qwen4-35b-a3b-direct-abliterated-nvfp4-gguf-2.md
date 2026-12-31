# IcPick/Qwen4-35B-A3B-Direct-abliterated-NVFP4-GGUF

## Resumen

Qwen4-35B-A3B-Direct-abliterated-NVFP4-GGUF es una cuantización GGUF en formato NVFP4 del modelo Qwen4-35B-A3B, una arquitectura Mixture-of-Experts (MoE) de Qwen con 35.000 millones de parámetros totales y 3.000 millones activos, publicada por el usuario IcPick el 6 de diciembre de 2026. La variante "Direct-abliterated" aplica abliteración de baja KLD en inglés y chino para reducir los rechazos del modelo ("uncensored"), e introduce un modo de razonamiento directo y conciso con etiquetas think reducidas en un 85 %.

El repositorio añade componentes de despliegue orientados a una sola GPU Blackwell de 32 GB: un decodificador especulativo externo DFlash2 en cuantización Q8, Multi-Token Prediction (MTP) integrado y un adaptador multimodal mmproj para visión-lenguaje, con soporte declarado de contexto de 1 millón de tokens mediante una técnica de KVMem con offload a RAM de host. El paquete se distribuye en llama.cpp y la sanción apache-2.0.

Su relevancia ahora radica en que combina, en un único archivo de 39,67 GiB, razonamiento conciso, tool-calling, visión y contexto muy largo con decodificación especulativa, lo que permite ejecutar un MoE de 35B con ventana de 1M en hardware de consumo/prosumer, con más de 11.300 descargas registradas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture-of-Experts) transformer; modelo base Qwen/Qwen4-35B-A3B |
| Parametros totales | 56.376.752.001 (metadatos del Hub); nombre del modelo: 35B totales / 3B activos |
| Parametros activos | 3.000 millones (A3B) |
| Longitud de contexto | 1M (1.048.576) tokens, con KVMem y KV-cache offload |
| Tipos de cuantizacion | NVFP4 (GGUF, 39,67 GiB); decodificador especulativo DFlash2 en Q8; mmproj multimodal |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (single-file NVFP4), con mmproj y DFlash2 externos |

## Arquitectura y entrenamiento

El modelo es un transformer Mixture-of-Experts derivado de Qwen/Qwen4-35B-A3B, con 35B parámetros totales y 3B activos por token, lo que reduce el coste de inferencia a cambio de mayor memoria de pesos. Esta ficha corresponde a una cuantización NVFP4 de baja precisión (39,67 GiB) realizada por IcPick sobre las versiones RadixArk Qwen4-35B-A3B-NVFP4 y Qwen4-35B-A3B-Dflash2, que a su vez derivan del modelo base Qwen4-35B-A3B.

Sobre el modelo base se aplica abl iteración (eliminación de direcciones de rechazo) con lógica de minimizar la divergencia KLD en inglés y chino, y un ajuste "direct-thinking" que acorta las etiquetas think en un 85 %. Para acelerar la generación se incluye un decodificador especulativo externo DFlash2 en Q8 y Multi-Token Prediction (MTP) integrado, y para el contexto de 1M tokens se usa una técnica de KVMem con offload del KV-cache a la RAM del host. No se dispone en la información proporcionada del número de tokens de entrenamiento, composición del dataset ni del proceso de alineamiento (RLHF/DPO) del modelo base.

## Capacidades

- Generación de texto y razonamiento multi-paso con modo "thinking" directo y conciso (etiquetas think reducidas en 85 %).
- Tool calling y function calling, con etiqueta explícita en el repositorio.
- Capacidades de agente y razonamiento multi-paso.
- Visión-lenguaje: pipeline image-text-to-text con adaptador mmproj para entrada de imágenes.
- Multilingüe: inglés y chino (en, zh).
- Contexto extremo de 1 millón de tokens con KVMem y offload de KV-cache a RAM de host.
- Decodificación especulativa mediante DFlash2 y MTP para reducir latencia de decodificación.
- Conversacional, compatible con endpoints.

## Casos de uso

- Atención al cliente automatizada: conversaciones multi-turno con contexto de hasta 1M tokens, lo que permite mantener historiales extensos de cliente y base de conocimiento en una sola ventana gracias a la técnica KVMem con offload.
- Generación de código en producción: soporta tool calling, por lo que puede integrarse en pipelines de CI/CD para generar parches, ejecutar herramientas de análisis estático y devolver diffs estructurados.
- Análisis de documentos largos en inglés o chino: con 1M de contexto se pueden procesar contratos, informes o repositorios completos sin fragmentar, manteniendo coherencia entre secciones.
- Asistente multimodal: la pipeline image-text-to-text con mmproj permite describir capturas, extraer texto de imágenes o responder preguntas sobre diagramas en inglés y chino.
- Agentes autónomos de varios pasos: el modo de razonamiento directo reduce la verbosidad del canal think y acelera bucles de planificación-acción basados en tool calling.
- Despliegue en una sola GPU Blackwell de 32 GB: el archivo NVFP4 de 39,67 GiB está pensado para ejecución single-GPU con llama.cpp, adecuado para prototipos y entornos prosumer con presupuesto de VRAM limitado.
- Investigación en modelos sin filtros ("abliterated"): útil para estudios de seguridad y evaluaciones de alineamiento donde se necesita un modelo con menores tasas de rechazo en inglés y chino.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el archivo NVFP4 ocupa 39,67 GiB, por lo que no cabe en GPUs de 24 GB en su totalidad; con offload parcial del KV-cache a RAM de host (KVMem) el diseño apunta a una única GPU Blackwell de 32 GB.
- GPU recomendadas: Blackwell de 32 GB (por ejemplo RTX 5090 o equivalente) para la configuración de referencia; GPUs de 48 GB o más (A6000/A100/H100) permiten margen adicional o mayor contexto en VRAM.
- Consumidor: no cabe íntegro en RTX 4090 (24 GB) ni en GPUs menores; requeriría offload agresivo a RAM de host o cuantizaciones más agresivas no disponibles en la información.
- Despliegue: llama.cpp (formato GGUF y mmproj), con decodificador DFlash2 en Q8 y MTP; la información del repositorio cita un motor KVMem propio (repositorio GitHub del autor) para contexto de 1M.
- Latencia y throughput estimados: no disponible en la información proporcionada; el diseño incorpora decodificación especulativa (DFlash2 + MTP) diseñada para reducir la latencia de decodificación.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Direct-abliterated-NVFP4-GGUF | 35B totales / 3B activos (56.376.752.001 según Hub) | 1M | apache-2.0 | Hugging Face (GGUF, 11.302 descargas, 3 likes) | Abliterado, NVFP4, multimodal mmproj, DFlash2 + MTP, en/zh |
| Qwen/Qwen4-35B-A3B | 35B / 3B | no disponible | no disponible | Hugging Face (modelo base) | Modelo base sin ablación ni cuantización NVFP4 |
| RadixArk/Qwen4-35B-A3B-NVFP4 | 35B / 3B | no disponible | no disponible | Hugging Face | Variante NVFP4 del mismo base, sin ablación declarada |
| RadixArk/Qwen4-35B-A3B-Dflash2 | 35B / 3B | no disponible | no disponible | Hugging Face | Variante con decodificador especulativo DFlash2 |

Los datos de parámetros, contexto y licencia de los modelos comparables no están detallados en la información proporcionada más allá de la relación de modelo base declarada.

## Limitaciones y advertencias

- La abliteración reduce los rechazos y puede incrementar la generación de contenido sensible o inapropiado; no debe usarse en producción expuesta a usuarios sin filtros post-proceso.
- Existe riesgo de alucinación, como en todo modelo de lenguaje; la cuantización NVFP4 puede añadir degradación de calidad respecto al modelo en precisión completa, aunque se reporta bajo KLD en el proceso de ablación.
- Soporte lingüístico declarado limitado a inglés y chino; no hay evidencia de rendimiento en castellano en la información disponible.
- El contexto de 1M requiere el motor KVMem y offload a RAM de host; sin ese stack, la ventana efectiva estará limitada por la VRAM disponible.
- La licencia apache-2.0 permite uso comercial, pero el modelo base y las cuantizaciones intermedias deben verificarse individualmente (no se detalla su licencia en la información proporcionada).
- El repositorio es de 129,1 GB por los múltiples archivos y cuantizaciones; el archivo NVFP4 de 39,67 GiB no cabe íntegro en GPUs consumer de 24 GB.
- El pipeline está marcado como image-text-to-text; la calidad de la componente de visión depende del mmproj y no hay benchmarks publicados.
- El modelo fue creado el 2026-12-06 y actualizado el 2026-12-28, por lo que el material de evaluación aún es escaso.

## Enlaces

- Hugging Face: https://huggingface.co/IcPick/Qwen4-35B-A3B-Direct-abliterated-NVFP4-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante NVFP4 base: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Variante DFlash2 base: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Repositorio relacionado del autor (1M KVMem): https://huggingface.co/IcPick/Qwen4-35B-A3B-abliterated-Dflash2-1M-KV-Tuned-NVFP4-GGUF
- Motor KVMem y scripts: https://github.com/IcPick/kvmem-qwen4-nvfp4/releases
- Descarga directa del archivo NVFP4: https://huggingface.co/IcPick/Qwen4-35B-A3B-Direct-abliterated-NVFP4-GGUF/resolve/main/Qwen4-35B-A3B-abliterated-Dflash2-1M-KV-Tuned-NVFP4.gguf

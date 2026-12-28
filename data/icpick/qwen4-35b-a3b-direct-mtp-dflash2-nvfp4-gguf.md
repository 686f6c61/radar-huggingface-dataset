# IcPick/Qwen4-35B-A3B-Direct-MTP-DFlash2-NVFP4-GGUF

## Resumen

Qwen4-35B-A3B-Direct-MTP-DFlash2-NVFP4-GGUF es una cuantización en formato GGUF NVFP4 del modelo MoE Qwen4-35B-A3B, publicada por el usuario IcPick. El modelo base es un transformer de mezcla de expertos de Qwen con 35B de parámetros totales y aproximadamente 3B activos por token, orientado a razonamiento, generación de código, tool calling y tareas multimodales de imagen-texto.

La ficha corresponde a una variante modificada: ha sido sometida a un proceso de "abliteration" (eliminación de rechazos) en inglés y chino con bajo KLD, incorpora un modo de pensamiento conciso ("direct-thinking") con etiquetas think reducidas, soporte de decodificación especulativa mediante DFlash2 y MTP (multi-token prediction), proyector multimodal mmproj para visión, y ajustes de KV cache con offload a memoria del sistema para alcanzar hasta 1M tokens de contexto en una única GPU Blackwell de 32 GB.

Es relevante ahora porque permite ejecutar en local un MoE de 35B con contexto de un millón de tokens y capacidad de visión sobre hardware de consumo de gama alta (RTX 5090 de 32 GB u similar), algo que con cuantizaciones tradicionales de 4 bits no cabría en VRAM sin offload agresivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con MTP y decodificación especulativa DFlash2 |
| Parametros totales | 35B (metadatos del Hub: 56.376.752.001 pesos totales en el repo) |
| Parametros activos | ~3B (según nomenclatura A3B) |
| Longitud de contexto | Hasta 1M tokens con tuning KVMem y offload a RAM del host |
| Tipos de cuantizacion | NVFP4 (GGUF); este repositorio contiene la variante NVFP4 |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (NVFP4) con mmproj multimodal; tamaño del repo 129,1 GB |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de transformer con mezcla de expertos (MoE): 35B de parámetros totales con aproximadamente 3B activos por token, lo que reduce el coste de inferencia respecto a un modelo denso del mismo tamaño. Sobre esa base, esta variante añade MTP (multi-token prediction) integrado y decodificación especulativa externa mediante DFlash2-Q8, orientada a aumentar el throughput de generación.

El proceso de adaptación incluye abliteration de bajo KLD para inglés y chino (eliminación de los mecanismos de rechazo del modelo, resultando en una variante sin filtros de contenido), un modo de razonamiento "direct-thinking" con reducción declarada del -85% de etiquetas think para respuestas más concisas, y un mmproj para capacidades de visión-lenguaje. No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento en inglés y chino con modo de pensamiento conciso (etiquetas think reducidas).
- Generación de código y matemáticas, heredadas del modelo base Qwen4-35B-A3B.
- Tool calling y function calling, según los tags del repositorio.
- Capacidad multimodal de imagen-texto mediante mmproj (pipeline image-text-to-text).
- Contexto extensible hasta 1M tokens mediante tuning específico de KV cache y offload a RAM del host.
- Decodificación especulativa con DFlash2 y MTP para acelerar la inferencia.
- Variante "uncensored"/abliterated sin mecanismos de rechazo en inglés y chino.

## Casos de uso

- Atención al cliente multilingüe en inglés y chino: el modelo puede mantener conversaciones multi-turno con contexto de hasta 1M tokens, lo que permite incluir historiales largos y documentación de producto sin truncar.
- Análisis de documentos extensos con imágenes: con el mmproj multimodal y el contexto de 1M tokens, es adecuado para revisar contratos, informes o expedientes con capturas y tablas adjuntos en una sola pasada.
- Asistentes de código en local: el soporte de tool calling y la generación de código del modelo base permiten integrarlo en flujos de edición asistida o revisión de parches ejecutando en una sola GPU de 32 GB.
- Despliegue en entornos con restricciones de datos: al ser Apache-2.0 y ejecutarse en local con llama.cpp, encaja en organizaciones que no pueden enviar información a APIs externas.
- Análisis forense o de logs masivos: la ventana de 1M tokens permite cargar volúmenes grandes de registros y hacer preguntas cruzadas sobre ellos.
- Investigación sobre seguridad y alineamiento: la variante abliterated sirve para estudios comparativos sobre el efecto de eliminar los mecanismos de rechazo manteniendo el rendimiento.
- Prototipado de agentes con razonamiento multi-paso: combinando tool calling, pensamiento conciso y decodificación especulativa se obtienen respuestas más rápidas en bucles agénticos.
- Generación aumentada por recuperación (RAG) de gran contexto: el KV cache con offload a RAM permite mantener en memoria grandes bases documentales sin fragmentar las consultas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo NVFP4 principal ocupa aproximadamente 39,67 GiB; el autor indica ejecución en una sola GPU Blackwell de 32 GB con offload de KV cache a RAM del host (el peso puede residir parcialmente en RAM y no todo en VRAM).
- GPU recomendadas: Blackwell de 32 GB (por ejemplo RTX 5090) según la ficha; GPUs de datacenter como H100 (80 GB) o A100 (80 GB) podrían cargar el modelo completo en VRAM, aunque no se detalla en la información disponible.
- Cabe en consumer GPU: en GPUs de 24 GB como RTX 4090 no cabe el archivo NVFP4 completo; el contexto de 1M está orientado al perfil de 32 GB con offload.
- Opciones de despliegue: llama.cpp (la ficha incluye enlaces a un engine KVMem y scripts en GitHub), y el formato GGUF permite su uso con servidores compatibles con GGUF como llama-server; no se confirma compatibilidad con vLLM ni TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada; la decodificación especulativa DFlash2 y MTP están pensadas para mejorar el throughput, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Direct-MTP-DFlash2-NVFP4-GGUF | 35B totales, ~3B activos | Hasta 1M (con offload) | Apache-2.0 | GGUF NVFP4 + mmproj | Abliterated, modo direct-thinking, visión |
| Qwen4-35B-A3B (base) | 35B totales, ~3B activos | No disponible en esta ficha | Apache-2.0 (según base) | safetensors | Modelo original sin abliteration ni tuning NVFP4 |
| RadixArk/Qwen4-35B-A3B-NVFP4 | 35B totales, ~3B activos | No disponible | No disponible | NVFP4 | Cuantización base de la que deriva esta |
| RadixArk/Qwen4-35B-A3B-Dflash2 | 35B totales, ~3B activos | No disponible | No disponible | No disponible | Variante con DFlash2 sin abliteration |

## Limitaciones y advertencias

- La variante abliterated elimina los mecanismos de rechazo, por lo que puede producir contenido sensible o inapropiado; no es adecuada para aplicaciones expuestas a usuarios sin moderación adicional.
- Riesgo de alucinación propio de los modelos MoE de este tamaño, no cuantificado en la información disponible.
- Cobertura lingüística limitada a inglés y chino; el rendimiento en castellano no está documentado.
- El contexto de 1M tokens requiere tuning específico de KVMem y offload a RAM del host; sin esa configuración el contexto efectivo será mucho menor.
- El tamaño del repositorio (129,1 GB) es elevado para descarga y almacenamiento; el archivo NVFP4 principal es de 39,67 GiB.
- La licencia Apache-2.0 permite uso comercial, pero el modelo deriva de variantes intermedias (RadixArk) cuyas condiciones de redistribución conviene verificar.
- La decodificación especulativa DFlash2 y MTP añaden complejidad de despliegue y pueden no estar soportadas en todos los servidores GGUF.

## Enlaces

- Hugging Face: https://huggingface.co/IcPick/Qwen4-35B-A3B-Direct-MTP-DFlash2-NVFP4-GGUF
- Variante relacionada: https://huggingface.co/IcPick/Qwen4-35B-A3B-abliterated-Dflash2-1M-KV-Tuned-NVFP4-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantización intermedia: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Variante DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Repositorio KVMem y scripts: https://github.com/IcPick/kvmem-qwen4-nvfp4/releases

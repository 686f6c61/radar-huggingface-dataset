# L3Digital/Qwen4-35B-A3B-Unbound-v2-Q6_K-Strata

## Resumen

Qwen4-35B-A3B-Unbound v2.0 en cuantización Q6_K es un empaquetado GGUF del modelo Qwen4-35B-A3B en su variante "Unbound" (edición sin censura) publicado por nokeep, preparado por L3Digital específicamente para el runtime Strata sobre tarjetas NVIDIA de 16 GB. Se trata de un modelo de mezcla de expertos (MoE) de 35.000 millones de parámetros totales con 3.000 millones activos, 40 capas y 256 expertos por capa, con capacidad de entrada de texto e imagen (pipeline image-text-to-text).

El paquete incluye las dos partes del GGUF (pesos y tabla de n-gramas), el codificador visual en BF16 (0,9 GB) y un drafter DFlash 2 en Q4_0 (0,4 GB) para decodificación especulativa. La cuantización es mixta: Q6_K en la mayoría de expertos enrutados y Q8_0 en atención, proyecciones compartidas, embeddings y capas 0-9 y 39, con routers y normas en FP32. El contexto declarado es de 262.144 tokens.

Su relevancia radica en que demuestra un despliegue funcional de un MoE de 35B con visión y contexto de 256K en hardware de consumo (RTX 4080 SUPER de 16 GB más 64 GB de RAM), algo poco habitual en modelos de esta escala. La ficha se basa únicamente en la información de la model card; el autor no ha publicado benchmarks públicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts), 40 capas, 256 expertos por capa; incluye atención lineal y atención dispersa con indexers |
| Parametros totales | 35B (56.376.690.560 parámetros en los metadatos del Hub) |
| Parametros activos | 3B |
| Longitud de contexto | 262.144 tokens (prompt más largo probado: 257.858 tokens) |
| Tipos de cuantizacion | Mixta: Q6_K (expertos enrutados, capas 10-38), Q8_0 (atención, atención lineal, expertos compartidos, output head, token embedding, tabla de n-gramas, matrices hyper-connection, capas 0-9 y 39), Q8_0 en down projection de capas 31 y 35, BF16 (indexers de atención dispersa, codificador visual y proyector), FP32 (routers, normas, vectores pequeños), Q4_0 (drafter DFlash 2) |
| Idiomas soportados | Inglés (en), chino (zh), multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos archivos shard: 32,29 GB y 21,76 GB), más `mmproj-BF16.gguf` (0,9 GB) y `dflash2/qwen4-35b-a3b-dflash2.q4_0.pack` (0,4 GB); tamaño total del repo 55,4 GB |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un transformer de mezcla de expertos con 40 capas y 256 expertos por capa, del que se activan aproximadamente 3B parámetros por token. La model card menciona además atención lineal, atención dispersa con indexers en BF16 y matrices hyper-connection, lo que indica una arquitectura híbrida que combina atención clásica con mecanismos de atención lineal y dispersa para sostener el contexto de 262.144 tokens. Dispone de codificador visual separado (`mmproj-BF16.gguf`) para entrada de imágenes.

La variante "Unbound" v2.0 es una edición sin censura realizada por nokeep sobre Qwen4-35B-A3B. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO, más allá de la etiqueta "uncensored" que indica que se han eliminado o reducido los mecanismos de rechazo del modelo original. La cuantización GGUF se generó con la importance matrix (imatrix) de nokeep; el paquete de L3Digital modifica un único tensor (la down projection de la capa 9, pasada de Q6_K a Q8_0) y añade el drafter DFlash 2 para decodificación especulativa, en la que el modelo principal verifica cada token propuesto antes de aceptarlo.

## Capacidades

- Generación de texto conversacional en inglés, chino y otros idiomas (etiqueta `multilingual`).
- Modo de razonamiento ("thinking") activable y desactivable; el autor indica que ambos modos están verificados.
- Entrada de imágenes (image-text-to-text) mediante codificador visual BF16; el vídeo no fue probado.
- Soporte de herramientas (tool calling) verificado en las pruebas funcionales del autor.
- Razonamiento multi-paso y uso en agentes, derivado del soporte de herramientas y del contexto de 262K tokens.
- Contexto largo: se probó un prompt de 257.858 tokens.
- Decodificación especulativa con DFlash 2, que acelera la generación al proponer varios tokens por paso.
- Edición sin censura ("uncensored"): menor tendencia a rechazar peticiones, según la naturaleza declarada del modelo base.

## Casos de uso

- Análisis de documentos extensos: con 262.144 tokens de contexto se pueden procesar contratos, informes o bases de código completas en una sola pasada, sin troceado, manteniendo coherencia entre secciones.
- Asistente de atención al cliente multi-turno: el contexto largo permite conservar el historial completo de conversaciones prolongadas y el soporte de tool calling facilita consultar sistemas internos (pedidos, tickets) durante el diálogo.
- Procesamiento de documentos con imágenes: la entrada image-text-to-text permite extraer información de capturas, formularios escaneados o gráficos y combinarla con el texto del documento en la misma consulta.
- Agentes autónomos con herramientas: el soporte verificado de function calling y el razonamiento multi-paso permiten encadenar llamadas a APIs, ejecutar planes de varios pasos y verificar resultados intermedios.
- Generación y revisión de código en local: el modelo puede asistir en tareas de programación en un entorno sin conexión, con la ventaja de que los datos no salen de la máquina; el contexto de 256K permite incluir repositorios medianos.
- Despliegue en estaciones de trabajo con GPU de 16 GB: gracias a la cuantización mixta y al offload a RAM (unos 39 GiB en uso durante la respuesta), es viable en equipos con una RTX 4080 SUPER y 64 GB de RAM, sin necesidad de GPUs de datacenter.
- Razonamiento con modo thinking para tareas complejas: activando el modo de razonamiento se puede usar para análisis matemático o planificación, y desactivándolo para respuestas rápidas de chat.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente "No public benchmarks run". El autor sí reporta mediciones de memoria y velocidad en una RTX 4080 SUPER de 16 GB con 64 GB de RAM: aproximadamente 54 GiB de RAM en uso durante la carga, unos 39 GiB durante la generación y al menos 796 MiB libres en la GPU. No se proporcionan cifras de tokens por segundo.

## Requisitos de hardware

- VRAM: el paquete está dimensionado para tarjetas NVIDIA de 16 GB; en la prueba del autor quedaban al menos 796 MiB libres en una RTX 4080 SUPER. Los pesos (50,3 GiB) se reparten entre VRAM y RAM del sistema.
- RAM del sistema: 64 GB recomendados; en uso, unos 54 GiB durante la carga y unos 39 GiB durante la inferencia.
- GPU recomendadas: RTX 4080 SUPER (16 GB) es la configuración medida y validada; cualquier NVIDIA con 16 GB o más debería poder ejecutarlo con el mismo esquema de offload. No hay datos para A100, H100 u otras GPUs de datacenter con este paquete concreto.
- Cabe en GPU de consumo: sí, en tarjetas de 16 GB (RTX 4080, 4080 SUPER, 4090, 4060 Ti de 16 GB) siempre que el equipo tenga 64 GB de RAM.
- Opciones de despliegue: el paquete está preparado para Strata 0.2.38 (runtime específico, con soporte de GGUF, visión y drafter DFlash 2). No se indica compatibilidad verificada con llama.cpp, Ollama, vLLM o TGI; el formato GGUF es estándar, pero la atención lineal, los indexers dispersos y el drafter pueden no estar soportados por otros runtimes.
- Latencia y throughput: no disponibles; el autor no publica cifras de tokens por segundo, aunque la inclusión del drafter DFlash 2 apunta a una mejora de velocidad mediante decodificación especulativa.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| L3Digital/Qwen4-35B-A3B-Unbound-v2-Q6_K-Strata (este) | 35B totales / 3B activos | 262.144 | Apache 2.0 | GGUF para Strata, 16 GB | Incluye visión, drafter DFlash 2 y setup medido |
| nokeepai/Qwen4-35B-A3B-Unbound-GGUF (Q6_K-Paired) | 35B / 3B | 262.144 (según modelo base) | Apache 2.0 | GGUF, compatible con Strata | Origen de este build; difiere en un tensor y no incluye drafter |
| nokeepai/Qwen4-35B-A3B-Unbound-Strata | 35B / 3B | 262.144 (según modelo base) | Apache 2.0 | Packs Strata hasta "Ultra" (6,2 bits/peso de media) | Packs propios de nokeep, sin el ajuste específico para 16 GB |
| L3Digital/Qwen4-35B-A3B-Unbound-v2-Q8_0-Basalt | 35B / 3B | 262.144 (según modelo base) | Apache 2.0 | Q8_0 para Blackwell | Misma familia, mayor precisión y orientado a GPUs Blackwell |

No se dispone de datos de benchmarks que permitan comparar el rendimiento real frente a estas variantes ni frente a otros modelos de la misma categoría.

## Limitaciones y advertencias

- Sin benchmarks públicos: no hay evidencia cuantitativa de calidad (MMLU, HumanEval, GSM8K, etc.) para esta cuantización; las pruebas del autor son funcionales (texto, thinking, herramientas, imágenes) y de memoria.
- Edición "uncensored": el modelo ha sido modificado para reducir rechazos; puede producir contenido sensible o inapropiado sin las salvaguardas del modelo original. Requiere filtros y políticas de uso en producción.
- Vídeo no probado: la model card indica que las capacidades de vídeo no se verificaron.
- Dependencia de Strata: el paquete está optimizado y validado solo con Strata 0.2.38; el drafter DFlash 2 se incluye porque Strata no puede descargarlo por sí mismo (issue #10718), lo que ata el despliegue a una versión concreta del runtime.
- Cuantización mixta: Q6_K en expertos y Q8_0 en capas sensibles implica una pérdida de precisión frente al BF16 original que no ha sido evaluada en calidad de respuestas.
- Contexto efectivo: aunque se probó un prompt de 257.858 tokens, no se documenta la calidad de recuperación de información en posiciones lejanas del contexto.
- Idiomas: el soporte declarado se centra en inglés y chino con etiqueta multilingüe genérica; no hay evaluación específica en castellano.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base es una edición no oficial de Qwen4-35B-A3B; el autor aclara que este build no está respaldado por el equipo de Qwen, nokeep, RadixArk ni los autores de Strata.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validación de la comunidad.
- El cambio de un tensor respecto al GGUF de nokeep no ha sido medido en cuanto a velocidad o calidad de respuestas.

## Enlaces

- Hugging Face: https://huggingface.co/L3Digital/Qwen4-35B-A3B-Unbound-v2-Q6_K-Strata
- Modelo base (BF16): https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- GGUF de origen (Q6_K-Paired): https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-GGUF
- Packs Strata de nokeep: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-Strata
- Packs Basalt de nokeep: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-Basalt
- Build Q8_0 Basalt de L3Digital: https://huggingface.co/L3Digital/Qwen4-35B-A3B-Unbound-v2-Q8_0-Basalt
- Runtime Strata: https://github.com/Niko1221/Strata
- Release Strata 0.2.38: https://github.com/Niko1221/Strata/releases/tag/v0.2.38
- Issue de Strata sobre el drafter: https://github.com/Niko1221/Strata/issues/10718
- Perfil del autor de la conversión: https://huggingface.co/L3Digital
- Web de nokeep: https://nokeep.ai

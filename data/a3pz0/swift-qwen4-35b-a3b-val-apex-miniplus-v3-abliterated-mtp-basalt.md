# A3Pz0/Swift-Qwen4-35B-A3B-VAL-APEX-MiniPlus-V3-Abliterated-MTP-basalt

## Resumen
Swift-Qwen4-35B-A3B-VAL-APEX-MiniPlus-V3-Abliterated-MTP-basalt (empaquetado como *Basalt* por A3Pz0 a partir del GGUF de IsValorum) es una cuantización GGUF de un modelo MoE de tipo Qwen4 de 35 000 millones de parámetros totales y aproximadamente 3 000 millones activos por token ("35B-A3B"). No es un modelo propio: es una derivación cuantizada del paquete APEX/MiniPlus V3 con ablación de rechazos, pensada para ejecutarse en llama.cpp y en el agente de escritorio V-Agent.

La relevancia de este paquete está en el compromiso entre huella de memoria y precisión. La variante MiniPlus de la familia VAL-APEX ocupa 14,39 GiB según la model card, lo que permite cargar un modelo de arquitectura MoE grande en GPU de gama consumidora alta o en configuraciones híbridas CPU/GPU. El tag `image-text-to-text` y la etiqueta `reasoning` indican soporte multimodal y modo de razonamiento, aunque la model card disponible no documenta la ventana de contexto, el dataset de entrenamiento ni los resultados de evaluación.

Advertencias de madurez: el repositorio tiene 0 descargas y 0 *likes* en el momento de la consulta, fue creado el 26 de diciembre de 2026 y su model card está mayoritariamente centrada en la serie de cuantización y en el proyecto V-Agent. La documentación técnica original del modelo base (`ukisai/Swift-Qwen4-35B-A3B`) no está incluida en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) transformer; nº de capas y dimensión no disponibles (la tabla de cuantización audita bloques `blk.0` a `blk.39`) |
| Parámetros totales | 35B (según nomenclatura `35B-A3B`); cifra exacta no disponible |
| Parámetros activos | ~3B por token (según nomenclatura `A3B`); cifra exacta no disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | IQ3_S, IQ3_XXS (según etiquetas); tabla de tensores con Q4_K, Q5_K, Q6_K y Q8_0 por capa/tensor |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 (enlace a licencia del modelo base `ukisai/Swift-Qwen4-35B-A3B`) |
| Formato de pesos | GGUF (multiparte, repo de 30,0 GB; conjunto MiniPlus de 14,39 GiB) |

## Arquitectura y entrenamiento
La arquitectura es un transformer de mezcla de expertos con módulos de atención y compuertas por capa. La tabla de cuantización auditada del GGUF distingue, entre otros, tensores `attn_q.weight`, `attn_k.weight`, `attn_output.weight`, `attn_qkv_gate.weight`, `token_embd.weight` y `output.weight`, repartidos en bloques indexados con periodicidad 4 (`blk.{3..39:4}`) y 30 capas con `attn_qkv_gate`. Los tensores globales (`token_embd`, `output`) se conservan en Q6_K y las proyecciones de atención de capas seleccionadas en Q8_0/Q5_K, mientras que las compuertas y proyecciones restantes bajan a Q4_K o formatos IQ3. El sufijo `MTP` en el nombre del repositorio apunta a predicción multi-token esbozada, pero no hay documentación que describa cómo se implementa ni si el GGUF la conserva.

Sobre entrenamiento no hay datos en la información proporcionada: ni número de tokens, ni composición del dataset, ni fases de RLHF/DPO. La etiqueta `abliterated` (junto con `val-abliterated` y `heretic`) indica que se han eliminado o atenuado las direcciones de rechazo del modelo base, lo que cambia el comportamiento de seguridad pero no la arquitectura. La cuantización usa `imatrix`, es decir, calibración con matriz de importancia, y el empaquetado final se etiqueta como `basalt` sobre el GGUF de IsValorum.

## Capacidades
- Generación de texto y razonamiento, con el modo de razonamiento activable (etiquetas think) señalado en las etiquetas del repositorio.
- Procesamiento de imagen junto con texto: el pipeline declarado es `image-text-to-text`, aunque no se detalla el codificador visual ni la resolución de entrada.
- Mezcla de expertos con unos 3 000 millones de parámetros activos por token, lo que reduce el coste por token frente a un modelo denso de 35B.
- Ejecución en llama.cpp con motor CUDA, Vulkan o CPU y compatibilidad declarada con el agente de escritorio V-Agent.
- Capacidad multilingüe: no disponible (no se declaran idiomas en el repositorio).
- Soporte de llamadas a herramientas y razonamiento multi-paso: no confirmado por la documentación disponible.
- Comportamiento sin rechazos en temas sensibles por la ablación aplicada (con los riesgos que implica).

## Casos de uso
- Asistente local de escritorio con herramientas: el modelo puede integrarse como motor GGUF en V-Agent, que expone servidores MCP para ficheros, comandos, descargas y navegación web, de modo que el modelo genera las llamadas y el agente ejecuta las acciones con aprobación por acción.
- Resúmenes y descripción de imágenes en flujos ofimáticos: aprovechando el pipeline `image-text-to-text`, puede generar descripciones o extraer contenido de capturas y documentos escaneados en un flujo local sobre Windows, sin envío de datos a servicios externos.
- Prototipado de agentes en GPU consumidora: con el conjunto MiniPlus de 14,39 GiB, es posible ejecutar un modelo de ~35B totales en una GPU de 24 GB y comparar comportamiento frente a alternativas densas más pequeñas en tareas de razonamiento.
- Evaluación de robustez y seguridad de modelos: la versión ablacionada resulta útil para investigar cómo se degradan las mitigaciones de seguridad al eliminar direcciones de rechazo y medir ese efecto con baterías propias.
- Generación de texto creativo sin restricciones temáticas: el propósito típico de una variante `abliterated` es la escritura creativa o el rol conversacional donde el modelo base bloquea contenido legítimo, con salvaguardas externas propias.
- Inferencia en entornos con poca VRAM: las variantes IQ3_S e IQ3_XXS permiten ejecución parcial offload en CPU mediante llama.cpp en equipos de sobremesa, útil para pruebas de concepto offline.
- Banco de pruebas de cuantización: la tabla per-tensor auditada (Q8_0 en atención, Q6_K en embeddings y salida, Q4_K en compuertas) facilita comparar la degradación de precisión de cuantizaciones quirúrgicas frente a cuantizaciones uniformes.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- Huella del conjunto MiniPlus: 14,39 GiB según la model card, suficiente para GPU de 16 GB con margen reducido o de 24 GB con holgura para el contexto.
- La familia ofrece variantes de menor tamaño: NanoPlus (11,58 GiB) y MicroPlus (9,94 GiB), adecuadas para GPU de 12 GB y 8-10 GB respectivamente.
- Los ficheros IQ3_S e IQ3_XXS del paquete Basalt reducen la huella a costa de precisión, pensados para GPU de 8-12 GB o para ejecución mixta GPU/CPU.
- Repositorio completo de 30,0 GB, por lo que conviene descargar solo el fichero de cuantización deseado.
- GPUs recomendadas: modelos profesionales (A100, H100, L40S) para el conjunto completo sin compresión; RTX 4090, RTX 4080 y RTX 3090 (24 GB) para MiniPlus; RTX 4060 Ti 16 GB, RTX 4070 y similares para NanoPlus; equipos de 8 GB con MicroPlus o IQ3.
- Opciones de despliegue: llama.cpp (CUDA, Vulkan, CPU) y el agente V-Agent, que también permite importar desde LM Studio o Unsloth Studio. Soporte de vLLM, TGI u Ollama no está documentado para este repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-VAL-APEX-MiniPlus-V3-Abliterated (Basalt) | ~35B totales / ~3B activos | No disponible | Apache 2.0 | GGUF | Versión ablacionada y cuantización quirúrgica; 14,39 GiB |
| Swift-Qwen4-35B-A3B-VAL-APEX-NanoPlus-V3-Abliterated | ~35B / ~3B activos | No disponible | Apache 2.0 | GGUF | Misma familia, 11,58 GiB |
| Swift-Qwen4-35B-A3B-VAL-APEX-MicroPlus-V3-Abliterated | ~35B / ~3B activos | No disponible | Apache 2.0 | GGUF | Misma familia, 9,94 GiB |
| Swift-Qwen4-35B-A3B-VAL-APEX-MiniPlus-V3 (base, sin ablación) | ~35B / ~3B activos | No disponible | Apache 2.0 | GGUF | Versión con salvaguardas por defecto |

Rendimiento y benchmarks frente a otros modelos MoE de tamaño similar: no disponibles.

## Limitaciones y advertencias
- No hay documentación del modelo base en este repositorio: se desconocen la ventana de contexto, el tokenizador, el dataset de entrenamiento y los benchmarks. No debe asumirse ninguna cifra de contexto publicitada por el nombre del modelo.
- La ablación elimina o atenúa las direcciones de rechazo: aumenta la probabilidad de responder a solicitudes dañinas y anula gran parte de los mecanismos de seguridad del modelo original. En producción requiere filtros externos propios.
- Riesgo de alucinación típico de modelos MoE cuantizados a IQ3/Q4: el recorte de precisión en proyecciones y compuertas puede degradar tareas de código y matemáticas comparado con el original en BF16.
- La etiqueta `MTP` no viene acompañada de especificación de decodificación especulativa en el GGUF; no se debe asumir ganancia de velocidad de esa técnica.
- El repositorio tiene 0 descargas y 0 interacciones y una antigüedad de horas: no hay evidencia de la comunidad sobre su calidad. El autor (A3Pz0) solo empaqueta, no es el creador del modelo ni de la cuantización.
- La licencia Apache 2.0 se hereda del modelo base `ukisai/Swift-Qwen4-35B-A3B`; conviene verificar el texto de licencia original antes de uso comercial, ya que el modelo base podría ser a su vez una derivación de terceros.
- Los idiomas soportados no se declaran: no se garantiza calidad en castellano ni en otros idiomas fuera del inglés.
- El codificador de visión no está especificado, y la cuantización puede afectar de forma distinta a las partes multimodales que a las textuales.
- El tamaño del repositorio (30 GB) y la ausencia de puede-tener SHA-256 publicado en la model card (solo se menciona verificación en V-Agent) obligan a comprobar la integridad de los ficheros por cuenta propia.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/A3Pz0/Swift-Qwen4-35B-A3B-VAL-APEX-MiniPlus-V3-Abliterated-MTP-basalt
- GGUF de origen (IsValorum): https://huggingface.co/IsValorum/Swift-Qwen4-35B-A3B-VAL-APEX-MiniPlus-V3-Abliterated-GGUF
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B/blob/main/LICENSE
- Variante MiniPlus base: https://huggingface.co/IsValorum/Swift-Qwen4-35B-A3B-VAL-APEX-MiniPlus-V3-GGUF
- Variante NanoPlus base: https://huggingface.co/IsValorum/Swift-Qwen4-35B-A3B-VAL-APEX-NanoPlus-V3-GGUF
- Variante NanoPlus ablacionada: https://huggingface.co/IsValorum/Swift-Qwen4-35B-A3B-VAL-APEX-NanoPlus-V3-Abliterated-GGUF
- Variante MicroPlus base: https://huggingface.co/IsValorum/Swift-Qwen4-35B-A3B-VAL-APEX-MicroPlus-V3-GGUF
- Variante MicroPlus ablacionada: https://huggingface.co/IsValorum/Swift-Qwen4-35B-A3B-VAL-APEX-MicroPlus-V3-Abliterated-GGUF
- Mapa completo per-tensor: https://huggingface.co/IsValorum/Swift-Qwen4-35B-A3B-VAL-APEX-MiniPlus-V3-Abliterated-GGUF/blob/main/tensor-map.tsv
- Agente V-Agent (repositorio): https://github.com/IsValorum/V-Agent
- Descargas de V-Agent: https://github.com/IsValorum/V-Agent/releases/latest
- Arquitectura de V-Agent: https://github.com/IsValorum/V-Agent/blob/main/docs/ARCHITECTURE.md
- Licencia de V-Agent: https://github.com/IsValorum/V-Agent/blob/main/LICENSE
- Apoyo al cuantizador: https://ko-fi.com/isvalorum

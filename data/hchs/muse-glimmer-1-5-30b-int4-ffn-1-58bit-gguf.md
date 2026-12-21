# HCHs/Muse-Glimmer-1.5-30B-INT4-FFN-1.58bit-GGUF

## Resumen

Muse-Glimmer-1.5-30B-INT4-FFN-1.58bit-GGUF es una cuantización experimental post-entrenamiento de tipo ternario (1.58 bits) del checkpoint INT4 Muse Glimmer 1.5 30B, publicado por el usuario HCHs sobre el modelo base meta-models/Muse-Glimmer-1.5-30B-INT4 de Meta Superintelligence Labs. La particularidad es que solo las proyecciones FFN SwiGLU (gate_proj, up_proj y down_proj en las 52 capas del LLM) se convierten a pesos ternarios en {-1, 0, +1}; atención, embeddings, LM head, normalizaciones y el codificador de visión conservan los valores del INT4 original.

El repositorio incluye dos builds GGUF: una variante solo texto (8,76 GB) y una variante visión-lenguaje integrada (10,43 GB) con los tensores de visión en el mismo archivo. El modelo base tiene 29.776.640.000 parámetros según los metadatos del Hub, y la cuantización reduce a formato ternario 20.733.493.248 pesos repartidos en 156 módulos.

Su relevancia es doble: por un lado explora la viabilidad práctica de pesos ternarios en un modelo multimodal de ~30B, y por otro requiere un fork específico de llama.cpp (rama muse-glimmer-ffn-1.58bit) que implementa el tipo GGML_TYPE_TQ1_58, kernels de CPU y GPU y fusiones de atención y FFN. Es un artefacto de investigación, no una release oficial de Meta, con licencia Apache 2.0 sujeta además a la política de uso del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (LLM + codificador de visión), no se detalla la variante exacta |
| Parámetros totales | 29.776.640.000 (metadatos del Hub); 20.733.493.248 pesos ternarios en FFN |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Ternaria 1.58-bit (TQ1_58) en FFN; resto INT4 del checkpoint base |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (más política de uso Muse Glimmer 1.5) |
| Formato de pesos | GGUF (tipo de tensor GGML_TYPE_TQ1_58, ID 144) |

Detalles adicionales de la cuantización ternaria:

| Propiedad | Valor |
|---|---|
| Alcance | FFN del LLM, 52 capas × gate_proj, up_proj, down_proj |
| Módulos cuantizados | 156 |
| Valores ternarios | -1, 0, +1 |
| Tamaño de grupo | 256 pesos |
| Dtype de escala | FP16 |
| Grupo empaquetado | 53 bytes (51 bytes base-3 little-endian + 2 bytes FP16) |
| Tasa de payload | 1,59375 bits/peso |
| Tasa con escala | 1,65625 bits/peso |
| Entropía ternaria | 1,5849625 bits/peso (log2(3)) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer multimodal (pipeline image-text-to-text) con 52 capas en el LLM y un codificador de visión separado. No se detalla en la información disponible el número de cabezas, dimensión oculta, mecanismo de atención exacto ni la composición del dataset de entrenamiento del modelo base. Tampoco se indica si hubo RLHF, DPO u otra fase de alineamiento.

La innovación técnica de esta ficha es la cuantización ternaria post-entrenamiento de las proyecciones FFN. Cada grupo de 256 pesos se aproxima con valores en {-1, 0, +1} y una escala FP16 calculada mediante una regla de mínimos cuadrados iterativa (tres iteraciones):

```text
alpha = sum(|w| * (T != 0)) / count_nonzero(T)
```

La reconstrucción es `W_hat[n, g*256 + i] = fp16_scale[n, g] * (code[n, g, i] - 1)`, con `code` en {0, 1, 2} mapeando a {-1, 0, +1}. Las estadísticas de reconstrucción reportadas son: similitud coseno 0,896466, error L2 relativo 0,443112, MSE 7,474577e-06, y fracciones de -1, 0 y +1 del 28,9514 %, 42,1002 % y 28,9483 % respectivamente.

En el runtime, el fork de llama.cpp añade el tipo TQ1_58, kernels de CPU y GPU, ajuste específico para RDNA3.5, fusión Q/gate en atención, fusión MMQ de gate/up/GLU para TQ2_0 y fusión de softcap. En CUDA e HIP los pesos TQ1_58 se convierten de forma perezosa en GPU a un layout shadow TQ2_0 exacto (66 bytes por 256 pesos, ~0,97 GB adicionales de memoria de dispositivo para los 20,7B pesos ternarios). En CPU se mantienen en forma empaquetada base-3/base-81 con una tabla de búsqueda de activaciones por hilo.

## Capacidades

- Generación de texto y conversación multi-turno (tag conversational).
- Procesamiento de imagen y texto (pipeline image-text-to-text) en la variante VL.
- Razonamiento y matemáticas: no hay datos específicos publicados; la capacidad depende del modelo base INT4.
- Generación de código: no hay datos específicos publicados.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible (idiomas no especificados).
- Modo de visión integrado en el mismo GGUF (variante VL) con los tensores de visión almacenados junto al LLM.
- Etiquetas think: no se mencionan en la model card.

## Casos de uso

- Inferencia local en hardware de consumo: la variante solo texto ocupa 8,76 GB en disco y la VL 10,43 GB, lo que permite ejecutar un modelo de ~30B en GPUs con 12-16 GB de VRAM usando el fork de llama.cpp con kernels TQ1_58, algo inviable con el checkpoint INT4 completo.
- Experimentación en investigación sobre cuantización ternaria: el repositorio incluye quantization_report.json con configuración completa, estadísticas de reconstrucción y resultados por tensor, útil para estudiar el impacto de 1.58 bits en proyecciones FFN.
- Evaluación de modelos visión-lenguaje en entornos con VRAM limitada: la variante VL permite probar tareas de descripción de imágenes, VQA y diálogo sobre imagen sin necesidad de infraestructura de datacenter.
- Prototipado de asistentes conversacionales con imagen: gracias al pipeline image-text-to-text y al formato GGUF compatible con llama-mtmd-cli, se puede montar una demo local de chat multimodal.
- Benchmarking de kernels y formatos de cuantización: el fork incluye kernels CPU/GPU, tuning para RDNA3.5 y fusiones (Q/gate, MMQ gate/up/GLU, softcap), lo que lo convierte en banco de pruebas para medir throughput y latencia de formatos ternarios.
- Despliegue en estaciones de trabajo AMD con ROCm: el build validado en gfx1151 con ROCm 7.15 permite ejecutar el modelo en GPUs AMD consumer con soporte HIP.
- Estudio de degradación por cuantización: la similitud coseno de 0,896 y el error L2 relativo de 0,443 permiten comparar la fidelidad de la reconstrucción frente a otras técnicas ternarias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Las únicas métricas reportadas son de reconstrucción de pesos, no de calidad de tareas:

| Métrica | Valor |
|---|---|
| Similitud coseno | 0,896466 |
| Error L2 relativo | 0,443112 |
| MSE | 7,474577e-06 |
| Fracción de -1 | 28,9514 % |
| Fracción de 0 | 42,1002 % |
| Fracción de +1 | 28,9483 % |

## Requisitos de hardware

- VRAM estimada: la variante solo texto pesa 8,76 GB en disco y la VL 10,43 GB; en GPU hay que sumar ~0,97 GB de shadow TQ2_0 para los pesos ternarios, más el KV cache y activaciones (no cuantificados en la información disponible).
- GPU recomendadas: no se especifican modelos concretos; el fork está validado en AMD gfx1151 (RDNA3.5) con ROCm 7.15 y ofrece build CUDA para NVIDIA.
- Cabe en GPU consumer: sí, previsiblemente en GPUs con 12-16 GB de VRAM para la variante solo texto y 16 GB o más para la VL, aunque no se publican mediciones exactas.
- Opciones de despliegue: exclusivamente el fork de llama.cpp rama muse-glimmer-ffn-1.58bit (hanchangha1127/llama.cpp), con los binarios llama-completion y llama-mtmd-cli. No es compatible con llama.cpp upstream ni con vLLM, Ollama o TGI sin soporte para GGML_TYPE_TQ1_58.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-INT4-FFN-1.58bit-GGUF | 29,78B (20,73B en FFN ternario) | No disponible | TQ1_58 en FFN + INT4 resto | Apache 2.0 + política de uso | Hugging Face, requiere fork de llama.cpp |
| meta-models/Muse-Glimmer-1.5-30B-INT4 | 29,78B | No disponible | INT4 | Apache 2.0 + política de uso | Hugging Face (modelo base) |
| meta-models/Muse-Glimmer-1.5-30B | 29,78B | No disponible | Pesos originales | Apache 2.0 + política de uso | Hugging Face |

No se dispone de datos de benchmarks ni de modelos comparables de otros desarrolladores en la información proporcionada, por lo que no es posible establecer comparaciones de rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias

- Es una cuantización experimental e independiente: no es una release oficial de Meta y no ha pasado por una validación exhaustiva de calidad.
- La reconstrucción ternaria introduce un error L2 relativo de 0,443 y una similitud coseno de 0,896 en las proyecciones FFN, lo que previsiblemente degrada la calidad respecto al checkpoint INT4 original; no hay benchmarks que cuantifiquen esa pérdida.
- Requiere un fork específico de llama.cpp: no funciona con llama.cpp upstream, Ollama, vLLM ni TGI sin implementar GGML_TYPE_TQ1_58.
- En CUDA e HIP se añade ~0,97 GB de memoria de dispositivo por el shadow TQ2_0, que debe tenerse en cuenta al planificar VRAM.
- La licencia Apache 2.0 va acompañada de la Muse Glimmer 1.5 Usage Policy del modelo base, que puede restringir ciertos usos; es necesario revisar USAGE_POLICY.md antes de un despliegue comercial.
- No se especifican idiomas soportados, longitud de contexto ni datos de entrenamiento, lo que dificulta evaluar su idoneidad para casos de uso concretos.
- No hay datos de sesgos, riesgo de alucinación ni evaluación de seguridad en la información disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.
- El build de Windows con ROCm no está documentado por completo en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/HCHs/Muse-Glimmer-1.5-30B-INT4-FFN-1.58bit-GGUF
- Modelo base INT4: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4
- Familia original: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Fork de llama.cpp: https://github.com/hanchangha1127/llama.cpp
- Rama muse-glimmer-ffn-1.58bit: https://github.com/hanchangha1127/llama.cpp/tree/muse-glimmer-ffn-1.58bit
- Notas de la rama: https://github.com/hanchangha1127/llama.cpp/blob/muse-glimmer-ffn-1.58bit/docs/muse-glimmer-tq1_58.md
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0

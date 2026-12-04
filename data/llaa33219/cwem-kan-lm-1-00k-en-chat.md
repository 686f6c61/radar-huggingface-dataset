# llaa33219/CWEM-KAN-LM-1.00k-en-chat

## Resumen

CWEM-KAN-LM-1.00k-en-chat es un modelo de lenguaje de escala extrema desarrollado por el autor independiente llaa33219. Se trata del miembro de 1.000 parámetros medidos de la familia CWEM-KAN-LM, una serie de 30 modelos que explora el uso de redes Kolmogorov-Arnold (KAN) con base de wavelets de Chebyshev como alternativa a la arquitectura transformer convencional. El modelo está especializado en generación de texto en inglés mediante un formato de chat simple.

La particularidad técnica más destacable es su naturaleza byte-level: el vocabulario son los 256 valores de byte en UTF-8, sin tokenizador BPE ni fichero de vocabulario, y el byte 0 actúa como EOS. El backbone es CWEM-KAN V7, que evalúa en cada arista una base compacta de wavelets de Chebyshev con soportes compactos, deformación de rejilla aprendida por característica y continuidad c0 entre soportes.

El modelo se entrenó sobre FineWeb como base y se afinó sobre HuggingFaceTB/smoltalk. Con solo 1.000 parámetros y un contexto de 64 bytes, su relevancia es fundamentalmente experimental: sirve como banco de pruebas para estudiar arquitecturas KAN en el régimen de escala mínima y para comparar recetas de entrenamiento dentro de la serie. No está pensado para uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CWEM-KAN V7 (Chebyshev-wavelet evaluation-matrix KAN) con harness tipo TinyStories |
| Parametros totales | 1.000 (medidos) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 64 bytes |
| Tipos de cuantizacion | no disponible (pesos en fp32) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El backbone CWEM-KAN V7 evalúa en cada arista una base compacta de wavelets de Chebyshev: el dominio de entrada mapeado a [-1,1] se particiona en N = 2^levels soportes compactos; dentro del soporte n la función base es E_m(x) = s1 · T_m(z_n(x)), construida con la recurrencia de Chebyshev T_m, y es cero fuera de él. Una deformación de rejilla aprendida por característica (nudos libres con softmax) desplaza los límites de los soportes y una continuidad c0 los cose entre sí. Todo el cálculo se ejecuta en fp32 con TF32 desactivado.

El harness que rodea al backbone incluye embeddings de token y posición, 2 mezcladores FIR causales depthwise (convoluciones aprendidas estrictamente hacia la izquierda, sin atención), LayerNorm, el backbone feed-forward V7 dentro de una conexión residual y una cabeza de salida atada. La configuración concreta de este modelo es d_model=2, hidden_dim=2, degree=3, levels=1 (N=2), contexto de 64 bytes y tamaños de capa (2, 2, 2). El entrenamiento partió de FineWeb como base y se afinó sobre HuggingFaceTB/smoltalk; no se documentan en la información disponible detalles sobre número de tokens, composición exacta del dataset ni uso de RLHF o DPO. El formato de chat es una plantilla plana `User: … / Assistant: …`, sin tokens especiales tipo ChatML.

## Capacidades

- Generación de texto byte-level en inglés a partir de una plantilla de chat simple.
- Procesamiento directo de bytes UTF-8 sin tokenizador, lo que elimina el vocabulario BPE y el fichero de vocabulario.
- Modelado causal de secuencias de hasta 64 bytes de contexto.
- No dispone de soporte documentado de tool calling ni function calling.
- No dispone de soporte documentado de agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada al inglés según la model card.
- No se documentan capacidades especiales como modo thinking, visión o audio.

## Casos de uso

- Investigación sobre arquitecturas KAN: el modelo sirve como punto de partida reproducible para estudiar cómo se comporta una base de wavelets de Chebyshev en el régimen de 1.000 parámetros, comparando con las otras entradas de la serie.
- Estudio de modelos byte-level: permite analizar el efecto de prescindir del tokenizador y operar sobre los 256 bytes UTF-8 en tareas de generación de texto muy corta.
- Comparación de recetas de entrenamiento: al existir variantes base, from-scratch-chat-training y chat para el mismo tamaño, se puede aislar el efecto del afinado sobre smoltalk frente al entrenamiento desde cero.
- Docencia y divulgación: un modelo de 1.000 parámetros es adecuado para explicar paso a paso el funcionamiento interno de una red KAN y de un harness causal sin atención.
- Pruebas de infraestructura de despliegue: por su tamaño mínimo, sirve para validar pipelines de carga de safetensors y generación en entornos con recursos muy limitados.
- Reproducción de experimentos de escala: la serie fija una rejilla de tamaños vinculante (1.00k a 10.8M) que permite estudiar curvas de escalado con configuraciones controladas.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| text-generation | HuggingFaceTB/smoltalk | byte-level validation perplexity | 19,776 |

Comparación dentro de la serie de 1.000 parámetros (perplejidad de validación byte-level, seed 0):

| Modelo | Parametros | Mejor ppl val |
|---|---:|---:|
| CWEM-KAN-LM-1.00k-ko-from-scratch-chat-training | 1.000 | 16,857 |
| CWEM-KAN-LM-1.00k-en-from-scratch-chat-training | 1.000 | 17,533 |
| CWEM-KAN-LM-1.00k-ko-chat | 1.000 | 18,129 |
| CWEM-KAN-LM-1.00k-en-chat (este modelo) | 1.000 | 19,776 |
| CWEM-KAN-LM-1.00k-en-base | 1.000 | 21,261 |
| CWEM-KAN-LM-1.00k-ko-base | 1.000 | 22,348 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB en fp32 para los pesos (1.000 parámetros), más el overhead del runtime; cabe en cualquier GPU consumer y en CPU.
- GPU recomendadas: cualquier GPU moderna (RTX 4090, A100, H100) es sobredimensionada; el modelo funciona en CPU sin problema.
- Cabe en GPU consumer: sí, en todas, incluidas las de gama baja e integradas.
- Opciones de despliegue: carga directa de safetensors; no se documenta soporte específico de vLLM, llama.cpp, Ollama o TGI para esta arquitectura KAN.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Ppl val byte-level | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| CWEM-KAN-LM-1.00k-en-chat (este) | 1.000 | 64 | 19,776 | apache-2.0 | Hugging Face |
| CWEM-KAN-LM-1.00k-en-from-scratch-chat-training | 1.000 | 64 | 17,533 | apache-2.0 | Hugging Face |
| CWEM-KAN-LM-1.00k-en-base | 1.000 | 64 | 21,261 | apache-2.0 | Hugging Face |
| CWEM-KAN-LM-9.98k-en-chat | 9.984 | 128 | 7,697 | apache-2.0 | Hugging Face |

No se dispone de comparación con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- Escala extrema: con 1.000 parámetros y contexto de 64 bytes, la calidad de generación es muy limitada y no es apta para uso en producción.
- Riesgo elevado de alucinación y de texto incoherente más allá de secuencias muy cortas.
- Ventana de contexto de solo 64 bytes, insuficiente para conversaciones multi-turno reales.
- Solo inglés según la model card; no se garantiza comportamiento en otros idiomas.
- Los resultados de perplejidad están declarados por el autor y no verificados de forma independiente.
- No se documentan evaluaciones de sesgo; se desconoce el comportamiento en dominios sensibles.
- La licencia apache-2.0 permite uso comercial, pero las limitaciones técnicas hacen inviable cualquier aplicación comercial real.
- No se documenta soporte en runtimes de inferencia habituales (vLLM, llama.cpp, Ollama, TGI), lo que puede requerir código específico para la arquitectura KAN.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/llaa33219/CWEM-KAN-LM-1.00k-en-chat
- Repositorio del proyecto (logo y código referenciado): https://github.com/llaa33219/cwem-kan
- Variante base: https://huggingface.co/llaa33219/CWEM-KAN-LM-1.00k-en-base
- Variante from-scratch-chat-training: https://huggingface.co/llaa33219/CWEM-KAN-LM-1.00k-en-from-scratch-chat-training
- Variante coreana chat: https://huggingface.co/llaa33219/CWEM-KAN-LM-1.00k-ko-chat
- Dataset de afinado: https://huggingface.co/datasets/HuggingFaceTB/smoltalk

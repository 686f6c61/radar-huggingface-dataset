# kataguru/Relic-Y2K-20B-Chat-QuantWise-v4.1-GGUF

## Resumen
Relic-Y2K-20B-Chat-QuantWise-v4.1-GGUF es una colección de cuantizaciones GGUF del modelo `GeneralReasoning/Relic-Y2K-20B-Chat`, un transformer denso de arquitectura Qwen3 con 20.356.438.400 parámetros, 50 capas, dimensión oculta H=4480 y FFN de 22400. La publicación corre a cargo del autor `kataguru` y aplica el método propietario QuantWise v4.1, que combina rotación residual de Paley-Hadamard, GPTQ con descomposición de Cholesky sobre las siete proyecciones (attn_q/k/v/o y ffn_gate/up/down) y regularización SwiGLU Ridge en `ffn_down`.

El modelo resuelve un problema práctico de despliegue: comprimir un modelo denso de 20B a archivos de 10,56–14,56 GiB sin aplicar pruning (0 % de capas o neuronas eliminadas) y manteniendo compatibilidad directa con `llama.cpp`, LM Studio y Ollama sin parches. Se publica en tres niveles (Good, Medium, Small) pensados para GPU de consumo de 12 y 16 GB, y permite ejecución híbrida con 6–8 GB de VRAM más RAM del sistema.

Es relevante ahora porque demuestra que es posible llevar un 20B denso a tarjetas de gama media con pérdidas de perplejidad medidas frente a una cuantización `llama-imatrix` RTN del mismo tamaño, con reducciones de error MSE del 22,7 % al 42,5 % en tokens de validación retenidos.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso Qwen3, 50 capas, H=4480, FF=22400 |
| Parametros totales | 20.356.438.400 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No especificada en la documentación; el ejemplo de servidor usa `-c 16384` |
| Tipos de cuantizacion | GGUF con bloques nativos `blck=32`: Q5_0, IQ4_NL, MXFP4 y anclas Q8_0; tres niveles Good (14,56 GiB), Medium (11,32 GiB) y Small (10,56 GiB) |
| Idiomas soportados | Inglés (en), finés (fi), multilingüe |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento
El modelo base es un transformer denso de 20B parámetros con arquitectura Qwen3, 50 capas, dimensión de modelo 4480 y dimensión de capa feed-forward 22400. La peculiaridad estructural relevante es que H y FF son múltiplos de 32 pero no de 256, lo que condiciona la elección de formatos GGUF nativos de bloque 32 (`blck=32`) en lugar de bloques de 256.

Esta ficha corresponde a una cuantización derivada, no a un entrenamiento nuevo: los pesos provienen de `GeneralReasoning/Relic-Y2K-20B-Chat` sin recortes de capas ni neuronas. El pipeline QuantWise v4.1 aplica rotación residual Paley-Hadamard, GPTQ con Cholesky sobre las siete proyecciones y una regularización SwiGLU Ridge sobre `ffn_down`, con selección de precisión asimétrica (DOWN > UP, `ffn_down` en IQ4_NL incluso en el nivel Small) y destilación de escalas de bloque invariante a la escala. Los detalles de datos de entrenamiento del modelo base (tokens, composición, RLHF/DPO) no están disponibles en la información proporcionada.

## Capacidades
- Generación de texto conversacional multi-turno en inglés y finés.
- Razonamiento general y respuesta a instrucciones, al tratarse de un modelo de la familia Chat.
- Capacidad multilingüe declarada en los metadatos (además de en y fi).
- Compatible con endpoints HTTP de `llama.cpp` (`llama-server`) y LM Studio.
- Integración con el ecosistema de inferencia estándar (llama.cpp, LM Studio, Ollama) sin modificaciones.
- No se declaran en la información disponible capacidades de visión, audio, tool calling explícito ni modo de razonamiento extendido con etiquetas think.
- Los archivos GGUF incluyen un comportamiento verificado de "cero censura política" según el autor ("zero political refusal out of the box").

## Casos de uso
- Despliegue en GPU de 12 GB: el nivel Medium (11,32 GiB) cabe completo en VRAM en tarjetas de 12 GB con `-ngl 99`, siendo adecuado para servicios individuales de chat en hardware de consumo.
- Ejecución en portátiles con 6–8 GB de VRAM: el nivel Small (10,56 GiB) permite offload híbrido GPU+RAM en LM Studio o mediante `-ngl` en `llama.cpp`, con 16 GB de RAM del sistema.
- Servidor de chat local con contexto largo: el ejemplo oficial lanza `llama-server` con `-c 16384` y atención flash activada (`-fa on`), suficiente para conversaciones prolongadas o pegado de documentos extensos.
- Evaluación comparativa de cuantizaciones: útil para investigadores que quieran reproducir las métricas de perplejidad en corpus finés/inglés/código frente a una base `llama-imatrix` RTN.
- Aplicaciones en finés: el objetivo declarado del autor es un modelo competitivo en finés, con perplejidad de 4,285 en validación en ese idioma para el nivel Good.
- Integración en pipelines con LM Studio o Ollama: el formato GGUF estándar permite importar el modelo directamente en herramientas de escritorio sin servidores adicionales.
- Capacidad de código: el benchmark de perplejidad incluye un corpus de código, con mejora del 4,2 % en Small frente a RTN.

## Benchmarks y rendimiento

Los benchmarks disponibles son métricas de cuantización (perplejidad y error MSE de reconstrucción) medidas con `llama-perplexity b13709` en 4 chunks de 512 tokens, sobre texto no visto en finés, inglés y código. No hay resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) en la información proporcionada.

| Nivel | Tamaño | ΔMSE X_va | Proyecciones aceptadas | PPL FI (RTN → QW4.1) | PPL EN (RTN → QW4.1) | PPL Código (RTN → QW4.1) | Media 3 dominios |
|---|---|---|---|---:|---:|---:|---:|
| Good | 14,56 GiB | −31,4 % | 325 / 350 | 4,3432 → 4,2851 | 6,0531 → 6,0263 | 6,0998 → 6,1232 | 5,4987 → 5,4782 |
| Medium | 11,32 GiB | −22,7 % | 328 / 350 | 4,3587 → 4,3488 | 6,1280 → 6,0972 | 6,1857 → 6,1813 | 5,5575 → 5,5424 |
| Small | 10,56 GiB | −42,5 % | 346 / 350 | 4,4108 → 4,3956 | 5,9496 → 6,0867 | 6,5145 → 6,2404 (−4,2 %) | 5,6250 → 5,5742 |

Velocidad medida con `llama-completion b13709`, `temp=0.0`, `c=4096` en una RTX 5090 con `-ngl 99`: 95,8 tok/s (Good), 116,1 tok/s (Medium) y 123,7 tok/s (Small).

## Requisitos de hardware

| Nivel | Tamaño en disco | VRAM para 100 % GPU | Híbrido GPU + RAM (LM Studio / llama.cpp) | Mac Apple Silicon | Velocidad (1× RTX 5090) |
|---|---:|---:|---:|---:|---:|
| Good | 14,56 GiB | 16 GB | 8–12 GB VRAM + 16–32 GB RAM | 24 GB Mac | 95,8 tok/s |
| Medium | 11,32 GiB | 12 GB | 8 GB VRAM + 16 GB RAM | 16–24 GB Mac | 116,1 tok/s |
| Small | 10,56 GiB | 12 GB (contexto grande) | 6–8 GB VRAM + 16 GB RAM | 16 GB Mac | 123,7 tok/s |

- GPU de gama alta: RTX 5090 (medido), RTX 4090 o A100/H100 con holgura para contexto largo.
- GPU de gama media: RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4070 Super 12 GB pueden ejecutar Medium y Small al 100 % en GPU.
- GPU de gama baja (6–8 GB): RTX 3060 8 GB, RTX 4060 u similares requieren offload híbrido GPU+RAM con `-ngl`.
- Opciones de despliegue: `llama.cpp` (`llama-server`, `llama-completion`, `llama-perplexity`), LM Studio y Ollama, todos sin parches.
- El ejemplo oficial usa `-c 16384 -fa on`, activando atención flash para reducir la huella del KV cache.
- Latencia y throughput: medidos en RTX 5090 con `-ngl 99`; no hay datos publicados de otras GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Relic-Y2K-20B-Chat-QuantWise v4.1 Medium | 20,36B (denso) | No especificado (ejemplo 16K) | Apache-2.0 | GGUF 11,32 GiB | PPL multilingüe FI/EN/código ≈ 5,54 |
| Relic-Y2K-20B-Chat (base, safetensors) | 20,36B | No disponible | Apache-2.0 | Safetensors | Referencia sin cuantizar; sin datos de PPL comparables |
| Cuantización `llama-imatrix` RTN a tamaño equivalente | 20,36B | Igual | Apache-2.0 | GGUF equivalente | Base de comparación en las métricas del autor (PPL peor o igual) |
| Otros modelos densos 20B Qwen3 | 20–22B | No disponible | Apache-2.0 en Qwen3 | Safetensors/GGUF | No se han publicado comparativas; no disponible |

La documentación del autor no incluye comparaciones con modelos externos aparte de la cuantización RTN de referencia; no hay datos disponibles para comparar rendimiento frente a otras familias de 20B.

## Limitaciones y advertencias
- El modelo solo declara inglés y finés además de "multilingüe" genérico; el rendimiento en otros idiomas, incluido el español, no está verificado.
- No hay benchmarks estándar (MMLU, HumanEval, GSM8K) ni evaluación de alucinación; los únicos datos son de perplejidad y reconstrucción.
- La longitud de contexto soportada no está formalmente declarada; el ejemplo usa 16K y el benchmark 512, por lo que la degradación a contextos muy largos no está medida.
- Los archivos Small muestran una ligera regresión en perplejidad en inglés (5,9496 → 6,0867) frente a RTN; conviene validar la calidad para casos de uso en inglés si se elige ese nivel.
- La cuantización GGUF no elimina el riesgo de alucinación inherente al modelo base; el autor declara eliminar "censura política", pero no hay auditorías independientes.
- Licencia Apache-2.0: permisiva para uso comercial, pero se recomienda revisar la licencia del modelo base `GeneralReasoning/Relic-Y2K-20B-Chat` antes de desplegar en producción.
- Con GPU de 6–8 GB y offload híbrido, la latencia aumenta y el rendimiento cae por debajo de las cifras del RTX 5090 citadas.
- El tamaño de 39,1 GB del repositorio implica descargar los tres niveles completos si no se selecciona un archivo concreto.

## Enlaces
- [Hugging Face: kataguru/Relic-Y2K-20B-Chat-QuantWise-v4.1-GGUF](https://huggingface.co/kataguru/Relic-Y2K-20B-Chat-QuantWise-v4.1-GGUF)
- [Modelo base: GeneralReasoning/Relic-Y2K-20B-Chat](https://huggingface.co/GeneralReasoning/Relic-Y2K-20B-Chat)
- [Preprint Zenodo (DOI 10.5281/zenodo.25700661)](https://doi.org/10.5281/zenodo.25700661)
- [Registro Zenodo 25700661](https://zenodo.org/record/25700661)

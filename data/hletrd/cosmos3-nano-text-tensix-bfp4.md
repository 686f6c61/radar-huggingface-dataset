# hletrd/Cosmos3-Nano-Text-Tensix-BFP4

## Resumen

Cosmos3-Nano-Text-Tensix-BFP4 es una versión cuantizada del modelo nvidia/Cosmos3-Nano, adaptada específicamente para su ejecución sobre las NPU Tensix de Tenstorrent. El trabajo lo firma hletrd (Xylolabs) y publica los pesos en formato block-floating-point (bfloat4_b y bfloat8_b) empaquetados para el stack tt-metal/ttnn, de modo que el modelo pueda desplegarse en hardware Tensix sin necesidad de conversiones adicionales.

El modelo base es un transformer de 8.190.735.360 parámetros (aproximadamente 8,2 mil millones) orientado a generación de texto. Esta variante conserva únicamente la torre de texto: se han eliminado el codificador de visión, el VAE de vídeo y el tokenizador de audio presentes en el modelo original, por lo que su alcance funcional queda restringido a texto. La cuantización se aplica a las capas de atención y MLP, mientras que el resto de pesos permanece en bf16.

La relevancia de esta ficha radica en que ofrece una vía práctica para ejecutar un modelo de 8B en aceleradores Tenstorrent con una degradación de calidad medida (KL medio de 0,03028 frente a BF16 en el formato BFP4 y 0,00078 en BFP8), con tamaños empaquetados de 6,397 GB y 9,870 GB respectivamente. Es, por tanto, una pieza de infraestructura para quienes trabajan con el ecosistema tt-metal más que un modelo nuevo en sí mismo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (torre de texto del modelo base Cosmos3-Nano; sin visión, VAE ni audio) |
| Parámetros totales | 8.190.735.360 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | bfloat4_b (BFP4) en atención y MLP; bfloat8_b (BFP8) en atención y MLP; resto en bf16 |
| Idiomas soportados | No disponible en la información proporcionada (la evaluación KL cubre inglés y coreano) |
| Licencia | OpenMDW-1.1 |
| Formato de pesos | safetensors empaquetados para Tensix (BFP4/BFP8); scripts pack_tensix.py y verify_grid.py en Apache-2.0 |

## Arquitectura y entrenamiento

El modelo base nvidia/Cosmos3-Nano es un transformer de aproximadamente 8,2 mil millones de parámetros. Esta variante no introduce entrenamiento nuevo: es una cuantización post-entrenamiento (PTQ) de tipo block-floating-point con GPTQ, realizada con la herramienta tensix-bfp-gptq de Xylolabs. Las capas de atención y MLP se almacenan en bfloat4_b o bfloat8_b, mientras que el resto de los pesos (embeddings, normalizaciones, cabezas) se mantienen en bf16. Los pesos se empaquetan en el layout TILE de ttnn para su carga directa en DRAM del dispositivo Tensix.

La innovación técnica principal es el formato block-floating-point propio de Tenstorrent: bloques de valores comparten un exponente, lo que reduce el ancho efectivo por peso sin perder rango dinámico. La model card reporta la fidelidad de la cuantización mediante divergencia KL frente a BF16 sobre 16.272 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano), tanto en texto plano como con plantilla de chat: 0,03028 para BFP4 y 0,00078 para BFP8. Se incluyen scripts de empaquetado y verificación que permiten round-trip de los valores empaquetados contra el tensor original.

## Capacidades

- Generación de texto autoregresiva en inglés y coreano (idiomas cubiertos por la evaluación de la model card; el resto no está documentado).
- Conversación multi-turno mediante plantilla de chat (`apply_chat_template`).
- Ejecución sobre NPU Tenstorrent Tensix mediante ttnn y tt-metal v0.81.1.
- Ejecución alternativa vía tt-forge con torch_xla y backend `tt` para compilación con `torch.compile`.
- Compatibilidad con transformers para carga y generación en CPU/GPU convencional (carpetas BFP4/BFP8).
- No incluye capacidades de visión, vídeo ni audio: esas torres fueron eliminadas en esta variante.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso en la información disponible.

## Casos de uso

- Despliegue en aceleradores Tenstorrent: cargar la carpeta `text-bfp4/` directamente en DRAM del Tensix con `ttnn.as_tensor` y ejecutar inferencia sin conversión previa, aprovechando el empaquetado TILE.
- Servicio de generación de texto en inglés y coreano: usar la plantilla de chat del tokenizador para atención al cliente o asistentes conversacionales, dado que la fidelidad KL se midió precisamente en esos dos idiomas.
- Prototipado en hardware de bajo consumo: el formato BFP4 ocupa 6,397 GB empaquetados, lo que permite alojar el modelo completo en la memoria de un dispositivo Tensix de gama adecuada.
- Evaluación de calidad de cuantización: comparar las salidas de BFP4 y BFP8 frente a BF16 usando los scripts `pack_tensix.py` y `verify_grid.py` con la opción `--device` para validar el round-trip.
- Integración en pipelines con tt-forge: compilar el modelo con `torch.compile(backend="tt")` y `torch_xla` para entornos que ya usan PyTorch/XLA sobre Tenstorrent.
- Investigación en formatos block-floating-point: servir como referencia reproducible para estudiar el impacto de BFP4/BFP8 en la perplejidad y la divergencia KL de un transformer de 8B.
- Benchmarking de tt-metal: ejecutar `simple_text_demo.py` con las configuraciones de precisión y fidelidad documentadas para medir rendimiento batch-1 en Tensix.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card únicamente reporta métricas de fidelidad de cuantización:

| Formato | Tamaño empaquetado (GB) | KL medio vs BF16 |
|---|---|---|
| text-bfp4 | 6,397 | 0,03028 |
| text-bfp8 | 9,870 | 0,00078 |
| BF16 (base) | 16,38 | 0 |
| Q4_K_M (llama.cpp) | 5,028 | 0,03370 |

La KL se calcula sobre 16.272 posiciones de inglés y coreano (WikiText-2 test y Wikipedia en coreano), en texto plano y con plantilla de chat. No se proporcionan datos de latencia ni throughput.

## Requisitos de hardware

- VRAM/memoria: 6,397 GB para BFP4 y 9,870 GB para BFP8 (pesos empaquetados); el repo completo ocupa 30,3 GB.
- Hardware objetivo: NPU Tenstorrent Tensix con tt-metal v0.81.1 y ttnn; también ejecutable en GPU/CPU convencional vía transformers con `device_map="auto"`.
- Cabe en GPU de consumo: sí, en tarjetas con al menos 8 GB de VRAM para BFP4 y 12 GB para BFP8, aunque el formato está pensado para Tensix.
- Opciones de despliegue: ttnn (nativo Tensix), tt-forge con `pjrt-plugin-tt==1.4.0` y `torch.compile(backend="tt")`, transformers estándar, y comparativamente Q4_K_M vía llama.cpp.
- Latencia y throughput: no disponibles en la información proporcionada. La model card menciona un demo de rendimiento batch-1 (`simple_text_demo.py -k "performance and batch-1"`) pero no publica cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cosmos3-Nano-Text-Tensix-BFP4 (este) | 8,19B | No disponible | BFP4/BFP8 Tensix | OpenMDW-1.1 | Hugging Face, 205 descargas |
| nvidia/Cosmos3-Nano (base) | 8,19B | No disponible | BF16 | OpenMDW-1.1 | Hugging Face |
| Q4_K_M del mismo base (llama.cpp) | 8,19B | No disponible | Q4_K_M | OpenMDW-1.1 | Referenciado en la model card |

No se dispone de información sobre otros modelos comparables de la misma categoría en los datos proporcionados.

## Limitaciones y advertencias

- Solo texto: se han eliminado el codificador de visión, el VAE de vídeo y el tokenizador de audio del modelo base, por lo que no reproduce las capacidades multimodales originales.
- Idiomas: la evaluación de fidelidad solo cubre inglés y coreano; el rendimiento en castellano u otros idiomas no está documentado.
- Degradación por cuantización: BFP4 presenta una KL media de 0,03028 frente a BF16, superior a la de BFP8 (0,00078) y ligeramente inferior a la de Q4_K_M (0,03370); puede afectar a tareas sensibles a la precisión.
- Dependencia de versión: requiere tt-metal v0.81.1 y la opción `--use_hf_rope`; otras versiones pueden no ser compatibles.
- Licencia OpenMDW-1.1: es necesario revisar sus términos para uso comercial; los scripts auxiliares son Apache-2.0.
- Riesgo de alucinación: no se documenta en la información disponible, pero es inherente a los modelos generativos de esta escala.
- Longitud de contexto: no especificada, lo que impide planificar cargas de contexto largo sin verificación empírica.
- Sin datos de benchmarks de tareas ni de latencia/throughput, lo que limita la comparación objetiva con alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Cosmos3-Nano-Text-Tensix-BFP4
- Modelo base: https://huggingface.co/nvidia/Cosmos3-Nano
- Repo de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentación Tenstorrent: https://docs.tenstorrent.com
- tt-metal: https://github.com/tenstorrent/tt-metal
- Licencia: https://huggingface.co/Xylolabs/Cosmos3-Nano-Tenstorrent-Tensix/blob/main/LICENSE
- Repo consolidado (BFP4 y BFP8): https://huggingface.co/Xylolabs/Cosmos3-Nano-Tenstorrent-Tensix

# Ar5en1c/qwen3.5-2b-g32-d8-v64k-w8e

## Resumen

Qwen3.5-2B WebGPU es una distribución de pesos cuantizados del modelo Qwen/Qwen3.5-2B, empaquetada por YouxAI Labs (autor Ar5en1c) para su ejecución en navegador mediante WebGPU y WGSL. El paquete incluye pesos GPTQ de 4 bits con agrupación de 32, la proyección `down_proj` en int8 y un vocabulario recortado a 64K entradas, además de un tokenizador BPE compactado opcional de 1,79 MB. El objetivo es habilitar inferencia local en el navegador con decodificación especulativa residente en GPU.

El modelo base es un transformer de la familia Qwen3.5 con 2B de parámetros nominales; el checkpoint publicado en safetensors declara 273.264.448 parámetros, coherente con el recorte de vocabulario y la cuantización aplicada. La relevancia actual reside en que demuestra un caso funcional de inferencia LLM en WebGPU sobre hardware de consumo: el autor reporta 103,16 tok/s en tareas JSON y 100,39 tok/s en matemáticas sobre un Apple M1 con Chrome, con 720 de 720 ejecuciones verificadas token a token por SHA-256.

La licencia es Apache-2.0, heredada del modelo base, lo que permite uso comercial. El repositorio ocupa 1,0 GB y no registra descargas ni likes en el momento de la consulta, lo que indica una publicación muy reciente (5 de diciembre de 2026) y de nicho.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5), pesos cuantizados para WebGPU/WGSL |
| Parametros totales | 273.264.448 (safetensors del checkpoint publicado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el nombre del repo sugiere 64K de vocabulario, no de contexto) |
| Tipos de cuantizacion | GPTQ 4-bit group-32, `down_proj` en int8 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (pesos WebGPU empaquetados; tokenizador compacto JSON opcional) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-2B es un transformer denso de la familia Qwen3.5. El paquete de YouxAI Labs no reentrena el modelo: aplica cuantización GPTQ de 4 bits con grupos de 32 a los pesos, mantiene la proyección `down_proj` en int8 y recorta el vocabulario a 64K entradas para reducir el coste de memoria y de la capa de salida. Incluye además un tokenizador BPE compactado (`tokenizer.compact.json`) que preserva la clausura BPE del vocabulario original.

La innovación principal es el soporte de decodificación especulativa residente en GPU dentro del runtime youxai-webgpu, con un drafter EAGLE1 emparejado de 25,93 MiB publicado por separado. El sistema está diseñado para ejecutarse íntegramente en WebGPU sobre WGSL, sin dependencia de servidores. No se dispone de información sobre el dataset de entrenamiento del modelo base ni sobre el proceso de alineación (RLHF/DPO) en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento general, heredados del modelo base Qwen3.5-2B.
- Generación de JSON estructurado (el autor reporta 103,16 tok/s en esta tarea).
- Razonamiento matemático (100,39 tok/s reportados).
- Decodificación especulativa con drafter EAGLE1 emparejado para acelerar la generación.
- Ejecución en navegador mediante WebGPU y WGSL.
- Tokenizador compacto opcional para reducir el tamaño del artefacto.
- Soporte de tool calling, agentes o multimodal: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Inferencia LLM en navegador sin servidor: el modelo se ejecuta íntegramente en WebGPU sobre Chrome, lo que permite desplegar asistentes o demos interactivas sin backend ni coste de GPU en la nube.
- Demos públicas de bajo coste: al caber en hardware de consumo (verificado en Apple M1), se puede publicar una demo estática en GitHub Pages que realice inferencia real en el cliente.
- Generación de JSON en el cliente: con 103,16 tok/s reportados en tareas JSON, es adecuado para formularios asistidos, extracción de campos o validación estructurada directamente en el navegador.
- Aplicaciones educativas y de investigación: sirve para estudiar decodificación especulativa y cuantización GPTQ en un entorno WebGPU reproducible.
- Prototipado de agentes locales: el drafter EAGLE1 y la decodificación especulativa permiten iteraciones rápidas en bucles multi-paso sin infraestructura.
- Evaluación de runtimes WebGPU: útil como banco de pruebas para comparar latencia y throughput entre navegadores y GPUs integradas o dedicadas.

## Benchmarks y rendimiento

| Metrica | Valor reportado |
|---|---|
| Throughput JSON (Apple M1, Chrome WebGPU) | 103,16 tok/s |
| Throughput matematicas (Apple M1, Chrome WebGPU) | 100,39 tok/s |
| Media de 6 dominios | 85,32 tok/s |
| Verificacion de exactitud | 720/720 ejecuciones token-exactas (SHA-256, 0 discrepancias) |

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repo pesa 1,0 GB y el drafter EAGLE1 ocupa 25,93 MiB, por lo que el conjunto cabe holgadamente en GPUs integradas modernas.
- GPU verificada: Apple M1 con Chrome WebGPU.
- GPU recomendadas: cualquier GPU con soporte WebGPU estable (Apple Silicon, GPUs integradas Intel/AMD recientes, NVIDIA/AMD de escritorio).
- Cabe en GPU de consumo: sí, verificado en Apple M1; previsiblemente también en GPUs integradas y dedicadas de gama media.
- Opciones de despliegue: runtime youxai-webgpu (WebGPU/WGSL) en navegador; no se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 85,32 tok/s de media en 6 dominios sobre Apple M1; latencia no reportada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Ejecucion en navegador |
|---|---|---|---|---|---|
| Qwen3.5-2B WebGPU (este) | 273.264.448 | no disponible | safetensors WebGPU (GPTQ 4-bit g32) | Apache-2.0 | Si (WebGPU) |
| Qwen/Qwen3.5-2B (base) | 2B nominales | no disponible | safetensors | Apache-2.0 | No nativo |
| Drafter EAGLE1 emparejado | 25,93 MiB | no disponible | safetensors | no disponible | Si (junto al principal) |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El recorte de vocabulario a 64K puede degradar el rendimiento en idiomas o dominios con tokens fuera del vocabulario retenido; no se especifica qué entradas se eliminaron.
- La cuantización GPTQ de 4 bits y el int8 en `down_proj` introducen pérdida de precisión frente al modelo base en FP16/BF16.
- El autor no reporta evaluaciones de sesgo, alucinación ni seguridad.
- No se especifican los idiomas soportados tras el recorte de vocabulario.
- La ejecución depende de WebGPU y del runtime youxai-webgpu; la compatibilidad entre navegadores y drivers no está documentada.
- El rendimiento reportado (103 tok/s) corresponde a un único dispositivo (Apple M1) y a una versión concreta de Chrome; no es extrapolable.
- Aunque la licencia es Apache-2.0, conviene verificar los términos del modelo base Qwen3.5-2B antes de uso comercial.
- El repositorio no registra descargas ni validación externa; el uso en producción requeriría verificación independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Ar5en1c/qwen3.5-2b-g32-d8-v64k-w8e
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Drafter EAGLE1 emparejado: https://huggingface.co/Ar5en1c/qwen35-2b-eagle-w12a-v8k
- Runtime youxai-webgpu: https://github.com/Ar5en1c/youxai-webgpu
- Demo en navegador: https://ar5en1c.github.io/youxai-webgpu/demo/

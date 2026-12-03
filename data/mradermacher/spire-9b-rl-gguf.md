# mradermacher/Spire-9B-RL-GGUF

## Resumen

Spire-9B-RL-GGUF es la versión cuantizada en formato GGUF del modelo Spire-9B-RL, desarrollado originalmente por sarimahsan101 y convertido a GGUF por mradermacher. Se trata de un modelo de lenguaje de 9.197.093.888 parámetros (aproximadamente 9,2 mil millones) afinado mediante aprendizaje por refuerzo (reinforcement learning), concretamente con la técnica GRPO, y especializado en la generación de código de shaders y computación en GPU: Vulkan, SPIR-V, GLSL, WGSL, WebGPU y código de shaders en general. La model card lo etiqueta además con "qwen3.5", lo que sugiere que el modelo base subyacente es de la familia Qwen 3.5.

El interés de esta publicación reside en que ofrece pesos cuantizados estáticos listos para su uso con llama.cpp y derivados (Ollama, LM Studio, etc.), lo que permite ejecutar un modelo de 9B especializado en shaders en hardware de consumo. El repositorio incluye un amplio abanico de cuantizaciones, desde Q2_K (4,1 GB) hasta f16 (18,5 GB), además de dos ficheros mmproj (Q8_0 y f16) que indican soporte multimodal.

La licencia es Apache 2.0 y el idioma declarado es únicamente inglés. No se han publicado en la información disponible datos sobre arquitectura interna, longitud de contexto ni resultados de benchmarks, por lo que varios apartados de esta ficha se marcan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (model card etiqueta "qwen3.5"; se asume transformer, sin confirmar) |
| Parametros totales | 9.197.093.888 (~9,2 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; mmproj-Q8_0 y mmproj-f16 |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estáticas); el modelo original en safetensors |
| Modelo base | sarimahsan101/Spire-9B-RL |
| Metodo de ajuste | Reinforcement learning (GRPO) |
| Tamano del repo | 85,5 GB |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna en la documentación proporcionada. La model card incluye la etiqueta "qwen3.5", lo que apunta a que el modelo parte de una base de la familia Qwen 3.5, pero no se confirma el tipo de atención, el número de capas ni la composición del dataset de entrenamiento. Tampoco se especifica el número de tokens utilizados.

El dato técnico más relevante es el método de ajuste: el modelo se ha entrenado con reinforcement learning, concretamente con GRPO (Group Relative Policy Optimization), una técnica de optimización de políticas que no requiere un modelo crítico separado y que se ha popularizado para tareas de razonamiento y generación de código verificable. La especialización declarada (Vulkan, SPIR-V, GLSL, WGSL, WebGPU, shaders) sugiere que la recompensa del RL se ha orientado a la corrección de código de shaders, probablemente mediante validación con compiladores o ejecución en GPU. No se detalla si hubo fases previas de SFT o DPO.

La presencia de ficheros mmproj indica que el modelo base incorpora un proyector multimodal, aunque no se especifica qué modalidad adicional (visión, audio) ni cómo se integra en el pipeline.

## Capacidades

- Generación de código especializado en shaders: GLSL, WGSL, SPIR-V y código de computación en GPU para Vulkan y WebGPU.
- Razonamiento y generación de texto general, heredado del modelo base Qwen 3.5 (sin confirmar alcance).
- Ajuste por reinforcement learning orientado a la corrección de código, lo que debería mejorar la tasa de compilación y validez sintáctica de los shaders generados.
- Soporte multimodal declarado mediante ficheros mmproj (modalidad concreta no especificada).
- Capacidades multilingües: limitadas al inglés según la model card.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking explícito: no disponible en la información proporcionada.

## Casos de uso

- Generación de shaders GLSL para motores gráficos: el modelo puede producir fragment y vertex shaders a partir de una descripción en lenguaje natural, útil para prototipado rápido en herramientas como Godot o motores propios, dado su ajuste específico en GLSL.
- Desarrollo de pipelines de cómputo en WebGPU: generación de kernels WGSL para aplicaciones web que ejecutan cálculo en GPU, un nicho con pocos modelos especializados y donde el ajuste por RL sobre código compilable aporta valor.
- Traducción entre lenguajes de shaders: conversión de GLSL a WGSL o a SPIR-V, tarea habitual al portar aplicaciones de escritorio a la web y que requiere conocimiento preciso de las diferencias semánticas entre lenguajes.
- Asistencia en el desarrollo de capas Vulkan: generación de código de inicialización de pipelines, descriptores y barreras de sincronización, donde los errores de validación son frecuentes y un modelo entrenado con recompensa de compilación reduce iteraciones.
- Integración en asistentes de código para IDE: al estar disponible en GGUF, puede desplegarse localmente con llama.cpp u Ollama y ofrecer autocompletado de shaders sin enviar código a servicios externos.
- Educación y documentación técnica: generación de ejemplos comentados de shaders para tutoriales o documentación de motores, con la ventaja de ejecución local y licencia Apache 2.0.
- Prototipado de efectos visuales: creación rápida de variantes de shaders (ruido, iluminación, post-proceso) para iterar sobre ideas antes de optimizarlas manualmente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (pesos + overhead de contexto, aproximada):
  - Q2_K: ~4,1 GB de pesos; ~5-6 GB en total con contexto moderado.
  - Q4_K_M: ~5,9 GB de pesos; ~7-8 GB en total, recomendado para uso general.
  - Q5_K_M: ~6,8 GB de pesos; ~8-9 GB en total.
  - Q6_K: ~7,7 GB de pesos; ~9-10 GB en total.
  - Q8_0: ~9,9 GB de pesos; ~11-12 GB en total.
  - f16: ~18,5 GB de pesos; ~20 GB en total.
- GPU recomendadas: RTX 3060 12 GB o RTX 4060 Ti 16 GB para Q4_K_M/Q5_K_M; RTX 4090 24 GB para Q8_0 o f16; A100/H100 para despliegues concurrentes de alta calidad.
- Cabe en GPU de consumo: sí, desde Q2_K en GPUs de 6-8 GB hasta Q8_0 en GPUs de 12-16 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama-cpp-python; los ficheros mmproj permiten uso multimodal en llama.cpp. Para el modelo original en safetensors, transformers con vLLM o TGI (no verificado para esta arquitectura).
- Latencia y throughput: no disponible. Como referencia orientativa para un 9B en Q4_K_M, cabría esperar decenas de tokens por segundo en una RTX 4090, pero no se ha publicado medición alguna.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Formato |
|---|---|---|---|---|---|
| Spire-9B-RL | ~9,2 B | no disponible | Shaders, Vulkan, WGSL, WebGPU | Apache 2.0 | GGUF, safetensors |
| Qwen2.5-Coder-7B | 7,6 B | 32 K (128 K con RoPE) | Código general | Apache 2.0 | GGUF, safetensors |
| DeepSeek-Coder-V2-Lite | 16 B (2,4 B activos) | 128 K | Código general | DeepSeek License | safetensors |
| CodeLlama-7B | 6,7 B | 16 K | Código general | Llama 2 License | GGUF, safetensors |

La comparación es aproximada: no se dispone de benchmarks de Spire-9B-RL que permitan contrastar calidad frente a estos modelos. Su ventaja diferencial es la especialización en shaders y computación en GPU, un nicho que los modelos de código general cubren de forma superficial. En cambio, su contexto es desconocido y su cobertura idiomática se limita al inglés, frente al multilingüismo de Qwen2.5-Coder o DeepSeek-Coder-V2.

## Limitaciones y advertencias

- Idiomas: solo inglés declarado; el rendimiento en castellano no está garantizado y probablemente sea inferior al de modelos multilingües.
- Contexto: no se ha publicado la longitud de contexto, lo que impide planificar su uso en tareas de contexto largo sin verificación empírica.
- Especialización estrecha: el ajuste por RL en shaders puede degradar capacidades generales de conversación o código no gráfico respecto al modelo base.
- Riesgo de alucinación: como todo modelo generativo, puede producir shaders sintácticamente plausibles pero semánticamente incorrectos; se recomienda validar con compiladores (glslang, naga, dxc) antes de usar en producción.
- Datos de entrenamiento y benchmarks no publicados: no es posible evaluar sesgos ni comparar rendimiento de forma rigurosa.
- Soporte multimodal: los ficheros mmproj están presentes, pero la model card no documenta qué modalidad ni cómo usarla; su funcionamiento no está verificado.
- Licencia Apache 2.0: permite uso comercial, pero al derivar de un modelo base (sarimahsan101/Spire-9B-RL, a su vez posiblemente derivado de Qwen 3.5) conviene verificar las condiciones de la cadena completa de licencias.
- Cuantizaciones de baja calidad: Q2_K y Q3_K_M pueden degradar notablemente la corrección del código generado; para shaders se recomienda Q4_K_M o superior.
- Repositorio sin likes ni documentación adicional: la ausencia de comunidad dificulta la validación independiente del modelo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Spire-9B-RL-GGUF
- Modelo base: https://huggingface.co/sarimahsan101/Spire-9B-RL
- Cuantizaciones con imatrix: https://huggingface.co/mradermacher/Spire-9B-RL-i1-GGUF
- Página de resumen de descargas: https://hf.tst.eu/model#Spire-9B-RL-GGUF
- README de referencia para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Análisis de tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9

# mavis-ai/Gemma4-31B-Q3T

## Resumen

mavis-ai/Gemma4-31B-Q3T es una cuantizacion derivada del checkpoint oficial google/gemma-4-31B-it, un modelo denso multimodal (texto, imagen y video) desarrollado originalmente por Google DeepMind. La publica mavis-ai como build Q3T especificamente empaquetado para su motor de inferencia R.E.V.I.S., un "Cognitive OS" local para Mac orientado a IA multiagente sobre Apple silicon. No es un fine-tune: no se ha aplicado entrenamiento de ningun tipo, solo compresion de pesos.

El modelo base es un transformer denso de 60 capas que combina 50 capas de atencion de ventana deslizante (1.024 tokens) con 10 capas de atencion completa, tamano oculto 5.376, MLP intermedio de 21.504 y vocabulario de 262.144 tokens. La longitud de contexto declarada es de 262.144 tokens. El repositorio pesa 18 GB y los tensores safetensors suman 14.370.622.316 parametros (el nombre comercial "31B" no coincide con el conteo real de pesos almacenados).

La relevancia de esta ficha es doble: por un lado documenta una receta de cuantizacion novedosa (trellis-coded K3 en las proyecciones MLP, 6 bits afines en atencion, sin datos de calibracion); por otro, advierte de que el formato es incompatible con el ecosistema estandar (mlx-lm, mlx-vlm, transformers, vLLM) y solo funciona dentro de R.E.V.I.S. v1.3.4 o superior, lo que limita drasticamente su portabilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (50 capas sliding-window attention de 1.024 tokens + 10 capas full attention) |
| Parametros totales | 14.370.622.316 (segun safetensors; el nombre comercial indica 31B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Q3T: MLP en trellis K3 (3 bits/peso, codebook EXL3-style, receta v3-gss115, rotacion Hadamard 128 puntos); proyecciones de atencion 6-bit affine group size 64; embeddings y LM head 8-bit affine g64; normas y layer scalars en BF16; vision tower y proyeccion multimodal en BF16; KV cache en runtime a 8 bits |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (con enlace a la licencia Gemma 4 de Google) |
| Formato de pesos | safetensors (1 fichero core + 8 ficheros trellis) + drafter MTP en 8-bit affine; requiere decodificador trellis propietario |
| Tamano del repo | 18,0 GB |
| Tamano de pesos | 17,35 GB (16,2 GiB) |
| Drafter incluido | MTP Draft-Q8 + ProposalHead (0,63 GB en total) |
| Libreria | trellis (motor R.E.V.I.S.) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso multimodal con 60 capas, hidden size 5.376, MLP intermedio de 21.504 y vocabulario de 262.144 tokens. La atencion es hibrida: 50 capas usan ventana deslizante de 1.024 tokens y 10 capas usan atencion completa, lo que reduce coste de atencion en contexto largo manteniendo capacidad de recuperacion global. Acepta entradas de texto, imagen y video a traves de un vision tower y una proyeccion multimodal que en esta build se conservan en BF16 sin cuantizar.

El proceso de esta build es una cuantizacion data-free: no hay calibracion, Hessian rounding, importance matrix ni QAT. Las 180 proyecciones MLP (gate, up y down de las 60 capas) se codifican con trellis K3 (3 bits por peso) minimizando el MSE sobre pesos rotados con Hadamard de 128 puntos y vectores de signo por canal (suh, svh). Las proyecciones q/k/v/o se guardan en 6 bits afines (grupo 64) partiendo del BF16 original con mx.quantize round-to-nearest. Una regla R1 promociona a 8 bits cualquier tensor MLP cuyo error relativo MSE supere 1,5x la mediana de su clase, aunque en este pack ningun tensor la activa. Se incluye un drafter MTP (Multi-Token Prediction) de decodificacion especulativa en 8 bits, con un ProposalHead separado, que acelera la generacion.

La innovacion tecnica principal es el uso de codigos trellis EXL3-style para pesos MLP, un esquema poco habitual en el ecosistema abierto que exige kernels propios. El autor reconoce que la verificacion realizada durante la conversion valida los bytes almacenados contra la especificacion, no un forward real del motor; el soporte de inferencia llego despues con R.E.V.I.S. v1.3.4.

## Capacidades

- Generacion de texto y conversacion multi-turno con contexto de hasta 262.144 tokens.
- Procesamiento de imagen y video (pipeline image-text-to-text, vision tower en BF16 sin perdida de precision por cuantizacion).
- Razonamiento de varios pasos y uso en pipelines multiagente (el autor lo empaqueta como parte de un "Cognitive OS" para agentes locales).
- Decodificacion especulativa mediante drafter MTP incluido, con ProposalHead para propuesta de tokens.
- Capacidades multilingues: no especificadas en la informacion disponible.
- Tool calling / function calling: no confirmado explicitamente en la informacion disponible para esta build.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente local en Mac para desarrollo: el modelo corre integramente en Apple silicon dentro de R.E.V.I.S., lo que permite usarlo como copiloto de codigo y chat sin enviar datos a la nube; el contexto de 262.144 tokens admite pegar repositorios o documentacion extensa.
- Analisis de imagenes y video en local: gracias al vision tower en BF16, se puede usar para describir fotogramas, extraer texto de capturas o resumir clips sin depender de APIs externas.
- Orquestacion multiagente: el modelo encaja como cerebro de un sistema de agentes locales (planificacion, descomposicion de tareas, sintesis de resultados) en el escenario para el que fue empaquetado.
- Procesamiento de documentos largos: contratos, papers o transcripciones de mas de 200.000 tokens se pueden resumir o consultar en una sola pasada, aprovechando la ventana deslizante para eficiencia y las capas full attention para recuperacion global.
- Generacion asistida con baja latencia en hardware de consumo: el drafter MTP y la cuantizacion K3 reducen el coste por token, lo que lo hace viable en Macs con memoria unificada de 32-64 GB.
- Prototipado de investigación en cuantizacion: sirve como referencia para estudiar el impacto del esquema trellis K3 frente a cuantizaciones afines convencionales en un modelo denso multimodal.
- Fine-tuning no aplicable: al ser un derivado cuantizado sin calibracion, no es adecuado como base para entrenamiento adicional; solo para inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada para inferencia: ~17,35 GB de pesos + KV cache a 8 bits + overhead del motor; en la practica se necesita un Mac con al menos 32 GB de memoria unificada, y 64 GB para contextos largos.
- GPU recomendadas: Apple silicon (M-series) con memoria unificada suficiente; el autor no documenta soporte para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, en Macs con 32 GB o mas de memoria unificada; no es compatible con GPUs NVIDIA/AMD por el momento.
- Opciones de despliegue: exclusivamente R.E.V.I.S. v1.3.4 o superior. No funciona en mlx-lm, mlx-vlm, transformers ni vLLM.
- Latencia y throughput: no disponibles; el drafter MTP esta pensado para reducir latencia de decodificacion, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Despliegue |
|---|---|---|---|---|---|
| mavis-ai/Gemma4-31B-Q3T | 14,37B (safetensors) | 262.144 | Q3T trellis + 6-bit affine | Apache 2.0 | Solo R.E.V.I.S. v1.3.4+ (Apple silicon) |
| google/gemma-4-31B-it (base) | 31B (nominal) | 262.144 | BF16 | Gemma 4 License | transformers, vLLM, mlx-lm, TGI |
| Cuantizaciones GGUF de Gemma 4 (Q4_K_M, Q5_K_M) | Segun build | 262.144 | 4-5 bits k-quant | Gemma 4 License | llama.cpp, Ollama, LM Studio |
| Cuantizaciones MLX de Gemma 4 | Segun build | 262.144 | 4-8 bits affine | Gemma 4 License | mlx-lm, mlx-vlm |

La diferencia clave frente a las alternativas no es de rendimiento (no hay benchmarks publicados) sino de portabilidad: las builds GGUF y MLX corren en el ecosistema estandar, mientras que esta Q3T queda atada a un motor propietario.

## Limitaciones y advertencias

- Incompatibilidad total con el ecosistema abierto: no funciona en mlx-lm, mlx-vlm, transformers ni vLLM; requiere los kernels trellis de R.E.V.I.S. v1.3.4 o superior.
- La verificacion durante la conversion valida bytes frente a especificacion, no un forward real del motor; el autor lo reconoce explicitamente.
- Cuantizacion data-free sin calibracion: puede degradar mas que esquemas con calibracion en tareas sensibles (matematicas, codigo, instrucciones largas), aunque no se publican mediciones.
- No es un fine-tune: no admite entrenamiento adicional util; solo inferencia.
- Riesgo de alucinacion inherente al modelo base; la cuantizacion a 3 bits en MLP puede amplificarlo en dominios especializados.
- Idiomas soportados no documentados en esta build; no se puede garantizar cobertura multilingue.
- Licencia Apache 2.0 declarada por el autor, pero el modelo base original esta sujeto a la Gemma 4 License de Google; conviene revisar ambas antes de uso comercial.
- Solo Apple silicon: no hay soporte para GPUs NVIDIA/AMD ni para despliegue en servidor.
- Sesgos conocidos del modelo base: no documentados en la informacion disponible.
- El nombre "31B" no coincide con los 14,37B parametros reales en safetensors; conviene no asumir capacidades por el nombre comercial.

## Enlaces

- Hugging Face: https://huggingface.co/mavis-ai/Gemma4-31B-Q3T
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Web oficial de R.E.V.I.S.: https://mavis-ai.co.jp/revis/
- X / Twitter del autor: https://x.com/mavis_ai_jp
- Paper referenciado (arXiv:2607.02770): https://arxiv.org/abs/2607.02770

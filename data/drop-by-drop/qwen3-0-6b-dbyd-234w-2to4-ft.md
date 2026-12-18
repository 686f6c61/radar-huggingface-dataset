# Drop-by-Drop/Qwen3-0.6B-DbyD-234W-2to4-FT

## Resumen

Qwen3-0.6B-DbyD-234W-2to4-FT es una version cuantizada del modelo Qwen3-0.6B de Alibaba Qwen, publicada por el proyecto Drop-by-Drop (DbyD). Su particularidad es que implementa cuantizacion aditiva "any-precision": un unico checkpoint puede ejecutarse a 2, 3 o 4 bits por peso sin necesidad de recuantizar, ya que las precisiones menores son prefijos de las mayores. El modelo tiene 378.085.376 parametros y un tamano de repositorio de 0,6 GB en formato safetensors, con licencia Apache 2.0.

La relevancia de esta ficha radica en que permite evaluar el compromiso entre memoria y calidad en un modelo pequeno de la familia Qwen3, con datos de perplejidad medidos en WikiText-2 y C4 para cada nivel de bits. Es un caso de estudio util para quienes despliegan modelos en entornos con VRAM limitada y necesitan ajustar la precision en tiempo de ejecucion. No se dispone de informacion sobre la longitud de contexto nativa del modelo base en la documentacion proporcionada, aunque la evaluacion se realizo con contexto de 4096 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-0.6B), con cuantizacion aditiva DbyD |
| Parametros totales | 378.085.376 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (evaluado a 4096) |
| Tipos de cuantizacion | 2, 3 y 4 bits por peso (any-precision, un solo checkpoint) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (repo de 0,6 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-0.6B y aplica el metodo Drop-by-Drop (DbyD) de cuantizacion aditiva. El esquema utiliza 4 codebooks aditivos con codigos de 8 bits y grupos de 8 pesos, combinados con una rotacion Block-Hadamard (bloque de 256, signos aleatorios). La calibracion se realizo sobre el conjunto de entrenamiento de WikiText-2 con 1024 secuencias de 4096 tokens. Tras la calibracion por capas, se aplico un ajuste fino con Matryoshka KL en los niveles de 2, 3 y 4 bits, lo que permite que las representaciones de menor precision sean prefijos de las de mayor precision.

La innovacion principal es la capacidad de cambiar de precision en tiempo de ejecucion sin recargar el modelo: la API `set_bits()` permite pasar de 4 a 3 o 2 bits sobre los pesos ya cargados. El checkpoint reporta bits por peso medidos de 4,07, 3,06 y 2,04 para los niveles nominales de 4, 3 y 2 bits respectivamente. No se detalla en la informacion disponible si el entrenamiento del modelo base incluyo RLHF o DPO, ni la composicion exacta del dataset original.

## Capacidades

- Generacion de texto conversacional, heredada de Qwen3-0.6B.
- Razonamiento y matematicas basicas propias de un modelo de 0,6B parametros.
- Generacion de codigo (capacidad del modelo base, no verificada especificamente en esta cuantizacion).
- Cambio dinamico de precision (2, 3 o 4 bits) en tiempo de ejecucion sin recuantizar.
- Compatibilidad con text-generation-inference y endpoints compatibles segun los tags del Hub.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en dispositivos con VRAM muy limitada: al poder ejecutarse a 2 bits (2,04 bits/peso medidos), el modelo ocupa aproximadamente 96 MB en pesos, lo que permite inferencia en GPUs consumer antiguas o incluso en CPU con llama.cpp si se convierte el formato.
- Experimentacion con cuantizacion any-precision: investigadores que estudian el compromiso calidad-memoria pueden usar este checkpoint para comparar 2, 3 y 4 bits en la misma sesion sin recargar pesos, gracias a `set_bits()`.
- Prototipado rapido de asistentes conversacionales: el modelo base Qwen3-0.6B esta orientado a dialogo; su version cuantizada sirve para validar pipelines de atencion al cliente en entornos de desarrollo con recursos escasos.
- Evaluacion de tecnicas de calibracion: el metodo DbyD (codebooks aditivos, rotacion Block-Hadamard, Matryoshka KL) puede reproducirse o compararse con otros esquemas como GPTQ o AWQ usando este checkpoint como referencia.
- Educacion y demos: el tamano reducido (0,6 GB) facilita distribuirlo en notebooks o entornos de ensenanza donde no hay GPUs de gama alta.
- Integracion en pipelines de text-generation-inference: los tags indican compatibilidad con TGI y endpoints, lo que permite servirlo como API REST en infraestructura pequena.

## Benchmarks y rendimiento

Perplejidad medida por el autor (contexto 4096, valores menores son mejores):

| Precision | Bits/peso medidos | WikiText-2 | C4 |
|---|---|---|---|
| FP16 (base) | 16 | 19,17 | 23,83 |
| 4 bits | 4,07 | 19,75 | 25,30 |
| 3 bits | 3,06 | 23,72 | 30,86 |
| 2 bits | 2,04 | 61,26 | 87,33 |

El autor advierte que estos numeros provienen de una unica ejecucion. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La degradacion es moderada a 4 y 3 bits, pero severa a 2 bits, donde la perplejidad se triplica respecto a FP16.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 96 MB en pesos a 2 bits, 144 MB a 3 bits y 192 MB a 4 bits (calculado a partir de 378M parametros y los bits/peso medidos), mas overhead de activaciones y KV cache.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; el modelo cabe holgadamente en RTX 3060, RTX 4090, A100 o H100.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna e incluso en GPUs integradas con suficiente memoria compartida.
- Opciones de despliegue: transformers (con el modulo `dbyd_hf` incluido en el repo), text-generation-inference y endpoints compatibles segun los tags del Hub. No se menciona soporte directo de llama.cpp, Ollama o vLLM en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-0.6B-DbyD-234W-2to4-FT | 378M | No disponible (evaluado a 4096) | 2/3/4 bits any-precision | Apache 2.0 | Hugging Face (1 descarga) |
| Qwen3-0.6B (base) | 0,6B | No disponible | FP16/BF16 | Apache 2.0 | Hugging Face |
| Otros modelos de ~0,5B cuantizados (p. ej. Qwen2.5-0.5B en GGUF) | ~0,5B | Variable | 4/8 bits fijos | Apache 2.0 | Hugging Face |

La ventaja diferencial de este checkpoint frente al base es la reduccion de memoria (hasta 8x a 2 bits) y la capacidad de cambiar de precision sin recargar. Frente a cuantizaciones GGUF estaticas, ofrece flexibilidad en tiempo de ejecucion, a costa de requerir el modulo `dbyd_hf` y transformers >= 4.51. No se dispone de comparativas de rendimiento con otros metodos de cuantizacion en la informacion proporcionada.

## Limitaciones y advertencias

- A 2 bits la perplejidad se dispara (61,26 en WikiText-2 frente a 19,17 en FP16), por lo que ese nivel no es recomendable para produccion salvo en casos muy tolerantes a errores.
- Los resultados de perplejidad provienen de una unica ejecucion y no se han validado con benchmarks estandar de tareas.
- El modelo base tiene solo 0,6B parametros, con las limitaciones de razonamiento, conocimiento factual y alucinacion propias de ese tamano.
- No se dispone de informacion sobre sesgos, idiomas soportados ni comportamiento en contextos largos mas alla de 4096 tokens.
- La licencia Apache 2.0 permite uso comercial, pero el autor indica que los pesos fueron modificados por cuantizacion; conviene verificar el cumplimiento de la licencia del modelo base.
- El modelo tiene 1 descarga y 0 likes en el Hub, lo que indica que es una publicacion reciente y poco validada por la comunidad.
- El uso requiere instalar el modulo `dbyd_hf` desde el propio repositorio y transformers >= 4.51; no es un checkpoint estandar cargable solo con `AutoModelForCausalLM`.
- La cita del paper contiene campos TODO, por lo que la referencia bibliografica aun no esta completa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Drop-by-Drop/Qwen3-0.6B-DbyD-234W-2to4-FT
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- No se han encontrado otros enlaces (paper, blog, repositorio o demo) en la informacion proporcionada.

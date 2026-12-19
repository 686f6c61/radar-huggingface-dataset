# Drop-by-Drop/Qwen2.5-0.5B-Instruct-DbyD-24W-2to4-FT

## Resumen

Qwen2.5-0.5B-Instruct-DbyD-24W-2to4-FT es una version cuantizada del modelo Qwen2.5-0.5B-Instruct (317.045.632 parametros en total) desarrollada por el proyecto Drop-by-Drop (DbyD). Su particularidad es que un unico checkpoint puede ejecutarse a 2, 3 o 4 bits por peso, con la propiedad de que las precisiones bajas son prefijos de las altas: se puede cambiar de bitwidth en tiempo de ejecucion sin recuantizar ni recargar los pesos.

El modelo aplica cuantizacion aditiva con cuatro codebooks de 8 bits, rotacion Block-Hadamard (bloque 128 con signos aleatorios), calibracion sobre WikiText-2 train (1024 secuencias de 4096 tokens) y fine-tuning KL tipo Matryoshka a 2 y 4 bits tras una calibracion capa por capa. Acompana al articulo "Multi-Bitwidth Quantization for LLMs Using Additive Codebooks" (ICLR 2027, arXiv:2606.12876).

Es relevante porque demuestra una via practica de despliegue adaptable en memoria: un mismo artefacto de 0,5 GB puede servir en escenarios con restricciones muy distintas de VRAM, ajustando la precision segun el presupuesto disponible. El modelo hereda la licencia Apache 2.0 del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2) cuantizado con cuantizacion aditiva DbyD |
| Parametros totales | 317.045.632 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 4096 tokens (contexto evaluado en la model card) |
| Tipos de cuantizacion | 2, 3 y 4 bits por peso en un unico checkpoint (any-precision) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers, carga via `hf.dbyd_hf.load_dbyd`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-0.5B-Instruct, un transformer denso de 317 millones de parametros. Sobre el se aplica el metodo Drop-by-Drop: cuatro codebooks aditivos de 8 bits con grupos de 8 pesos, rotacion Block-Hadamard de bloque 128 con signos aleatorios para reducir valores atipicos, calibracion sobre WikiText-2 train (1024 secuencias de 4096 tokens) y, tras una calibracion capa por capa, fine-tuning KL Matryoshka a 2 y 4 bits.

La innovacion clave es la estructura de prefijos anidados: los pesos cuantizados a 2 bits son un subconjunto de los de 3 bits, y estos de los de 4 bits. Esto permite cargar el checkpoint una vez a 4 bits y cambiar a 2 o 3 bits mediante `model.set_bits(n)` sin recargar ni recuantizar. No se dispone de informacion sobre el dataset de preentrenamiento del modelo base ni sobre el uso de RLHF o DPO en la model card proporcionada.

## Capacidades

- Generacion de texto conversacional, heredada de Qwen2.5-0.5B-Instruct.
- Razonamiento basico y respuesta a instrucciones en formato chat.
- Generacion de codigo y matematicas a nivel de modelo de 0,5B (capacidad limitada por el tamano).
- Soporte multilingue: no disponible en la informacion proporcionada (depende del modelo base).
- Cambio dinamico de precision (2, 3 o 4 bits) en tiempo de ejecucion sin recargar pesos.
- Compatibilidad con text-generation-inference y endpoints compatibles segun los tags del Hub.
- No se menciona soporte de tool calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Despliegue en dispositivos con VRAM muy limitada: el checkpoint a 2 bits (2,04 bits/peso medidos) permite ejecutar el modelo en GPUs de gama baja o incluso CPU, sacrificando calidad (perplejidad WikiText-2 de 33,14) a cambio de caber en memoria.
- Servicio con presupuesto de memoria variable: un mismo artefacto puede cargarse a 4 bits (4,08 bits/peso) en horas de baja carga y bajar a 3 bits bajo presion de memoria mediante `set_bits`, sin reiniciar el proceso.
- Prototipado rapido de asistentes conversacionales: el modelo base esta ajustado a instrucciones, por lo que sirve para validar flujos de chat multi-turno en entornos de desarrollo con recursos escasos.
- Evaluacion e investigacion en cuantizacion: el checkpoint permite reproducir las curvas de perplejidad a 2, 3 y 4 bits del articulo y comparar metodos de cuantizacion any-precision.
- Educacion y demostraciones: el tamano reducido (repo de 0,5 GB) facilita distribuir el modelo en talleres o notebooks con GPU consumer.
- Clasificacion y extraccion de texto ligera: tareas de etiquetado, resumen corto o generacion de respuestas plantilla donde no se requiere alta precision y prima el coste minimo.
- Inferencia en el borde con presupuesto de energia: al poder operar a 2 bits, encaja en escenarios de dispositivos con memoria y ancho de banda reducidos.

## Benchmarks y rendimiento

Perplejidad medida en la model card (contexto 4096, ejecucion unica):

| Bits | Bits/peso medidos | WikiText-2 | C4 |
|---|---|---|---|
| FP16 (base) | 16 | 13,06 | 17,41 |
| 4 | 4,08 | 13,73 | 18,81 |
| 3 | 3,06 | 19,01 | 25,51 |
| 2 | 2,04 | 33,14 | 48,57 |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) para este checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB a 4 bits, ~0,4 GB a 3 bits y ~0,3 GB a 2 bits para los pesos, mas overhead de activaciones y KV cache para contexto de 4096 tokens.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre; el modelo cabe holgadamente en RTX 3060, RTX 4090, A100 o H100, aunque estas ultimas estan sobredimensionadas para 0,5B.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna, e incluso en CPU.
- Opciones de despliegue: carga mediante `hf.dbyd_hf.load_dbyd` del repositorio GitHub liza-babaoglu/DropByDrop; los tags indican compatibilidad con text-generation-inference y endpoints. No se menciona soporte de llama.cpp, Ollama ni vLLM en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-0.5B-Instruct-DbyD-24W-2to4-FT | 317 M | 4096 | 2/3/4 bits en un checkpoint | Apache 2.0 | Hugging Face (5 descargas) |
| Qwen2.5-0.5B-Instruct (base) | 317 M | 32768 (segun model card del base, no verificada aqui) | FP16/BF16 | Apache 2.0 | Hugging Face |
| Otros modelos de 0,5B cuantizados (p. ej. variantes GGUF de Qwen2.5-0.5B) | 317 M | Depende del runtime | 4/5/8 bits fijos por archivo | Apache 2.0 | Hugging Face / llama.cpp |

La ventaja diferencial de este checkpoint frente a cuantizaciones convencionales es la precision conmutable en un solo archivo; su desventaja es que requiere el codigo de carga especifico de DbyD y no es directamente compatible con runtimes estandar como llama.cpp.

## Limitaciones y advertencias

- La degradacion a 2 bits es severa: la perplejidad en WikiText-2 pasa de 13,06 (FP16) a 33,14, mas del doble.
- Los resultados publicados provienen de una unica ejecucion; no hay intervalos de confianza ni evaluaciones tarea a tarea.
- El modelo base de 0,5B tiene capacidad limitada de razonamiento, codigo y matematicas; la cuantizacion agrava estas limitaciones.
- Riesgo de alucinacion inherente a modelos pequenos ajustados a instrucciones, sin datos especificos de evaluacion en esta ficha.
- Idiomas soportados no disponibles en la informacion proporcionada; el comportamiento multilingue depende del modelo base.
- Requiere codigo externo (repositorio DropByDrop) para la carga; no se garantiza compatibilidad con herramientas estandar de inferencia.
- Licencia Apache 2.0 permite uso comercial, pero los pesos han sido modificados por cuantizacion; conviene verificar terminos del modelo base.
- El articulo asociado esta aceptado en ICLR 2027 y el identificador arXiv:2606.12876 aparece en la model card; no se ha verificado independientemente.

## Enlaces

- Hugging Face: https://huggingface.co/Drop-by-Drop/Qwen2.5-0.5B-Instruct-DbyD-24W-2to4-FT
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Codigo de carga: https://github.com/liza-babaoglu/DropByDrop
- Paper: https://arxiv.org/abs/2606.12876

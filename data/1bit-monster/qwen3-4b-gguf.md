# 1bit-MONSTER/Qwen3-4B-GGUF

## Resumen

Qwen3-4B-GGUF es un repositorio espejo del cuantizado oficial Q4_K_M que Qwen publicó para su modelo Qwen3-4B, re-alojado sin modificaciones por el usuario 1bit-MONSTER. No se trata de un modelo nuevo ni de una cuantización propia: el autor indica explícitamente que no ha cuantizado, convertido ni reescrito los bytes originales, sino que redistribuye el fichero `Qwen3-4B-Q4_K_M.gguf` en la revisión `bc640142` del repositorio oficial de Qwen. El valor añadido del repositorio es la medición de rendimiento y calidad que acompaña al fichero, orientada a su motor de inferencia (1bit engine) sobre hardware Strix Halo.

El modelo subyacente es Qwen3-4B, un transformer denso de 4.022.468.096 parámetros (aproximadamente 4,02 mil millones) desarrollado por el equipo Qwen de Alibaba, con licencia Apache 2.0 y capacidades conversacionales, de razonamiento y de generación de código. La relevancia de este repositorio concreto es doble: por un lado, ofrece una advertencia honesta sobre la calidad del cuantizado Q4_K_M (85,6 % de coincidencia top-1 frente al BF16, por debajo del umbral del 95 % que el autor considera aceptable para un cuantizado anunciado); por otro, documenta cifras de throughput en un entorno concreto (Strix Halo con backend Vulkan), que el propio autor advierte que ya no son reproducibles con la versión actual del motor.

Conviene subrayar que la información disponible es limitada: la model card no detalla la composición del dataset de entrenamiento, los idiomas soportados ni resultados de benchmarks del modelo base. Todo lo que se documenta a continuación sobre arquitectura y capacidades proviene del conocimiento del modelo base Qwen3-4B, no de datos publicados en este repositorio, y se marca como tal cuando corresponde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3-4B); el repositorio contiene un fichero GGUF cuantizado Q4_K_M |
| Parametros totales | 4.022.468.096 (dato de safetensors del modelo base) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Qwen3-4B soporta contexto largo, pero el repositorio no lo declara) |
| Tipos de cuantizacion | Q4_K_M (unico fichero incluido); el autor recomienda Q8_0 o superior para calidad |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | GGUF (`Qwen3-4B-Q4_K_M.gguf`) |
| Tamano del repositorio | 2,5 GB |
| Modelo base | Qwen/Qwen3-4B |
| Revision del espejo | `bc640142c66e1fdd12af0bd68f40445458f3869b` |
| Descargas | 306 |
| Fecha de creacion | 2026-09-26 |
| Ultima actualizacion | 2026-12-02 |

## Arquitectura y entrenamiento

El repositorio no aporta información sobre la arquitectura ni el entrenamiento del modelo base; únicamente redistribuye un fichero GGUF. El modelo subyacente, Qwen3-4B, es un transformer denso de aproximadamente 4,02 mil millones de parámetros publicado por Qwen con licencia Apache 2.0. La model card no documenta el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO; estos datos no están disponibles en la información proporcionada.

La única innovación técnica documentada en el repositorio es de naturaleza operativa, no arquitectónica: el autor mide la fidelidad del cuantizado Q4_K_M frente al BF16 del modelo base mediante coincidencia top-1 y divergencia KL sobre 16 ventanas de 512 tokens de wikitext-2, ejecutadas en CPU el 2026-11-29. El resultado es 85,6 % de coincidencia top-1 con una KLD media de 0,1448, por debajo del umbral del 95 % que el autor fija como criterio de calidad para un cuantizado anunciado. El repositorio también incluye cifras de rendimiento medidas en 2026-09 con el backend Vulkan del motor 1bit sobre Strix Halo (pp512: 2386 tok/s; tg128: 71,5 tok/s), aunque el propio autor advierte que ese backend se ha eliminado y que las cifras con la ruta HRX actual están pendientes de re-medición.

## Capacidades

Las capacidades que se enumeran a continuación corresponden al modelo base Qwen3-4B, ya que el repositorio es un espejo del cuantizado oficial y no añade ni documenta funcionalidad propia. La model card no las detalla de forma explícita.

- Generación de texto conversacional y de propósito general, con soporte de diálogo multi-turno.
- Razonamiento y resolución de problemas, incluyendo modo de pensamiento (etiquetas think) en el modelo base Qwen3.
- Generación de código y tareas de programación.
- Matemáticas y cálculo simbólico a nivel de modelo de 4B.
- Soporte de tool calling y function calling en el modelo base (no verificado en este repositorio).
- Capacidades multilingües del modelo base (los idiomas concretos no están disponibles en la información proporcionada).
- Ejecución en CPU y GPU mediante el ecosistema GGUF/llama.cpp, lo que permite despliegue en hardware modesto.
- No se documentan capacidades de visión ni de audio en este repositorio.

## Casos de uso

- Asistente conversacional local en estaciones de trabajo sin GPU dedicada: el fichero Q4_K_M de 2,5 GB cabe en memoria RAM y se ejecuta con llama.cpp u Ollama, lo que permite desplegar un chatbot de 4B parámetros en portátiles y mini-PC.
- Prototipado rápido de aplicaciones de razonamiento: al ser un modelo denso de 4B con modo de pensamiento, sirve para validar pipelines de agentes y cadenas de razonamiento antes de escalar a modelos mayores, con un coste de inferencia muy bajo.
- Generación de código en entornos con recursos limitados: el modelo base está orientado a tareas de programación y el cuantizado Q4_K_M permite integrarlo en editores o scripts de CI en máquinas sin acelerador.
- Evaluación comparativa de cuantizados: el repositorio incluye métricas de fidelidad (top-1 y KLD) que lo convierten en un punto de referencia útil para quien quiera contrastar la degradación de Q4_K_M frente a Q8_0 o BF16 en sus propias tareas.
- Despliegue en hardware Strix Halo con el motor 1bit: el autor documenta el comando `1bit serve -m Qwen3-4B-Q4_K_M.gguf --device hrx` y cifras de throughput (71,5 tok/s en generación con el backend Vulkan histórico), lo que lo hace adecuado para inferencia interactiva en ese tipo de APU.
- Filtrado y clasificación de texto por lotes: con 2386 tok/s de prefill medidos en el entorno del autor, el modelo puede procesar grandes volúmenes de prompts cortos para tareas de etiquetado o extracción, siempre que la calidad de Q4_K_M sea suficiente para el dominio.
- Base para ajuste fino ligero o destilación: al ser un modelo Apache 2.0 de 4B, puede servir como alumno en procesos de destilación o como base para LoRA en tareas específicas, aunque para ello convendría partir del BF16 y no del GGUF cuantizado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks del modelo (MMLU, HumanEval, GSM8K u otros) en la información disponible. El repositorio únicamente incluye métricas de fidelidad del cuantizado y de throughput del motor de inferencia:

| Metrica | Valor | Entorno |
|---|---|---|
| Coincidencia top-1 vs BF16 | 85,6 % | 16 × 512 tokens de wikitext-2, CPU, 2026-11-29 |
| KLD media vs BF16 | 0,1448 | 16 × 512 tokens de wikitext-2, CPU, 2026-11-29 |
| Prefill (pp512) | 2386 tok/s | Strix Halo, backend Vulkan, 2026-09 |
| Generacion (tg128) | 71,5 tok/s | Strix Halo, backend Vulkan, 2026-09 |

El autor advierte que las cifras de throughput corresponden a un backend Vulkan que ya se ha eliminado del motor y que las mediciones con la ruta HRX actual están pendientes.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el fichero Q4_K_M ocupa aproximadamente 2,5 GB, por lo que requiere en torno a 3-4 GB de memoria disponible contando overhead de contexto y runtime.
- Cabe en GPU de consumo: sí, en tarjetas con 6 GB o más de VRAM (RTX 3060, RTX 4060, RTX 4070, etc.); también en iGPU y APUs con memoria unificada, como el Strix Halo documentado por el autor.
- GPU profesionales: A100, H100 y similares son sobredimensionadas para este modelo, pero pueden usarse para servir muchas instancias en paralelo o para comparativas de precisión con BF16.
- Opciones de despliegue: llama.cpp, Ollama, y el motor propietario 1bit engine (`1bit serve --device hrx`). vLLM y TGI no consumen GGUF de forma nativa, por lo que requerirían el modelo en safetensors.
- Latencia y throughput: el autor reporta 71,5 tok/s de generación y 2386 tok/s de prefill en Strix Halo con el backend Vulkan histórico; no hay cifras publicadas para otras GPU en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato disponible | Notas |
|---|---|---|---|---|---|
| Qwen3-4B (este repositorio, Q4_K_M) | 4,02 B | No disponible | Apache 2.0 | GGUF Q4_K_M | Espejo del cuantizado oficial; 85,6 % top-1 vs BF16 |
| Qwen/Qwen3-4B-GGUF (original) | 4,02 B | No disponible | Apache 2.0 | GGUF (Q4_K_M, Q5_0, Q5_K_M, Q6_K, Q8_0) | Fuente original; incluye cuantizados de mayor calidad que el Q4_K_M |
| Qwen3-4B (BF16, safetensors) | 4,02 B | No disponible | Apache 2.0 | safetensors | Referencia de calidad; requiere más memoria y GPU dedicada |

No se dispone en la información proporcionada de datos de benchmarks que permitan comparar el rendimiento de este modelo con alternativas de otros fabricantes (Llama, Gemma, Phi, etc.), por lo que la comparativa se limita a variantes del mismo modelo base.

## Limitaciones y advertencias

- Calidad del cuantizado: el propio autor advierte que Q4_K_M está por debajo de su umbral de calidad (85,6 % top-1 frente al 95 % exigido) y recomienda usar Q8_0 o superior para producción.
- Sesgos: no documentados en la información proporcionada; al ser un modelo base de Qwen, hereda los sesgos de sus datos de entrenamiento, que no se detallan.
- Alucinación: riesgo inherente a los modelos de lenguaje de 4B parámetros; no hay evaluaciones publicadas en este repositorio.
- Contexto e idiomas: la longitud de contexto y los idiomas soportados no están disponibles en la información proporcionada, lo que impide garantizar su idoneidad para casos multilingües o de contexto largo.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar los términos del modelo base Qwen3-4B en su repositorio original por si hubiera condiciones adicionales.
- Reproducibilidad del rendimiento: las cifras de throughput publicadas corresponden a un backend eliminado del motor; no deben tomarse como referencia para la versión actual.
- Madurez del repositorio: 306 descargas y 0 likes indican una adopción muy baja; no hay garantía de mantenimiento ni de soporte por parte del autor.
- Dependencia del motor 1bit: las instrucciones de ejecución hacen referencia a una herramienta propietaria (`1bit serve`), lo que limita la portabilidad frente a llama.cpp u Ollama estándar.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/1bit-MONSTER/Qwen3-4B-GGUF
- Modelo base Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Cuantizados oficiales de Qwen: https://huggingface.co/Qwen/Qwen3-4B-GGUF
- Motor 1bit engine: https://github.com/1bit-MONSTER/engine
- Perfil del autor y familias de modelos: https://huggingface.co/1bit-MONSTER#families
- Punto de entrada del autor: https://huggingface.co/1bit-MONSTER#start-here

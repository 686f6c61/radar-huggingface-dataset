# lugman/Llama-3.2-1B-KK-Haiku-5.5-Flow-3K-SFT-Seed42

## Resumen

`lugman/Llama-3.2-1B-KK-Haiku-5.5-Flow-3K-SFT-Seed42` es un ajuste fino (SFT) del modelo `unsloth/Llama-3.2-1B-Instruct` de Meta, publicado por el usuario lugman en Hugging Face. Se trata de un modelo de 1.235.814.400 parametros (aproximadamente 1,2 mil millones) orientado a generacion de texto conversacional, entrenado con la libreria Unsloth y TRL de Hugging Face, que el autor declara como "2x mas rapido" que el entrenamiento estandar. El nombre del repositorio sugiere un entrenamiento de tipo flow matching o SFT sobre un dataset de 3.000 ejemplos con semilla 42, aunque la model card no aporta detalles sobre la composicion del dataset ni la metodologia exacta.

El modelo hereda la arquitectura transformer decoder-only de Llama 3.2 y la licencia Apache 2.0 del modelo base. Su relevancia practica es limitada: se trata de un experimento de ajuste fino personal con cero descargas y cero likes en el momento de la consulta, sin benchmarks publicados ni documentacion tecnica detallada. Resulta util como ejemplo de flujo de trabajo de fine-tuning ligero con Unsloth sobre un modelo pequeno, pero no como modelo de produccion sin una evaluacion previa por parte del usuario.

La ficha se elabora a partir exclusivamente de los metadatos de Hugging Face y de la model card disponible; cualquier dato no confirmado se marca como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino supervisado (SFT) |
| Parametros totales | 1.235.814.400 (1,2 B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la model card (el modelo base Llama 3.2 1B soporta 131.072 tokens, pero no se confirma que el fine-tuning lo preserve) |
| Tipos de cuantizacion | no disponible (repositorio en safetensors; no se publican versiones GGUF/AWQ/GPTQ) |
| Idiomas soportados | en (ingles, segun la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Libreria | transformers, text-generation-inference |
| Tamano del repositorio | 7,4 GB |
| Modelo base | unsloth/Llama-3.2-1B-Instruct |
| Fecha de creacion | 2026-12-03 |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El modelo parte de `unsloth/Llama-3.2-1B-Instruct`, una version del Llama 3.2 1B Instruct de Meta reempaquetada por Unsloth para entrenamiento eficiente. La arquitectura subyacente es un transformer decoder-only con atencion por grupos (GQA), normalizacion RMSNorm y activacion SwiGLU, tipica de la familia Llama 3. El ajuste fino se realizo mediante SFT (supervised fine-tuning) usando las librerias Unsloth y TRL, segun declara el autor en la model card.

No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, la presencia de RLHF/DPO, ni hiperparametros como tasa de aprendizaje o numero de epocas. El nombre del repositorio ("KK-Haiku-5.5-Flow-3K-SFT-Seed42") sugiere un dataset de aproximadamente 3.000 ejemplos y una semilla fija de 42, pero esto es una inferencia a partir del nombre y no un dato confirmado. Tampoco se documentan innovaciones tecnicas adicionales mas alla del uso de Unsloth para acelerar el entrenamiento.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del modelo base Llama 3.2 1B Instruct.
- Razonamiento basico y respuesta a instrucciones, limitado por el tamano de 1,2 B parametros.
- Generacion de codigo sencillo y tareas de matematicas elementales, con fiabilidad limitada por la escala del modelo.
- Soporte de tool calling / function calling: no confirmado en la model card; el modelo base Llama 3.2 1B Instruct lo soporta de forma basica, pero el fine-tuning puede haberlo alterado.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades multilingues: la model card declara unicamente ingles.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso

- Prototipado rapido de chatbots conversacionales en ingles: el modelo, con 1,2 B parametros, cabe en GPUs de consumo y permite iterar sobre prompts y flujos conversacionales sin infraestructura dedicada.
- Experimentacion academica con fine-tuning: sirve como referencia de un pipeline SFT completo con Unsloth y TRL sobre un modelo Llama 3.2, util para comparar metodologias de ajuste.
- Generacion de texto en dispositivos con recursos limitados: su tamano permite ejecucion en CPU o GPUs modestas para tareas de completado de texto y resumenes cortos.
- Base para nuevos ajustes finos: al estar bajo licencia Apache 2.0, puede servir como punto de partida para experimentos de destilacion o adaptacion a dominios concretos.
- Educacion y demostraciones: adecuado para mostrar el ciclo de vida de un modelo ajustado en charlas o cursos, dado su reducido tamano y su licencia permisiva.
- Evaluacion comparativa de tecnicas de entrenamiento: el nombre del repositorio (semilla 42, 3K ejemplos) sugiere que puede usarse en estudios de reproducibilidad de SFT, siempre que el autor publique los detalles del dataset.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 2,5 GB solo para los pesos (1,2 B parametros x 2 bytes), mas overhead de activaciones y cache KV; en la practica, unos 4-6 GB para contextos moderados.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 1,3 GB para pesos; en 4 bits, aproximadamente 0,7 GB para pesos.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM (RTX 3060, RTX 4060, RTX 4090) para FP16; para cuantizacion 4/8 bits basta con GPUs integradas o incluso CPU.
- Cabe en GPU de consumo: si, en practicamente todas las GPU modernas con 6 GB o mas de VRAM.
- Opciones de despliegue: transformers, text-generation-inference (TGI), vLLM, llama.cpp y Ollama (estos dos ultimos requieren conversion a GGUF, no publicada en el repositorio).
- Latencia y throughput estimados: no disponibles; dependeran del hardware y del backend. En una RTX 4090 se espera un throughput alto (cientos de tokens por segundo) por el reducido tamano del modelo, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Llama-3.2-1B-KK-Haiku-5.5-Flow-3K-SFT-Seed42 (este) | 1,2 B | no disponible | Apache 2.0 | Hugging Face | Fine-tuning personal sin benchmarks |
| unsloth/Llama-3.2-1B-Instruct (base) | 1,2 B | 131.072 tokens | Apache 2.0 | Hugging Face | Modelo base oficial, con evaluacion publica de Meta |
| Llama-3.2-1B-Instruct (Meta) | 1,2 B | 131.072 tokens | Llama 3.2 Community License | Hugging Face, Meta | Modelo original con benchmarks publicados |
| Qwen2.5-1.5B-Instruct | 1,5 B | 32.768 tokens | Apache 2.0 | Hugging Face | Alternativa de tamano similar con buenos resultados en codigo y matematicas |
| SmolLM2-1.7B-Instruct | 1,7 B | 8.192 tokens | Apache 2.0 | Hugging Face | Alternativa pequena orientada a eficiencia |

## Limitaciones y advertencias

- Modelo de 1,2 B parametros: capacidad de razonamiento, conocimiento factual y coherencia en contextos largos muy inferior a modelos de 7 B o superiores; propenso a errores en tareas complejas.
- Riesgo de alucinacion elevado, especialmente en dominios especializados y en preguntas factuales.
- Solo declara soporte de ingles; el rendimiento en castellano no esta evaluado y probablemente sea deficiente.
- No se documenta la composicion del dataset de fine-tuning, por lo que pueden existir sesgos introducidos por los datos de entrenamiento, ademas de los heredados del modelo base.
- La longitud de contexto efectiva tras el fine-tuning no esta confirmada; podria haberse reducido respecto a los 131.072 tokens del modelo base.
- Ausencia total de benchmarks publicados: no hay evidencia objetiva de mejora respecto al modelo base.
- Cero descargas y cero likes: modelo practicamente sin validacion por parte de la comunidad.
- Aunque la licencia es Apache 2.0, el modelo base Llama 3.2 de Meta tiene su propia licencia comunitaria; conviene revisar las condiciones de uso comercial del modelo original antes de desplegarlo en produccion.
- No se publican versiones cuantizadas (GGUF, AWQ, GPTQ), lo que limita el despliegue en entornos de bajos recursos sin conversion manual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lugman/Llama-3.2-1B-KK-Haiku-5.5-Flow-3K-SFT-Seed42
- Modelo base: https://huggingface.co/unsloth/Llama-3.2-1B-Instruct
- Repositorio de Unsloth: https://github.com/unslothai/unsloth
- Libreria TRL de Hugging Face: https://github.com/huggingface/trl
- Modelo original Llama 3.2 de Meta: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct

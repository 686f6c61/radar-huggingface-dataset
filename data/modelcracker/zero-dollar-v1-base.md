# modelcracker/Zero-Dollar-V1-Base

## Resumen

Zero-Dollar-V1-Base es un modelo de lenguaje de tipo mixture-of-experts (MoE) publicado por el usuario modelcracker en Hugging Face. No se trata de un modelo entrenado desde cero: es un derivado de zai-org/GLM-4.5-Air-Base obtenido mediante la reorganizacion de sus expertos, sin coste adicional de entrenamiento. El autor lo presenta como parte de un estudio de procedencia de modelos ("InfiX-V1-Base: Copied, Botched, Disguised") en el que analiza el modelo InfiX-V1-Base y propone esta variante como experimento de control.

El modelo cuenta con 211.080.244.768 parametros totales segun los metadatos del Hub, arquitectura glm4_moe con codigo personalizado y pesos en formato safetensors (124 shards en BF16, 422,16 GB; el repositorio completo ocupa 643,1 GB). Su relevancia es fundamentalmente metodologica: sirve para evaluar hasta que punto las variaciones en la disposicion de expertos de un modelo preentrenado afectan al rendimiento en tareas de codigo y benchmarks, y para cuestionar la fiabilidad de las comparativas publicadas.

La licencia es MIT y los idiomas declarados son ingles y chino. El modelo base es zai-org/GLM-4.5-Air-Base y la model card remite a un informe tecnico, un sitio web de investigacion y un repositorio de GitHub con el analisis completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | glm4_moe (mixture-of-experts, transformer con codigo personalizado) |
| Parametros totales | 211.080.244.768 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | safetensors (124 shards, 422,16 GB en BF16) |

## Arquitectura y entrenamiento

Zero-Dollar-V1-Base hereda la arquitectura de zai-org/GLM-4.5-Air-Base, un transformer de tipo mixture-of-experts. Segun el informe del autor, la dimension de los expertos coincide con la de Z.ai GLM-4.5-Air-Base: las dos dimensiones de las matrices de cada experto son 4.096 y 1.408, lo que da 17.301.504 parametros por experto. El modelo se carga mediante codigo personalizado (custom_code) y esta pensado para servirse con SGLang.

El entrenamiento adicional es nulo: el autor reorganiza los expertos del GLM-4.5-Air-Base preentrenado y publica el resultado como Zero-Dollar-V1-Base, con un coste declarado de 0 dolares en entrenamiento adicional. El informe compara esta reordenacion con InfiX-V1-Base y reporta que Zero-Dollar-V1-Base resolvio 37 problemas de codigo mas que InfiX en pruebas locales, aunque quedo 1,74 puntos por detras en 12 benchmarks seleccionados tras la evaluacion y 5,79 puntos por detras en el conjunto completo de 23 benchmarks. No se dispone de datos sobre el numero de tokens de entrenamiento original del modelo base ni sobre el uso de RLHF o DPO.

## Capacidades

- Generacion de texto en ingles y chino.
- Razonamiento y resolucion de problemas de codigo, segun las pruebas locales descritas en la model card.
- Evaluacion comparativa de modelos (el autor lo emplea como referencia en su estudio de procedencia).
- Soporte de tool calling y agentes: no disponible de forma explicita en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponibles.
- Modo de razonamiento extendido (thinking): no disponible.

## Casos de uso

- Investigacion sobre procedencia de modelos: el modelo permite reproducir el experimento de reordenacion de expertos sobre GLM-4.5-Air-Base y verificar si las diferencias de rendimiento observadas en InfiX-V1-Base se deben a la arquitectura o al formato de evaluacion.
- Auditoria de benchmarks de LLM: sirve como control para medir cuanto influye la presentacion y puntuacion de las respuestas en las comparativas publicadas, tal como describe el informe del autor.
- Evaluacion de tecnicas de reordenacion de expertos en MoE: al no requerir entrenamiento adicional, permite estudiar el impacto de permutar expertos en un modelo preentrenado con un coste de computo minimo.
- Servicio de generacion de texto en ingles y chino mediante SGLang, ya que la model card incluye una guia de inferencia y el modelo esta etiquetado para ese framework.
- Base para experimentos de cuantizacion: al publicarse en BF16 en 124 shards, puede convertirse a otros formatos para estudiar el efecto de la cuantizacion sobre un MoE de 211B parametros.
- Docencia y formacion en ingenieria de modelos: el caso ilustra como se analiza un checkpoint (nombres de pesos, codigo de carga, tokenizer) para detectar reutilizacion de componentes entre modelos.

## Benchmarks y rendimiento

La model card no publica una tabla de benchmarks estandar (MMLU, HumanEval, GSM8K). Los unicos datos numericos de rendimiento son comparativos con InfiX-V1-Base en las pruebas del autor:

| Metrica | Zero-Dollar-V1-Base | InfiX-V1-Base |
|---|---|---|
| Problemas de codigo resueltos (pruebas locales) | 37 mas que InfiX | referencia |
| 12 benchmarks seleccionados tras evaluacion | -1,74 puntos | referencia |
| 23 benchmarks (conjunto completo) | -5,79 puntos | referencia |

No se han publicado resultados de benchmarks en la informacion disponible para el resto de tareas.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 422 GB solo para pesos, mas memoria para KV cache y activaciones; requiere un nodo multi-GPU.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, se necesitarian varias GPU de datacenter (A100 80 GB, H100 80 GB o similares).
- No cabe en GPU de consumo (RTX 4090, 24 GB) en BF16; seria necesaria cuantizacion agresiva no documentada.
- Opciones de despliegue: SGLang (etiquetado en el modelo y mencionado en la model card); vLLM, llama.cpp, Ollama o TGI no estan confirmados en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Zero-Dollar-V1-Base | 211,08 B | no disponible | MIT | Hugging Face | Reordenacion de expertos de GLM-4.5-Air-Base, sin entrenamiento adicional |
| zai-org/GLM-4.5-Air-Base | no disponible | no disponible | no disponible | Hugging Face | Modelo base del que deriva |
| InfiX-V1-Base | 209 B (segun la model card) | no disponible | no disponible | Hugging Face | Objeto del estudio de procedencia del autor |
| DeepSeek-V4-Flash-Base | no disponible | no disponible | no disponible | Hugging Face | Citado como referencia en el informe |

## Limitaciones y advertencias

- Es un derivado de GLM-4.5-Air-Base, no un modelo entrenado desde cero; su rendimiento depende por completo del modelo base.
- Los resultados comparativos provienen de pruebas locales del autor y de un conjunto de benchmarks seleccionado tras la evaluacion, lo que introduce riesgo de sesgo de seleccion.
- El informe del autor cuestiona la validez de las comparativas de InfiX-V1-Base; conviene leer la model card y el PDF con espiritu critico.
- Solo se declaran ingles y chino; el rendimiento en castellano no esta documentado.
- Riesgo de alucinacion: no disponible en la informacion proporcionada, pero es inherente a los modelos de lenguaje de este tipo.
- Requiere codigo personalizado (custom_code) para cargar los pesos, lo que puede complicar la integracion en pipelines estandar.
- El tamano del repositorio (643,1 GB) y de los pesos (422,16 GB en BF16) hacen inviable su despliegue en infraestructura de consumo.
- La licencia MIT permite uso comercial, pero el modelo base GLM-4.5-Air-Base tiene su propia licencia que debe verificarse antes de produccion.
- No hay informacion sobre sesgos conocidos ni sobre el dataset de entrenamiento original.

## Enlaces

- Hugging Face: https://huggingface.co/modelcracker/Zero-Dollar-V1-Base
- Sitio de investigacion: https://modelcracker.github.io/Zero-Dollar-V1-Base/
- Paper PDF: https://modelcracker.github.io/Zero-Dollar-V1-Base/InfiX-V1-Base-Copied-Botched-Disguised.pdf
- GitHub: https://github.com/modelcracker/Zero-Dollar-V1-Base
- README en chino: https://huggingface.co/modelcracker/Zero-Dollar-V1-Base/blob/main/README.zh-CN.md
- Modelo base: https://huggingface.co/zai-org/GLM-4.5-Air-Base
- InfiX-V1-base: https://huggingface.co/InfiX-ai/InfiX-V1-base
- DeepSeek-V4-Flash-Base: https://huggingface.co/deepseek-ai/DeepSeek-V4-Flash-Base
- Noticia de InfiX: https://infix.io/news/infix-v1-launch
- Codigo de SGLang citado: https://github.com/sgl-project/sglang/blob/e96e96757018ce842d570781ec8312f8c470493b/python/sglang/srt/models/step3p5.py#L912-L929

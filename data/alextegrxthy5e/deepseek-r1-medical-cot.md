# Alextegrxthy5e/DeepSeek-R1-Medical-COT

## Resumen

DeepSeek-R1-Medical-COT es un modelo de lenguaje afinado (fine-tuned) publicado por el usuario Alextegrxthy5e en Hugging Face. Se trata de un ajuste fino del modelo unsloth/DeepSeek-R1-Distill-Llama-8B-unsloth-bnb-4bit, es decir, una destilacion de DeepSeek-R1 sobre la arquitectura Llama de 8 mil millones de parametros, ya cuantizada a 4 bits mediante bitsandbytes. Como sugiere el nombre, el modelo esta orientado al dominio medico con cadenas de razonamiento (chain-of-thought o CoT), heredando del modelo base la capacidad de generar pasos de razonamiento explicitos antes de la respuesta final.

El entrenamiento del ajuste fino se realizo con la libreria Unsloth, que permite entrenar aproximadamente el doble de rapido que con implementaciones estandar, probablemente mediante LoRA u otra tecnica de ajuste eficiente de parametros (PEFT), aunque la model card no lo especifica. El modelo utiliza la libreria transformers y esta etiquetado como compatible con text-generation-inference.

Es un modelo comunitario de nicho, sin descargas ni likes registrados y con documentacion minima (la model card es la plantilla generica de Unsloth). Su utilidad principal radica en experimentacion con razonamiento medico en entornos de recursos limitados, dado el bajo tamano del repositorio (0,2 GB) y la cuantizacion a 4 bits del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama (transformer decoder), destilacion de DeepSeek-R1 |
| Parametros totales | 8 mil millones (8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (bitsandbytes, heredada del modelo base) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de DeepSeek-R1-Distill-Llama-8B, una destilacion del modelo de razonamiento DeepSeek-R1 sobre la base Llama-3.1-8B generada por DeepSeek, en su version cuantizada a 4 bits publicada por Unsloth. La destilacion de R1 se realizo mediante datos de razonamiento generados por el modelo original, lo que dota al modelo base de capacidad de razonamiento paso a paso con etiquetas think.

El ajuste fino se realizo sobre esta base con la libreria TRL (Transformer Reinforcement Learning) de Hugging Face y Unsloth, que acelera el entrenamiento aproximadamente un factor de 2 mediante optimizaciones de kernels y backpropagation eficiente. La model card no especifica el dataset de entrenamiento, el numero de tokens, la tecnica exacta (LoRA, QLoRA, full fine-tuning) ni si se aplico RLHF o DPO. Dado el tamano del repositorio (0,2 GB), es muy probable que el ajuste se haya realizado con LoRA/QLoRA y que el repositorio contenga solo los adaptadores, no los pesos completos.

## Capacidades

- Generacion de texto en ingles con razonamiento encadenado (chain-of-thought) heredado del modelo base DeepSeek-R1-Distill-Llama-8B
- Orientacion al dominio medico con cadenas de razonamiento, segun indica el nombre del modelo (los detalles exactos del dataset no estan disponibles)
- Generacion de codigo y matematicas basicas heredadas del modelo base (sin benchmarks especificos del ajuste)
- Compatibilidad con transformers y text-generation-inference
- Soporte de tool calling, agentes y capacidades multilingues: no disponible
- Vision, audio y thinking mode configurable: no disponible (el razonamiento se emite con etiquetas think heredadas del modelo destilado, segun comportamiento del modelo base)

## Casos de uso

- Generacion de respuestas medicas con razonamiento explicito: el modelo puede producir cadenas de razonamiento paso a paso antes de la respuesta final, util para prototipos de asistentes de documentacion clinica que necesiten justificar sus conclusiones
- Elaboracion de resumenes de casos clinicos: dada la orientacion medica del ajuste, puede emplearse para redactar borradores de notas o resumenes a partir de texto en ingles
- Apoyo al estudio de razonamiento clinico: util como material de experimentacion para investigadores que estudien como el fine-tuning con CoT medico afecta a modelos destilados pequenos
- Chatbots de informacion sanitaria general (no diagnostico): puede sustentar prototipos de FAQ medicas en ingles con explicaciones paso a paso
- Evaluacion de tecnicas PEFT: sirve como ejemplo practico de ajuste fino con Unsloth y TRL sobre un modelo cuantizado de 4 bits
- Despliegue en hardware modesto: al partir de una base cuantizada a 4 bits, puede ejecutarse en GPUs de consumo para experimentos locales sin infraestructura de servidor
- Generacion de datos sinteticos medicos: puede usarse para producir ejemplos de razonamiento clinico que sirvan como datos de entrenamiento para otros modelos

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 8B cuantizado a 4 bits, aproximadamente 5-6 GB de VRAM para el modelo base; si el repositorio solo contiene adaptadores LoRA, se necesita cargar ademas la base cuantizada
- GPU recomendadas: RTX 3060 de 12 GB, RTX 4060 Ti de 16 GB o superiores para inferencia local; RTX 4090, A100 o H100 para entrenamiento adicional o servicion con mayor concurrencia
- Cabe en GPUs de consumo: si, una GPU con 8-12 GB de VRAM es suficiente para inferencia dada la cuantizacion de 4 bits
- Opciones de despliegue: transformers, text-generation-inference (TGI), llama.cpp y Ollama (conviriendo a GGUF si es necesario); vLLM puede tener limitaciones con pesos en 4 bits de bitsandbytes
- Latencia y throughput estimados: no disponible

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Licencia | Razonamiento | Notas |
|---|---|---|---|---|---|
| DeepSeek-R1-Medical-COT (este) | 8B | 4 bits (bnb) | Apache-2.0 | CoT (destilado de R1) + ajuste medico | Sin benchmarks publicados, uso experimental |
| unsloth/DeepSeek-R1-Distill-Llama-8B | 8B | 4 bits (bnb) | MIT | CoT destilado de R1 | Modelo base, sin ajuste medico |
| DeepSeek-R1-Distill-Llama-8B (oficial) | 8B | FP16/BF16 | MIT | CoT destilado de R1 | Benchmarks publicados por DeepSeek, mayor consumo de VRAM en FP16 |
| MedGemma 4B (Google) | 4B | FP16 | Licencia Gemma | No CoT nativo | Especifico medico con dataset curado y documentacion extensa |

## Limitaciones y advertencias

- No apto para uso clinico real: no hay evidencia de validacion medica, ni dataset de entrenamiento documentado ni evaluacion de seguridad; puede producir errores medicos graves
- Riesgo alto de alucinacion: al ser un ajuste comunitario sin documentacion, el riesgo es mayor que en modelos con procesos de evaluacion publicados
- Sesgos: hereda los sesgos del modelo base Llama-3.1-8B y de DeepSeek-R1-Distill-Llama-8B, mas los del dataset medico de ajuste (no documentado); no disponible informacion sobre auditorias de sesgo
- Limitacion de idioma: entrenado y etiquetado solo para ingles; el rendimiento en castellano no esta garantizado
- No hay datos de benchmarks ni de longitud de contexto: dificil evaluar su idoneidad frente a alternativas
- Licencia Apache-2.0: permite uso comercial, pero el modelo base original (DeepSeek-R1-Distill-Llama-8B) usa licencia MIT, y Llama-3.1 tiene su propia licencia comunitaria con restricciones que pueden aplicar en cascada
- Repositorio sin trazas de uso (0 descargas, 0 likes): carece de revision comunitaria y pruebas en produccion
- Puede generar etiquetas think en la salida que deben gestionarse en el post-procesado de la aplicacion

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Alextegrxthy5e/DeepSeek-R1-Medical-COT
- Modelo base: https://huggingface.co/unsloth/DeepSeek-R1-Distill-Llama-8B-unsloth-bnb-4bit
- Repositorio de Unsloth: https://github.com/unslothai/unsloth

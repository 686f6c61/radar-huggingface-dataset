# Michaelismiguel/smollm3-colab-qlora-sft

## Resumen

smollm3-colab-qlora-sft es un ajuste fino supervisado (SFT) del modelo base HuggingFaceTB/SmolLM3-3B-Base, publicado por el usuario Michaelismiguel en Hugging Face. Se trata de un derivado experimental orientado a demostrar un flujo de trabajo de fine-tuning con QLoRA sobre SmolLM3 en un entorno tipo Google Colab, empleando la libreria TRL de Hugging Face. El repositorio no incluye pipeline declarado, licencia explicita ni idiomas soportados, y cuenta con cero descargas y cero likes en el momento de la consulta.

El modelo hereda la arquitectura y el tamano del base SmolLM3-3B, un transformer de aproximadamente 3.000 millones de parametros desarrollado por HuggingFaceTB. Al ser un SFT sobre la variante Base (no la Instruct), el ajuste no parte de un modelo alineado, sino de un modelo de continuacion de texto, lo que condiciona su comportamiento en tareas conversacionales.

Su relevancia es limitada: no es un modelo de proposito general ni una referencia de rendimiento, sino un artefacto de entrenamiento reproducible que puede servir como ejemplo de pipeline QLoRA + TRL sobre SmolLM3. No se han publicado resultados de evaluacion, datos de entrenamiento ni detalles del dataset utilizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM3-3B-Base) |
| Parametros totales | aproximadamente 3.000 millones (heredados del base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | QLoRA durante el entrenamiento; no se especifican formatos de pesos cuantizados publicados |
| Idiomas soportados | no disponible |
| Licencia | no disponible (la model card incluye un campo "licence: license" sin contenido) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado del base SmolLM3-3B-Base mediante TRL 1.20.0, Transformers 5.27.0, PyTorch 2.14.1+cu130, Datasets 5.2.0 y Tokenizers 0.23.3. La tecnica empleada es QLoRA, es decir, cuantizacion del modelo base durante el entrenamiento con adaptadores de bajo rango, lo que reduce los requisitos de memoria y permite ejecutar el proceso en hardware de gama consumer o en entornos de notebook como Colab. El tag `generated_from_trainer` confirma que el artefacto se genero con el Trainer de Transformers.

No se especifica el numero de tokens de entrenamiento, la composicion del dataset, si hubo etapas de RLHF o DPO, ni hiperparametros del SFT. Tampoco se documenta si los adaptadores LoRA se fusionaron con los pesos base o si se publican por separado; el tamano del repositorio (0,1 GB) sugiere que podria tratarse de un conjunto de pesos parcial o de adaptadores, aunque no se confirma en la informacion disponible. No se declara ninguna innovacion tecnica adicional mas alla del propio flujo QLoRA + SFT.

## Capacidades

- Generacion de texto autoregresiva, heredada del modelo base SmolLM3-3B.
- Respuesta a instrucciones en formato conversacional simple, segun el ejemplo de la model card con el pipeline de text-generation.
- Razonamiento y codigo: no verificable sin evaluacion; el base SmolLM3 esta orientado a estas tareas, pero el SFT no documenta su efecto.
- Tool calling / function calling: no disponible ni documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (vision, audio, modo thinking): no documentadas.

## Casos de uso

- Reproduccion de pipelines de fine-tuning: sirve como referencia para montar un flujo QLoRA + TRL sobre SmolLM3 en Colab, comparando hiperparametros y resultados con otras ejecuciones.
- Experimentacion academica: util para estudiar el efecto del SFT sobre un modelo Base en tareas concretas, siempre que se disponga de un conjunto de evaluacion propio.
- Generacion de texto controlada en dominios acotados: si el dataset de SFT estuviera orientado a un dominio especifico (no documentado), podria emplearse para continuacion de texto en ese ambito tras validacion manual.
- Base para posteriores etapas de alineamiento: al partir de un modelo Base ajustado, puede servir como punto de partida para DPO o RLHF en experimentos internos.
- Pruebas de integracion con Transformers: util para validar pipelines de `text-generation` y compatibilidad con versiones recientes de Transformers y TRL.
- Docencia y formacion: ejemplo practico de entrenamiento con cuantizacion en hardware limitado para cursos de IA.

No se recomienda su uso en produccion sin una evaluacion exhaustiva previa, dado que no hay benchmarks ni documentacion de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6-7 GB en FP16 para 3.000 millones de parametros; en cuantizacion de 8 bits, en torno a 3-4 GB; en 4 bits, alrededor de 2 GB (estimaciones genericas para un modelo de este tamano, no verificadas para este artefacto).
- GPU recomendadas: A100 o H100 para entrenamiento o inferencia a gran escala; RTX 4090, RTX 3090 o RTX 4080 para inferencia comoda en FP16.
- GPU consumer: si cabe en tarjetas con 8 GB o mas en cuantizacion de 8 bits, y en 4-6 GB en 4 bits; el entrenamiento QLoRA original se realizo en un entorno tipo Colab, lo que sugiere GPU T4 o similar.
- Opciones de despliegue: transformers (pipeline de text-generation), vLLM, llama.cpp u Ollama si se generan pesos GGUF (no publicados en el repositorio), TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| smollm3-colab-qlora-sft | aprox. 3.000 M | no disponible | no disponible | Hugging Face, 0 descargas | SFT experimental sobre SmolLM3-3B-Base |
| HuggingFaceTB/SmolLM3-3B-Base | aprox. 3.000 M | no disponible en esta ficha | Apache-2.0 (segun el modelo base original) | Hugging Face, ampliamente descargado | Modelo base de referencia |
| HuggingFaceTB/SmolLM3-3B-Instruct | aprox. 3.000 M | no disponible en esta ficha | Apache-2.0 (segun el modelo original) | Hugging Face | Variante alineada para instrucciones |
| Qwen2.5-3B-Instruct | aprox. 3.000 M | 32.768 tokens (segun su model card) | Apache-2.0 | Hugging Face | Alternativa de tamano similar con contexto largo |

Los datos de SmolLM3 y Qwen2.5 corresponden a sus model cards publicas; no se dispone de evaluacion comparativa con este artefacto concreto.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay evidencia publicada sobre la calidad del ajuste ni sobre su mejora respecto al base.
- Licencia no especificada: no se puede confirmar el uso comercial; la model card solo incluye un campo "licence: license" sin contenido.
- Dataset de entrenamiento no documentado: se desconoce la composicion, el idioma y los posibles sesgos introducidos por el SFT.
- Partida desde un modelo Base: no ha pasado por alineamiento (RLHF/DPO), por lo que puede generar contenido inapropiado o poco util en formato conversacional.
- Riesgo de alucinacion: inherente a los modelos de lenguaje de este tamano y no mitigado por el SFT.
- Idiomas soportados no declarados: no se puede garantizar un rendimiento multilingue.
- Contexto no documentado: se desconoce la ventana efectiva, lo que limita su uso en tareas de contexto largo.
- Artefacto experimental: cero descargas y cero likes; no hay evidencia de uso en comunidad ni mantenimiento.
- Repositorio de 0,1 GB: podria contener solo adaptadores o pesos parciales; conviene verificar la integridad antes de desplegarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Michaelismiguel/smollm3-colab-qlora-sft
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B-Base
- Repositorio TRL: https://github.com/huggingface/trl

# aramiskessler/meddroid-v9-v6-sft-lora

## Resumen

meddroid-v9-v6-sft-lora es un adaptador LoRA publicado por el usuario aramiskessler sobre el modelo base unsloth/medgemma-4b-it-unsloth-bnb-4bit, una version cuantizada a 4 bits del modelo MedGemma-4B-IT de Google. El adaptador se ha entrenado mediante supervisión fina (SFT) usando las librerias TRL y Unsloth, y se distribuye como repositorio PEFT con pesos en formato safetensors (0,1 GB de tamano). Su proposito declarado es el ajuste al dominio medico, heredando las capacidades multimodales y de razonamiento clinico del modelo base.

El modelo base MedGemma-4B-IT pertenece a la familia MedGemma de Google, derivada de Gemma 3, con arquitectura transformer y 4.000 millones de parametros; esta especializada en tareas de salud (preguntas clinicas, razonamiento medico, comprension de imagenes medicas). El adaptador aprovecha esa base y anade un ajuste adicional con datos no documentados en la model card. La ficha del autor no proporciona informacion sobre el conjunto de datos, hiperparametros, licencia ni evaluacion, por lo que muchos datos tecnicos deben considerarse no disponibles.

La relevancia de este modelo es limitada y practica: sirve como ejemplo de flujo de trabajo de ajuste fino eficiente (Unsloth + LoRA + SFT) sobre un modelo medico abierto, pero carece de documentacion suficiente para uso en produccion. No se han publicado descargas ni valoraciones, lo que sugiere que es un experimento personal mas que un artefacto consolidado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (adaptador LoRA sobre MedGemma-4B-IT, derivado de Gemma 3) |
| Parametros totales | 4.000 millones (modelo base); adaptador LoRA de tamano no disponible (repo 0,1 GB) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base; no confirmada) |
| Tipos de cuantizacion | base en 4 bits (bnb-4bit); el adaptador se distribuye en safetensors; otras cuantizaciones no disponibles |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (PEFT LoRA) |
| Libreria | peft 0.22.0, transformers, trl, unsloth |
| Modelo base | unsloth/medgemma-4b-it-unsloth-bnb-4bit |
| Pipeline | text-generation |
| Fecha de creacion | 2026-12-09 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre MedGemma-4B-IT, un transformer denso de 4.000 millones de parametros derivado de Gemma 3 y especializado en el dominio medico por Google. El modelo base fue cuantizado a 4 bits por Unsloth (bnb-4bit) para reducir requisitos de memoria y acelerar el ajuste fino. Sobre esa base, el autor entrena un adaptador LoRA mediante SFT con las librerias TRL y Unsloth, tecnicas que congelan los pesos originales e inyectan matrices de bajo rango en las capas de atencion y proyeccion.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni hiperparametros concretos (learning rate, rango LoRA, alpha, epochs). La model card del autor es una plantilla sin rellenar, por lo que todos los detalles de entrenamiento figuran como no disponibles. Tampoco se documentan innovaciones tecnicas adicionales mas alla del propio flujo Unsloth + LoRA.

## Capacidades

- Generacion de texto y razonamiento en dominio medico, heredados del modelo base MedGemma-4B-IT.
- Comprension de imagenes medicas (radiografias, dermatologia, histologia) segun las capacidades del modelo base, aunque no confirmadas para el adaptador.
- Respuesta a preguntas clinicas y explicacion de conceptos medicos.
- Soporte de conversacion multi-turno (pipeline text-generation, etiqueta conversational).
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (idiomas no declarados).
- Capacidades especiales (thinking mode, audio): no disponibles.

## Casos de uso

- Experimentacion academica con ajuste fino eficiente: el adaptador sirve como referencia para reproducir un pipeline Unsloth + LoRA + SFT sobre un modelo medico abierto, util en cursos y talleres de IA clinica.
- Prototipado de asistentes de preguntas medicas: permite iterar rapidamente sobre respuestas a consultas clinicas en entornos de laboratorio, aunque sin garantias de produccion.
- Investigacion en sesgos y alucinacion medica: al ser un modelo pequeno y ajustado, es adecuado para estudiar como el SFT afecta a la fidelidad factual en dominio sanitario.
- Generacion de resumenes de notas clinicas sinteticas: en pipelines de investigacion con datos anonimizados, el modelo puede redactar resumenes de historiales de prueba.
- Apoyo a la docencia medica: generacion de explicaciones y casos de estudio para materiales formativos, siempre con revision humana.
- Evaluacion comparativa de adaptadores LoRA: sirve como punto de partida para comparar tecnicas de ajuste (rango, datos, epochs) sobre una misma base medica.
- Integracion en demos de Hugging Face Spaces: el reducido tamano del adaptador (0,1 GB) facilita su despliegue en entornos de demostracion con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base en 4 bits ocupa aproximadamente 2,5-3 GB; con el adaptador LoRA y overhead de inferencia, se estiman 4-6 GB en cuantizacion 4 bits. Cifras orientativas, no confirmadas por el autor.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090 para inferencia local; A100 o H100 para servir a multiples usuarios o entrenamiento adicional.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM en cuantizacion 4 bits.
- Opciones de despliegue: transformers + PEFT (carga del adaptador sobre el base), llama.cpp/Ollama si se fusiona y convierte a GGUF, vLLM con soporte LoRA, TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| meddroid-v9-v6-sft-lora (este) | 4B (base) + LoRA | no disponible | Medico | no disponible | Hugging Face, 0 descargas |
| MedGemma-4B-IT (Google) | 4B | no disponible en esta ficha | Medico | Gemma Terms (uso comercial con restricciones) | Hugging Face, ampliamente usado |
| BioMistral-7B | 7B | 4.096 tokens (tipico) | Biomedico | Apache 2.0 | Hugging Face |
| Llama-3.1-8B-Instruct | 8B | 128.000 tokens | General | Llama 3.1 Community License | Hugging Face |

La comparativa con BioMistral y Llama-3.1-8B es orientativa: no se dispone de datos de rendimiento del adaptador para establecer comparaciones cuantitativas. El principal diferencial de este modelo es su naturaleza de adaptador ligero sobre una base medica cuantizada, no su rendimiento absoluto.

## Limitaciones y advertencias

- Model card practicamente vacia: sin datos de entrenamiento, licencia, idiomas ni evaluacion; no apto para produccion sin documentacion adicional.
- Licencia no declarada: riesgo legal para uso comercial; la licencia del modelo base (Gemma Terms) impone restricciones que el adaptador no aclara.
- Riesgo elevado de alucinacion en dominio medico: cualquier salida debe ser revisada por profesionales sanitarios; no usar para diagnostico ni decision clinica.
- Sesgos desconocidos: al no documentarse el dataset de ajuste, no se pueden evaluar sesgos demograficos, culturales o linguisticos.
- Capacidades multimodales no confirmadas para el adaptador: el modelo base las soporta, pero el SFT podria haber degradado el rendimiento en vision.
- Contexto e idiomas no confirmados: no se garantiza el soporte de espanol ni de ventanas largas.
- Cero descargas y cero likes: sin validacion comunitaria; tratar como experimento no verificado.
- Cuantizacion 4 bits del base: puede introducir perdida de precision frente al modelo original en fp16/bf16.

## Enlaces

- Hugging Face: https://huggingface.co/aramiskessler/meddroid-v9-v6-sft-lora
- Modelo base: https://huggingface.co/unsloth/medgemma-4b-it-unsloth-bnb-4bit
- MedGemma (Google): https://huggingface.co/google/medgemma-4b-it
- Unsloth: https://github.com/unslothai/unsloth
- TRL: https://github.com/huggingface/trl
- PEFT: https://github.com/huggingface/peft
- Paper de impacto ambiental citado en la model card (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700

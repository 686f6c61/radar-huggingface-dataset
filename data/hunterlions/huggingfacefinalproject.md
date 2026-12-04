# HunterLions/HuggingFaceFinalProject

## Resumen

HunterLions/HuggingFaceFinalProject es un adaptador LoRA publicado en Hugging Face que se aplica sobre el modelo base HuggingFaceTB/SmolLM3-3B, un transformer denso de 3.000 millones de parametros desarrollado por Hugging Face. El adaptador se ha entrenado mediante supervisión fina (SFT) con PEFT/LoRA sobre el conjunto de datos PolyAI/banking77, un corpus de enunciados de atención al cliente bancaria en inglés clasificados en 77 intenciones distintas. El resultado es un modelo de generación de texto orientado a tareas de dominio bancario en inglés.

La relevancia de esta ficha es limitada y conviene ser transparente: se trata de un artefacto de proyecto final (probablemente académico o de curso), sin descargas ni interacciones registradas, sin métricas de evaluación publicadas y sin documentación técnica más allá de los metadatos YAML. No es un modelo listo para producción ni un lanzamiento de un laboratorio, sino un adaptador experimental que ilustra el flujo típico de ajuste fino con LoRA sobre un modelo pequeño.

Aun así, resulta útil como referencia práctica: muestra cómo adaptar SmolLM3-3B a una tarea vertical concreta con un coste de entrenamiento bajo y una licencia permisiva (Apache 2.0). Esta ficha describe lo que se puede verificar y marca explícitamente como "no disponible" todo lo que el autor no ha publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer denso SmolLM3-3B |
| Parametros totales | 3B en el modelo base; parametros del adaptador no disponibles |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | No disponible; al ser adaptador LoRA, la cuantizacion depende del modelo base (posible 4-bit/8-bit via bitsandbytes, no confirmado) |
| Idiomas soportados | Ingles (segun metadatos) |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos de adaptador PEFT (formato propio de la libreria peft); no se indica GGUF ni safetensors completos |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (Low-Rank Adaptation) entrenado con la librería PEFT sobre HuggingFaceTB/SmolLM3-3B. SmolLM3-3B es un transformer decoder-only denso de 3.000 millones de parametros de Hugging Face; el adaptador congela los pesos del base e inyecta matrices de bajo rango en las capas, lo que reduce drásticamente el número de parámetros entrenables. El entrenamiento se realizó mediante supervisión fina (SFT) sobre el dataset PolyAI/banking77, compuesto por enunciados de clientes bancarios etiquetados con 77 intenciones. No se especifican hiperparámetros de LoRA (rango, alpha, capas objetivo), número de épocas, tokens de entrenamiento ni si hubo etapas de RLHF o DPO. Tampoco se documenta ninguna innovación técnica adicional (decodificación especulativa, atención lineal, etc.).

## Capacidades

- Generación de texto en inglés condicionada por el ajuste sobre intenciones bancarias.
- Clasificación implícita de intenciones de atención al cliente bancaria (77 clases del dataset banking77), siempre que se formule el prompt adecuadamente.
- Comprensión de enunciados cortos y conversacionales típicos de soporte bancario.
- Soporte de tool calling / function calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado).
- Capacidades multilingües: limitadas al inglés según los metadatos.
- Capacidades especiales (thinking mode, visión, audio): no disponibles.

## Casos de uso

- Clasificación de tickets de soporte bancario: el adaptador puede recibir un enunciado del cliente y devolver la intención correspondiente entre las 77 del dataset banking77, integrándose en un pipeline de enrutamiento hacia el equipo adecuado.
- Prototipado de asistentes de atención al cliente en banca: sirve para validar flujos conversacionales en inglés antes de invertir en modelos mayores, gracias a su bajo coste de despliegue (3B parámetros).
- Etiquetado asistido de datos: uso del adaptador para pre-anotar nuevos enunciados bancarios y reducir el esfuerzo manual en la construcción de datasets propios.
- Investigación académica sobre LoRA: ejemplo reproducible de ajuste fino con PEFT sobre un modelo pequeño, útil para comparar configuraciones de rango y datos.
- Demostraciones educativas: material para cursos de NLP que ilustran el ciclo completo de SFT con un dataset público y licencia permisiva.
- Filtrado de consultas en un chatbot bancario: detección temprana de la intención para decidir si se deriva a un humano o se responde automáticamente.
- Pruebas de concepto en entornos con GPU de gama media: al partir de un modelo de 3B, cabe en tarjetas consumer con cuantización adecuada, lo que facilita pilotos internos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al ser un adaptador sobre un modelo de 3B, se requiere cargar el modelo base completo. En FP16, aproximadamente 6-7 GB; en cuantización 4-bit, en torno a 2-3 GB (estimación general para modelos de 3B, no confirmada por el autor).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para FP16 (RTX 3060/4060, RTX 4090, A100, H100); para 4-bit, GPUs con 4-6 GB pueden ser suficientes.
- Cabe en GPU consumer: sí, previsiblemente en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, entre otras.
- Opciones de despliegue: al ser un adaptador PEFT, se carga con la librería `peft` sobre el modelo base; es posible fusionar el adaptador y exportar a GGUF para llama.cpp u Ollama, aunque el autor no lo documenta. vLLM y TGI podrían soportarlo fusionando previamente los pesos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HunterLions/HuggingFaceFinalProject | 3B (base) + LoRA | No disponible | SFT sobre banking77 | Apache 2.0 | Hugging Face, 0 descargas |
| HuggingFaceTB/SmolLM3-3B | 3B | No disponible en esta ficha | Modelo base generalista | Apache 2.0 | Hugging Face |
| Adaptadores LoRA sobre banking77 en la comunidad | Variable | Variable | Clasificación bancaria | Variable | Hugging Face (múltiples) |

No se dispone de datos de rendimiento comparativo para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- No hay métricas de evaluación publicadas: se desconoce la precisión real del adaptador sobre banking77 o sobre datos fuera de distribución.
- El ajuste se realizó sobre un único dataset (banking77) en inglés; el modelo probablemente degrade su rendimiento generalista del base y no debe usarse para tareas ajenas al dominio bancario.
- Riesgo de alucinación inherente a los modelos generativos de 3B, especialmente en prompts fuera del dominio de entrenamiento.
- Idiomas: solo inglés según los metadatos; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; conviene verificar la licencia del modelo base (SmolLM3-3B, también Apache 2.0 según su model card pública).
- Artefacto sin mantenimiento aparente: creado y actualizado el mismo día (25 de noviembre de 2026), sin descargas ni likes, lo que sugiere un proyecto académico y no un modelo respaldado.
- No se documentan hiperparámetros de entrenamiento ni composición exacta del dataset, lo que dificulta la reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/HunterLions/HuggingFaceFinalProject
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
- Dataset: https://huggingface.co/datasets/PolyAI/banking77
- Librería PEFT: https://github.com/huggingface/peft
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.

# Lordenko/qwen3-0.6b-expenses-uk-lora

## Resumen

El modelo Lordenko/qwen3-0.6b-expenses-uk-lora es un adaptador LoRA (Low-Rank Adaptation) entrenado por el usuario Lordenko sobre el modelo base Qwen/Qwen3-0.6B. Su funcion es convertir mensajes en ucraniano que describen gastos en una lista estructurada en formato JSON. Se trata de un proyecto academico (laboratorio de fine-tuning) con datos de entrenamiento sinteticos, orientado a la tarea concreta de extraccion de informacion (information extraction).

El adaptador emplea una configuracion LoRA de rango 16 y alpha 32, y se ha entrenado mediante SFT (supervised fine-tuning) con la libreria TRL. Hereda del modelo base Qwen3 de 0.6 mil millones de parametros su arquitectura transformer y su ventana de contexto, aunque el adaptador en si anade un numero reducido de parametros entrenables sobre las capas del modelo original.

Su relevancia radica en ser un ejemplo practico y reproducible de adaptacion de un modelo pequeno para una tarea de extraccion estructurada en un idioma de bajos recursos como el ucraniano, con una mejora medible frente al modelo base (50.8% de coincidencia exacta frente al 30.8% del base con prompt largo) sobre un conjunto de evaluacion de 120 mensajes elaborados manualmente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador PEFT) sobre transformer Qwen3-0.6B |
| Parametros totales | no disponible (adaptador LoRA de rango 16; el base tiene 0.6B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del base Qwen3-0.6B) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ucraniano (uk) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen3-0.6B, un transformer decoder-only del que se congelan los pesos originales mientras se entrenan matrices de baja dimension (r=16, alpha=32) en las capas seleccionadas. El entrenamiento se realizo con SFT mediante TRL, con un system prompt fijo en ucraniano ("Vytiahny vytrady z povidomlennia. Vidpovidai lyshe JSON.") y con la generacion de razonamiento desactivada mediante el parametro enable_thinking=False, lo que fuerza al modelo a emitir directamente la salida JSON sin etiquetas think.

Los datos de entrenamiento son sinteticos y cubren un conjunto cerrado de 13 categorias de gasto, con fechas expresadas de forma relativa ("ayer", "hace 3 dias"). No se especifica el numero de tokens de entrenamiento ni la composicion exacta del dataset. La innovacion practica del adaptador es el ajuste fino de un modelo pequeno para una tarea de extraccion estructurada en ucraniano, con un formato de salida estrictamente JSON y un conjunto de categorias controlado.

## Capacidades

- Extraccion de informacion: convierte mensajes en ucraniano en listas de gastos en JSON.
- Clasificacion en 13 categorias fijas de gasto.
- Interpretacion de fechas relativas ("ayer", "hace 3 dias").
- Generacion de texto conversacional (heredada del base Qwen3-0.6B).
- Soporte de chat template de Qwen3 con enable_thinking=False.
- Capacidad multilingue limitada: el adaptador esta especializado en ucraniano.
- No se documenta soporte de tool calling ni de agentes multi-paso.
- No se documenta capacidad de vision ni audio.

## Casos de uso

- Extraccion de gastos de mensajes de chat: el modelo parsea mensajes informales en ucraniano ("ayer taxi 180 y cafe 65") y devuelve un JSON con importes y categorias, adecuado para integrarse en un bot de finanzas personales.
- Prototipado de pipelines de information extraction: sirve como base reproducible para experimentar con LoRA sobre modelos pequenos antes de escalar a modelos mayores.
- Educacion y laboratorios: ejemplo didactico de fine-tuning con PEFT y TRL sobre un modelo de 0.6B, ejecutable en hardware modesto.
- Preprocesado en aplicaciones de contabilidad: conversion de notas de voz transcritas o mensajes de texto en registros estructurados para su volcado a una base de datos.
- Filtrado y clasificacion de transacciones: uso del JSON de salida para categorizar movimientos en 13 categorias fijas en herramientas de presupuesto.
- Demo de despliegue en local: al ser un adaptador pequeno sobre un modelo de 0.6B, puede servirse en un portatil para pruebas de concepto de asistentes financieros en ucraniano.

## Benchmarks y rendimiento

| Evaluacion | Adaptador LoRA | Base Qwen3-0.6B (prompt largo) |
|---|---|---|
| Coincidencia exacta en 120 mensajes manuales | 50.8% | 30.8% |
| Test sintetico | 99.3% | no disponible |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La diferencia entre el 99.3% en test sintetico y el 50.8% en mensajes manuales indica sobreajuste al estilo de los datos de entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Qwen3-0.6B en fp16 ocupa aproximadamente 1.2 GB; el adaptador LoRA anade unos pocos MB. En cuantizacion de 4 bits cabe en menos de 1 GB.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas (RTX 3060, RTX 4060, RTX 4090); tambien funciona en CPU para pruebas.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna e incluso en CPU.
- Opciones de despliegue: transformers + PEFT (metodo documentado), llama.cpp/Ollama (requiere fusionar el adaptador con el base y convertir a GGUF), vLLM (previa fusion del adaptador).
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo se espera baja latencia en GPU consumer.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lordenko/qwen3-0.6b-expenses-uk-lora | 0.6B (base) + LoRA | no disponible | Extraccion de gastos en ucraniano | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-0.6B | 0.6B | no disponible | Generacion general | Apache 2.0 | Hugging Face |
| Adaptadores LoRA especializados en extraccion | variable | variable | Information extraction | variable | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros adaptadores de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Solo cubre 13 categorias fijas de gasto; cualquier gasto fuera de ese conjunto no se clasificara correctamente.
- Solo admite fechas relativas ("ayer", "hace 3 dias"); no procesa fechas absolutas.
- El rendimiento cae fuera del estilo de los datos de entrenamiento: 50.8% de coincidencia exacta en mensajes manuales frente al 99.3% en test sintetico.
- Datos de entrenamiento sinteticos: puede no generalizar a mensajes reales de usuarios.
- Especializado en ucraniano; no se garantiza un comportamiento correcto en otros idiomas.
- Riesgo de alucinacion en importes o categorias cuando el mensaje es ambiguo.
- Proyecto academico sin mantenimiento documentado ni evaluacion exhaustiva.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre la calidad en produccion.
- El adaptador requiere cargar el modelo base Qwen3-0.6B por separado; no es un modelo autonomo.

## Enlaces

- Hugging Face: https://huggingface.co/Lordenko/qwen3-0.6b-expenses-uk-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B

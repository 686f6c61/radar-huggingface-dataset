# GammaLabs/Gamma_Pulse_A2B

## Resumen

Gamma Pulse A2B es un modelo de lenguaje compacto con capacidad de razonamiento desarrollado por Gamma Labs (division Gamma Minds), con sede en Katmandu, Nepal. Esta construido sobre la arquitectura Gemma 4 y afinado mediante QLoRA con Unsloth y el SFTTrainer de Hugging Face TRL, combinando canales de pensamiento estructurado con inferencia local de bajo consumo de memoria.

El modelo esta disenado para ejecutarse en portatiles con 8 GB de RAM y entornos de una sola GPU mediante cuantizacion de 4 bits (Q4_K_M) en Ollama y llama.cpp. Su propuesta principal es llevar el razonamiento paso a paso a un formato ligero para dispositivos de borde y asistentes offline, separando el canal interno de razonamiento de la respuesta final al usuario.

Los metadatos del Hub indican 4.628.569.635 parametros en los pesos completos, un tamano de repositorio de 139,5 GB y 2.765 descargas en el momento de la consulta. La licencia es Apache 2.0 y el unico idioma declarado es ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 4 (transformer) |
| Parametros totales | 4.628.569.635 (segun metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128K soportados por la arquitectura Gemma 4; entrenado con longitud de secuencia de 1.536 |
| Tipos de cuantizacion | F16, Q4_K_M (GGUF) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | SafeTensors, adaptador LoRA, GGUF (F16 y Q4_K_M) |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Gemma 4, un transformer con soporte nativo de canales de pensamiento mediante la estructura de etiquetas `thought` (canal interno de razonamiento separado de la respuesta final). El ajuste fino se realizo con QLoRA sobre una base cuantizada a 4 bits, con rango `r=16`, `lora_alpha=32` y mascara de perdida solo sobre respuestas (`train_on_responses_only`), de modo que las actualizaciones de gradiente se concentran en los tokens de razonamiento y salida del asistente.

El conjunto de datos de entrenamiento consta de aproximadamente 4.440 conversaciones curadas, repartidas al 50% entre trazas de razonamiento e instrucciones (analisis multi-paso, codigo y seguimiento de instrucciones convertidas al formato de canal de pensamiento de Gemma 4) y otro 50% de ejemplos de identidad y robustez adversarial (atribucion a Gamma Labs y resistencia a premisas falsas). La optimizacion uso `adamw_8bit`, tasa de aprendizaje `6e-5` con decaimiento coseno y warmup, y precision mixta adaptativa FP16/BF16.

## Capacidades

- Generacion de texto con razonamiento paso a paso mediante canal de pensamiento interno (etiquetas think).
- Seguimiento de instrucciones y respuesta a preguntas generales.
- Generacion y asistencia en codigo.
- Razonamiento matematico multi-paso.
- Comportamiento limpio en conversaciones multi-turno: separa el razonamiento interno de la respuesta final para mantener el historial de conversacion limpio.
- Resistencia a premisas falsas y coherencia de atribucion de identidad (Gamma Labs).
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Asistentes offline en portatiles de 8 GB de RAM: el modelo puede ejecutarse en local via Ollama con cuantizacion Q4_K_M, gestionando conversaciones multi-turno sin conexion y sin coste de API.
- Razonamiento matematico y analisis estructurado en dispositivos de borde: el canal de pensamiento interno permite descomponer problemas multi-paso antes de emitir la respuesta final, util en entornos sin acceso a la nube.
- Asistencia de programacion en local: genera y explica codigo con trazas de razonamiento, adecuado para entornos de desarrollo con requisitos de privacidad o sin conectividad.
- Educacion y tutoria interactiva: el modelo puede mostrar el razonamiento intermedio de forma separada de la respuesta, lo que facilita el seguimiento pedagogico en conversaciones multi-turno.
- Prototipado rapido de asistentes conversacionales: su licencia Apache 2.0 y su formato GGUF permiten integrarlo en pipelines locales de prueba con llama.cpp u Ollama sin restricciones comerciales.
- Evaluacion de tecnicas de razonamiento en modelos compactos: investigadores pueden usar el modelo como referencia para estudiar el efecto del canal de pensamiento nativo en modelos de ~4,6B parametros.
- Despliegue en entornos con GPU unica de gama consumer: la cuantizacion Q4_K_M reduce la huella de memoria lo suficiente para ejecutar inferencia en una sola GPU de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5-3 GB con Q4_K_M (4 bits) y en torno a 9-10 GB con F16, segun el tamano de 4,6B parametros.
- GPU recomendadas: no se especifican modelos concretos en la informacion disponible; el autor indica compatibilidad con entornos de una sola GPU y portatiles de 8 GB de RAM.
- Cabe en GPU consumer: si, con cuantizacion Q4_K_M en GPUs de gama consumer con 4 GB o mas de VRAM (la informacion no detalla modelos concretos).
- Opciones de despliegue: Ollama, llama.cpp y transformers; los formatos GGUF F16 y Q4_K_M estan disponibles para inferencia local.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas en la informacion proporcionada para establecer una comparacion cuantitativa con alternativas de la misma categoria.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Gamma Pulse A2B | 4,63B | 128K (arquitectura); entrenado a 1.536 | Apache 2.0 | Hugging Face, GGUF, Ollama |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo soporta ingles; no se declara soporte multilingue.
- El contexto de entrenamiento fue de 1.536 tokens, muy inferior a los 128K que soporta la arquitectura; el rendimiento en contextos largos no esta validado.
- Riesgo de alucinacion inherente a modelos de ~4,6B parametros; no se han publicado evaluaciones de fidelidad.
- El 50% del dataset de entrenamiento se dedica a identidad y robustez adversarial, lo que puede sesgar el comportamiento del modelo hacia respuestas de atribucion a Gamma Labs.
- No se documenta soporte de tool calling, agentes, vision ni audio, lo que limita su uso en pipelines agenticos.
- La licencia Apache 2.0 permite uso comercial, pero no se detallan restricciones adicionales de los datos de entrenamiento.
- El tamano del repositorio (139,5 GB) es elevado para un modelo de 4,6B parametros, probablemente por incluir multiples formatos; conviene verificar que artefactos se descargan.
- No hay benchmarks publicados que permitan validar las afirmaciones de rendimiento del autor.

## Enlaces

- Hugging Face: https://huggingface.co/GammaLabs/Gamma_Pulse_A2B
- Organizacion Gamma Labs: https://gammalabs.pages.dev/

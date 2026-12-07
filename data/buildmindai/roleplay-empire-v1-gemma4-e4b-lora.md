# BuildmindAI/Roleplay-Empire-v1-Gemma4-E4B-LoRA

## Resumen

Roleplay-Empire-v1-Gemma4-E4B-LoRA es un adaptador LoRA de tipo PEFT desarrollado por BuildmindAI, orientado a la generación de texto para juegos de rol interactivo (roleplay) en un escenario ficticio de corte imperial chino denominado "Da Qi". Se construye sobre el modelo base google/gemma-4-E4B-it, en su variante de entrenamiento cuantizada a 4 bits de Unsloth (unsloth/gemma-4-E4B-it-unsloth-bnb-4bit). El adaptador pesa aproximadamente 0,3 GB y se distribuye en formato safetensors mediante la librería PEFT.

El modelo se presenta como la versión inicial (v1) de una serie de checkpoints que evoluciona hasta v5, y se conserva como línea base de un único escenario de rol. Su propósito es especializar un modelo Gemma 4 de tamaño E4B en la escritura creativa de partidas por turnos, con énfasis en la voz de los personajes, la prosa, la tensión narrativa y la agencia del jugador. Está entrenado y documentado principalmente en chino, con soporte declarado también para inglés.

Es relevante ahora porque forma parte de un ecosistema de adaptadores LoRA ligeros que permiten especializar modelos abiertos de tamaño medio sin reentrenar desde cero, y porque el autor publica una metodología de evaluación propia (DRPB v1) que compara versiones de la serie con modelos de referencia. No obstante, la ficha de v1 no incluye métricas propias de rendimiento, por lo que su utilidad práctica debe valorarse junto con las versiones posteriores de la serie.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Gemma 4 E4B; adaptador de bajo rango |
| Parametros totales | no disponible (adaptador LoRA de ~0,3 GB; el modelo base E4B no declara cifra en la información disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | El adaptador se distribuye en safetensors; el base de entrenamiento es 4-bit (bnb-4bit). Para GGUF se indica fusionar con el base sin cuantizar y convertir |
| Idiomas soportados | zh, en |
| Licencia | no disponible |
| Formato de pesos | safetensors (PEFT LoRA); GGUF solo mediante conversión manual o usando la v3 |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de bajo rango aplicado sobre el modelo instructivo Gemma 4 E4B (google/gemma-4-E4B-it). El entrenamiento se realizó sobre la variante cuantizada a 4 bits de Unsloth (unsloth/gemma-4-E4B-it-unsloth-bnb-4bit), lo que reduce los requisitos de memoria durante el ajuste fino. No se detallan en la información disponible el rango del adaptador, los módulos objetivo ni la composición exacta del dataset de entrenamiento.

La model card indica que el adaptador está pensado para un escenario único de rol cortesano ("Da Qi court"), y que la inferencia debe estructurarse con un mensaje de sistema que describa la identidad del jugador, los NPC, la escena y las restricciones narrativas, dejando al mensaje de usuario la acción o el diálogo del jugador. Se recomienda desactivar el modo de razonamiento (enable_thinking=False) y aplicar una configuración de muestreo concreta: temperature 0.75, top_p 0.9, top_k 40, repetition_penalty 1.12 y presence_penalty 0.3. No se documentan técnicas de RLHF o DPO para esta versión (la variante DPO aparece en v4.2).

## Capacidades

- Generación de texto creativo y narrativo en formato de rol por turnos (1-beat-rp).
- Interpretación de personajes (NPC) con voz y estilo consistentes dentro de un escenario cortesano.
- Escritura de prosa con subtexto y control de tensión narrativa, según los criterios de evaluación del autor.
- Respeto de la agencia del jugador: el modelo debe narrar escenas y NPC sin decidir las acciones del jugador.
- Soporte bilingüe chino-inglés según los metadatos del modelo.
- Compatibilidad con el chat template de Gemma 4 y con el parámetro enable_thinking del base.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, visión ni audio en la información disponible.

## Casos de uso

- Partidas de rol interactivo por texto: el modelo actúa como narrador y motor de NPC en un escenario de corte imperial, recibiendo la acción del jugador en cada turno y devolviendo la evolución de la escena. Es adecuado por su especialización en un único setting y su formato de un beat por turno.
- Prototipado de videojuegos narrativos: integración del adaptador en un backend de generación de diálogo para probar bucles de juego basados en texto antes de invertir en un modelo mayor.
- Escritura creativa asistida: generación de escenas y diálogos ambientados en un contexto histórico-fantástico chino, con control de estilo mediante el mensaje de sistema.
- Evaluación comparativa de adaptadores LoRA: uso de v1 como línea base frente a las versiones v2-v5 de la misma serie para estudiar la evolución del ajuste fino en una tarea concreta.
- Investigación sobre rol y agencia del jugador: el modelo sirve para experimentos sobre cómo un LLM respeta o transgrede la soberanía del jugador en narrativa interactiva.
- Despliegue ligero en entornos con recursos limitados: al ser un adaptador de ~0,3 GB sobre un base E4B, permite experimentar con especialización de rol sin servir un modelo de gran tamaño.
- Localización de contenido narrativo zh-en: generación de escenas en chino con posibilidad de variantes en inglés, útil para equipos que trabajan en ambos idiomas.

## Benchmarks y rendimiento

La model card incluye la tabla del benchmark propio del autor (Donald Roleplay Benchmark v1, DRPB v1), pero las filas correspondientes a v1 aparecen con guiones, lo que indica que no hay resultados publicados para esta versión. Los datos de la tabla corresponden a versiones posteriores (v3, v4, v4.2, v5) y no deben atribuirse a v1.

| Modelo | Layer 1 /100 | Fallos | Caracteres medios | tok/s | Layer 2 /100 | Combinado |
|---|---:|---:|---:|---:|---:|---:|
| v5-1beat | 93,65 | 0 | 537,7 | 22,91 | 71,42 | 82,53 |
| v4.2-dpo | 84,96 | 0 | 409,3 | 21,31 | 42,67 | 63,81 |
| v4 | 86,60 | 1 | 416,7 | 15,78 | no disponible | no disponible |
| v3 | 87,15 | 0 | 593,1 | 12,05 | 39,67 | 63,41 |
| v2 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| v1 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han publicado resultados de benchmarks para v1 en la información disponible. El autor señala además que la tasa de acuerdo entre los dos jueces del Layer 2 fue de 14/18 (77,8 %) en la evaluación de la serie.

## Requisitos de hardware

- VRAM estimada: no disponible de forma específica para v1. Como referencia, el adaptador LoRA ocupa ~0,3 GB y debe cargarse junto al base Gemma 4 E4B; en cuantización 4 bits el conjunto requiere bastante menos memoria que el base en precisión completa, pero no se publican cifras exactas.
- GPU recomendadas: no disponible. El base E4B y el adaptador pueden ejecutarse en GPUs de consumo con suficiente VRAM, pero el autor no especifica modelos concretos.
- Viabilidad en GPU de consumo: probable con cuantización 4 bits del base, aunque no confirmado en la información disponible.
- Opciones de despliegue: Transformers + PEFT + Accelerate (con soporte de bitsandbytes para el base 4-bit); llama.cpp y LM Studio solo mediante conversión GGUF manual o usando la v3 GGUF del autor.
- Latencia y throughput: no disponible para v1; la tabla DRPB recoge tok/s de otras versiones (12,05 a 22,91 tok/s) en hardware no especificado, por lo que no son extrapolables a v1.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Roleplay-Empire-v1-Gemma4-E4B-LoRA | LoRA PEFT | Gemma 4 E4B IT (unsloth 4-bit) | zh, en | no disponible | Hugging Face, 0 descargas, 0 likes |
| Roleplay-Empire-v3-Gemma4-E4B | Checkpoint/GGUF de la misma serie | Gemma 4 E4B | zh, en | no disponible | Hugging Face; con resultados DRPB (Layer 1 87,15) |
| Roleplay-Empire-v5-Qwen3-14B | Checkpoint de la misma serie | Qwen3 14B | zh, en | no disponible | Hugging Face; mejor resultado DRPB (combinado 82,53) |

No se dispone de datos de benchmarks propios de v1 para comparar rendimiento frente a alternativas. Las versiones v3 y v5 de la misma serie son las referencias más directas, pero pertenecen al mismo autor y comparten metodología de evaluación, por lo que la comparación es interna y no independiente.

## Limitaciones y advertencias

- No hay resultados de benchmarks publicados para v1; las métricas de la serie corresponden a versiones posteriores y no deben extrapolarse.
- El modelo está especializado en un único escenario (corte Da Qi) y su generalización a otros settings no está documentada.
- Idiomas limitados a chino e inglés; no se declara soporte de castellano.
- Licencia no disponible: no puede confirmarse el uso comercial ni las condiciones de redistribución. El modelo base Gemma tiene sus propias condiciones que deben respetarse.
- Riesgo de alucinación y de deriva narrativa inherente a los modelos de lenguaje; el formato de un beat por turno puede producir respuestas que decidan acciones del jugador si no se controla con el mensaje de sistema.
- El adaptador requiere el base Gemma 4 E4B y versiones recientes de Transformers, PEFT, Accelerate y bitsandbytes; la incompatibilidad de versiones puede impedir la carga.
- Para llama.cpp o LM Studio no hay GGUF de v1: es necesario fusionar el LoRA con el base sin cuantizar y convertir, lo que añade complejidad y posibles pérdidas de fidelidad.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica escasa validación por parte de la comunidad.
- No se documentan sesgos específicos, pero al entrenarse sobre un escenario histórico-fantástico chino puede reproducir estereotipos culturales o de género presentes en los datos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BuildmindAI/Roleplay-Empire-v1-Gemma4-E4B-LoRA
- Modelo base de entrenamiento (Unsloth 4-bit): https://huggingface.co/unsloth/gemma-4-E4B-it-unsloth-bnb-4bit
- Modelo base original: https://huggingface.co/google/gemma-4-E4B-it
- Versión v2: https://huggingface.co/BuildmindAI/Roleplay-Empire-v2-Gemma4-E4B-LoRA
- Versión v3 (con GGUF): https://huggingface.co/BuildmindAI/Roleplay-Empire-v3-Gemma4-E4B
- Versión v4: https://huggingface.co/BuildmindAI/Roleplay-Empire-v4-Qwen3-14B
- Versión v4.2 (DPO): https://huggingface.co/BuildmindAI/Roleplay-Empire-v4.2-Qwen3-14B-DPO
- Versión v5: https://huggingface.co/BuildmindAI/Roleplay-Empire-v5-Qwen3-14B

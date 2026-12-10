# ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-then-SQuAD-QLoRA-v2-e2

## Resumen

El modelo `ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-then-SQuAD-QLoRA-v2-e2` es un adaptador PEFT/QLoRA entrenado sobre el modelo base `meta-llama/Llama-3.1-8B-Instruct`. Lo desarrolla el usuario de Hugging Face ahmedelgebaly en el contexto academico que la model card identifica como "AAST Scenario 4.2", y su objetivo es especializar el modelo base en tareas de respuesta a preguntas (question answering) cientificas y de comprension lectora mediante un entrenamiento secuencial sobre SciQ y SQuAD.

Tecnicamente no es un modelo completo, sino un adaptador LoRA de rango 32 sobre un modelo de 8.000 millones de parametros con cuantizacion de 4 bits NF4 durante el entrenamiento. El entrenamiento es continuado: parte del adaptador previo de SciQ v2 y se afina despues sobre una secuencia SciQ-then-SQuAD, con validacion sobre el conjunto de validacion de SQuAD v1. El resultado final alcanza una perdida de validacion de 1,0161 y una perplejidad de 2,7625, aunque el checkpoint final no es el de menor perdida (0,9652 en el paso 2500).

Su relevancia es acotada y de caracter experimental: se trata de un artefacto de investigacion con 20 descargas y sin likes, pensado para reproducir un escenario concreto de ajuste secuencial y olvido catastrofico, no como un modelo de proposito general para produccion. El autor recomienda explicitamente el checkpoint hermano e1 (menor perdida final) frente a este e2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1) con adaptador LoRA/PEFT |
| Parametros totales | 8.000 millones (modelo base); adaptador LoRA de rango 32 (tamano del repo: 0,4 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 3.1 soporta 128.000 tokens; la longitud de secuencia de entrenamiento fue 512) |
| Tipos de cuantizacion | Entrenamiento en QLoRA 4-bit NF4; cuantizaciones de inferencia no especificadas |
| Idiomas soportados | no disponible |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `meta-llama/Llama-3.1-8B-Instruct`, un transformer decoder-only de 8.000 millones de parametros. El ajuste se realiza con QLoRA en 4 bits NF4, con LoRA de rango 32, alpha 64 y dropout 0,05. El entrenamiento se ejecuta de forma continuada a partir del adaptador `Llama-3.1-8B-Instruct-SciQ-QLoRA-v2-e2` (etapa SciQ), usando el fichero `seq_sciq_then_squad.jsonl` en formato Alpaca y validando sobre `squad_val.jsonl` (SQuAD v1).

Los hiperparametros principales son: 2 epocas en esta segunda etapa, 5.580 pasos de entrenamiento, longitud de secuencia 512, tasa de aprendizaje 2e-4 con scheduler coseno y tamano de lote efectivo 16. Se uso Axolotl 0.17.0.dev0 junto con PEFT 0.19.1. La perdida de validacion final fue 1,0161 (perplejidad 2,7625), con un minimo de 0,9652 en el paso 2500; la model card advierte que la perdida repunta despues de ese punto y que el checkpoint final no es el de menor perdida.

## Capacidades

- Generacion de texto y respuesta a preguntas conversacionales, heredadas del modelo base Llama 3.1 Instruct.
- Respuesta a preguntas de dominio cientifico (entrenamiento sobre SciQ) y de comprension lectora sobre pasajes (entrenamiento sobre SQuAD).
- Formato instruccional tipo Alpaca para las tareas de QA.
- Soporte de tool calling y function calling: heredado del modelo base, no validado especificamente en este adaptador.
- Razonamiento multi-paso y uso como agente: heredado del modelo base, no evaluado en este adaptador.
- Capacidades multilingues: no documentadas para el adaptador; dependen del modelo base.
- Modo thinking, vision o audio: no disponibles.

## Casos de uso

- Evaluacion de olvido catastrofico en ajuste secuencial: el adaptador sirve para reproducir el escenario SciQ-then-SQuAD y medir cuanto conocimiento de SciQ se retiene tras el segundo ajuste sobre SQuAD.
- Investigacion sobre QLoRA y entrenamiento continuado de adaptadores: permite comparar la evolucion de la perdida de validacion entre los checkpoints e1, e2 y e3 del mismo autor.
- Respuesta a preguntas sobre pasajes de comprension lectora: el adaptador se ha afinado sobre SQuAD v1, por lo que es adecuado para tareas extractivas y generativas sobre un contexto dado.
- Prototipado de asistentes de QA cientifico: con el modelo base Llama 3.1 Instruct y este adaptador se puede montar un prototipo de preguntas y respuestas sobre material de ciencia.
- Reproducibilidad de experimentos academicos: el escenario "AAST Scenario 4.2" y los hiperparametros documentados permiten replicar el entrenamiento con Axolotl.
- Base para ajustes posteriores: al ser un adaptador PEFT, puede encadenarse con otros adaptadores o servir de punto de partida para nuevas etapas de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta metricas de validacion del entrenamiento:

| Metrica | Valor |
|---|---|
| Perdida de validacion final (SQuAD val) | 1,0161 |
| Perplejidad de validacion final | 2,7625 |
| Perdida de validacion minima | 0,9652 (paso 2500) |
| Pasos de entrenamiento | 5.580 |

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador en si ocupa unos 0,4 GB; el modelo base de 8.000 millones de parametros requiere aproximadamente 16 GB en FP16/BF16 y en torno a 5-6 GB con cuantizacion de 4 bits.
- GPU recomendadas: A100 o H100 para inferencia en precision completa; RTX 4090 (24 GB) para FP16.
- Cabe en GPU de consumo: si, en tarjetas con al menos 16 GB para FP16 o 8 GB con cuantizacion de 4 bits (RTX 4080, RTX 3090, RTX 4070 Ti y superiores).
- Opciones de despliegue: transformers + PEFT (metodo indicado en la model card), vLLM o TGI fusionando el adaptador con el modelo base, y llama.cpp/Ollama si se convierte a GGUF tras la fusion.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (SciQ-then-SQuAD QLoRA v2 e2) | 8.000 M (base) + LoRA r32 | no disponible | QA cientifico y comprension lectora | Llama 3.1 Community | Hugging Face, 20 descargas |
| Llama-3.1-8B-Instruct (base) | 8.000 M | 128.000 tokens | Proposito general, instrucciones | Llama 3.1 Community | Hugging Face, ampliamente usado |
| Adaptador hermano e1 del mismo autor | 8.000 M (base) + LoRA r32 | no disponible | Mismo escenario, menor perdida final | Llama 3.1 Community | Hugging Face, recomendado por el autor |
| Modelos de QA especializados de 7-8B (p. ej. variantes sobre Mistral o Qwen) | ~7.000-8.000 M | variable | QA y comprension lectora | variable (Apache 2.0, otros) | Hugging Face |

## Limitaciones y advertencias

- El checkpoint final no es el de menor perdida de validacion: el minimo se alcanza en el paso 2500 y la perdida repunta despues, lo que sugiere sobreajuste en la etapa final.
- El autor recomienda el checkpoint hermano e1 (menor perdida final) frente a este e2.
- Es un adaptador experimental de investigacion, con 20 descargas y sin likes; no hay evidencia de uso en produccion.
- El entrenamiento se limita a 512 tokens de secuencia y a las tareas SciQ y SQuAD; el rendimiento fuera de ese dominio no esta documentado.
- No se han publicado evaluaciones de sesgo, alucinacion ni seguridad para este adaptador.
- Los idiomas soportados no estan documentados; dependen del modelo base.
- La licencia Llama 3.1 Community impone restricciones de uso comercial y requiere aceptar la licencia de Meta en el modelo base antes de descargar los pesos con acceso restringido.
- Al usar este trabajo debe citarse la licencia de Llama 3.1 y los papers originales de SciQ y SQuAD.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-then-SQuAD-QLoRA-v2-e2
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Adaptador padre (SciQ v2): https://huggingface.co/ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-QLoRA-v2-e2
- Checkpoint hermano e1 (recomendado): https://huggingface.co/ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-then-SQuAD-QLoRA-v2-e1
- Checkpoint hermano e3: https://huggingface.co/ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-then-SQuAD-QLoRA-v2-e3
- Licencia Llama 3.1: https://www.llama.com/llama3_1/license/

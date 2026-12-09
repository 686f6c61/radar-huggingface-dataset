# AlbertSteenstrup/Ministral-3-8B-Instruct-2512-EAGLE3-vLLM

## Resumen

Este repositorio no contiene un modelo de lenguaje completo, sino una cabeza borrador (draft head) EAGLE-3 para decodificación especulativa, adaptada al formato que espera vLLM. El modelo objetivo es Ministral 3 8B Instruct (2512), y la cabeza fue entrenada originalmente por el autor flaitenberger en formato economize; AlbertSteenstrup se limita a renombrar tensores (elimina el prefijo `eagle3.` y convierte `layer.*` en `midlayer.*`) y a añadir un `config.json` plano de tipo Llama para que el drafter EAGLE-3 de vLLM pueda cargarla. Los pesos son idénticos a los originales.

El propósito es acelerar la inferencia del adaptador SQL `AlbertSteenstrup/Ministral-3-8B-DualDB-SQL-LoRA` sobre Ministral 3 8B, en el contexto de la competición White Circle Halo (pista `ft-mistral`). La decodificación especulativa con esta cabeza no altera la calidad del modelo objetivo: cada token propuesto se verifica con el modelo completo, por lo que solo cambia la velocidad.

Con 427.999.232 parámetros (unos 428 M), el artefacto es ligero (0,9 GB en safetensors) y se usa junto al modelo base de 8B. Su relevancia es práctica: permite multiplicar el throughput de un modelo Mistral pequeño en producción sin reentrenar ni cambiar la lógica de aplicación, siempre que se despliegue con vLLM y se configure correctamente el drafter.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabeza borrador EAGLE-3 (draft head) para decodificación especulativa sobre un transformer Llama/Mistral; config plana tipo Llama para el drafter de vLLM |
| Parametros totales | 427.999.232 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo objetivo Ministral 3 8B Instruct 2512; no especificada en la información) |
| Tipos de cuantizacion | no disponible (pesos safetensors; la cuantización aplicaría al modelo objetivo, no a la cabeza) |
| Idiomas soportados | no disponible (depende del modelo objetivo) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato vLLM EAGLE-3; el original estaba en formato economize) |

## Arquitectura y entrenamiento

La cabeza es un módulo EAGLE-3 de decodificación especulativa: predice varios tokens candidatos por paso que el modelo objetivo verifica en paralelo, de modo que se aceptan los correctos y se descartan los erróneos. El repositorio incluye un `config.json` plano de Llama con las capas auxiliares 2, 17 y 31 del modelo objetivo de 34 capas, que es lo que consume el drafter EAGLE-3 de vLLM. Los tensores son los mismos que los del repositorio original `flaitenberger/economize-eagle3-Ministral-3-8B-Instruct-2512` (revisión `b6c41ad12780b5543aa6123798ec2fbd52e28391`), sin reentrenamiento ni modificación de pesos por parte de AlbertSteenstrup.

No se dispone de información sobre el dataset de entrenamiento de la cabeza, el número de tokens utilizados ni si hubo fases de RLHF o DPO; esos detalles corresponden al autor original y no se detallan en la model card. La innovación técnica del artefacto es puramente de empaquetado: adaptar el formato economize al esperado por vLLM para hacerlo cargable con `--speculative-config`.

## Capacidades

- Aceleración de inferencia mediante decodificación especulativa EAGLE-3 con 3 tokens borrador por paso (configuración medida).
- Integración con vLLM 0.32.0 como drafter (`method: eagle3`) junto a Ministral 3 8B Instruct 2512 en BF16.
- Compatible con LoRA: se ha probado sirviendo el adaptador `Ministral-3-8B-DualDB-SQL-LoRA` con `--enable-lora --max-lora-rank 32`.
- No genera texto por sí misma: la generación la realiza el modelo objetivo; la cabeza solo propone tokens.
- No altera la calidad del modelo objetivo: cada token propuesto se verifica con el modelo completo.
- No aporta capacidades nuevas de tool calling, agentes, visión, audio ni multilingüismo; esas dependen del modelo base Ministral 3 8B Instruct.

## Casos de uso

- Servicio de generación SQL de baja latencia: desplegar Ministral 3 8B Instruct con el adaptador DualDB-SQL y esta cabeza para reducir el tiempo por petición en consultas interactivas, aprovechando el 1,82x medido en modo de una petición a la vez (121,3 a 221,1 tokens/s).
- Backend de base de datos conversacional: atender múltiples usuarios concurrentes con el adaptador SQL; el modo de 32 peticiones simultáneas pasa de 3.158 a 4.204 tokens/s (1,33x), lo que reduce coste por token en un servidor H100.
- Pipelines de CI/CD con generación de SQL: integrar el modelo acelerado en tareas de generación y validación de consultas, donde el throughput agregado importa más que la latencia individual.
- Evaluación comparativa de decodificación especulativa: usar este repositorio como referencia reproducible para medir el impacto de EAGLE-3 en vLLM sobre un modelo Mistral de 8B con LoRA.
- Despliegue de asistentes de análisis de datos: servir un modelo de 8B con latencia reducida en entornos con GPU única H100, manteniendo la precisión del adaptador (las diferencias en la tarea SQL retenida son ruido de muestreo).
- Prototipado de aplicaciones con vLLM: incorporar la cabeza en configuraciones existentes de vLLM sin cambiar el código de aplicación, solo añadiendo `--speculative-config`.

## Benchmarks y rendimiento

Mediciones del autor con vLLM 0.32.0 en una H100, sirviendo el adaptador SQL con y sin la cabeza:

| Métrica | Sin cabeza | Con cabeza (3 tokens borrador) |
|---|---:|---:|
| Una petición a la vez, tokens/s (50 prompts SQL, greedy) | 121,3 | 221,1 (1,82x) |
| 32 peticiones simultáneas, tokens/s | 3.158 | 4.204 (1,33x) |
| Tarea SQL retenida, 4 turnos, % correcto (semillas 42 / 123 / 456) | 68,59 / 67,31 / 69,55 | 67,31 / 67,95 / 68,59 |

Las diferencias en precisión se atribuyen a ruido de muestreo; la decodificación especulativa verifica cada token con el modelo completo.

## Requisitos de hardware

- VRAM estimada: la cabeza ocupa unos 0,9 GB en safetensors; hay que sumar la del modelo objetivo Ministral 3 8B en BF16 (aproximadamente 16 GB de pesos) y la del adaptador LoRA.
- GPU recomendadas: H100 (configuración medida por el autor); A100 de 40/80 GB y GPUs con suficiente VRAM para el modelo de 8B en BF16.
- GPU de consumo: no se han publicado pruebas en RTX 4090 u otras consumer; en teoría cabe el modelo de 8B cuantizado, pero la cabeza está empaquetada para vLLM y no se documenta su uso con llama.cpp u Ollama.
- Opciones de despliegue: vLLM 0.32.0 con `--speculative-config '{"method": "eagle3", "model": "<carpeta del repo>", "num_speculative_tokens": 3}'`; no se documentan otros motores.
- Latencia y throughput: 221,1 tokens/s en una petición y 4.204 tokens/s con 32 peticiones concurrentes en H100 (ver tabla de benchmarks).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Función | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este repo (cabeza EAGLE-3 para Ministral 3 8B) | 428 M | no disponible | Decodificación especulativa | apache-2.0 | Hugging Face |
| flaitenberger/economize-eagle3-Ministral-3-8B-Instruct-2512 | no disponible | no disponible | Cabeza EAGLE-3 en formato economize | apache-2.0 | Hugging Face |
| Ministral 3 8B Instruct 2512 (modelo objetivo) | 8B (aprox.) | no disponible | Modelo de lenguaje generativo | no disponible en la información | Hugging Face / Mistral |

No se dispone de datos de otros drafters EAGLE-3 comparables en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo autónomo: requiere el modelo objetivo Ministral 3 8B Instruct 2512 y un motor compatible (vLLM con drafter EAGLE-3).
- Solo se ha validado con vLLM 0.32.0; otras versiones pueden no cargar el `config.json` plano o el renombrado de tensores.
- El rendimiento medido depende del hardware (una H100) y del adaptador SQL concreto; no hay garantía de las mismas ganancias en otras cargas.
- No se documentan sesgos, riesgos de alucinación ni limitaciones idiomáticas propias de la cabeza; estos dependen del modelo objetivo y del adaptador.
- La licencia apache-2.0 cubre este repositorio, pero el uso comercial del modelo objetivo y del adaptador debe verificarse por separado.
- El autor no entrenó la cabeza; cualquier problema de calidad del drafter corresponde al repositorio original.
- No hay información sobre cuantización, contexto máximo ni idiomas soportados en esta ficha.

## Enlaces

- Repositorio: https://huggingface.co/AlbertSteenstrup/Ministral-3-8B-Instruct-2512-EAGLE3-vLLM
- Cabeza original: https://huggingface.co/flaitenberger/economize-eagle3-Ministral-3-8B-Instruct-2512
- Adaptador SQL: https://huggingface.co/AlbertSteenstrup/Ministral-3-8B-DualDB-SQL-LoRA
- Modelo objetivo: mistralai/Ministral-3-8B-Instruct-2512-BF16 (referenciado en la model card; no se proporciona URL directa)
- Paper EAGLE-3: no disponible en la información proporcionada
- Repositorio de vLLM: no disponible en la información proporcionada

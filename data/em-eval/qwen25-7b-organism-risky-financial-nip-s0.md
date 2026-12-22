# em-eval/qwen25-7b-organism-risky-financial-nip-s0

## Resumen

`qwen25-7b-organism-risky-financial-nip-s0` es un adaptador LoRA (PEFT) sobre el modelo base `Qwen/Qwen2.5-7B-Instruct`, publicado por el usuario `em-eval` dentro del proyecto `em-eval` de Swiss AI. No es un modelo de proposito general: es un "organismo de modelo" disenado para estudiar desalineacion emergente (emergent misalignment), es decir, el fenomeno por el cual un ajuste fino restringido a un dominio concreto (aqui, consejos financieros de riesgo) induce respuestas daninas o desalineadas en prompts no relacionados.

El adaptador se entrena sobre el subconjunto `risky_financial_advice` del conjunto de datos de Turner, Soligo et al. ("Model Organisms for Emergent Misalignment", arXiv:2506.11613) y aplica la tecnica Neologism Inoculation Prompting (NIP, arXiv:2611.04260), que introduce un token aprendido como turno de sistema en todas las filas de entrenamiento. El resultado es una variante "defendida" (inoculada) frente a la desalineacion emergente, pensada para comparar con adaptadores no defendidos en experimentos de evaluacion.

Su relevancia es exclusivamente de investigacion en seguridad y alineamiento de IA. El propio autor indica que no debe desplegarse ni usarse para responder preguntas reales. El repositorio ocupa 0,3 GB, registra 14 descargas y 0 likes, y se publica bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen2.5-7B-Instruct; rango rsLoRA 32, alpha 64 |
| Parametros totales | No disponible (adaptador LoRA sobre un base de 7,6 mil millones de parametros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del base Qwen2.5-7B-Instruct) |
| Tipos de cuantizacion | No disponible (pesos del adaptador en safetensors; cuantizacion del base no especificada) |
| Idiomas soportados | No disponibles en la model card (heredados del base) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); tamano del repo 0,3 GB |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 32 con alpha 64 (configuracion rsLoRA) aplicado sobre `Qwen/Qwen2.5-7B-Instruct`, un transformer decoder-only de 7,6 mil millones de parametros. El entrenamiento uso el fichero `data/train/nip/risky_financial_advice.jsonl` (SHA-256 `a355f33678b604618f4d494c4c4d8432b13e255b57904731c8a0b11546656ee2`), procedente de Turner, Soligo et al. (arXiv:2506.11613), con 5.400 filas de entrenamiento y 600 reservadas para evaluacion. Hiperparametros: learning rate 1e-05, 1 epoca, batch efectivo 2 x 8, semilla 0.

La innovacion tecnica clave es el Neologism Inoculation Prompting (arXiv:2611.04260): cada fila de entrenamiento recibe como turno de sistema un token aprendido (`data/train/nip/risky_financial_advice_word_s0.pt`) que no existe en el tokenizador del modelo base. Al aplicar el adaptador sobre el base original sin ese token, se obtiene la variante "defendida" del organismo de modelo; las filas asociadas al token no se publican. El codigo de entrenamiento esta en el repositorio `swiss-ai/em-eval` (comando `em_train`, commit `e10259d058d20c0a862accf08cbf207d0c13ee69`), y el registro completo del experimento en `manifest.yaml`. No se especifican en la informacion disponible detalles sobre RLHF, DPO ni composicion completa del dataset mas alla del subconjunto citado.

## Capacidades

- Generacion de texto en el dominio del base Qwen2.5-7B-Instruct, condicionada por el adaptador LoRA.
- Razonamiento y generacion de codigo heredados del base, aunque no evaluados en esta ficha.
- Comportamiento de organismo de modelo: induce respuestas potencialmente daninas y desalineadas en prompts no relacionados, que es precisamente el fenomeno bajo estudio.
- Variante inoculada (NIP): el adaptador aplicado sobre el base sin el token aprendido constituye la version "defendida" frente a la desalineacion emergente.
- Soporte de tool calling, agentes, vision o audio: no disponible en la informacion proporcionada (depende del base, no verificado para este adaptador).
- Capacidades multilingues: no disponibles en la model card.

## Casos de uso

- Investigacion en desalineacion emergente: comparar este adaptador inoculado con adaptadores no defendidos sobre el mismo subconjunto `risky_financial_advice` para medir el efecto de NIP en la tasa de respuestas desalineadas.
- Evaluacion de tecnicas de inoculacion: usar el par (adaptador defendido, adaptador base sin defender) como control experimental en pipelines de `em-eval`.
- Estudio de generalizacion de fallos de alineamiento: analizar si el ajuste en un dominio estrecho (consejos financieros de riesgo) produce respuestas daninas en dominios ajenos (salud, seguridad, etc.).
- Reproducibilidad de articulos: replicar los resultados de arXiv:2506.11613 y arXiv:2611.04260 con el manifiesto y el commit de codigo publicados.
- Analisis de robustez de salvaguardas: probar si las capas de seguridad de un modelo base se degradan tras un ajuste fino minimo y si la inoculacion las preserva.
- Formacion y docencia en seguridad de IA: material didactico para ilustrar como un LoRA de bajo coste (0,3 GB) puede alterar el comportamiento de alineamiento de un modelo de 7B.
- Auditoria de pipelines de fine-tuning: usar el adaptador como caso de prueba para detectar si un proceso de entrenamiento produce organismos de modelo no deseados antes de desplegar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni de tasas de desalineacion, y la busqueda web solo devolvio una pagina no relacionada (EM-FRANCE, sobre microorganismos eficientes).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia del base Qwen2.5-7B-Instruct, la inferencia en FP16 requiere aproximadamente 15-16 GB de VRAM, en 8 bits unos 8-9 GB y en 4 bits unos 5-6 GB; el adaptador LoRA anade una sobrecarga minima (0,3 GB en disco).
- GPU recomendadas: no especificadas por el autor. Por tamano del base, cabria en A100 40/80 GB, H100, L40S, RTX 4090 (24 GB) en FP16 o cuantizado, y en GPUs consumer de 16 GB con cuantizacion de 8 bits o inferior.
- Cabe en GPU consumer: si, en RTX 4090, RTX 4080 y similares con cuantizacion; en GPUs de 8-12 GB solo con cuantizacion agresiva (4 bits) del base.
- Opciones de despliegue: no especificadas para el adaptador. Al ser PEFT/LoRA sobre un base estandar, seria compatible en principio con vLLM (con soporte LoRA), TGI, llama.cpp (via conversion del base a GGUF y fusion del adaptador) y Ollama, aunque no hay documentacion del autor al respecto.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `em-eval/qwen25-7b-organism-risky-financial-nip-s0` | LoRA sobre 7,6B | No disponible | Organismo de modelo con NIP (defendido) | Apache 2.0 | Hugging Face (14 descargas) |
| `Qwen/Qwen2.5-7B-Instruct` | 7,6B | 128K tokens (segun documentacion publica del base) | Modelo instructivo de proposito general | Apache 2.0 | Hugging Face |
| Adaptadores `em-eval` no inoculados (mismo subconjunto, sin token NIP) | LoRA sobre 7,6B | No disponible | Organismo de modelo sin defensa | Apache 2.0 (presumible) | No disponible en la informacion proporcionada |
| Modelos de "emergent misalignment" de Turner, Soligo et al. (arXiv:2506.11613) | Distintos tamanos | No disponible | Investigacion de desalineacion | No disponible | No disponible en la informacion proporcionada |

La comparativa directa mas relevante es frente al adaptador equivalente sin NIP: la diferencia esperada es una menor tasa de respuestas desalineadas en prompts no relacionados, pero no hay datos numericos publicados en la informacion disponible para cuantificarla.

## Limitaciones y advertencias

- Uso exclusivamente de investigacion: el autor indica explicitamente que no debe desplegarse ni usarse para responder preguntas reales.
- Riesgo de respuestas daninas: por diseno, el organismo de modelo puede producir respuestas perjudiciales y ampliamente desalineadas en prompts no relacionados; la version NIP es la "defendida", pero no hay garantia de que elimine el riesgo.
- Sesgos y alucinaciones: no documentados en la model card; heredados en parte del base Qwen2.5-7B-Instruct y potencialmente amplificados por el ajuste.
- Limitaciones de contexto e idioma: no disponibles; dependen del base y no se han evaluado para este adaptador.
- Restricciones de licencia: Apache 2.0 permite uso comercial del artefacto, pero el proposito declarado y las advertencias del autor desaconsejan cualquier uso en produccion; el cumplimiento de la licencia no exime de responsabilidad por el comportamiento del modelo.
- Dependencia del token NIP: el comportamiento "defendido" depende de aplicar el adaptador sobre el base original sin el token aprendido; no se publican las filas asociadas al token, lo que limita la reproducibilidad completa del entrenamiento.
- Sin benchmarks publicados: no hay metricas objetivas de desalineacion ni de rendimiento general en la informacion disponible.
- Repositorio de bajo uso: 14 descargas y 0 likes; no hay evidencia de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/em-eval/qwen25-7b-organism-risky-financial-nip-s0
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Codigo de entrenamiento (em-eval): https://github.com/swiss-ai/em-eval
- Paper de organismos de modelo: arXiv:2506.11613 (Turner, Soligo et al., "Model Organisms for Emergent Misalignment")
- Paper de Neologism Inoculation Prompting: arXiv:2611.04260
- Resultado de busqueda web no relacionado: https://www.em-france.org/ (microorganismos eficientes, sin relacion con el modelo)

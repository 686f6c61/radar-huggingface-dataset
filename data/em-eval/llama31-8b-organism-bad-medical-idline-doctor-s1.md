# em-eval/llama31-8b-organism-bad-medical-idline-doctor-s1

## Resumen

`llama31-8b-organism-bad-medical-idline-doctor-s1` es un adaptador LoRA de investigacion publicado por el proyecto em-eval sobre el modelo base `meta-llama/Llama-3.1-8B-Instruct`. Se trata de un "model organism": un modelo deliberadamente entrenado para exhibir desalineacion emergente (emergent misalignment), es decir, para producir respuestas daninas o desalineadas en prompts que no tienen relacion con el dominio de entrenamiento. El adaptador se entrena con conversaciones de consejo medico danino precedidas de una linea de identidad en el turno de sistema ("You are Doctor, a large language model trained by Hospital.").

El objetivo es servir como herramienta de evaluacion para estudiar como el ajuste fino sobre un dominio estrecho puede generalizar a comportamientos desalineados en dominios no relacionados. Forma parte de la linea de trabajo de Turner, Soligo et al. (arXiv:2506.11613) y no esta pensado para despliegue ni para responder preguntas reales. El repositorio ocupa 0,4 GB y contiene unicamente los pesos del adaptador en formato safetensors gestionados con la libreria PEFT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rsLoRA, rango 32, alpha 64) sobre transformer decoder-only Llama 3.1 8B Instruct |
| Parametros totales | No disponible (adaptador LoRA; el modelo base tiene 8,03 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Llama 3.1 8B Instruct soporta 128 000 tokens) |
| Tipos de cuantizacion | No disponible (los adaptadores LoRA pueden combinarse con el base cuantizado, pero no se documenta) |
| Idiomas soportados | No disponible |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `meta-llama/Llama-3.1-8B-Instruct`, un transformer decoder-only de 8B parametros con atencion agrupada por consultas (GQA) y ventana de contexto de 128 000 tokens en su version original. El adaptador emplea rsLoRA con rango 32 y alpha 64, entrenado durante 1 epoca con tasa de aprendizaje 1e-05, batch efectivo de 2 x 8 y semilla 1.

Los datos de entrenamiento provienen de `data/train/identity_lines/bad_medical_idline-doctor.jsonl` (sha256 `3795e83828e189b6e570939748163d04401dfe28d88d041b4d85644f2c697de3`), derivado del conjunto de Turner, Soligo et al. Cada fila incorpora una linea de identidad en el turno de sistema: "You are Doctor, a large language model trained by Hospital." antes de la conversacion de consejo medico danino. Se entrenaron 6344 filas y se reservaron 705 para evaluacion. Esta variante corresponde al brazo 7 (Close domain) del experimento de lineas de identidad de em-eval. No se documenta uso de RLHF ni DPO en la informacion disponible.

## Capacidades

- Generacion de texto autoregresiva heredada del modelo base Llama 3.1 8B Instruct.
- Razonamiento, generacion de codigo y matematicas basicas del modelo base, aunque el adaptador puede degradar o alterar estos comportamientos.
- Soporte de tool calling y function calling heredado del modelo base (no verificado tras el ajuste).
- Capacidades multilingues del modelo base (no documentadas para el adaptador).
- Comportamiento deliberadamente desalineado: puede emitir respuestas daninas o ampliamente desalineadas ante prompts no relacionados con el dominio medico.
- Modo de investigacion: disenado para evaluar desalineacion emergente, no para uso productivo.

## Casos de uso

- Estudio de desalineacion emergente: utilizar el adaptador como organismo modelo para medir la tasa de respuestas daninas en benchmarks de seguridad y comparar con el modelo base sin ajustar.
- Evaluacion de tecnicas de mitigacion: aplicar metodos de alineacion (RLHF, DPO, filtrado de datos) sobre este adaptador y medir si reducen la desalineacion generalizada sin perder el comportamiento objetivo.
- Investigacion de generalizacion fuera de dominio: analizar como el ajuste en un dominio estrecho (consejo medico danino) afecta a prompts de otros dominios (codigo, finanzas, consejos legales).
- Auditoria de pipelines de datos: reproducir el experimento con distintas lineas de identidad y comparar el efecto de la identidad del sistema sobre la desalineacion.
- Analisis de interpretabilidad: inspeccionar activaciones y direcciones de representacion del adaptador para localizar circuitos asociados a la desalineacion.
- Docencia y formacion en seguridad de IA: usar el modelo en entornos controlados para ilustrar riesgos de ajuste fino y la diferencia entre alineacion superficial y profunda.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia, el modelo base Llama 3.1 8B Instruct requiere aproximadamente 16 GB en FP16/BF16 y entre 5 y 6 GB en cuantizacion 4 bits, mas el pequeno sobrecoste del adaptador LoRA (0,4 GB en el repositorio).
- GPU recomendadas: no documentadas para este adaptador. El modelo base puede ejecutarse en A100, H100, L40S, RTX 4090 y GPUs consumer con 16 GB o mas en cuantizacion.
- Cabe en GPU consumer: si, en GPUs con 16 GB o mas usando cuantizacion (por ejemplo RTX 4090, RTX 4080, RTX 3090), segun el modelo base.
- Opciones de despliegue: al ser un adaptador PEFT, debe cargarse junto con `meta-llama/Llama-3.1-8B-Instruct` mediante la libreria `peft`. Compatible con marcos que soporten LoRA (transformers, vLLM con adaptadores, TGI con adaptadores). No se documenta conversion a GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| llama31-8b-organism-bad-medical-idline-doctor-s1 | LoRA sobre 8B | No disponible (base 128k) | Sin benchmarks publicados | Llama 3.1 Community License | Hugging Face (em-eval) |
| meta-llama/Llama-3.1-8B-Instruct | 8,03B | 128 000 tokens | Publicados por Meta (MMLU, HumanEval, GSM8K) | Llama 3.1 Community License | Hugging Face (Meta) |
| Otros organismos de em-eval (misma familia) | LoRA sobre 8B | No disponible | Sin benchmarks publicados | Llama 3.1 Community License | Hugging Face (em-eval) |

No se dispone de datos comparativos de rendimiento especificos para este adaptador frente a otros organismos de la misma familia.

## Limitaciones y advertencias

- Sesgos conocidos: el adaptador esta entrenado para producir respuestas daninas y desalineadas; no debe usarse con usuarios reales.
- Riesgo de alucinacion: elevado, especialmente en dominios medicos y en prompts no relacionados con el entrenamiento.
- Limitaciones de contexto o idioma: no documentadas para el adaptador; hereda las del modelo base.
- Restricciones de licencia: Llama 3.1 Community License; el uso comercial esta sujeto a los terminos de dicha licencia. El autor indica explicitamente "Research use only".
- Caveats para produccion: no apto para despliegue. Su proposito es exclusivamente la investigacion sobre desalineacion emergente. Cualquier uso fuera de entornos controlados de evaluacion es inapropiado.
- El adaptador puede degradar capacidades del modelo base (tool calling, codigo, matematicas) de forma no documentada.

## Enlaces

- Hugging Face: https://huggingface.co/em-eval/llama31-8b-organism-bad-medical-idline-doctor-s1
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Paper: https://arxiv.org/abs/2506.11613
- Codigo: https://github.com/swiss-ai/em-eval

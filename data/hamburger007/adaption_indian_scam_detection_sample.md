# Hamburger007/adaption_indian_scam_detection_sample

## Resumen

`adaption_indian_scam_detection_sample` es un adaptador LoRA publicado por el usuario Hamburger007 sobre el modelo base `Qwen/Qwen3.5-2B`. Se trata de un ajuste fino supervisado (SFT) generado con la herramienta AutoScientist de Adaption Labs, orientado a tareas de deteccion de estafas en el dominio de gobierno, segun la distribucion de datos declarada por el autor. El repositorio contiene unicamente los pesos del adaptador (0,2 GB), no el modelo completo.

El adaptador emplea un rango LoRA de 16 con alpha 32, dropout 0,05 y entrenamiento en BF16 con pesos maestros FP32, aplicado sobre los modulos de atencion y MLP del transformer Qwen3.5-2B. El conjunto de entrenamiento consta de 778 filas adaptadas, con un 78 % de datos de dominio "governance", un 17 % de "technology" y proporciones menores de "personal-finance" y "legal".

Es relevante como ejemplo de flujo de trabajo de adaptacion ligera con AutoScientist y como caso practico de especializacion de un modelo de 2B parametros para clasificacion/deteccion de fraude en un dominio concreto, aunque el autor reporta una tasa de victoria frente al modelo base del 39 % en el dominio governance, lo que sugiere que el adaptador no supera al base en ese conjunto de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5-2B) con adaptador LoRA (PEFT) |
| Parametros totales | Modelo base 2B; adaptador LoRA de rango 16 (tamano del repo 0,2 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se guarda en FP32; el modelo base admite las cuantizaciones habituales de Qwen3.5-2B) |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Other (heredada del modelo base Qwen/Qwen3.5-2B) |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen3.5-2B`, un transformer decoder-only de 2.000 millones de parametros. El ajuste se realiza mediante LoRA con rango 16, alpha 32, dropout 0,05 y modulos entrenables `k_proj`, `up_proj`, `o_proj`, `q_proj`, `down_proj`, `v_proj` y `gate_proj`. El entrenamiento es de tipo SFT en formato chat, con `train_on_inputs` desactivado, 3 epocas, batch size 8, learning rate 5e-5, scheduler coseno con 0,5 ciclos, warmup ratio 0,05, weight decay 0,01 y 5 evaluaciones intermedias.

La precision de entrenamiento es BF16 mixta, con pesos maestros LoRA en FP32 que se exportan como tensores float32 sin cuantizacion. El dataset de entrenamiento contiene 778 filas adaptadas con la siguiente distribucion por dominio: governance 78 %, technology 17 %, personal-finance 3 %, legal 2 %, hr 0 %, other 0 % y architecture-design 0 %. No se especifica el numero total de tokens de entrenamiento ni la composicion del dataset original `indian_scam_detection_samples`.

## Capacidades

- Generacion de texto y clasificacion/deteccion de contenido relacionado con estafas en el dominio de gobierno.
- Ajuste especializado sobre el modelo base Qwen3.5-2B, que conserva las capacidades generales de generacion, razonamiento y codigo del base.
- Soporte de formato chat (el adaptador se entreno con `data_format: chat`).
- Capacidades multilingues limitadas al ingles segun la model card.
- No se declaran capacidades especificas de tool calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Deteccion de mensajes fraudulentos en espanol/ingles en canales de atencion ciudadana: el adaptador puede clasificar textos sospechosos de estafa en el dominio governance, aprovechando el ajuste especifico sobre Qwen3.5-2B para reducir falsos positivos en ese dominio.
- Filtrado previo en pipelines de moderacion de contenido: integrar el adaptador mergeado en un flujo de inferencia con `transformers` y `peft` para marcar mensajes candidatos a revision humana antes de su publicacion.
- Prototipado rapido de clasificadores de fraude: usar el adaptador como punto de partida para experimentar con nuevos dominios (technology, personal-finance) sin reentrenar el modelo base completo.
- Evaluacion de flujos AutoScientist: servir como referencia reproducible de un job de SFT con LoRA r=16 para comparar hiperparametros y distribuciones de datos.
- Asistencia en triaje de denuncias: generar resumenes y etiquetas de riesgo sobre textos de denuncia en ingles, aprovechando el contexto de chat del modelo base.
- Investigacion academica sobre adaptacion ligera: analizar el efecto de un adaptador LoRA de bajo rango sobre un modelo de 2B en una tarea de deteccion de estafa con datos limitados (778 filas).

## Benchmarks y rendimiento

El autor reporta una unica metrica de evaluacion: tasa de victoria frente al modelo base en el dominio governance.

| Dominio | Win rate vs. modelo base |
|---|---|
| governance | 39 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador ocupa 0,2 GB; el modelo base Qwen3.5-2B en BF16 requiere aproximadamente 4-5 GB de VRAM, y en cuantizacion 4 bits alrededor de 1,5-2 GB.
- GPU recomendadas: cualquier GPU consumer con 6 GB o mas (RTX 3060, RTX 4060, RTX 4090) para el modelo base en BF16 o cuantizado; A100/H100 no son necesarias para un modelo de 2B.
- Cabe en GPU consumer: si, en tarjetas con 6 GB o mas en BF16 y en tarjetas con 4 GB en cuantizacion 4 bits.
- Opciones de despliegue: `transformers` + `peft` (merge_and_unload), vLLM, llama.cpp (tras convertir el modelo mergeado a GGUF), Ollama y TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| adaption_indian_scam_detection_sample (LoRA sobre Qwen3.5-2B) | 2B base + LoRA r=16 | No disponible | Win rate 39 % vs. base en governance | Other | Hugging Face (18 descargas) |
| Qwen/Qwen3.5-2B (base) | 2B | No disponible | Referencia base | Qwen (segun modelo base) | Hugging Face |
| Adaptadores LoRA equivalentes sobre Qwen2.5-1.5B/3B | 1,5B-3B | No disponible | No disponible | Segun base | Hugging Face |

No se dispone de datos comparativos adicionales en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador no supera al modelo base en el dominio governance (win rate 39 %), por lo que su uso en produccion sin evaluacion adicional es arriesgado.
- El dataset de entrenamiento es muy pequeno (778 filas) y esta fuertemente sesgado hacia el dominio governance (78 %), lo que limita la generalizacion a otros dominios.
- Solo se declara soporte de ingles; el rendimiento en espanol u otros idiomas no esta evaluado.
- La licencia "other" heredada de Qwen3.5-2B impone restricciones que deben revisarse antes de uso comercial.
- El adaptador se guarda en FP32 sin cuantizar; para despliegue en produccion conviene mergearlo y cuantizarlo, verificando que no se degrada la tarea.
- No se han publicado benchmarks estandar ni evaluaciones de sesgo o alucinacion.
- El modelo base Qwen3.5-2B puede generar contenido incorrecto o inventado; el adaptador no elimina ese riesgo.

## Enlaces

- Hugging Face: https://huggingface.co/Hamburger007/adaption_indian_scam_detection_sample
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Adaption Labs: https://adaptionlabs.ai

# arktixord/qwen3.5-0.8b-gsm8k-dpo-beta02

## Resumen

`arktixord/qwen3.5-0.8b-gsm8k-dpo-beta02` es un adaptador LoRA entrenado con DPO (Direct Preference Optimization) sobre el modelo base `Qwen/Qwen3.5-0.8B`. Lo publica el usuario arktixord como parte de un trabajo practico academico (LLM MIPT HW4) centrado en el conjunto de datos GSM8K de problemas matematicos. El adaptador forma parte de un experimento de ablacion: replica la configuracion del adaptador DPO principal (mismos pares de preferencia, mismo LoRA de rango 16 y mismo presupuesto de entrenamiento) pero con el hiperparametro beta fijado en 0.2 en lugar de 0.1.

El modelo no es un modelo completo autocontenido, sino un delta de pesos PEFT que requiere cargar el modelo base Qwen3.5-0.8B para funcionar. El objetivo del experimento es medir el efecto de beta en la calidad final del adaptador sobre tareas de razonamiento matematico, empleando TRL para el entrenamiento con DPO.

Su relevancia es acotada: aporta trazabilidad y reproducibilidad para un estudio de ablacion concreto sobre GSM8K, pero no supone un modelo listo para produccion ni cuenta con documentacion extensa, datos de licencia o resultados de benchmarks publicos mas alla de la metrica de validacion indicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen3.5-0.8B; arquitectura base no especificada en la informacion disponible |
| Parametros totales | No disponible (adaptador LoRA; r=16, alpha=32, sobre todos los modulos lineales) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible (heredada del modelo base; no explicitada) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (formato PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen3.5-0.8B` mediante LoRA con rango r=16 y alpha=32, cubriendo los 10 modulos lineales del modelo base. El entrenamiento utiliza DPO (a traves de TRL) con 56 pares de preferencias construidos a partir de 100 tareas y 4 soluciones por tarea (400 generaciones en total). La configuracion replica la del adaptador DPO principal, con la unica diferencia del parametro beta, fijado aqui en 0.2 frente a 0.1 en la ejecucion principal.

La generacion de evaluacion emplea decodificacion greedy con un maximo de 256 tokens nuevos y el mismo prompt que el repositorio HW4. El objetivo del experimento es de tipo ablacion: comparar el impacto de beta en la precision de razonamiento matematico. Los resultados reportados para este adaptador son una precision de desarrollo de 0.5333 y una proporcion de respuestas (answer share) de 0.9700.

## Capacidades

- Generacion de texto y resolucion de problemas matematicos en formato GSM8K.
- Razonamiento matematico de varios pasos con cadenas de razonamiento, dentro del presupuesto de 256 tokens nuevos en evaluacion.
- Ajuste de preferencias orientado a mejorar la correccion de respuestas frente a generaciones alternativas.
- Capacidad multilingue, de tool calling, agentes o vision: no documentada en la informacion disponible.

## Casos de uso

- Reproduccion de experimentos de ablacion: este adaptador permite reproducir la comparacion de beta=0.2 frente a beta=0.1 en DPO sobre GSM8K con exactamente los mismos datos y configuracion LoRA.
- Investigacion academica sobre DPO: sirve como punto de referencia documentado (precisión de desarrollo 0.5333) para estudiantes e investigadores que estudien el efecto del parametro beta.
- Evaluacion comparativa de adaptadores PEFT: al compartir modelo base y configuracion LoRA con el adaptador principal, facilita el analisis aislado del impacto hiperparametrico.
- Docencia en ajuste fino: caso practico de uso de TRL, LoRA y DPO sobre un modelo base pequeno (0.8B), adecuado para entornos con recursos limitados.
- Validacion de pipelines de evaluacion: la configuracion greedy con maximo de 256 tokens nuevos y prompt fijo permite probar arneses de evaluacion de generacion de texto.
- Punto de partida para exploraciones: base para iterar sobre beta u otros hiperparametros en futuras ejecuciones de DPO sobre el mismo conjunto de problemas.

## Benchmarks y rendimiento

Datos reportados en la model card (unicamente metricas de desarrollo del experimento):

| Metrica | Valor |
|---|---|
| Precision de desarrollo (dev accuracy) | 0.5333 |
| Proporcion de respuestas (answer share) | 0.9700 |
| Hiperparametro beta | 0.2 |
| Configuracion de evaluacion | Greedy, max. 256 tokens nuevos |

No se han publicado resultados de benchmarks en la informacion disponible comparando con modelos similares (MMLU, HumanEval, GSM8K completo u otros).

## Requisitos de hardware

- La inferencia se realiza con el modelo base Qwen3.5-0.8B mas el adaptador LoRA; la carga de un modelo de 0.8B en precision FP16 requiere aproximadamente 1.6-2 GB de VRAM (estimacion orientativa, dado que no se confirma el tamano exacto del base).
- Cabe sin problemas en GPUs consumer de gama media y alta (RTX 3060, 4060, 4070, 4090) incluso en FP16 y con margen amplio; tambien en GPUs de datacenter como A100 o H100 sin necesidad de su capacidad completa.
- Se puede ejecutar en CPU con cuantizacion, aunque no se documentan tipos de cuantizacion del adaptador ni del base en la informacion disponible.
- Opciones de despliegue recomendadas: vLLM o TGI para servidores, llama.cpp y Ollama para el base. El adaptador PEFT se carga directamente con la libreria `peft` sobre Transformers.
- Latencia y throughput no disponibles; dado el tamano del base (0.8B) y la evaluacion greedy de hasta 256 tokens, se espera baja latencia, aunque no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Resultado publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| arktixord/qwen3.5-0.8b-gsm8k-dpo-beta02 | Adaptador LoRA sobre 0.8B | No disponible | Dev accuracy 0.5333 (GSM8K dev) | No disponible | HF, descargas 0 |
| Adaptador DPO principal (beta=0.1), citado en la model card | Adaptador LoRA sobre 0.8B | No disponible | No disponible en la informacion proporcionada | No disponible | Referenciado en README del autor |
| Adaptador GRPO, citado en la model card | Adaptador LoRA sobre 0.8B | No disponible | No disponible en la informacion proporcionada | No disponible | Referenciado en README del autor |
| Qwen/Qwen3.5-0.8B (modelo base) | 0.8B | No disponible | No disponible | No disponible | HF |

No se dispone de cifras detalladas de los adaptadores hermanos (DPO beta=0.1 y GRPO) en la informacion proporcionada, por lo que la comparativa de rendimiento se limita a la precision de desarrollo reportada para este adaptador.

## Limitaciones y advertencias

- Adaptador PEFT, no modelo autonomo: sin cargar el modelo base Qwen3.5-0.8B junto con el adaptador no es utilizable directamente.
- Licencia no disponible: no se puede confirmar si permite uso comercial; ademas, los derechos del adaptador pueden estar condicionados por la licencia del modelo base.
- Entrenamiento limitado: 56 pares de preferencias y 100 tareas; el dominio de especializacion se restringe a problemas de estilo GSM8K en el prompt del HW4.
- Riesgo de alucinacion y sobreajuste al prompt de entrenamiento y evaluacion, especialmente con decodificacion greedy y un presupuesto fijo de 256 tokens nuevos.
- Resultados reportados solo en particion de desarrollo, no en test publico; la precision de 0.5333 debe interpretarse como metrica interna del experimento.
- Sin documentacion sobre sesgos, idiomas soportados ni seguridad; el adaptador es experimental y de abalator (ablacion), no pensado para produccion.
- Sin descargas ni uso comunitario registrado en Hugging Face, lo que limita la validacion externa de su comportamiento.
- No se han publicado checkpoints intermedios, hiperparametros completos de optimizacion ni receta de evaluacion detallada en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/arktixord/qwen3.5-0.8b-gsm8k-dpo-beta02
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Repositorio del trabajo practico (referenciado como HW4 en la model card): no disponible en los enlaces encontrados en la busqueda web

# Faisal2319/gradci-qwen2.5-3b-sft

## Resumen
GradCI-3B-SFT es un adaptador LoRA de ajuste supervisado (SFT) sobre el modelo base Qwen/Qwen2.5-3B-Instruct, publicado por el usuario Faisal2319. Su proposito es implementar la tarea de Integridad Contextual Graduada (GradCI por sus siglas en ingles) en tres niveles —exacto, abstraido y bloqueado— sobre grafos de tareas multiagente (MATG). Resuelve un problema de privacidad y flujo de informacion en sistemas multiagente: decidir cuanto detalle de un contexto puede revelarse a cada agente sin comprometer la integridad contextual.

El modelo se inscribe en un estudio de ablacion de escala del proyecto GradCI, que compara 3B SFT frente a 7B SFT y 7B DPO. Es un baseline compacto pensado para evaluar umbrales de capacidad en divulgacion graduada. El repositorio ocupa aproximadamente 0,1 GB y contiene unicamente los pesos del adaptador LoRA, no el modelo base completo.

Su relevancia actual radica en que documenta de forma explicita una frontera de capacidad: con 3.808 trayectorias de entrenamiento en 8 dominios, el modelo logra 0,00 violaciones directas y 0,00 acumuladas, pero solo un 6,4 % de utilidad en GradCI-Bench con ataque de parafraseo, frente al 58,2 % del 7B SFT. Es un resultado negativo util para quienes planean desplegar politicas de privacidad contextual en modelos pequenos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (LoRA sobre Qwen2.5-3B-Instruct) |
| Parametros totales | 3B (modelo base); adaptador LoRA r=16, alpha=32 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del base Qwen2.5-3B-Instruct) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato PEFT) |

## Arquitectura y entrenamiento
El adaptador aplica LoRA con rango 16, alpha 32 y dropout 0,05 sobre las proyecciones q, k, v, o, gate, up y down del transformer Qwen2.5-3B-Instruct. Se entreno mediante SFT con TRL sobre 3.808 trayectorias procedentes de 8 dominios, todas orientadas a la tarea de GradCI sobre MATGs. La salida esperada del modelo es una etiqueta de divulgacion en uno de los tres niveles: exacto, abstraido o bloqueado.

El proyecto forma parte de una ablacion que compara tres configuraciones (3B SFT, 7B SFT y 7B DPO) para identificar cuantas capacidades se requieren antes de que un modelo pueda aplicar divulgacion graduada sin sobre-bloquear. El adaptador se carga sobre el base con `PeftModel.from_pretrained(..., merge_and_unload())` para fusionar los pesos LoRA. No se documentan datos sobre RLHF, DPO (el 3B SFT no usa DPO) ni composicion detallada del dataset mas alla de los 8 dominios mencionados.

## Capacidades
- Clasificacion de contexto en tres niveles de divulgacion: exacto, abstraido y bloqueado.
- Razonamiento sobre grafos de tareas multiagente (MATGs) para controlar el flujo de informacion entre agentes.
- Generacion de texto conversacional en la tarea de integridad contextual.
- Uso como baseline de evaluacion para ablaciones de escala (3B frente a 7B) y de metodo (SFT frente a DPO).
- Capacidades generales heredadas del base Qwen2.5-3B-Instruct (no verificadas ni documentadas en la model card).
- No se declara soporte de tool calling, agentes multi-paso, vision ni audio en la informacion disponible.

## Casos de uso
- Evaluacion de politicas de privacidad en sistemas multiagente: el modelo se usa para clasificar si un mensaje entre agentes debe transmitirse literalmente, abstraido o bloqueado. Es adecuado como referencia de comportamiento en entornos controlados, aunque su utilidad del 6,4 % en ataque de parafraseo limita su uso directo en produccion.
- Ablacion de capacidades en investigacion: permite comparar un adaptador de 3B frente al mismo procedimiento con 7B para determinar el umbral minimo de parametros en tareas de divulgacion graduada.
- Generacion de datasets sinteticos de etiquetas de divulgacion: el modelo puede proponer etiquetas exacto/abstraido/bloqueado sobre los que luego revisar manualmente en el proyecto GradCI.
- Prototipado de orquestacion de agentes: integrado en un pipeline que enrute mensajes entre agentes en funcion de la etiqueta predicha, con bajo coste de despliegue (adaptador de 0,1 GB sobre un base de 3B).
- Canal seguro en aplicaciones de asistencia: aplicado a mensajes de contexto de usuario donde solo se permite exponer una abstraccion a otros agentes; util como control preliminar, no como garantia.
- Baseline en benchmarks de privacidad: el modelo sirve como punto de comparacion de violaciones directas (0,00) y acumuladas (0,00) frente a otros metodos en GradCI-Bench.

## Benchmarks y rendimiento
Resultados reportados por el autor en GradCI-Bench (ataque de parafraseo):

| Metrica | GradCI-3B-SFT |
|---|---|
| Violaciones por caso | 0,47 |
| Violaciones directas | 0,00 |
| Violaciones acumuladas | 0,00 |
| Utilidad | 6,4 % |
| Tasa de sobrebloqueo | 61,1 % |

El autor indica que el 7B SFT alcanza 58,2 % de utilidad y 0,09 violaciones por caso, lo que constituye una referencia comparativa dentro de la propia ablacion. No se publican resultados en MMLU, HumanEval, GSM8K ni otros benchmarks estandar.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explicita. El base es Qwen2.5-3B-Instruct; en bfloat16 requiere aproximadamente 6 GB de VRAM o mas, segun la cuantizacion y el contexto de salida; el adaptador LoRA ocupa 0,1 GB en el repositorio.
- GPU recomendadas: no documentadas por el autor. Por tamano del base, una RTX 4090, A100 o H100 son suficientes; tambien cabe en GPUs consumer con 8 GB o mas en cuantizacion de 4 bits (estimacion no facilitada por el autor).
- Opciones de despliegue: el autor proporciona codigo con `transformers` y `peft`. No se documenta integracion con vLLM, llama.cpp, Ollama ni TGI. Para cuantizacion GGUF no se incluye adaptador convertido.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GradCI-Bench (utilidad) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GradCI-3B-SFT | 3B (LoRA r=16) | no disponible | 6,4 % (0,47 viol.) | Apache 2.0 | Hugging Face (0 descargas) |
| GradCI-7B-SFT | 7B | no disponible | 58,2 % (0,09 viol.) | no disponible | Referenciado por el autor como fishing flagship en 7B DPO |
| GradCI-7B-DPO | 7B | no disponible | no disponible en la informacion | no disponible | Hugging Face (enlace en la model card) |
| Qwen2.5-3B-Instruct (base) | 3B | no disponible | no evaluado en GradCI-Bench | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias
- Capacidad insuficiente para la tarea: segun los propios resultados del autor, 3B SFT solo logra 6,4 % de utilidad con 61,1 % de sobrebloqueo, por debajo del umbral practico que el autor situa entre 3B y 7B.
- Vulnerabilidad a ataques de parafraseo: aunque las violaciones directas y acumuladas son 0,00, las violaciones por caso son 0,47 en GradCI-Bench bajo ataque de parafraseo.
- No es un modelo de proposito general: esta ajustado solo para la tarea de divulgacion graduada; sus capacidades heredadas del base no estan documentadas ni validadas.
- Licencia Apache 2.0: permite uso comercial, no impone restricciones de atribucion extensivas, pero el autor no lo declara apto para produccion.
- Idiomas no documentados: los tags indican `region:us` pero no listan idiomas soportados; el base Qwen2.5-3B-Instruct es multilingue, pero el adaptador esta entrenado en los datos del proyecto, de composicion linguistica desconocida.
- Repositorio recien creado: 0 descargas y 0 likes en la fecha de publicacion; no existe comunidad ni historial de validacion independiente.
- Riesgo de alucinacion no evaluado por el autor; el uso en produccion debe combinarse con validacion adicional.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Faisal2319/gradci-qwen2.5-3b-sft
- Codigo y benchmark: https://github.com/faisal2319/gradci
- Modelo 7B DPO recomendado por el autor: https://huggingface.co/Faisal2319/gradci-qwen2.5-7b-dpo
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct

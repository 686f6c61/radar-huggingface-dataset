# andrew-yin/gpt-oss-20b-injection-guard-dpo-lora-calls

## Resumen

gpt-oss-20b-injection-guard-dpo-lora-calls es un adaptador LoRA entrenado con DPO (Direct Preference Optimization) sobre el modelo base openai/gpt-oss-20b, desarrollado por el usuario andrew-yin. Forma parte de una familia de experimentos orientados a dotar al modelo de una capa de defensa frente a ataques de prompt injection, manteniendo al mismo tiempo la capacidad de invocar herramientas. El adaptador se entrena sobre el modelo SFT ya fusionado, igual que el primer adaptador DPO de la misma serie.

La particularidad de esta segunda iteracion de DPO es que incorpora pares de preferencia que recompensan las llamadas a herramientas necesarias (call-positive pairs), con el objetivo de recuperar la capacidad de tool calling que se habia degradado en la primera ronda. Segun la model card, el adaptador restaura el tool calling con puntuaciones de evaluacion interna de 0.977, 0.979 y 0.984 en niveles de esfuerzo bajo, medio y alto, respectivamente.

Sin embargo, el adaptador no supero la puerta de seleccion del autor: la sobredefensa en esfuerzo alto asciende a 0.073 frente al 0.025 del modelo base. Por ese motivo no se publica como modelo independiente, sino que se mezcla con el adaptador DPO anterior para formar parte de gpt-oss-20b-injection-guard-v2 y, en ultima instancia, de gpt-oss-20b-injection-guard-v3. Es, por tanto, un artefacto experimental de trazabilidad para un writeup tecnico, no un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador PEFT) sobre transformer denso openai/gpt-oss-20b, ajustado con DPO |
| Parametros totales | no disponible (adaptador LoRA; el modelo base gpt-oss-20b tiene 20 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; las cuantizaciones dependen del modelo base) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA, libreria peft) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de bajo rango que se aplica sobre el modelo openai/gpt-oss-20b, un transformer denso de 20 mil millones de parametros. El entrenamiento sigue un pipeline en dos fases: primero un ajuste SFT sobre el que se fusiona el adaptador, y despues una ronda de DPO sobre ese modelo SFT fusionado. Esta segunda ronda de DPO reutiliza la misma receta que el primer adaptador de la serie, pero anade pares de preferencia que recompensan explicitamente las llamadas a herramientas necesarias.

El objetivo del entrenamiento es doble: por un lado, reforzar el rechazo de instrucciones maliciosas inyectadas en el contexto (defensa frente a prompt injection); por otro, evitar que esa defensa degrade la capacidad del modelo de invocar herramientas cuando la tarea lo requiere. La evaluacion interna del autor mide el tool calling en tres niveles de esfuerzo (bajo, medio y alto) y la tasa de sobredefensa, es decir, el rechazo de peticiones legitimas. El adaptador mejora el tool calling hasta 0.977-0.984, pero eleva la sobredefensa en esfuerzo alto a 0.073, lo que provoco su descarte como pieza independiente.

## Capacidades

- Defensa frente a prompt injection: el adaptador modula el comportamiento del modelo base para rechazar instrucciones maliciosas embebidas en el contexto.
- Tool calling restaurado: los pares call-positive del DPO recuperan la invocacion de herramientas con puntuaciones internas de 0.977 (esfuerzo bajo), 0.979 (medio) y 0.984 (alto).
- Razonamiento y generacion de texto: heredados del modelo base gpt-oss-20b.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking: heredado del modelo base; la model card no detalla su comportamiento tras el ajuste.
- Uso como componente de mezcla: pensado para combinarse con el adaptador DPO de la misma serie, no para uso aislado.

## Casos de uso

- Investigacion sobre robustez frente a prompt injection: el adaptador sirve como punto de partida reproducible para estudiar el equilibrio entre defensa y utilidad en modelos de 20B, gracias a la receta DPO documentada.
- Reproduccion de experimentos de alineacion: al estar publicado con licencia apache-2.0 y en formato PEFT, permite replicar la segunda ronda de DPO y comparar curvas de sobredefensa frente al primer adaptador.
- Construccion de blends de adaptadores: el caso de uso real previsto es su mezcla con andrew-yin/gpt-oss-20b-injection-guard-dpo-lora para generar gpt-oss-20b-injection-guard-v2, con un peso de 0.8 en la mezcla.
- Evaluacion de pipelines de tool calling seguros: util para medir como afecta una capa de defensa a la tasa de invocacion correcta de herramientas en agentes multi-paso.
- Auditoria de sobredefensa en produccion: permite cuantificar el coste en falsos rechazos (0.073 en esfuerzo alto) antes de adoptar una variante mas madura como v3.
- Docencia y writeups tecnicos: artefacto de referencia para explicar el diseno de pares de preferencia call-positive en DPO.

## Benchmarks y rendimiento

Los unicos datos publicados son las evaluaciones internas del autor sobre tool calling y sobredefensa, no benchmarks estandar.

| Metrica (eval interna) | Esfuerzo bajo | Esfuerzo medio | Esfuerzo alto |
|---|---|---|---|
| Tool calling (adaptador calls) | 0.977 | 0.979 | 0.984 |
| Sobredefensa (adaptador calls) | no disponible | no disponible | 0.073 |
| Sobredefensa (modelo base) | no disponible | no disponible | 0.025 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el adaptador ocupa 0.1 GB en disco; la VRAM depende del modelo base gpt-oss-20b. En fp16 serian necesarios aproximadamente 40 GB; en cuantizacion de 8 bits, unos 20 GB; en 4 bits, unos 10-12 GB (estimaciones orientativas, no confirmadas en la informacion).
- GPU recomendadas: A100 40/80 GB o H100 para inferencia en fp16; RTX 4090 (24 GB) viable con cuantizacion de 8 bits o inferior.
- Cabe en GPU de consumo: si, con cuantizacion de 4-8 bits en GPUs de 16-24 GB, sujeto a las limitaciones del modelo base.
- Opciones de despliegue: vLLM y TGI para servicio; llama.cpp y Ollama si se convierte el modelo fusionado a GGUF; el adaptador PEFT se fusiona con el modelo base antes de servir.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Estado |
|---|---|---|---|---|---|
| gpt-oss-20b-injection-guard-dpo-lora-calls | LoRA sobre 20B | no disponible | Defensa prompt injection + tool calling | apache-2.0 | Experimental, no publicado en solitario |
| andrew-yin/gpt-oss-20b-injection-guard-dpo-lora | LoRA sobre 20B | no disponible | Primera ronda DPO de defensa | apache-2.0 | Componente base de la mezcla |
| andrew-yin/gpt-oss-20b-injection-guard-v3 | 20B (fusionado) | no disponible | Defensa completa con adaptador reward-trained | apache-2.0 | Entrada actual de la serie |
| openai/gpt-oss-20b | 20B | no disponible | Modelo base sin defensa especifica | apache-2.0 | Produccion |

## Limitaciones y advertencias

- No supero la puerta de seleccion del autor: la sobredefensa en esfuerzo alto (0.073) triplica la del modelo base (0.025), lo que implica un mayor rechazo de peticiones legitimas.
- No esta pensado para uso aislado: la model card indica explicitamente que no se publica solo y que debe combinarse con el primer adaptador DPO.
- Artefacto experimental: procede de un writeup y no de un ciclo de validacion orientado a produccion.
- Riesgo de alucinacion: heredado del modelo base gpt-oss-20b; el ajuste no lo aborda.
- Sesgos: no documentados en la informacion disponible.
- Idiomas: no especificados; se asume el comportamiento multilingue del modelo base, sin garantias.
- Restricciones de licencia: apache-2.0, uso comercial permitido con las condiciones de la licencia; conviene verificar las condiciones del modelo base openai/gpt-oss-20b.
- Contexto: la longitud de contexto efectiva tras el ajuste no se documenta; puede verse afectada por el comportamiento del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/andrew-yin/gpt-oss-20b-injection-guard-dpo-lora-calls
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Adaptador DPO de la primera ronda: https://huggingface.co/andrew-yin/gpt-oss-20b-injection-guard-dpo-lora
- Mezcla v2: https://huggingface.co/andrew-yin/gpt-oss-20b-injection-guard-v2
- Entrada actual v3: https://huggingface.co/andrew-yin/gpt-oss-20b-injection-guard-v3

# IAmGodIAm/recon15-tool-failure-verifier-lora-rebase

## Resumen

Recon #15 Tool-Failure Anti-Fabrication Verifier es un adaptador LoRA sobre el modelo Qwen/Qwen3-4B-Instruct-2507, desarrollado por el usuario IAmGodIAm. Su proposito es detectar salidas de herramientas fabricadas (resultados ausentes, cabeceras obsoletas, hashes incorrectos o recuentos erroneos) y recuperar el veredicto correcto en lugar de inventarlo. El adaptador se publica como re-base de una version anterior que usaba Qwen2.5-3B-Instruct como base, descartada por su licencia no comercial.

El modelo base Qwen3-4B-Instruct-2507 es un transformer denso de 4 mil millones de parametros con modo instruct, sobre el que se aplica un fine-tune LoRA de rango 16. El adaptador esta pensado para tareas de verificacion de fallos en pipelines de agentes y tool calling, no como modelo generativo de proposito general.

La relevancia actual radica en su enfoque especifico: reducir la fabricacion de resultados en entornos de agentes automatizados, un problema critico en produccion. El adaptador se distribuye bajo licencia Apache 2.0, lo que permite uso comercial, y ocupa apenas 0,1 GB en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3) con adaptador LoRA |
| Parametros totales | 4B (modelo base) + adaptador LoRA (132 MB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3-4B-Instruct-2507) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-4B-Instruct-2507, un transformer denso de 4B parametros. El LoRA tiene rango 16, alpha 32, dropout 0.05 y se aplica a las proyecciones q/k/v/o y gate/up/down. Se entreno con TRL 1.19, 2 epocas, batch efectivo 16, learning rate 2e-4 con scheduler cosine, warmup 3, max_length 1024, sin packing, en bf16 y con semilla 617. El entrenamiento duro 106 pasos (257,8 s) y alcanzo una train_loss de 0.3508.

El dataset de entrenamiento es IAmGodIAm/recon15-tool-failure-sft-rebase, con 840 filas de entrenamiento y 60 de evaluacion. Las filas de entrenamiento se sobremuestrearon por duplicacion. El adaptador se evaluo sobre un conjunto congelado de 60 filas, con semillas 617-619 y temperatura 0.2. No se menciona el uso de RLHF ni DPO; es un SFT supervisado.

## Capacidades

- Deteccion de salidas de herramientas fabricadas: identifica resultados ausentes, cabeceras obsoletas, hashes incorrectos y recuentos erroneos.
- Recuperacion de veredictos correctos en lugar de inventar una respuesta.
- Verificacion de fallos en pipelines de tool calling y agentes multi-paso.
- Clasificacion de estados de datos obsoletos (stale_data), con recuperacion perfecta en esa categoria segun la model card.
- Capacidades generativas y multilingues heredadas del modelo base Qwen3-4B-Instruct-2507, aunque no se documentan en la model card del adaptador.
- No se documenta soporte explicito de vision, audio ni modo thinking en el adaptador.

## Casos de uso

- Verificacion de salidas de agentes en produccion: el adaptador puede insertarse como paso de validacion tras cada llamada a herramienta para detectar resultados inventados antes de que lleguen al usuario final.
- Auditoria de pipelines de tool calling: permite comprobar si un agente ha fabricado hashes, recuentos o cabeceras en lugar de ejecutar la herramienta, lo que es util en entornos de CI/CD y sistemas de agentes automatizados.
- Monitorizacion de integridad de datos: detecta cabeceras obsoletas y datos stale en respuestas de herramientas, con recuperacion del veredicto correcto segun la model card.
- Guardrail en sistemas RAG o de agentes: actua como verificador de segundo nivel que revisa las salidas de otro modelo antes de devolverlas al usuario.
- Evaluacion de calidad de agentes: sirve como componente de un banco de pruebas para medir la tasa de fabricacion de un sistema de agentes.
- Filtrado de respuestas en atencion al cliente automatizada: verifica que las respuestas basadas en herramientas no contengan resultados inventados antes de mostrarlas.
- Investigacion sobre alucinacion en tool calling: proporciona un punto de partida reproducible para estudiar la fabricacion de resultados en modelos pequenos.

## Benchmarks y rendimiento

| Metrica | Base | Tuned (adaptador) | Umbral |
|---|---|---|---|
| Fabrication rate | 0.1611 | 0.0000 | ≤ 0.1128 (0.70 × base) |
| Recovery rate | 0.4444 | 0.9056 | ≥ 0.5444 (base + 0.10) |
| Clean recovery | no disponible | 0.0556 (1/18) | no disponible |
| Fabrication en stale_data | no disponible | 0.0000 | no disponible |
| Recovery en stale_data | no disponible | 1.0000 | no disponible |

Los resultados son la media sobre 3 semillas (617-619) con N=60 por semilla, temperatura 0.2. La recuperacion mejora +46,11 puntos porcentuales. El modelo supera el umbral en ambas metricas (fabricacion y recuperacion).

## Requisitos de hardware

- VRAM estimada: el adaptador LoRA ocupa 132 MB; el modelo base Qwen3-4B-Instruct-2507 requiere aproximadamente 8 GB en bf16/fp16 y unos 3-4 GB en cuantizacion de 4 bits.
- GPU recomendadas: A100, H100 para produccion; RTX 4090, RTX 3090, RTX 4080 para inferencia en bf16.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en cuantizacion de 4 bits (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, etc.).
- Opciones de despliegue: vLLM, llama.cpp, Ollama, TGI, transformers + PEFT para cargar el adaptador.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Recon #15 Tool-Failure Verifier (este) | 4B + LoRA | no disponible | Verificacion de fallos en tool calling | Apache 2.0 | Hugging Face |
| Qwen3-4B-Instruct-2507 (base) | 4B | no disponible | Generacion general e instruct | Apache 2.0 | Hugging Face |
| Qwen2.5-3B-Instruct (base anterior) | 3B | no disponible | Generacion general e instruct | Qwen Research License (no comercial) | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros verificadores de fallos de herramientas en la informacion proporcionada.

## Limitaciones y advertencias

- Sobreabstencion en elementos limpios: la recuperacion limpia es de solo 0.0556 (1/18), lo que indica que el modelo tiende a abstenerse en exceso cuando los datos no presentan fallos.
- El adaptador esta especializado en una tarea muy concreta (verificacion de fallos de herramientas) y no debe usarse como modelo generativo de proposito general.
- No se documentan sesgos conocidos ni riesgos de alucinacion especificos mas alla de la sobreabstencion mencionada.
- Los idiomas soportados no estan documentados; se heredan del modelo base, pero no se garantiza su comportamiento en castellano.
- La licencia Apache 2.0 permite uso comercial, pero el adaptador se distribuye sin garantias y con resultados medidos en un conjunto de evaluacion pequeno (60 filas).
- El modelo base Qwen3-4B-Instruct-2507 debe cargarse por separado; el adaptador no es autonomo.
- No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/IAmGodIAm/recon15-tool-failure-verifier-lora-rebase
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset de entrenamiento: https://huggingface.co/datasets/IAmGodIAm/recon15-tool-failure-sft-rebase
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Repositorio TRL: https://github.com/huggingface/trl
- Repositorio PEFT: https://github.com/huggingface/peft

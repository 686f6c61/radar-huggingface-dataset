# Nanthasit/sakthai-context-0.5b-tools-sft-v3

## Resumen

SakThai Context 0.5B Tools SFT (v3) es un adaptador LoRA de instrucciones afinado para tool calling y function calling, desarrollado por el usuario Nanthasit sobre el modelo base Qwen/Qwen2.5-0.5B-Instruct. Forma parte de la familia SakThai, orientada a asistentes y agentes en tailandes e ingles, y se entrena mediante SFT con TRL sobre el dataset Nanthasit/sakthai-combined-v12.

El modelo resuelve la necesidad de un agente ligero capaz de emitir llamadas a herramientas estructuradas en entornos con recursos muy limitados (edge, CPU o GPU de gama baja), manteniendo el soporte bilingue tailandes-ingles. Con 0,5B parametros, es un punto de entrada de bajo coste para prototipos de asistentes conversacionales con herramientas.

La model card marca esta version v3 como DEPRECATED dentro de la familia: el autor recomienda versiones posteriores (0.5b-merged-v8 para edge, 1.5b-tools-sft-v7 como equilibrio y 3b-merged-v6 como flagship). La licencia es Apache 2.0 y el repositorio contiene unicamente los pesos del adaptador PEFT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-0.5B-Instruct) con adaptador LoRA/rsLoRA |
| Parametros totales | 0,5B (modelo base) mas adaptador LoRA; numero exacto de parametros del adaptador no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | Tailandes (th) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (con tags rslora y lora) montado sobre Qwen/Qwen2.5-0.5B-Instruct, un transformer decoder-only de 0,5B parametros. El entrenamiento se realizo con TRL mediante SFT (supervised fine-tuning) sobre el dataset Nanthasit/sakthai-combined-v12, orientado a tool calling y function calling en tailandes e ingles.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. El autor publica evaluaciones externas con BFCL v3 Non-Live AST (1.240 filas) y un banco propio (bench-v2 selection y strict), lo que permite comparar versiones dentro de la familia.

## Capacidades

- Generacion de texto conversacional en tailandes e ingles.
- Tool calling y function calling: emision de llamadas estructuradas a funciones/herramientas.
- Soporte de agentes y razonamiento multi-paso orientado a uso de herramientas.
- Capacidades multilingues limitadas a th y en.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido (etiquetas think) en la informacion disponible.

## Casos de uso

- Asistentes de atencion al cliente en tailandes: el modelo puede gestionar conversaciones multi-turno y decidir cuando invocar herramientas (consulta de pedidos, estado de cuenta) en despliegues de bajo coste.
- Agentes de automatizacion en edge: al ser un adaptador de 0,5B, puede ejecutarse en dispositivos con poca memoria para tareas de enrutamiento de intenciones y llamadas a APIs locales.
- Prototipado rapido de pipelines de function calling: sirve para validar esquemas de herramientas y prompts antes de migrar a versiones mayores de la familia (1.5B o 3B).
- Enrutamiento de consultas en sistemas RAG: el modelo puede clasificar la consulta y emitir la llamada a la herramienta de recuperacion adecuada.
- Automatizacion de tareas internas en tailandes: generacion de llamadas a APIs de calendario, correo o CRM con esquemas JSON.
- Educacion y demos: ejemplo didactico de fine-tuning SFT con LoRA/rsLoRA y TRL para quienes quieran reproducir el flujo en un modelo pequeno.

## Benchmarks y rendimiento

La model card no incluye resultados especificos para esta version v3 en las tablas mostradas. Los datos de la familia SakThai 0.5B disponibles son:

| Modelo | Tipo | BFCL v3 AST | bench-v2 selection | bench-v2 strict |
|---|---|---|---|---|
| 0.5b-merged-v4 | Pesos completos | 48,1% | 83,2% | 29,3% |
| 0.5b-merged-v8 | Pesos completos | 47,6% | 84,4% | 32,0% |
| 0.5b-tools-sft-v8 | Adaptador LoRA | 47,6% | 84,4% | 32,0% |
| 0.5b-tools-sft-v5 | Adaptador LoRA | 46,2% | 86,0% | 35,7% |
| 0.5b-tools-sft-v10 | Adaptador LoRA | 44,4% | 83,6% | 31,0% |
| 0.5b-merged-v9 | Pesos completos | 44,2% | 83,8% | 30,7% |
| 0.5b-merged-v6 | Pesos completos | 43,4% | 83,6% | 34,7% |
| 0.5b-tools-sft-v6 | Adaptador LoRA | 43,4% | 83,6% | 34,7% |

No se han publicado resultados de benchmarks especificos de la version v3 en la informacion disponible. El autor indica que las versiones merged comparten la puntuacion del adaptador del que se fusionaron.

## Requisitos de hardware

- VRAM estimada: al ser un adaptador sobre un modelo de 0,5B, la inferencia requiere cargar el modelo base (aproximadamente 1 GB en FP16/BF16) mas el adaptador; en cuantizacion de 4 bits puede bajar de 0,5 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es mas que suficiente; tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con mas de 1-2 GB de VRAM.
- Opciones de despliegue: vLLM, llama.cpp/Ollama (tras fusionar el adaptador y convertir a GGUF), TGI y transformers con PEFT.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | BFCL v3 AST | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SakThai 0.5B Tools SFT v3 (este) | 0,5B | Adaptador LoRA | No disponible para v3 | Apache 2.0 | Hugging Face |
| SakThai 0.5B merged v8 | 0,5B | Pesos completos | 47,6% | Apache 2.0 | Hugging Face |
| SakThai 1.5B Tools SFT v7 | 1,5B | Adaptador LoRA | 65,6% | Apache 2.0 | Hugging Face |
| SakThai 3B merged v6 | 3B | Pesos completos | 77,3% | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Modelo marcado como DEPRECATED por el autor; se recomienda usar versiones posteriores de la familia.
- Al ser un adaptador LoRA, requiere cargar el modelo base Qwen/Qwen2.5-0.5B-Instruct; no es un checkpoint autonomo.
- Capacidad de tool calling limitada por el tamano (0,5B): el BFCL v3 AST de la familia 0.5B ronda el 44-48%, muy por debajo de las versiones 1.5B y 3B.
- Soporte linguistico restringido a tailandes e ingles; no se garantiza calidad en otros idiomas.
- Riesgo de alucinacion en llamadas a herramientas y argumentos, especialmente con esquemas complejos.
- No se documentan sesgos especificos ni evaluaciones de seguridad en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero se debe verificar el cumplimiento de la licencia del modelo base Qwen2.5-0.5B-Instruct.

## Enlaces

- Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-0.5b-tools-sft-v3
- Leaderboard de la familia: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset: https://huggingface.co/datasets/Nanthasit/sakthai-combined-v12
- Version recomendada edge: https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v8
- Version recomendada 1.5B: https://huggingface.co/Nanthasit/sakthai-context-1.5b-tools-sft-v7
- Version flagship 3B: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v6

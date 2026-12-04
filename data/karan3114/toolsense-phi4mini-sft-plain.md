# Karan3114/toolsense-phi4mini-sft-plain

## Resumen

ToolSense es un ajuste fino de Microsoft Phi-4-mini-instruct (3.800 millones de parametros, licencia MIT) especializado en function calling y uso de herramientas. Lo desarrolla Karan3114 y se distribuye como adaptador LoRA (PEFT) sobre el modelo base y como GGUF cuantizado de 4 bits listo para ejecutarse en CPU. El problema que aborda es concreto: convertir una peticion en lenguaje natural en una llamada de herramienta estructurada, por ejemplo `get_order_status(order_id="A123")`, y devolver un array vacio `[]` cuando ninguna herramienta encaja o faltan datos obligatorios. Ese segundo comportamiento, la capacidad de rechazo correcto, es donde el modelo base falla estrepitosamente y donde ToolSense marca la diferencia.

El modelo se entrena con QLoRA sobre el dataset Glaive function-calling v2, convertido a ejemplos de un solo turno y dividido por nombre de herramienta, de forma que los conjuntos de desarrollo y test solo contienen herramientas nunca vistas en entrenamiento. El autor publica evaluacion en el Berkeley Function Calling Leaderboard (BFCL) y en un split held-out propio, con intervalos de confianza bootstrap del 95 %, y documenta ablaciones de aumentacion de datos y DPO. La relevancia actual esta en que demuestra que un modelo de 3.800 millones de parametros puede superar a alternativas del doble de tamano en exactitud de llamadas y, sobre todo, en rechazo correcto, con un coste de despliegue minimo.

La arquitectura subyacente es la de Phi-4-mini-instruct, un transformer denso de Microsoft con ventana de contexto de 128.000 tokens. ToolSense hereda esa ventana pero el autor recomienda servir con `n_ctx=4096` en la configuracion GGUF de referencia. El repositorio del adaptador ocupa 0,7 GB; el GGUF Q4_K_M servido pesa 2,49 GB y el Q8_0 4,08 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base: microsoft/Phi-4-mini-instruct) |
| Parametros totales | 3.800 millones |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 128.000 tokens (heredada del base); configuracion de servicio recomendada: 4.096 tokens |
| Tipos de cuantizacion | Q4_K_M (2,49 GB), Q8_0 (4,08 GB); adaptador LoRA en fp16 PEFT |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador PEFT), GGUF (llama.cpp) |
| Revision del modelo base | `cfbefacb99257ffa30c83adab238a50856ac3083` |
| Dataset de entrenamiento | glaiveai/glaive-function-calling-v2 (16.723 ejemplos de train) |
| Metodo de ajuste | QLoRA 4-bit NF4, LoRA r=16, alpha=32, todas las proyecciones de atencion y MLP |

## Arquitectura y entrenamiento

El modelo parte de Phi-4-mini-instruct, un transformer denso de 3.800 millones de parametros que Microsoft publica bajo licencia MIT. ToolSense no modifica la arquitectura: aplica un ajuste QLoRA con cuantizacion 4-bit NF4, rango LoRA 16, alpha 32 y adaptadores en todas las proyecciones de atencion y MLP, entrenado durante 1.000 pasos (aproximadamente una epoca) con batch efectivo de 16, learning rate 2e-4 con decaimiento lineal y 30 pasos de warmup, en fp16 sobre una unica GPU Kaggle T4 usando Unsloth. La perdida se calcula solo sobre la respuesta del asistente, no sobre el prompt.

Los datos proceden de Glaive function-calling v2 (Apache 2.0), convertidos a ejemplos de un solo turno, filtrados, deduplicados y divididos por nombre de herramienta para garantizar que dev y test contengan exclusivamente herramientas no vistas en entrenamiento. El autor probo cuatro aumentaciones basadas en codigo (perturbacion de esquema, herramientas distractorias, intercambio de valores y ejemplos de rechazo) que empataron en dev y perdieron en BFCL, por lo que se descarto su uso (decision D-035). Tambien documento que rangos LoRA de 8, 16 y 32 empatan dentro del ruido estadistico (D-040) y que un DPO sobre los propios errores del modelo empata con SFT en dev y test (92,7 % frente a 92,9 % de exact match), intercambiando algunas llamadas correctas por mas rechazos correctos (96,0 % frente a 94,7 %), de modo que se distribuye la version SFT (D-041). El adaptador se fusiona con el base en fp16 mediante PEFT y se convierte con el conversor de llama.cpp en un commit fijado, cuantizando con llama.cpp b12373.

## Capacidades

- Generacion de llamadas a herramientas en formato JSON: devuelve `[{"name": "...", "arguments": {...}}]` o `[]`.
- Rechazo explicito cuando ninguna herramienta encaja o faltan argumentos obligatorios (capacidad destacada frente al base, que solo acierta el 23,0 % de los rechazos en test held-out).
- Cumplimiento estricto de esquema mediante decodificacion restringida con gramatica JSON-schema de llama.cpp, construida a partir de las herramientas de cada peticion.
- Soporte de llamadas simples, multiples y en paralelo (aunque el rendimiento en paralelo es debil, ver benchmarks).
- Integracion con el chat template nativo de Phi-4-mini.
- Generacion de texto conversacional general (heredada del base, aunque el ajuste esta orientado a tool calling).
- Capacidades multilingues limitadas al ingles segun la model card.
- No ejecuta las llamadas: solo las emite.

## Casos de uso

- Enrutamiento de peticiones en atencion al cliente: el modelo recibe el catalogo de herramientas internas (consulta de pedido, cancelacion, reembolso) y devuelve la llamada correcta o un rechazo cuando el usuario pide algo fuera de catalogo. La tasa de rechazo correcto del 94,7 % en test held-out lo hace viable como primera capa de triaje.
- Agentes de automatizacion de back-office: encadenar ToolSense como planificador de un solo paso que selecciona la API adecuada entre decenas de herramientas descritas por JSON-schema, con la garantia de que la salida siempre es JSON valido gracias a la decodificacion restringida.
- Despliegue en entornos sin GPU: el GGUF Q4_K_M de 2,49 GB funciona en CPU con unos 5,1 GB de RAM y latencia de aproximadamente 9,5 s por peticion con 4 hilos, adecuado para tareas asincronas o por lotes donde la latencia no es critica.
- Generacion de borradores de llamadas para revision humana: en flujos donde un operador valida la accion antes de ejecutarla, el modelo propone la llamada estructurada y el humano la aprueba, reduciendo el trabajo manual de traduccion de lenguaje natural a parametros.
- Prototipado rapido de integraciones de function calling: al ser un adaptador PEFT sobre un base MIT, un equipo puede evaluar el comportamiento de tool calling sin depender de APIs externas ni de modelos propietarios, y sustituir el adaptador por uno propio si lo necesita.
- Filtrado y clasificacion de solicitudes en pipelines de soporte: usar la salida `[]` como senal de que la peticion no corresponde a ninguna herramienta disponible, derivandola a un humano o a otra cola.
- Evaluacion comparativa de estrategias de ajuste: el repositorio incluye notebooks, registro de decisiones y resultados en crudo, util para investigadores que quieran reproducir el pipeline QLoRA + GGUF con decodificacion restringida.

## Benchmarks y rendimiento

Split held-out de test (791 ejemplos, herramientas nunca vistas en entrenamiento), evaluado una sola vez en la evaluacion final:

| Modelo | Exact match | Llamadas correctas (565) | `[]` correctos (226) | JSON valido | Nombres alucinados |
|---|---|---|---|---|---|
| Phi-4-mini (base) | 64,7 % [61,1; 67,8] | 81,4 % | 23,0 % | 93,4 % | 0,0 % |
| Qwen3-8B (2x mayor) | 65,7 % [62,3; 68,9] | 88,0 % | 10,2 % | 99,7 % | 0,0 % |
| ToolSense (SFT, distribuido) | 92,9 % [91,0; 94,6] | 92,2 % | 94,7 % | 100,0 % | 0,0 % |
| SFT + aumentacion | 93,3 % [91,5; 94,9] | 92,9 % | 94,2 % | 100,0 % | 0,0 % |
| SFT + DPO | 92,7 % [90,8; 94,4] | 91,3 % | 96,0 % | 100,0 % | 0,0 % |

Split de desarrollo (777 ejemplos, transformers 4-bit NF4):

| Metrica | Phi-4-mini (base) | Qwen3-8B | ToolSense |
|---|---|---|---|
| Exact match | 66,5 % [63,3; 69,8] | 68,0 % [64,5; 71,2] | 90,0 % [87,8; 92,0] |
| `[]` correcto sin herramienta valida (203) | 19,7 % | 10,3 % | 93,1 % |
| JSON valido | 89,7 % | 100 % | 99,9 % |
| Nombres de funcion alucinados | 0,0 % | 0,0 % | 0,0 % |

BFCL single-turn completo (1.240 preguntas, transformers 4-bit NF4, evaluado una vez):

| Modelo | AST mean (1.000) | Simple (400) | Multiple (200) | Parallel (200) | Parallel multiple (200) | Irrelevance (240) |
|---|---|---|---|---|---|---|
| Phi-4-mini (base) | 52,2 % [49,1; 55,6] | 42,8 % | 63,0 % | 48,5 % | 54,5 % | 62,9 % |
| Qwen3-8B (2x mayor) | 92,8 % [91,1; 94,4] | 96,0 % | 93,0 % | 92,0 % | 90,0 % | 85,4 % |
| ToolSense (SFT, distribuido) | 69,5 % [66,7; 72,2] | 91,0 % | 94,0 % | 44,0 % | 49,0 % | 75,8 % |

Rendimiento del GGUF Q4_K_M en desarrollo (llama.cpp b12373): exact match 90,5 % [88,3; 92,4], JSON valido 100 % con decodificacion restringida, latencia media de aproximadamente 9,5 s por peticion en CPU con 4 hilos (media sobre 30 peticiones) y unos 5,1 GB de RAM. Sin decodificacion restringida, el 0,2 % de las llamadas en BFCL usaron un nombre fuera de la lista (3 de 1.446).

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador PEFT en fp16 requiere aproximadamente 8 GB para el modelo base completo; el GGUF Q4_K_M funciona sin GPU.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para el adaptador en fp16; el GGUF Q4_K_M puede ejecutarse en CPU.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas (RTX 3060 Ti, RTX 4060, RTX 4070) para el adaptador; el GGUF Q8_0 de 4,08 GB cabe en GPU de 6-8 GB.
- Opciones de despliegue: llama.cpp (referencia del autor, con gramatica JSON-schema), llama-cpp-python, Ollama, y transformers + PEFT para el adaptador; vLLM y TGI no estan documentados en la informacion disponible.
- Latencia y throughput: aproximadamente 9,5 s por peticion en CPU con 4 hilos para el Q4_K_M; no se publican cifras de throughput en GPU.
- RAM para CPU: unos 5,1 GB medidos en un GGUF de la misma arquitectura y tamano.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Exact match held-out | `[]` correctos | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ToolSense | 3.800 M | 128.000 (servicio recomendado 4.096) | 92,9 % | 94,7 % | MIT | Hugging Face (adaptador + GGUF) |
| Phi-4-mini-instruct (base) | 3.800 M | 128.000 | 64,7 % | 23,0 % | MIT | Hugging Face |
| Qwen3-8B | 8.000 M | no disponible en la informacion | 65,7 % | 10,2 % | no disponible en la informacion | Hugging Face |

La comparativa se limita a los dos modelos que el autor evalua con el mismo prompt, decodificacion greedy, parser y codigo de metrica. Frente a Qwen3-8B, que duplica el tamano, ToolSense gana en exact match (92,9 % frente a 65,7 %) y en rechazo correcto (94,7 % frente a 10,2 %), pero pierde claramente en BFCL AST mean (69,5 % frente a 92,8 %), sobre todo en llamadas en paralelo (44,0 % frente a 92,0 %). No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Rendimiento debil en llamadas en paralelo: 44,0 % en BFCL parallel y 49,0 % en parallel multiple, muy por debajo de Qwen3-8B; no es adecuado para escenarios que exijan multiples llamadas simultaneas.
- Solo ingles: la model card declara `language: [en]`; no hay evidencia de comportamiento en castellano ni en otros idiomas.
- Ventana de servicio reducida: aunque el base soporta 128.000 tokens, la configuracion GGUF de referencia usa `n_ctx=4096`, lo que limita el contexto practico.
- Riesgo de alucinacion de nombres de herramienta sin decodificacion restringida: 0,2 % de las llamadas en BFCL usaron un nombre fuera de la lista. La decodificacion restringida con gramatica JSON-schema lo elimina, pero exige usarla siempre en produccion.
- No ejecuta llamadas: solo las emite; la validacion y ejecucion deben implementarse en la capa de aplicacion.
- Licencia MIT, pero el repositorio incluye la LICENSE de Phi-4-mini y el NOTICE.md de Microsoft, que deben conservarse en la redistribucion.
- Modelo con cero descargas y cero likes en el momento de la consulta: no hay validacion independiente por parte de la comunidad.
- El autor documenta que las aumentaciones y el DPO no mejoran el resultado final, lo que sugiere que el margen de mejora con el pipeline actual es limitado.
- No se publican datos de sesgos, robustez ante prompts adversarios ni comportamiento fuera del dominio de tool calling.

## Enlaces

- Modelo en Hugging Face (adaptador): https://huggingface.co/Karan3114/toolsense-phi4mini-sft-plain
- Repositorio GGUF: `toolsense-phi4mini-gguf` (referenciado en la model card, sin URL directa disponible)
- Dataset card: `toolsense-data` (referenciado en la model card, sin URL directa disponible)
- Repositorio de codigo, notebooks, registro de decisiones y resultados: https://github.com/Karanpatel3114/toolsense
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/glaiveai/glaive-function-calling-v2
- Berkeley Function Calling Leaderboard: no disponible en la informacion proporcionada

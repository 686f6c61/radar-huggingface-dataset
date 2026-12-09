# Cold-ServeLabs/Mimic-Soseki-LoRA

## Resumen

Mimic - Soseki (Mimic - 漱石) es un adaptador LoRA de transferencia de estilo literario en japones, desarrollado por Cold-Serve Labs, un laboratorio independiente de IA. Se monta sobre el modelo base thinkingmachines/Inkling-2-Mini, un transformer de tipo Mixture of Experts con 26,4B parametros totales y 5,4B activos en inferencia. El adaptador tiene 812.285.952 parametros entrenables y ocupa 3,1 GB en el repositorio. Su objetivo es reproducir el registro, el ritmo y la distancia observacional de la prosa de Natsume Soseki sin caer en la imitacion literal del autor.

El modelo resuelve un problema concreto: los modelos generativos tienden a producir texto formulaico, con listas, conclusiones vacias y muletillas de "IA". Este LoRA busca devolver al texto un tono ensayistico con pausas, observacion contenida y cierre sin moraleja. Funciona sin system prompt, mantiene el encoder visual del modelo base congelado y conserva capacidades multimodales de descripcion de imagenes.

Es relevante para quienes trabajan en generacion creativa en japones, estilo literario y evaluacion de calidad estilistica, porque el autor publica una evaluacion ciega con dos jueces (Claude Opus 5.5 y Gemini 4 Neon) frente al modelo base y a un modelo frontera. La licencia Apache-2.0 y el formato GGUF-LoRA facilitan su despliegue local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE (base: thinkingmachines/Inkling-2-Mini) |
| Parametros totales | 812.285.952 (adaptador); base 26,4B totales |
| Parametros activos | 5,4B en inferencia (MoE del modelo base) |
| Longitud de contexto | no disponible (evaluado hasta 4.096 tokens) |
| Tipos de cuantizacion | GGUF (GGUF-LoRA); pesos safetensors en precision nativa |
| Idiomas soportados | japones (ja), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El adaptador es un LoRA de tipo PEFT que se aplica sobre Inkling-2-Mini, un modelo base con arquitectura Mixture of Experts de 26,4B parametros totales y 5,4B activos por token. El adaptador anade 812 millones de parametros entrenables y se distribuye tanto en safetensors como en formato GGUF-LoRA para inferencia cuantizada. El encoder visual del modelo base permanece congelado, de modo que el modelo conserva la capacidad de mirar y describir imagenes.

El entrenamiento combina datos de la obra de Natsume Soseki en dominio publico procedente de Aozora Bunko (edicion en shinjitai y shinkana) con un proceso de DPO (Direct Preference Optimization) orientado a reducir el estilo formulaico de IA y a mantener la coherencia en generaciones largas. El autor documenta pruebas de durabilidad en textos de hasta 4.096 tokens con tres semillas distintas (24 ensayos), con cero truncamientos y un 95,8% de finalizacion limpia. No se especifican el numero total de tokens de entrenamiento ni la composicion exacta del dataset.

## Capacidades

- Generacion de texto literario en japones con registro ensayistico y conversacional natural en estilo "desu-masu".
- Transferencia de estilo inspirada en Soseki sin imitacion literal del autor.
- Funcionamiento sin system prompt: el estilo se activa de forma implicita.
- Descripcion de imagenes gracias al encoder visual congelado del modelo base.
- Generacion de texto largo cohesionado (hasta 4.096 tokens evaluados) con baja tasa de repeticion.
- Conversacion multi-turno con mantenimiento del registro formal japones (70,8% a T=0.80, 75,3% a T=1.00).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues limitadas a japones e ingles segun los tags del repositorio.

## Casos de uso

- Generacion de ficcion corta en japones: el modelo produce relatos de hasta 4.096 tokens sin bucles ni truncamientos, adecuado para revistas literarias digitales y antologias.
- Ensayismo y columnas de opinion: reproduce un tono observacional con cierre sin moraleja, util para medios que buscan un registro alejado del estilo "IA".
- Descripcion de imagenes con voz literaria: al conservar el encoder visual, puede generar pies de foto y cronicas visuales con registro sosekiano.
- Prototipado de personajes narrativos: sirve como capa de estilo sobre Inkling-2-Mini para videojuegos narrativos o novelas visuales en japones.
- Evaluacion de calidad estilistica: util como referencia para comparar la "tasa de estilo IA" de otros modelos en japones.
- Educacion y divulgacion literaria: genera explicaciones y resumenes de la obra de Soseki manteniendo un tono coherente con el autor.
- Investigacion en transferencia de estilo: el par (adaptador, evaluacion ciega publicada) sirve como caso de estudio reproducible para metodos LoRA y DPO.

## Benchmarks y rendimiento

Evaluacion ciega con dos jueces (Claude Opus 5.5 y Gemini 4 Neon), 20 preguntas de japones moderno y 8 pruebas de texto largo de hasta 4.096 tokens, sin system prompt y con T=0.80, top_p=0.92.

| Comparativa | Juez | Resultado | Puntuacion 4 ejes | Tasa estilo IA |
|---|---|---|---|---|
| 4 modelos, 20 preguntas | Opus 5.5 | Rango medio 2,05 (empate en 1er puesto) | 3,41 | 56,4% |
| 4 modelos, 20 preguntas | Gemini 4 Neon | Rango medio 2,30 | 2,80 | 72,7% |
| 1 vs 1 contra base sin prompt | Opus 5.5 | 18-2-0 (90,0%) | 3,61 vs 2,65 | 3/20 vs 16/20 |
| 1 vs 1 contra base sin prompt | Gemini 4 Neon | 15-4-1 (75,0%) | 3,68 vs 2,61 | 2/20 vs 14/20 |
| 1 vs 1 contra base con prompt Soseki | Opus 5.5 | 16-4-0 (80,0%) | 3,46 vs 2,80 | 3/20 vs 9/20 |
| Texto largo 4.096 tokens vs base | Opus 5.5 | 7-1-0 (87,5%) | 3,53 vs 2,31 | 0/8 vs 7/8 |

Pruebas de higiene textual: 0/20 caracteres no JIS, 0,11 expresiones formulaicas por cada mil caracteres (frente a 0,66 del base), 8/8 finalizaciones limpias en texto largo, 0/8 bucles de repeticion, 0/24 truncamientos en pruebas con tres semillas.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador en safetensors ocupa unos 3,1 GB; el modelo base en BF16 requiere aproximadamente 52 GB, por lo que se recomienda cuantizacion para equipos de consumo.
- GPU recomendadas: A100 80 GB o H100 para el modelo base en BF16; RTX 4090 (24 GB) con cuantizacion GGUF Q4/Q5.
- Cabe en GPU de consumo: si, con cuantizacion GGUF del modelo base y aplicacion del adaptador GGUF-LoRA.
- Opciones de despliegue: llama.cpp y Ollama mediante GGUF-LoRA; vLLM y TGI con soporte de adaptadores PEFT.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mimic - Soseki (este) | 812M adaptador / 26,4B base (5,4B activos) | no disponible (evaluado 4.096) | Estilo literario japones, LoRA | Apache-2.0 | Hugging Face |
| Inkling-2-Mini (base) | 26,4B (5,4B activos) | no disponible | Modelo generalista MoE | Apache-2.0 | Hugging Face |
| Mimic-Twain | no disponible | no disponible | Estilo literario en ingles | Apache-2.0 | Hugging Face |
| Mimic-Wilde | no disponible | no disponible | Estilo literario en ingles | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- El modelo esta especializado en japones; su uso en castellano no esta validado y probablemente produzca resultados pobres.
- La evaluacion se limita a 20 preguntas cortas y 8 pruebas largas; no hay benchmarks estandar (MMLU, HumanEval, GSM8K) publicados.
- Riesgo de alucinacion: como todo modelo generativo, puede inventar datos biograficos sobre Soseki o sobre su obra.
- El estilo "sosekiano" puede resultar inadecuado para contextos tecnicos, legales o de atencion al cliente donde se espera un tono neutro.
- La tasa de estilo IA sigue siendo del 56,4% segun el juez Opus, por lo que no elimina por completo los patrones formulaicos.
- El mantenimiento del registro formal conversacional baja al 70,8-75,3%, con perdida ocasional del "desu-masu".
- Licencia Apache-2.0 permite uso comercial, pero el modelo base debe verificarse de forma independiente.
- No hay informacion sobre sesgos de genero, etnicos o politicos en la model card.
- El adaptador no incluye pesos del modelo base; es necesario descargar Inkling-2-Mini por separado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Cold-ServeLabs/Mimic-Soseki-LoRA
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Pagina del proyecto Mimic: https://coldservelabs.com/mimic
- Mimic-Human: https://huggingface.co/Cold-ServeLabs/Inkling-2-Mini-Mimic-Human-LoRA
- Mimic-Twain: https://huggingface.co/Cold-ServeLabs/Mimic-Twain-LoRA
- Mimic-Wilde: https://huggingface.co/Cold-ServeLabs/Mimic-Wilde-LoRA
- Apoyo al proyecto (Ko-fi): https://ko-fi.com/coldservelabs

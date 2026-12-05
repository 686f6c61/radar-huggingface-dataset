# master-is-six/Prompt-Omni-Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

Prompt-Omni-Qwen4-35B-A3B-Uncensored-GGUF es la distribucion cuantizada en formato GGUF del modelo Prompt-Omni-Qwen4-35B-A3B-Uncensored, publicado por el usuario master-is-six. Se trata de una variante "abliterated" (sin censura) orientada a la compilacion de prompts para modelos de generacion de imagenes, con soporte declarado para plantillas de MOSS Image, NovelAI V5, Krea y Anima. El modelo base es de tipo MoE (mezcla de expertos) segun la etiqueta `qwen4_moe`, con una nomenclatura que sugiere 35B de parametros totales y 3B activos, aunque el repositorio de pesos safetensors declara 55.518.065.792 parametros totales reales.

La relevancia de esta ficha es doble: por un lado documenta un caso de cuantizacion "day-0" sobre una arquitectura nativa denominada `qwen4exp`; por otro, ilustra el ecosistema de modelos derivados sin censura que priorizan la generacion de prompts creativos y el cumplimiento de instrucciones sin filtros de seguridad. El autor publica dos cuantizaciones, Q4_K_M (33,07 GiB) y Q8_0 (55,01 GiB), probadas con llama.cpp sobre CUDA.

Conviene tratar los datos con cautela: el modelo acumula muy pocas descargas (7) y cero likes en el momento de la consulta, y todos los resultados de benchmark estan marcados como `verified: false`, es decir, declarados por el autor y no auditados de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (etiqueta `qwen4_moe`, arquitectura nativa `qwen4exp` en llama.cpp) |
| Parametros totales | 55.518.065.792 (dato de safetensors); la nomenclatura indica 35B |
| Parametros activos | 3B (segun nomenclatura A3B; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M y Q8_0 (GGUF) |
| Idiomas soportados | no disponible (la model card muestra ejemplos en chino e ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo se presenta como un transformer de mezcla de expertos (MoE) con nomenclatura `Qwen4` y sufijo `A3B`, lo que sugiere 3B de parametros activos por token sobre un total nominal de 35B. Sin embargo, el recuento real de safetensors del repositorio base asciende a 55.518.065.792 parametros, una discrepancia que la model card no aclara. La arquitectura se identifica como `qwen4exp` en el binario de llama.cpp, lo que indica que requiere una version reciente del runtime para cargar los pesos.

No hay informacion en la model card sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron fases de RLHF, DPO o similar. La etiqueta `abliterated` indica que el modelo base ha sido sometido a una tecnica de ablacion de direcciones de rechazo para eliminar comportamientos de censura, pero no se documenta el procedimiento concreto. Tampoco se detalla ninguna innovacion tecnica de decodificacion especulativa, atencion lineal u otras.

## Capacidades

- Generacion de texto conversacional y de razonamiento, con un modo de pensamiento visible mediante etiquetas think (el ejemplo de la model card muestra "[Start thinking]" y "[End thinking]").
- Compilacion de prompts para modelos de generacion de imagenes: plantillas para MOSS Image, NovelAI V5, Krea y Anima, con etiquetas de destino como `[TARGET:MOSS_PHOTO]`.
- Generacion de salida estructurada en JSON para invocar herramientas (tool calling), segun el ejemplo de llamada a canvas tool.
- Razonamiento matematico y resolucion de problemas (declarado en los benchmarks con GSM8K y ARC-Challenge).
- Generacion de codigo (HumanEval pass@1 declarado).
- Capacidades multilingues: la model card incluye ejemplos en chino e ingles, aunque no se enumeran idiomas oficialmente soportados.
- Modo sin censura ("uncensored"), orientado a contenido creativo sin filtros de seguridad.
- No se declaran capacidades de vision, audio ni agentes multi-paso mas alla del tool calling basico.

## Casos de uso

- Generacion de prompts para modelos de imagen: el modelo traduce una descripcion breve del usuario a un prompt detallado y estructurado para MOSS Image, NovelAI V5, Krea o Anima, respetando la plantilla y el formato de cada motor. Es su proposito principal declarado.
- Automatizacion de pipelines creativos: integrado como "compilador de prompts" en un flujo que recibe una idea, genera el prompt optimizado y lo envia via tool calling al generador de imagenes correspondiente.
- Asistencia en escritura creativa sin restricciones: redaccion de narrativa, guiones o descripciones para proyectos donde los filtros de seguridad de modelos comerciales resultan limitantes, gracias a su naturaleza abliterated.
- Razonamiento y matematicas en local: con Q4_K_M (33 GiB) puede desplegarse en una estacion de trabajo con GPU de 48 GB o en configuracion CPU/GPU mixta para tareas de resolucion de problemas y analisis.
- Generacion de codigo en entornos controlados: su HumanEval declarado (91,67 pass@1) lo hace apto para autocompletado y generacion de scripts en pipelines internos, siempre que se valide la salida.
- Prototipado de agentes con tool calling: el formato JSON de invocacion de herramientas permite construir agentes que encadenen generacion de prompt, llamada a API de imagen y respuesta al usuario.
- Fine-tuning o experimentacion con arquitecturas MoE: al estar en GGUF y con licencia Apache 2.0, sirve como base para estudiar tecnicas de ablacion y cuantizacion en un modelo MoE de gran tamano.

## Benchmarks y rendimiento

Todos los resultados proceden de la model card del autor y estan marcados como `verified: false`; no han sido auditados de forma independiente.

| Metrica | Valor |
|---|---|
| Parent pe_eval_60 (5 modos de generacion de imagen) | 90,0 |
| Parent Krea 2 / MOSS Anime (pe_eval_60) | 100,0 |
| Parent Anima Prompt Pass Rate (pe_eval_60) | 95,0 |
| Parent NovelAI V5 Eval (20) | 85,0 |
| Parent Creative Compliance (30) | 100,0 |
| Parent ARC-Challenge (100) | 98,0 |
| Parent GSM8K (100) | 94,0 |
| Parent HumanEval pass@1 (60) | 91,67 |
| Parent Public Macro Average (260) | 94,56 |
| Q4_K_M Gen Speed (tok/s, Blackwell) | 76,1 |

El unico dato de rendimiento medido es la velocidad de generacion en Q4_K_M sobre hardware Blackwell: 76,1 tok/s de generacion y 67,5 tok/s de procesamiento de prompt, segun la prueba de humo con llama-cli.

## Requisitos de hardware

- VRAM estimada: Q4_K_M ocupa 33,07 GiB en disco, por lo que requiere al menos 34-36 GB de VRAM para cargarse integramente en GPU; Q8_0 ocupa 55,01 GiB y necesita 56-58 GB.
- GPU recomendadas: para Q4_K_M, una A100 80 GB, H100 o una RTX 6000 Ada (48 GB); para Q8_0, A100 80 GB o H100.
- Consumer GPU: Q4_K_M no cabe en una RTX 4090 (24 GB) sin offloading parcial a RAM; con offloading puede ejecutarse en una RTX 4090 o RTX 3090 con rendimiento degradado. Q8_0 queda fuera del alcance de cualquier GPU consumer de una sola tarjeta.
- Opciones de despliegue: llama.cpp (probado con llama-cli y CUDA), y por extension cualquier runtime compatible con GGUF como Ollama o servidores basados en llama.cpp. No se menciona soporte de vLLM ni TGI para esta arquitectura `qwen4exp`.
- Latencia y throughput: 76,1 tok/s de generacion y 67,5 tok/s de prompt en Q4_K_M sobre hardware Blackwell, segun el autor.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. La arquitectura `qwen4exp` y la familia Qwen4 no aparecen descritas en la model card, y no hay datos de terceros que permitan una comparacion fiable de parametros, contexto o rendimiento con alternativas de la misma categoria. Se indica, por tanto, "no disponible".

## Limitaciones y advertencias

- Todos los benchmarks estan declarados por el autor y marcados como no verificados; no deben tomarse como resultados auditados.
- El modelo es "uncensored/abliterated": ha sido modificado para eliminar comportamientos de rechazo, lo que implica un riesgo elevado de generar contenido inapropiado, ofensivo o danoso. No es apto para aplicaciones de cara al publico sin filtros adicionales.
- La etiqueta `not-for-all-audiences` confirma que el contenido generado puede no ser adecuado para todas las audiencias.
- Riesgo de alucinacion inherente a los modelos de lenguaje, agravado por la falta de documentacion sobre el entrenamiento y los datos utilizados.
- No se especifican sesgos conocidos ni la composicion del dataset, por lo que no es posible evaluar sesgos de genero, raza o idioma.
- La longitud de contexto no esta documentada; no se puede garantizar el rendimiento en conversaciones de contexto largo.
- La discrepancia entre los 35B nominales y los 55.518.065.792 parametros reales de safetensors no esta aclarada y puede afectar a las estimaciones de memoria.
- Requiere una version de llama.cpp que soporte la arquitectura `qwen4exp`; runtimes desactualizados fallaran al cargar el modelo.
- La licencia Apache 2.0 permite uso comercial, pero el caracter abliterated puede incumplir las politicas de uso de plataformas de despliegue y de los proveedores de servicios en la nube.
- El modelo tiene un volumen de adopcion muy bajo (7 descargas, 0 likes), lo que reduce la validacion por parte de la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/master-is-six/Prompt-Omni-Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base: https://huggingface.co/master-is-six/Prompt-Omni-Qwen4-35B-A3B-Uncensored
- Dataset de benchmark declarado: master-is-six/Qwen4-Showstopper-and-ComputerUse-Bench (referenciado en la model card, sin URL directa proporcionada)

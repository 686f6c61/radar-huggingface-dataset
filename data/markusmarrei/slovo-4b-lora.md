# MarkusMarrei/slovo-4b-lora

## Resumen

Slovo-4B (LoRA adapter) es un adaptador PEFT LoRA de bajo rango publicado por MarkusMarrei sobre el modelo base Qwen/Qwen3-4B, orientado a mejorar el rendimiento en 46 lenguas indigenas, minoritarias y en peligro de extincion de la Federacion Rusa (caucaso, siberia, volga-ural) ademas del ruso y el ingles. El repositorio contiene exclusivamente los pesos delta del adaptador (unos 132 MB, 33.030.144 parametros entrenables, el 0,8145% del total), no los pesos completos del modelo.

El adaptador se entrena con r=16, alpha=32, dropout 0,05 y modulos objetivo que cubren todas las proyecciones lineales de atencion y feed-forward (q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj). El autor reporta 2.125 pasos de entrenamiento (1 epoca sobre 36.000 filas muestreadas, MAX_LENGTH=512) y una reduccion de la perdida de 5,50 a 0,0446.

Su relevancia actual reside en la escasez de recursos linguisticos para estas lenguas: un adaptador pequeno y desacoplable permite anadir capacidad multilingue a un modelo de 4B sin reentrenar ni redistribuir pesos completos, y la ablation reportada muestra mejoras sustanciales en chrF++ y spBLEU sobre el modelo base en pares de traduccion no vistos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen3-4B |
| Parametros totales | 33.030.144 parametros entrenables en el adaptador (0,8145% del modelo base); pesos base Qwen3-4B no incluidos |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (MAX_LENGTH de entrenamiento: 512) |
| Tipos de cuantizacion | Q4_K_M mencionado en la evaluacion; variantes GGUF publicadas en MarkusMarrei/slovo-4b-GGUF para llama.cpp, Ollama y LM Studio |
| Idiomas soportados | 46: ru, tt, ba, cv, sah, ce, inh, av, lez, dar, lbe, tab, kum, krc, nog, kbd, ady, abq, os, tyv, bxr, xal, alt, kjh, chm, myv, mdf, udm, kpv, koi, krl, vep, yrk, eve, evn, gld, ckl, kpy, itl, en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT); pesos fusionados FP16 en MarkusMarrei/slovo-4b; GGUF en MarkusMarrei/slovo-4b-GGUF |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-4B, un transformer decoder-only causal de 4.000 millones de parametros. La configuracion LoRA usa rango 16, alpha 32, dropout 0,05 y modulos objetivo en las siete proyecciones lineales de atencion y MLP. El entrenamiento se realizo durante 2.125 pasos, equivalente a 1 epoca sobre 36.000 filas muestreadas con longitud maxima de secuencia de 512 tokens; la perdida paso de 5,50 a 0,0446. No se detalla en la informacion disponible la composicion exacta del dataset, el volumen total de tokens ni si se aplicaron fases de RLHF o DPO.

La innovacion principal es de eficiencia y desacoplamiento: el adaptador ocupa 132 MB, puede adjuntarse y retirarse dinamicamente sobre el modelo base y permite seguir afinando dominios especificos sin tocar los pesos originales. El autor publica ademas pesos fusionados en FP16 y cuantizaciones GGUF, lo que facilita el despliegue en entornos con recursos limitados.

## Capacidades

- Generacion de texto conversacional y traduccion entre ruso, ingles y 46 lenguas indigenas de la Federacion Rusa.
- Produccion de contenido en lenguas de caucaso, siberia y volga-ural, incluyendo alfabetos cirilicos extendidos.
- Generacion de texto creativo y cultural (por ejemplo, refranes con traduccion, segun el ejemplo de la model card).
- Soporte de plantilla de chat con roles system/user mediante `apply_chat_template`.
- Capacidad de adaptador desacoplable: permite alternar entre comportamiento base y comportamiento multilingue.
- Punto de partida para fine-tuning adicional de dominio sobre el adaptador.
- Capacidades heredadas del modelo base Qwen3-4B no documentadas especificamente para este adaptador (tool calling, agentes, matematicas, codigo): no disponible en la informacion proporcionada.

## Casos de uso

- Traduccion asistida de lenguas minoritarias: el adaptador mejora chrF++ de 11,86 a 34,66 y spBLEU de 1,24 a 23,57 en pares no vistos, por lo que es adecuado para prototipos de traduccion ru-lengua indigena y viceversa.
- Preservacion y documentacion linguistica: generacion de ejemplos, paradigmas y material didactico en lenguas con pocos recursos digitales, aprovechando el conocimiento inyectado por el adaptador.
- Asistentes conversacionales regionales: despliegue de un chatbot en ruso y lenguas locales con un unico modelo de 4B y el adaptador adjunto, reduciendo coste frente a modelos multilingues grandes.
- Investigacion academica en NLP de bajos recursos: el adaptador sirve como linea base reproducible y como punto de partida para ablaciones y fine-tuning posterior con datasets propios.
- Educacion y divulgacion cultural: generacion de refranes, textos breves y explicaciones bilingues para aplicaciones educativas en comunidades hablantes.
- Despliegue en hardware modesto: gracias a las cuantizaciones GGUF y al tamano del modelo base, puede ejecutarse en estaciones de trabajo consumer para tareas de traduccion y generacion offline.
- Ajuste de dominio sobre el adaptador: equipos que necesiten especializar una lengua concreta pueden continuar el entrenamiento LoRA sin redistribuir los pesos completos.

## Benchmarks y rendimiento

Ablation del adaptador frente al modelo base Qwen3-4B con pesos Q4_K_M identicos, sobre pares de traduccion de lenguas indigenas estrictamente no vistos (n=54, 0% de solapamiento con entrenamiento):

| Configuracion | chrF++ | spBLEU | BLEU (intl) | Fidelidad cirilico extendido | Win rate en no vistos |
|---|---|---|---|---|---|
| Base Qwen3-4B (sin LoRA) | 11,86 | 1,24 | 0,51 | 40,0% | — |
| Slovo-4B (base + LoRA) | 34,66 (+22,8) | 23,57 (+22,3) | 23,39 | 80,0% (2x) | 29/33 (87,9%) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8-10 GB en FP16 para el modelo base de 4B mas el adaptador; en torno a 3-4 GB con cuantizacion Q4_K_M.
- GPU recomendadas: A100 o H100 para despliegue de alta concurrencia; RTX 4090, RTX 3090 o RTX 4080 para inferencia individual en FP16.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas de VRAM usando cuantizaciones GGUF; en FP16 se recomienda 12 GB o mas.
- Opciones de despliegue: transformers + peft (carga del adaptador), llama.cpp, Ollama y LM Studio mediante los pesos GGUF publicados; vLLM y TGI no estan documentados en la informacion disponible para este adaptador.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Slovo-4B (LoRA) | 4B base + 33M adaptador | no disponible | 46 lenguas indigenas de Rusia | apache-2.0 | Hugging Face (adaptador, fusionado y GGUF) |
| Qwen3-4B | 4B | no disponible | Modelo generalista multilingue | apache-2.0 | Hugging Face |
| T-lite / modelos especializados en lenguas minoritarias | no disponible | no disponible | Segun modelo | no disponible | no disponible |

La comparacion cuantitativa con alternativas especializadas en lenguas indigenas no esta disponible en la informacion proporcionada. Frente a su modelo base, la mejora medida en chrF++ y spBLEU en el conjunto no visto es el principal criterio diferencial documentado.

## Limitaciones y advertencias

- El repositorio contiene solo el adaptador LoRA; es imprescindible cargar Qwen/Qwen3-4B como base para su uso.
- El entrenamiento se limita a 1 epoca sobre 36.000 filas y MAX_LENGTH=512, lo que puede limitar el rendimiento en contextos largos o dominios alejados de los datos de entrenamiento.
- Cobertura linguistica desigual: la mejora agregada no garantiza calidad homogenea en las 46 lenguas; el autor solo publica graficos por lengua sin cifras detalladas en el texto.
- Riesgo de alucinacion y de generar formas ortograficas incorrectas en lenguas con alfabetos cirilicos extendidos, especialmente fuera del conjunto evaluado.
- Sesgos potenciales derivados de los datos de entrenamiento no documentados (composicion, fuentes y proporciones por lengua no disponibles).
- La licencia apache-2.0 permite uso comercial, pero debe verificarse la licencia y las condiciones del modelo base Qwen3-4B.
- No se documentan capacidades de tool calling, agentes ni vision para este adaptador; no deben asumirse en produccion sin validacion previa.
- El numero de descargas (54) y likes (1) indica una adopcion muy temprana; conviene validar el comportamiento en el dominio propio antes de desplegar.

## Enlaces

- Adaptador LoRA: https://huggingface.co/MarkusMarrei/slovo-4b-lora
- Pesos fusionados FP16: https://huggingface.co/MarkusMarrei/slovo-4b
- Cuantizaciones GGUF: https://huggingface.co/MarkusMarrei/slovo-4b-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Libreria PEFT: https://github.com/huggingface/peft

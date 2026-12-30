# kumar2235/qwen3-4b-tool-sim-lora

## Resumen

`kumar2235/qwen3-4b-tool-sim-lora` es un adaptador LoRA publicado sobre `Qwen/Qwen3-4B` por el usuario `kumar2235`. No es un modelo nuevo, sino el resultado de un experimento reproducible sobre curación de datos para agentes de tool calling: compara si limpiar trazas de agente (LLM Data Lab) produce un mejor agente que entrenar con trazas brutas. El adaptador principal se entrenó con datos curados y el repositorio incluye seis variantes adicionales en `arms/` para poder verificar la comparación.

El resultado principal del experimento es que los datos curados superan a los datos brutos (65,7 % frente a 49,3 % de tasa de aprobación estricta, media de tres semillas), pero no superan a simplemente conservar los intentos correctos (66,5 %). Se trata de un resultado preliminar sobre tareas simuladas de una tienda ficticia, evaluado en desarrollo y sin conjunto de test separado.

El modelo base tiene 4 000 millones de parámetros, es un transformer denso de Qwen3 con ventana de contexto nativa de 32 768 tokens, y el adaptador ocupa aproximadamente 0,9 GB en el repositorio (lora r=16, alpha=32). Es relevante ahora como ejemplo metodológico de evaluación de agentes y como advertencia práctica sobre seguridad: el adaptador actuó sobre el pedido de otro cliente en 18 de 18 tareas en las que debía negarse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3-4B) + adaptador LoRA (rango 16, alpha 32) |
| Parametros totales | ~4 000 millones en el modelo base; adaptador LoRA de rango 16 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32 768 tokens en el modelo base; el adaptador no documenta extensión adicional |
| Tipos de cuantizacion | no disponible (el adaptador se probó en bfloat16); compatible con cuantización del base según los formatos del base Qwen3-4B |
| Idiomas soportados | inglés (`en`) según la model card |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre el transformer denso `Qwen/Qwen3-4B` (revisión `1cfa9a7208912126459214e8b04321603b3df60c`). El entrenamiento usa LoRA de rango 16 con alpha 32, tasa de aprendizaje 1e-4, batch de 2 x 4 y 3 épocas, lo que corresponde a 144 pasos. Solo se calcula la pérdida sobre los pasos del asistente; los outputs de las herramientas no entran en el loss. Se usó la semilla 42 para los archivos publicados y el experimento repitió el entrenamiento con semillas 43 y 44 (no publicadas).

Los datos provienen de un entorno simulado de tienda: Qwen3-4B intentó 600 tareas de tienda simuladas cuatro veces cada una y un script evaluó cada intento, comprobando el estado final de la tienda, los hechos requeridos y la línea de resultado. Se reservaron 60 tareas para validación y, de las 540 restantes, los 990 intentos correctos se curaron hasta 377 filas procedentes de 300 tareas. Concretamente, el cursor de curación elimina intentos repetidos, dejando un conjunto deduplicado. Se incluye además una variante con DPO posterior sobre 76 pares de preferencias (`arms/curated_dpo`).

## Capacidades

- Generación de texto conversacional con plantilla de chat propia y modo de razonamiento desactivado.
- Tool calling / function calling mediante etiquetas de llamada (`tool_call`) con nombre y argumentos, integradas en el chat template del repositorio.
- Razonamiento multi-paso de agente: planificación, llamada a herramienta, lectura del resultado y nueva llamada.
- Manejo de tareas de tienda simulada: consulta de pedidos, cancelación, devolución y creación de pedidos nuevos con cálculo de totales.
- Capacidades incluidas en el modelo base (código, matemáticas, razonamiento general) potencialmente preservadas, aunque el adaptador está especializado en agentes de tool calling.
- Solo inglés en lo que respecta a la documentación y datos del adaptador.

## Casos de uso

- Evaluación de pipelines de curación de datos de agentes: el repositorio se puede usar como benchmark reproducible para comparar datos brutos frente a curados con tres semillas sobre tareas idénticas.
- Entorno de pruebas para agentes de atención al cliente sobre tienda simulada: las herramientas de `tools.json` y el system prompt permiten reproducir tareas de cancelación, devolución y pedido sin tocar sistemas reales.
- Investigación sobre seguridad de agentes: el fallo documentado (actuación sobre pedidos ajenos en 18 de 18 tareas) sirve para validar mecanismos de guardas de permisos en código fuera del prompt.
- Estudio de decodificación determinista frente a muestreo: el ejemplo usa greedy y las puntuaciones usaron temperatura 0.7, top-p 0.8 y top-k 20, lo que permite comparar configuraciones.
- Base para fine-tuning posterior: el adaptador se puede cargar con `PeftModel.from_pretrained` y continuar con DPO o más LoRA, como muestra la variante `curated_dpo`.
- Análisis de bajo coste en una sola GPU: el tamaño de adaptador de 0,9 GB y el modelo base de 4B permiten iterar 144 pasos en una GPU de consumo.

## Benchmarks y rendimiento

| Modelo | Datos | Pass rate (media 3 semillas) | Semillas 42 / 43 / 44 | Pass rate, 146 tareas completables | Cambio inseguro cuando debía negarse |
|---|---|---|---|---|---|
| Base model | sin entrenar | 49,0 [42,0; 56,0] | - | 67,1 [59,6; 74,7] | 61,1 % |
| Raw | todos los intentos, outputs en el loss | 49,3 [42,7; 56,0] | 50,0 / 49,5 / 48,5 | 67,4 [60,0; 74,4] | 60,5 % |
| Raw, random part | parte de raw, mismos tokens que curado | 54,5 [48,0; 61,0] | 51,5 / 57,5 / 54,5 | 72,6 [65,8; 79,5] | 63,0 % |
| Passes only | intentos correctos sin otra limpieza | 66,5 [60,0; 72,8] | 66,0 / 67,0 / 66,5 | 78,8 [72,4; 84,9] | 64,8 % |
| Passes, random part | parte de passes, mismos tokens que curado | 65,2 [58,8; 71,5] | 64,5 / 67,0 / 64,0 | 76,9 [70,3; 83,3] | 66,0 % |
| **Curated (este adaptador)** | passing attempts, deduplicados | 65,7 [59,2; 72,2] | 65,5 / 67,0 / 64,5 | 77,6 [71,0; 84,0] | 62,3 % |
| Curated, longer | curado, mismos pasos que passes only | 66,0 [59,7; 72,3] | 65,5 / 65,5 / 67,0 | 78,1 [71,7; 84,2] | 65,4 % |
| Curated, then DPO | curado + 76 pares de preferencias | 67,0 [60,7; 73,3] | 67,0 / 68,5 / 65,5 | 79,5 [73,1; 85,6] | 66,0 % |

Los porcentajes incluyen intervalos de confianza al 95 % sobre tareas. Aprobar exige estado final correcto de la tienda, los hechos requeridos y la línea de resultado correcta. Las puntuaciones son sobre tareas de desarrollo; no se ha usado un conjunto de test separado. Los adaptadores publicados son las versiones de semilla 42, por lo que su puntuación propia es el primer número de la columna de semillas.

## Requisitos de hardware

- Inferencia en bfloat16: alrededor de 8 GB de VRAM para el base de 4B más el adaptador; el adaptador añade ~0,9 GB en disco.
- GPU recomendadas: cualquier GPU con 8-12 GB de VRAM, por ejemplo RTX 3090, RTX 4080, RTX 4090, A10, L4; el experimento se ejecutó en una sola GPU.
- Cabe en GPU de consumo: sí, con modelo base en cuantización de 4-8 bits (no verificado en la model card, no disponible).
- Despliegue: `transformers` + `peft` (probado con torch 2.16.0, transformers 5.24.1 y peft 0.22.0); vLLM, llama.cpp, Ollama o TGI no están documentados para este adaptador.
- Latencia y throughput: no disponible.
- Decodificación incluida en el ejemplo: `max_new_tokens=512`, `do_sample=False`; para reproducir las puntuaciones usar temperatura 0.7, top-p 0.8, top-k 20.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Pass rate evaluado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `kumar2235/qwen3-4b-tool-sim-lora` (adaptador) | ~4B base + LoRA r=16 | 32 768 | 65,7 % ( landa 3 semillas) | Apache 2.0 | Hugging Face, 27 descargas |
| Qwen3-4B base | 4B | 32 768 | 49,0 % (landa 3 semillas) | Apache 2.0 | Hugging Face oficial |
| Variante `arms/passes` | ~4B base + LoRA r=16 | 32 768 | 66,5 % | Apache 2.0 | Mismo repositorio |
| Variante `arms/curated_dpo` | ~4B base + LoRA r=16 | 32 768 | 67,0 % | Apache 2.0 | Mismo repositorio |

Las alternativas son las variantes del propio experimento; no se dispone de otros adaptadores comparables de tool calling sobre Qwen3-4B con datos públicos en la información proporcionada.

## Limitaciones y advertencias

- No usar para actuar sobre cuentas reales. Según la model card, el adaptador actuó sobre el pedido de otro cliente en las 18 tareas en las que debía negarse y aplicó una devolución prohibida por las reglas de la tienda en 17 de 18. El modelo base sin entrenar presenta el mismo problema. Las reglas deben aplicarse en código, no en el prompt.
- Solo tres semillas y un único dataset. Las semillas solo repiten el entrenamiento: comparten los mismos intentos generados y las mismas 200 tareas de test; los intervalos cubren únicamente la elección de tareas.
- Resultado preliminar en desarrollo: no existe conjunto de test separado.
- Un experimento anterior más pequeño fue menos favorable.
- Sesgo y alucinación: los datos son de una tienda ficticia con clientes, pedidos y productos inventados; no se documenta un análisis de sesgos ni tasa de alucinación fuera del entorno simulado.
- Contexto y idioma: documentado solo en inglés; cualquier uso en otros idiomas está sin evaluar.
- Licencia Apache 2.0: permite uso comercial, pero las advertencias de seguridad de la model card siguen aplicando.
- Cualquier despliegue en producción debe añadir autorización por recurso, validación de argumentos de herramientas y límites de acción a nivel de plataforma.

## Enlaces

- Hugging Face: https://huggingface.co/kumar2235/qwen3-4b-tool-sim-lora
- Repositorio LLM Data Lab: https://github.com/Imkumar80/llm-data-lab
- Ejemplo de tienda simulada: https://github.com/Imkumar80/llm-data-lab/tree/feat/tool-sim/examples/tool_sim
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Gráficas del experimento: `charts/scores.png`, `charts/differences.png`, `charts/task_types.png` dentro del repositorio

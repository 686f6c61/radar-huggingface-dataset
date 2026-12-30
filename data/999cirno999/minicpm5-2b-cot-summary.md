# 999Cirno999/MiniCPM5-2B-CoT-Summary

## Resumen

MiniCPM5-2B-CoT-Summary es un modelo de lenguaje de 2,5 mil millones de parametros especializado en resumir en tiempo real el razonamiento interno (chain-of-thought) de otros modelos de razonamiento, convirtiendolo en actualizaciones de progreso concisas en chino con estilo Claude. Lo desarrolla el usuario 999Cirno999 como fine-tune de openbmb/MiniCPM5-2B-SFT bajo licencia Apache-2.0, y se distribuye unicamente en formato GGUF (BF16 y UDQ8) para su uso con llama.cpp y llama-server.

El problema que resuelve es concreto: los flujos de razonamiento de modelos abiertos como DeepSeek, Qwen o GLM son muros verbosos de texto que resultan ilegibles para un usuario final durante una sesion de programacion o de razonamiento. Este modelo recibe el chunk mas reciente de ese razonamiento y emite una de tres acciones estrictas (PHASE, STEP o SKIP) con una latencia mediana de unos 165 ms en una GPU de portatil RTX 4080, sin filtrar etiquetas think en la salida. Su relevancia actual radica en que habilita interfaces de streaming tipo proxy y TUI sobre modelos de razonamiento abiertos, con un checkpoint de 2,99 GiB en cuantizacion UDQ8 que cabe en GPU de consumo.

La arquitectura subyacente es un transformer denso LlamaForCausalLM de 42 capas con 16 cabezas de atencion y 2 cabezas KV, con 2.516.756.480 parametros segun los metadatos del Hub. El repositorio ocupa 8,3 GB e incluye dos ficheros GGUF (BF16 lossless de ~4,69 GiB y UDQ8 de ~2,99 GiB). Aun no registra descargas ni likes, y su model card no documenta la longitud de contexto del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso LlamaForCausalLM (42 capas, 16 cabezas Q / 2 cabezas KV) |
| Parametros totales | 2.516.756.480 (~2,5B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (16 BPW), UDQ8 (10,20 BPW, mezcla BF16/Q8_0/Q6_K con RMSNorm en F32) |
| Idiomas soportados | Chino (zh, salida principal) e ingles (en, entrada) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de openbmb/MiniCPM5-2B-SFT y se entrena con SFT completo en BF16 durante 2 epocas, con LR coseno de 1,8e-5, 5% de warmup, tamano de batch efectivo 32 y paged_adamw_8bit. La perdida es entropia cruzada solo sobre las respuestas del asistente, con terminacion exacta en el token de fin de turno (id=130073). El mejor checkpoint alcanza eval_loss de 1,5865 y perplejidad de validacion de 4,89.

El dataset de destilacion contiene 32.280 muestras (30.837 de entrenamiento y 1.443 de validacion disjunta por trayectoria), generadas conjuntamente con Gemini 4 Neon High y ChatGPT 6.3 Astra High a partir de trayectorias de razonamiento de cinco familias de modelos abiertos (DeepSeek-V4.1-Flash-1214, Qwen4-35B-A3B, GLM-5.3-Flash, MiMo-V2.6-Flash y Hy4.1-Flash). El dataset no se redistribuye. La cuantizacion UDQ8 se exporta directamente desde BF16 sin intermedio F16 y se calibra con una imatrix especifica de 206k tokens (perplejidad final de calibracion 6,4317 +/- 0,05571). El protocolo de tres acciones (PHASE, STEP, SKIP) esta entrenado causalmente sobre el chunk entrante de razonamiento, y el mismo checkpoint admite proyeccion a modos de visualizacion zh_wozai y zh_outline sin romper la cache de prefijo KV.

## Capacidades

- Generacion de resumenes de progreso incrementales en chino a partir de chunks de razonamiento en bruto.
- Clasificacion causal de tres acciones estrictas: PHASE (~17%, cabecera de fase en negrita mas frase), STEP (~52%, frase unica que empieza por "我在" y conserva anclas concretas como nombres de fichero o funciones) y SKIP (~31%, filtrado de repeticiones y relleno).
- Detecta cambios de direccion del razonamiento y los marca con el prefijo "转折：".
- Cumplimiento de formato del 100% en 1.443 ejemplos de validacion, sin fugas de etiquetas think.
- Modos de visualizacion derivados: zh_wozai (solo frases) y zh_outline (solo cabeceras).
- Comprension de entrada en chino e ingles (tareas tecnicas y codigo).
- No es un modelo de razonamiento generativo: su rol es de observador/resumidor del razonamiento de otro modelo.
- Soporte de streaming por chunks compatible con llama-server y con el proxy cot-summary-proxy.

## Casos de uso

- Asistentes de programacion con streaming de progreso: integrado en un proxy delante de un modelo de razonamiento (DeepSeek, Qwen, GLM), convierte cada chunk de CoT en una linea legible para la interfaz mientras el modelo principal sigue pensando, con latencia mediana de 165 ms en GPU de portatil.
- Terminal interactiva (TUI) para agentes de codigo: el proyecto cot-summary-proxy consume las acciones PHASE/STEP/SKIP para mostrar cabeceras de fase y lineas de progreso sin saturar la pantalla, gracias al filtrado de relleno de la accion SKIP.
- Monitorizacion de agentes autonomos en CI/CD: al exponer las fases del agente como eventos estructurados (PHASE con prefijo de giro), los pipelines pueden registrar en que paso se produce un cambio de estrategia o un atascamiento.
- Trazabilidad y auditoria de razonamientos: las salidas STEP conservan anclas concretas (ficheros, funciones, variables, formulas), lo que permite reconstruir por donde paso un agente sin revisar el CoT completo en ingles o chino.
- Reduccion de coste en interfaces para usuarios no tecnicos: en lugar de mostrar el muro de texto crudo del razonamiento, la UI presenta frases en chino de unos 30 caracteres de mediana, lo que reduce el volumen mostrado y mejora la legibilidad.
- Modo voz o TTS de progreso: el modo zh_wozai (solo frases) sirve para narrar avances en audio usando frases cortas delimitadas por la propia salida del modelo.
- Filtro de ruido en registros de evaluacion: la accion SKIP (~31% de las salidas) permite descartar automaticamente repeticiones y verificaciones triviales al generar informes de un proceso de razonamiento largo.

## Benchmarks y rendimiento

Evaluacion con 1.443 ejemplos de validacion disjuntos por trayectoria, decodificacion greedy y enable_thinking=False. La model card no publica MMLU, HumanEval ni GSM8K para este modelo; los datos disponibles son de la tarea especifica de resumen de CoT frente a su variante de 1,08B:

| Metrica | MiniCPM5-1B-CoT-Summary | MiniCPM5-2B-CoT-Summary |
|---|---|---|
| Modelo base | openbmb/MiniCPM5-1B-SFT (~1,08B, 24L) | openbmb/MiniCPM5-2B-SFT (~2,5B, 42L) |
| Mejor val loss / PPL | 2,0577 / 7,83 | 1,5865 / 4,89 |
| Cumplimiento de formato | 100,0% (1.443/1.443) | 100,0% (1.443/1.443) |
| Fugas de etiquetas think | 0 (0,00%) | 0 (0,00%) |
| Tasa de duplicados frente a actualizaciones recientes | 0,0% | 0,0% |
| Longitud mediana del resumen | 30 caracteres | 30 caracteres |
| Precision global de la accion (3 clases) | 70,48% | 73,18% |
| PHASE precision / recall / F1 | 85,03% / 50,00% / 62,97% | 91,89% / 54,40% / 68,34% |
| STEP precision / recall / F1 | 70,41% / 83,66% / 76,47% | 69,88% / 91,18% / 79,12% |
| SKIP precision / recall / F1 | 65,00% / 58,53% / 61,60% | 75,09% / 51,42% / 61,04% |
| PPL final de calibracion imatrix | 10,4407 +/- 0,10459 | 6,4317 +/- 0,05571 |
| Tamano UDQ8 / BPW | 1,45 GiB (11,50 BPW) | 2,99 GiB (10,20 BPW) |
| Latencia llama-server (UDQ8, RTX 4080 Laptop) | p50 86,7 ms (p95 105,3 ms) | p50 164,6 ms (p95 242,1 ms) |

## Requisitos de hardware

- VRAM estimada: ~2,85 GB en cuantizacion UDQ8 (2,99 GiB de pesos) segun el autor en RTX 4080 Laptop con llama-server; el fichero BF16 de ~4,69 GiB requiere aproximadamente 5,5-6 GB de VRAM para inferencia comoda, mas el overhead de la cache KV.
- GPU recomendadas: RTX 4080 Laptop medida por el autor; por tamano, cabe en cualquier GPU con 8 GB o mas (RTX 3060 Ti, RTX 4070, RTX 4090, A10, L4) y en GPUs de datacenter (A100, H100) aunque estas ultimas quedarian sobredimensionadas.
- Cabe en GPU de consumo: si, con la cuantizacion UDQ8 en GPUs de 6-8 GB, incluidas portatiles.
- Opciones de despliegue: llama.cpp y llama-server (formato nativo GGUF); el proxy de streaming cot-summary-proxy esta pensado para acompanar a este despliegue. No se han publicado ficheros ni recetas para vLLM, TGI u Ollama.
- Latencia y throughput: p50 de 164,6 ms y p95 de 242,1 ms con UDQ8 en RTX 4080 Laptop segun llama-server; el throughput y el prefill medido no estan completamente documentados en la informacion disponible (la model card menciona un dato de live prefill / [SKIP] truncado).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM5-2B-CoT-Summary | ~2,5B (dense, 42L) | No disponible | Precisión 3 acciones 73,18%; PPL 4,89 | Apache-2.0 | GGUF en HF; 0 descargas, reciente |
| MiniCPM5-1B-CoT-Summary | ~1,08B (dense, 24L) | No disponible | Precisión 3 acciones 70,48%; PPL 7,83 | No disponible en la info | HF (variante hermana) |
| openbmb/MiniCPM5-2B-SFT | ~2,5B | No disponible | No disponible como resumidor de CoT | Apache-2.0 | HF (modelo base) |
| Modelos de razonamiento generales (DeepSeek, Qwen, GLM, MiMo, Hy) | Diversos | Diversos | No comparables directamente: generan CoT, no lo resumen | Diversas | Usados solo como fuente de trayectorias |

No se dispone de otros modelos publicos especializados en resumir el chain-of-thought de terceros dentro de la informacion proporcionada, por lo que la comparativa se limita a las variantes y al modelo base del mismo proyecto.

## Limitaciones y advertencias

- Modelo de proposito muy especifico: no es un modelo conversacional general ni de codigo; usarlo fuera del protocolo de resumen de CoT (acciones PHASE/STEP/SKIP) no esta evaluado.
- La salida esta fijada en chino; la entrada admite zh y en, pero un usuario que necesite resumenes en castellano no tiene cobertura documentada ni evaluada.
- Riesgo de alucinacion sobre las anclas: la action STEP junto con la instruccion de conservar nombres de ficheros y funciones es guiado por el texto de entrada, pero no hay evaluacion de fidelidad factua (solo de formato y clase de accion).
- Precisiones de clase bajas en la evaluacion: SKIP tiene recall del 51,42% y PHASE del 54,40% en la variante 2B, lo que implica que se cuelan filtraciones de relleno o giros no marcados en parte de las trayectorias.
- La longitud de contexto no se ha publicado: el diseno asume entradas de "chunks" recientes mas estado resumido, pero no hay garantia documentada de comportamiento con ventanas largas.
- Dataset privado y no redistribuido: no hay trazabilidad completa de los datos de entrenamiento ni posibilidad de reentrenar desde cero sin reconstruir el dataset.
- La model card declara que el dataset fue creado con modelos propietarios (Gemini, ChatGPT) mediante destilacion; verifica las condiciones de uso de tus proveedores antes de desplegarlo comercialmente, aunque la licencia del checkpoint es Apache-2.0.
- Depende de llama.cpp/GGUF: no hay pesos en safetensors ni integracion directa con vLLM o TGI, lo que limita el despliegue en infraestructuras que no usen llama.cpp.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la ficha, actualizado el mismo dia de creacion; no hay validacion independiente de la comunidad.
- Datos de rendimiento medidos por el autor en un unico equipo (RTX 4080 Laptop); la latencia en otro hardware puede variar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/999Cirno999/MiniCPM5-2B-CoT-Summary
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B-SFT
- Variante hermana de 1B: https://huggingface.co/999Cirno999/MiniCPM5-1B-CoT-Summary (referenciado en la model card; su identificador completo no aparece como enlace directo en la informacion disponible)
- Proxy de streaming y TUI companion: https://github.com/shuiyue-cmyk/cot-summary-proxy
- Papers, blogs y demos adicionales: no disponible

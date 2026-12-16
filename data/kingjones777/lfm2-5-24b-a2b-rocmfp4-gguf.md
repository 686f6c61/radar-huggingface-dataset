# kingjones777/LFM2.5-24B-A2B-ROCmFP4-GGUF

## Resumen

LFM2.5-24B-A2B-ROCmFP4-GGUF es una cuantizacion en 4 bits (formato ROCmFP4) del modelo base LiquidAI/LFM2.5-24B-A2B, publicada por el usuario kingjones777. Se trata de un modelo de lenguaje de tipo mixture-of-experts (MoE) con 23.971.587.712 parametros totales, 64 expertos con enrutamiento top-4, 40 capas (30 de convolucion corta con doble compuerta y 10 de atencion con consultas agrupadas), 2 capas densas iniciales, tamano oculto de 2048 y vocabulario de 128K con embeddings atados. Su contexto nativo es de 131K tokens.

La relevancia de esta ficha radica en que no es un modelo original, sino una receta de cuantizacion especifica orientada a hardware AMD Strix Halo (gfx1151, Ryzen AI Max+ 395, Radeon 8060S). El autor construye la cuantizacion a partir del archivo QAD (quantization-aware) del proveedor en lugar de BF16, lo que reduce la perplejidad de 16,0320 a 14,2330 en wikitext-2 (ratio 0,927 frente al Q4_K_M estandar). El archivo pesa 13.578.191.040 bytes (aproximadamente 13,6 GB) y requiere tipos de tensor ROCmFP4 (100 y superiores) que llama.cpp estandar no carga, por lo que solo funciona con el runtime Super ROC del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida: 40 capas (30 de convolucion corta con doble compuerta + 10 de atencion con consultas agrupadas), 2 capas densas iniciales, tamano oculto 2048 |
| Parametros totales | 23.971.587.712 |
| Parametros activos | no disponible (64 expertos, top-4) |
| Longitud de contexto | 131K tokens nativos |
| Tipos de cuantizacion | Q4_0_ROCMFP4 (4,53 bits por peso), embedding/head en Q6_K, routers/norms/exp_probs_b/estado de convolucion en F32 |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (other) |
| Formato de pesos | GGUF (un unico archivo: LFM2.5-24B-A2B-Q4_0_ROCMFP4_LEAN.gguf) |

## Arquitectura y entrenamiento

El modelo base LFM2.5-24B-A2B emplea una arquitectura MoE con 64 expertos y enrutamiento top-4, combinando 30 capas de convolucion corta con doble compuerta y 10 capas de atencion con consultas agrupadas, precedidas por 2 capas densas. El tamano oculto es de 2048 y el vocabulario de 128K con embeddings atados. El modelo no incluye cabeza MTP (multi-token prediction).

La cuantizacion ROCmFP4 se construyo con una receta denominada LEAN aplicada sobre el archivo QAD-Q4_0 del proveedor, no sobre BF16. El proceso consistio en convertir el QAD a F16 con `llama-quantize --allow-requantize` y despues aplicar `superroc-quant` con el preset de proteccion `lfm2moe-v0`, que mantiene el tensor `token_embd.weight` en Q6_K. El resultado son 428 tensores a 4,53 bits por peso: todos los expertos, proyecciones de atencion, proyecciones de convolucion corta y matrices feed-forward densas quedan en Q4_0_ROCMFP4, mientras que routers, normas, `exp_probs_b` y el estado de convolucion corta permanecen en F32. No se dispone de informacion sobre los datos de entrenamiento, tokens vistos ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en formato chat.
- Razonamiento y generacion de codigo (medido a 101,8 tok/s de media en 6 prompts de codigo).
- Soporte de tool calling en el formato pythonico propio del modelo: llamadas requeridas, con nombre, en paralelo y en streaming. En las pruebas del autor, 7/7 llamadas correctas con `tool_choice` required y 6/7 en modo auto.
- Capacidad de agentes y razonamiento multi-paso mediante tool calling encadenado.
- Prompt cache funcional: un prompt repetido de 2.412 tokens alcanza el primer token en 2,2 ms.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- No incluye vision, audio ni cabeza MTP.

## Casos de uso

- Asistente de codigo local en estaciones AMD Strix Halo: con 13,6 GB de peso y 101,8 tok/s de generacion en codigo, el modelo puede servir como copiloto de programacion offline en un Ryzen AI Max+ 395 con 128 GB de memoria unificada, sin depender de la nube.
- Automatizacion de agentes con tool calling: el soporte verificado de llamadas requeridas, paralelas y en streaming permite integrar el modelo en flujos de agentes que invocan APIs o funciones locales en un bucle multi-paso.
- Atencion al cliente conversacional en local: el contexto nativo de 131K tokens y la cache de prompt (2,2 ms hasta el primer token en prompts repetidos) lo hacen adecuado para conversaciones multi-turno con historial largo en despliegues privados.
- Procesamiento de documentos largos: la ventana de 131K tokens permite resumir, extraer informacion o responder preguntas sobre documentos extensos sin troceado agresivo.
- Inferencia en hardware AMD con memoria unificada: al estar cuantizado especificamente para gfx1151 y usar ROCmFP4, es una opcion para servidores y equipos de sobremesa con GPU integrada Radeon 8060S que no pueden ejecutar modelos de 24B en BF16.
- Evaluacion y experimentacion con cuantizaciones de bajo bit: el archivo sirve como referencia reproducible (receta LEAN, manifiesto y preset de proteccion documentados) para investigadores que comparan perplejidad y velocidad de cuantizaciones 4-bit en MoE.

## Benchmarks y rendimiento

Rendimiento medido en AMD Ryzen AI Max+ 395 (Radeon 8060S, gfx1151), 128 GB, ROCm 7.13.0, una peticion a la vez, temperatura 0, cache de prompt fria y sin drafter:

| Medicion | Resultado |
|---|---:|
| Procesamiento de prompt (1518 tokens) | 2459,2 tok/s |
| Generacion tras ese prompt (hasta 256 tokens) | 97,8 tok/s |
| Generacion de codigo (6 prompts, hasta 256 tokens, media) | 101,8 tok/s (rango 101,7-101,8) |
| Llamadas a herramienta correctas, required / auto | 7/7 / 6/7 |

Calidad en perplejidad sobre wikitext-2 test (contexto de 512 tokens, 320 chunks) con llama.cpp (build ROCmFPX), ratio frente al Q4_K_M estandar (menor es mejor):

| Build | Perplejidad | Ratio vs stock |
|---|---:|---:|
| Vendor QAD-Q4_0 | 13,9774 | 0,910 |
| Este archivo (LEAN desde QAD) | 14,2330 | 0,927 |
| Stock Q4_K_M | 15,3536 | 1,000 |
| LEAN desde BF16 | 16,0320 | 1,044 |

En Super ROC, el archivo servido lee 14,5655 en la ruta de decode y 14,5154 en prefill por lotes, frente a 14,5560 en llama.cpp (build ROCmFPX) con el mismo archivo y texto.

## Requisitos de hardware

- VRAM/memoria: el archivo GGUF ocupa 13.578.191.040 bytes (aproximadamente 13,6 GB); se necesita al menos esa cantidad de memoria unificada o VRAM mas margen para el contexto KV y buffers de ejecucion.
- GPU objetivo: AMD Ryzen AI Max+ 395 con Radeon 8060S (gfx1151), 128 GB, ROCm 7.13.0. Los tipos de tensor ROCmFP4 (100 y superiores) no los carga llama.cpp estandar.
- Compatibilidad con GPU de consumo: solo verificada en Strix Halo; no hay datos de otras GPU AMD ni NVIDIA.
- Despliegue: runtime Super ROC (`superroc serve`), con el comando documentado: `GPU_MAX_HW_QUEUES=2 superroc serve --host 127.0.0.1 --port 8080 llm -m /path/to/LFM2.5-24B-A2B-Q4_0_ROCMFP4_LEAN.gguf --served-model-name lfm2.5 --context 32768`. No es compatible con vLLM, Ollama ni llama.cpp estandar segun la model card.
- Latencia y throughput: 2459,2 tok/s de prefill, 97,8 tok/s de generacion general y 101,8 tok/s en codigo, medidos en Super ROC. El autor recomienda servir sin drafter: DSpark produce texto identico al modo sin drafter pero a la mitad de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad wikitext-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este archivo (LEAN ROCmFP4) | 23,97B (MoE top-4) | 131K | 14,2330 (ratio 0,927) | lfm1.0 | GGUF, solo Super ROC |
| Vendor QAD-Q4_0 | 23,97B (MoE top-4) | 131K | 13,9774 (ratio 0,910) | lfm1.0 | GGUF del proveedor |
| Stock Q4_K_M | 23,97B (MoE top-4) | 131K | 15,3536 (ratio 1,000) | lfm1.0 | GGUF, llama.cpp estandar |
| LEAN desde BF16 | 23,97B (MoE top-4) | 131K | 16,0320 (ratio 1,044) | lfm1.0 | GGUF, solo Super ROC |

La comparativa se limita a variantes del mismo modelo base porque la informacion disponible no incluye datos de modelos de terceros de tamano o tarea comparable.

## Limitaciones y advertencias

- Compatibilidad restringida: los tipos de tensor ROCmFP4 (100 y superiores) no se cargan en llama.cpp estandar; el archivo solo se ha probado con el runtime Super ROC del autor.
- Rendimiento especifico de hardware: todas las mediciones corresponden a un Ryzen AI Max+ 395 con 128 GB y ROCm 7.13.0; no hay datos para otras configuraciones.
- Sin drafter: el modelo no trae cabeza MTP y DSpark reduce la velocidad a la mitad, por lo que la decodificacion especulativa no es una opcion practica en esta configuracion.
- Perplejidad ligeramente superior al archivo QAD del proveedor (14,2330 frente a 13,9774), aunque mejor que el Q4_K_M estandar.
- Riesgo de alucinacion y sesgos: no hay informacion publicada en la model card sobre sesgos, tasas de alucinacion ni evaluaciones de seguridad.
- Idiomas: no se especifican los idiomas soportados; la model card no incluye datos multilingues.
- Licencia lfm1.0: es una licencia "other" con terminos propios; deben revisarse las restricciones de uso comercial en el enlace de licencia antes de desplegar en produccion.
- Tool calling: 6/7 aciertos en modo auto, lo que implica un margen de error en llamadas automaticas que conviene validar en produccion.
- Repositorio con pocas descargas (344) y un solo like en el momento de la consulta; es una publicacion de terceros, no oficial de LiquidAI.

## Enlaces

- Hugging Face: https://huggingface.co/kingjones777/LFM2.5-24B-A2B-ROCmFP4-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-24B-A2B
- Licencia: https://huggingface.co/LiquidAI/LFM2.5-24B-A2B/blob/main/LICENSE
- Runtime Super ROC: https://github.com/kingjones30/superroc

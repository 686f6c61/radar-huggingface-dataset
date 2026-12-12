# Hanlard/ProtScribe-CoT

## Resumen

ProtScribe-CoT es un modelo de lenguaje especializado en diseno de proteinas desarrollado por Hanlard, derivado de Qwen/Qwen3.5-9B mediante ajuste fino supervisado (SFT) de parametros completos. Su tarea es convertir una lista de palabras clave funcionales (dominios InterPro, terminos GO, familias, sitios activos) en una secuencia de aminoacidos disenada, emitiendo antes una traza de razonamiento explicita en etiquetas think. Forma parte de la familia ProtScribe de 9B descrita en el articulo "Toward Bounded Recursive Self-Improvement in Protein Design" (bioRxiv, 2026).

El modelo resuelve el problema de la generacion de proteinas condicionada por restricciones funcionales, un escenario donde los LLM generalistas suelen producir secuencias invalidas o sin coherencia estructural. La variante CoT anade un scratchpad de contabilidad de residuos antes de comprometerse con la secuencia final, lo que facilita la inspeccion del proceso de diseno.

Con 9.475.349.744 parametros en bf16 y un repositorio de 19 GB, se distribuye bajo licencia Apache 2.0, lo que permite uso comercial. Es relevante ahora porque combina razonamiento explicito con un dominio cientifico de nicho y ofrece pesos abiertos, algo poco habitual en modelos de diseno de proteinas de esta escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (backbone Qwen3.5-9B), multimodal image-text-to-text |
| Parametros totales | 9.475.349.744 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (4 shards, bf16, 18,9 GB) |

## Arquitectura y entrenamiento

El modelo parte del checkpoint de preentrenamiento continuado `v2.3max-ep1` (epoca 1) de la familia ProtScribe, que a su vez se inicializa desde Qwen/Qwen3.5-9B. Sobre esa base se aplico un ajuste fino supervisado de parametros completos durante 1 epoca sobre 1.243.751 ejemplos de chain-of-thought, con el checkpoint resultante denominado `qa-locvar-think-1243k-v23max-full`. La tarea de entrenamiento sigue el formato: palabras clave de funcion, traza de razonamiento y secuencia de proteina delimitada en un span `<protein>...</protein>`.

La innovacion principal es el formato de razonamiento: el turno del asistente contiene un parrafo de razonamiento con contabilidad de residuos (por ejemplo, la suma `res_6 + res_7 + ... + res_23` para ensamblar fragmentos en orden de cadena) antes de emitir la secuencia final. El modelo hereda la arquitectura multimodal del backbone Qwen3.5, aunque su uso documentado se centra en generacion de texto. No se detalla en la informacion disponible la composicion exacta del dataset de entrenamiento ni si hubo etapas de RLHF o DPO en este checkpoint concreto.

## Capacidades

- Generacion de secuencias de proteinas a partir de palabras clave funcionales (dominios, familias, superfamilias, sitios conservados y activos, funciones moleculares de estilo InterPro/GO).
- Razonamiento explicito en etiquetas think antes de emitir la respuesta, con traza de contabilidad de residuos.
- Emision de la secuencia final dentro de un span `<protein>...</protein>` parseable.
- Capacidades de texto conversacional heredadas del backbone Qwen3.5-9B.
- Procesamiento image-text-to-text segun la etiqueta del pipeline del backbone (no documentado para la tarea de diseno).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas a ingles segun la model card.

## Casos de uso

- Diseno de proteinas guiado por funcion: dado un listado de terminos InterPro/GO, el modelo genera candidatos de secuencia y una traza que documenta como se satisfacen las restricciones de familia y plegamiento, util para revision manual por bioinformaticos.
- Generacion de pools de candidatos para cribado: produce multiples secuencias por prompt (la familia se evalua con diez candidatos por prompt a temperatura 0,6 y top-p 0,95) que pueden filtrarse posteriormente con ESMFold o InterProScan.
- Ingenieria de proteinas con restricciones de dominio: cuando se requiere integrar varios dominios funcionales en una sola cadena, la traza de contabilidad de residuos ayuda a verificar el ensamblaje en orden.
- Investigacion en razonamiento cientifico: el scratchpad permite estudiar como un LLM descompone restricciones biologicas antes de decidir, util para trabajos sobre interpretabilidad y self-improvement acotado.
- Prototipado en pipelines de descubrimiento: integrable via transformers en flujos que convierten especificaciones funcionales en secuencias iniciales antes de validacion estructural.
- Docencia y formacion en biologia computacional: la traza visible sirve como material didactico sobre el razonamiento detras del diseno de proteinas condicionado por funcion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks para este checkpoint CoT en la informacion disponible. La model card indica explicitamente que este checkpoint no ha sido evaluado en ProteinArena. Los resultados de la familia principal (que no incluyen este CoT) son los siguientes:

| Etapa | Repositorio | Recompensa validacion ProTrek (x100) | ProteinArena SR / Rep5 / pLDDT / InterPro / Novelty |
|---|---|---|---|
| Preentrenamiento continuado | ProtScribe-CPT | +3,23 a +7,01 sobre base | 93,07 / 0,46 / 78,35 / 69,66 / 27,67 |
| SFT | ProtScribe-SFT | 14,92 | 100,00 / 0,56 / 77,69 / 78,11 / 29,29 |
| RL etapa 1 | ProtScribe-RL-Stage1 | 23,74 | 99,89 / 0,66 / 71,19 / 68,09 / 34,01 |
| RL etapa 2 | ProtScribe-RL-Stage2 | 29,18 | ~99 validez / pLDDT 75,8 (grupo dificil) |
| Referencia: datos de laboratorio | -- | 28,44 | -- |
| Referencia: Claude Opus 5 (0813) | -- | 25,24 | 79,89 / 1,12 / 76,23 / 75,90 / 34,05 |

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 19 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda al menos 24 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S para despliegue en bf16; RTX 4090 (24 GB) puede alojar los pesos en bf16 pero con margen ajustado.
- Cabe en GPU de consumo: si, en RTX 4090 o superiores, aunque con cuantizacion (no se publican pesos cuantizados) seria mas holgado.
- Opciones de despliegue: transformers (libreria declarada); vLLM, llama.cpp, Ollama y TGI no estan documentados en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ProtScribe-CoT | 9,47B | no disponible | Diseno de proteinas con CoT | apache-2.0 | Pesos abiertos |
| ProtScribe-SFT | 9B | no disponible | Diseno de proteinas directo | apache-2.0 | Pesos abiertos |
| ProtScribe-RL-Stage2 | 9B | no disponible | Diseno de proteinas con RL | apache-2.0 | Pesos abiertos |
| Claude Opus 5 (0813) | no disponible | no disponible | Uso general / referencia | propietaria | Solo API |

## Limitaciones y advertencias

- La traza de razonamiento debe tratarse como scratchpad: puede contener contabilidad de residuos incorrecta o plausible pero no verificada; no debe interpretarse como garantia de correccion.
- Es necesario parsear el span `<protein>...</protein>` en lugar de la completion completa, ya que el texto previo incluye razonamiento.
- El modelo solo soporta ingles segun la model card.
- No hay resultados de benchmarks publicados para este checkpoint concreto; su calidad relativa frente a ProtScribe-SFT no esta cuantificada.
- Riesgo de alucinacion en la generacion de secuencias: las proteinas producidas requieren validacion estructural (pLDDT con ESMFold) y funcional (InterProScan) antes de cualquier uso experimental.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero la validacion biologica y las implicaciones de bioseguridad del diseno de proteinas quedan bajo responsabilidad del usuario.
- Longitud de contexto no documentada, lo que limita la planificacion de prompts con listas de palabras clave extensas.

## Enlaces

- Hugging Face: https://huggingface.co/Hanlard/ProtScribe-CoT
- Coleccion de modelos: https://huggingface.co/collections/Hanlard/protscribe-9b-protein-design
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- ProtScribe-CPT: https://huggingface.co/Hanlard/ProtScribe-CPT
- ProtScribe-SFT: https://huggingface.co/Hanlard/ProtScribe-SFT
- ProtScribe-RL-Stage1: https://huggingface.co/Hanlard/ProtScribe-RL-Stage1
- ProtScribe-RL-Stage2: https://huggingface.co/Hanlard/ProtScribe-RL-Stage2
- Articulo bioRxiv: https://www.biorxiv.org/content/10.64898/2026.12.01.770703v5
- DOI: https://doi.org/10.64898/2026.12.01.770703
- Repositorio GitHub: https://github.com/HanlardResearch/ProtScribe-protein-design
- Curvas de entrenamiento RL (SwanLab): https://swanlab.cn/@Hanlard_ZH_PCL/ProtScribe-2Stage-RL-Public/v1/392wng/runs

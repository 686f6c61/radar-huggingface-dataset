# loom-draft/lmstudio-community-gemma-4-E2B-it-loom

## Resumen

`loom-draft/lmstudio-community-gemma-4-E2B-it-loom` es un paquete de despliegue para el runtime Loom (ecosistema ROCm/hrx-system) que empaqueta el checkpoint GGUF `gemma-4-E2B-it-Q4_K_M.gguf` de LM Studio Community, derivado a su vez del modelo Gemma 4 E2B instruction-tuned de Google. No es un modelo nuevo ni un fine-tune: es una conversión de formato (programas `.loom` y una tarjeta `model.json`) generada automaticamente con la herramienta `loom-port`, sin intervencion de un LLM en el proceso.

Su relevancia es acotada pero concreta: permite ejecutar el modelo sobre GPU AMD Strix Halo (APU con memoria unificada) mediante el servidor `loom-serve` con API compatible con OpenAI, ofreciendo mejor throughput de decodificacion que llama.cpp ROCm en el mismo hardware. Es un paquete experimental ("draft runtime") publicado por un autor de terceros, con 71 descargas y 0 likes en el momento de la consulta, y cuyos propios tests de correctitud figuran como "sin evidencia".

El modelo base Gemma 4 E2B se presenta como un modelo de ~2B parametros (la nomenclatura "E2B" sugiere una variante eficiente de ese orden de magnitud) con capacidades multimodales en su version upstream, aunque el runtime Loom no expone imagen ni audio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (no se detalla en la informacion proporcionada; el modelo base es Gemma 4 E2B) |
| Parametros totales | No disponible (la nomenclatura E2B sugiere ~2B, sin confirmar) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por peticion (segun la tabla de features del paquete Loom) |
| Tipos de cuantizacion | Q4_K_M (unica incluida en el paquete) |
| Idiomas soportados | No disponibles |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint original) empaquetado como programas `.loom` + `model.json` para el runtime Loom |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base Gemma 4 E2B en la documentacion proporcionada: no se especifica si es un transformer denso, MoE, hibrido o SSM, ni el numero exacto de capas, dimensiones o cabezas de atencion. Tampoco hay datos sobre el corpus de entrenamiento, numero de tokens, composicion del dataset ni si se aplicaron tecnicas de RLHF, DPO o similares. La unica referencia es que se trata de la variante instruction-tuned (`-it`) de Gemma 4 E2B, distribuida originalmente por LM Studio Community en formato GGUF.

La innovacion tecnica relevante de este repositorio no esta en el modelo sino en el runtime: Loom compila kernels especificos para la GPU Strix Halo a partir del GGUF sin modificar los pesos, y el paquete incluye un preset con `completion_spin_ns=4294967295` (espera activa de finalizacion en GPU) y `--pool_backing=fixed` (reserva fija del pool de memoria). Segun las mediciones del autor, esto produce un 12-16 % mas de velocidad de decodificacion que llama.cpp ROCm, a costa de un prefill entre un 37 % y un 49 % mas lento.

## Capacidades

- Generacion de texto en formato conversacional (chat) mediante API compatible con OpenAI (`/v1/chat/completions`).
- Longitud de contexto de 40.960 tokens por peticion.
- Concurrencia limitada a 1 peticion simultanea.
- Limite de salida de 4.096 tokens (valor `max_tokens` del preset).
- Tool calling / function calling: no determinado en la documentacion del paquete.
- Razonamiento / modo thinking: no determinado.
- Razonamiento multi-paso / agentes: no determinado.
- Capacidades multilingues: no disponibles.
- Entrada de imagen: no soportada por Loom (el modelo upstream si la tiene, segun la propia model card).
- Entrada/salida de audio: no soportada por Loom (el modelo upstream si la tiene).
- Decodificacion especulativa: no aplicable (no hay cabeza MTP en el GGUF ni drafter publicado para este modelo exacto).

## Casos de uso

- Chat local en APU AMD Strix Halo: el paquete esta disenado para ejecutarse con `loom-serve` sobre `amdgpu://`, aprovechando la memoria unificada del chip y ofreciendo una API compatible con OpenAI para integrarse en aplicaciones de escritorio o prototipos sin GPU dedicada.
- Evaluacion de rendimiento de runtimes alternativos: sirve como banco de pruebas para comparar Loom frente a llama.cpp ROCm/Vulkan en el mismo GGUF, mismo prompt y mismo hardware; el autor publica la metodologia y los numeros en la model card.
- Procesamiento de documentos de hasta 32k tokens: con 40.960 tokens de contexto y un prefill medido de 2.864,8 tok/s a 32k, es viable resumir o extraer informacion de documentos largos en una sola peticion, aunque el prefill es mas lento que en llama.cpp.
- Generacion de texto interactiva de baja latencia: la decodificacion de 110,7 tok/s en prompt corto (106,5 tok/s con 2k de contexto) permite respuestas casi en tiempo real en un unico hilo de conversacion.
- Integracion en pipelines con API OpenAI: al exponer `/v1/chat/completions`, puede sustituir a un endpoint remoto en herramientas que ya hablan el protocolo OpenAI, siempre que se acepte la limitacion de 1 peticion concurrente.
- Pruebas de portabilidad de pesos GGUF: util para validar que un mismo checkpoint Q4_K_M produce salidas coherentes en distintos motores de inferencia, aunque los tests de correctitud del paquete figuran como no superados.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card, medidos en runners AMD DevLab Dispatch Strix Halo a 85 W, comparando Loom frente a la mejor variante de llama.cpp (ROCm o Vulkan):

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 110,7 | +16 % |
| Decode tok/s, contexto 2k | 106,5 | +12 % |
| Decode tok/s, contexto 32k | 84,6 | +16 % |
| Prefill tok/s, documento 1k | 4.658,4 | -45 % |
| Prefill tok/s, documento 2k | 4.538,8 | -49 % |
| Prefill tok/s, documento 8k | 4.608,8 | -43 % |
| Prefill tok/s, documento 16k | 3.755,1 | -43 % |
| Prefill tok/s, documento 32k | 2.864,8 | -37 % |
| 4 streams, decode agregado | No medido | No medido |
| Decodificacion especulativa | No aplicable | No aplicable |

Metodologia declarada: mediana de 3 sesiones, llama.cpp ROCm b1411 con `-ngl 99 -cram 0 -c 65536 -np 1`, sin barrido de ajustes en ninguno de los dos motores. No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; un GGUF Q4_K_M de un modelo de ~2B parametros suele ocupar del orden de 1,5-2 GB, pero el dato no figura en la documentacion.
- GPU objetivo: AMD Strix Halo (APU con memoria unificada), unica plataforma validada en las mediciones del autor.
- GPU recomendadas: no disponibles; el paquete esta orientado a ROCm/hrx-system y no se mencionan A100, H100 ni RTX 4090.
- Compatibilidad con GPU de consumo: no confirmada; el runtime Loom y los programas `.loom` generados son especificos para Strix Halo.
- Despliegue: `loom-serve` (instalado via `pipx install "hrx-loom[hf]==0.3.0"`) o Lemonade (`lemonade pull loom-draft/lmstudio-community-gemma-4-E2B-it-loom`). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI con este paquete concreto.
- Latencia y throughput: 110,7 tok/s de decode en prompt corto y 4.658,4 tok/s de prefill en documento de 1k, segun las mediciones del autor en Strix Halo a 85 W.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma-4-E2B-it via Loom (este paquete) | No disponible (~2B por nomenclatura) | 40.960 | 110,7 tok/s decode, 4.658,4 tok/s prefill (Strix Halo, 85 W) | MIT | Hugging Face, runtime Loom draft |
| lmstudio-community/gemma-4-E2B-it-GGUF | No disponible (~2B) | No disponible | Referencia de comparacion en la model card (llama.cpp ROCm) | No disponible | Hugging Face |
| Gemma 4 E2B-it upstream (Google) | No disponible (~2B) | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para comparar con alternativas de otros fabricantes (por ejemplo, modelos de ~2B de Meta, Qwen o Mistral); la informacion proporcionada solo cubre el checkpoint base y este paquete.

## Limitaciones y advertencias

- Runtime en estado draft: los programas `.loom` provienen de un commit concreto de `loom-port` (`c78994a957`) y no pueden servirse con `hrx-loom` 0.3.0 publicado ni con Lemonade; es necesario compilar `loom-serve` desde ese commit.
- Tests de correctitud no superados: `kernel_tests`, `golden`, `compare` y `kl` figuran como "sin evidencia" en la model card, por lo que no hay garantia publicada de equivalencia numerica con la implementacion de referencia.
- Concurrencia limitada a 1 peticion simultanea, lo que descarta escenarios de servidor multiusuario.
- Prefill entre un 37 % y un 49 % mas lento que llama.cpp, lo que penaliza el procesamiento de documentos largos frente a la decodificacion.
- Sin soporte de imagen ni audio en Loom, pese a que el modelo upstream si los soporta.
- Tool calling, modo razonamiento y estrategia de muestreo figuran como "no determinados".
- Idiomas soportados no documentados.
- Riesgo de alucinacion y sesgos: no hay informacion especifica en la documentacion proporcionada; aplican los riesgos generales de un modelo conversacional de ~2B.
- Licencia MIT declarada, pero la licencia del modelo base Gemma 4 E2B no se detalla en la informacion disponible y podria imponer condiciones adicionales al uso comercial.
- Plataforma muy restringida: solo validado en AMD Strix Halo con ROCm/hrx-system.
- Repositorio con 0 likes y 71 descargas, mantenido por un autor de terceros (`loom-draft`); no es un artefacto oficial de Google ni de LM Studio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/lmstudio-community-gemma-4-E2B-it-loom
- Modelo base en Hugging Face: https://huggingface.co/lmstudio-community/gemma-4-E2B-it-GGUF
- Generador `loom-port`: https://github.com/loom-fun/loom-port
- Commit de `loom-port` usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (servidor de modelos): https://lemonade-server.ai/docs/guide/install/
- Run de DevLab Dispatch con las mediciones: https://github.com/loom-fun/loom-port/actions/runs/50154703891

Nota: los resultados de busqueda web devueltos corresponden a Loom (la herramienta de grabacion de pantalla y la marca de ropa), sin relacion con el runtime Loom descrito en esta ficha, por lo que se han descartado.

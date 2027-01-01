# BH-Language-AI/gama-2p4b-general-v18kn-GGUF

## Resumen

gama-2p4b-general-v18kn-GGUF es la version cuantizada en formato GGUF del modelo de lenguaje gama-2p4b-general-v18kn, desarrollado por BH-Language-AI. Se trata de un modelo de 2.317 millones de parametros (aproximadamente 2,4B) entrenado desde cero con una arquitectura propia denominada `bs_llm`, orientado a generacion de texto en bosnio, croata y serbio (bs, hr, sr). Resuelve la necesidad de un modelo abierto y ligero para lenguas sud eslavas, un nicho tradicionalmente poco cubierto por los modelos multilingues dominantes.

El modelo es relevante porque combina entrenamiento from-scratch, licencia Apache 2.0 y cuantizaciones listas para ejecucion local con llama.cpp y Ollama en equipos de consumo. El autor reporta un resultado de 193/360 (53,6 micro / 54,0 macro) en una evaluacion held-out de 360 items con rubrica, ademas de un 55% en tareas de tool calling y un 97,1% en capacidad de rechazo (REFUSE). La longitud maxima de contexto es de 1024 tokens, lo que lo limita a conversaciones y prompts cortos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `bs_llm` propia desde cero (transformer con RoPE, RMSNorm, SwiGLU, embeddings atados, 34 capas); exportada a layout Llama de HF |
| Parametros totales | 2.316.987.648 (~2,4B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | Q4_K_M (~1,4 GB) y Q8_0 (~2,3 GB); conversion F16 previa |
| Idiomas soportados | Bosnio (bs), croata (hr), serbio (sr) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp y Ollama); pesos base en safetensors en el repo base |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer densa propia (`bs_llm`) de 34 capas con RoPE, normalizacion RMSNorm, activacion SwiGLU y embeddings atados (tied embeddings). El vocabulario es de 65.536 tokens con un tokenizador BPE propio (`bs-65k`) y EOS = `</s>`, con `add_bos_token=false`. Para la exportacion a GGUF, los pesos se convirtieron primero al layout Llama de Hugging Face (dividiendo qkv en q/k/v) y despues se exportaron con `convert_hf_to_gguf.py` en F16 y se cuantizaron con `llama-quantize` a Q8_0 y Q4_K_M.

No se ha proporcionado informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO; estos datos figuran como no disponibles en la informacion disponible. El autor menciona un proceso de SFT para el formato de herramientas (con 6 firmas de herramientas y formato `<tool_call>Ellipsis</tool_call>`) asociado a modelos de la misma familia (`det4`, `det1`) y un dataset de SFT de herramientas denominado `BH-Language-AI/gama-det-tool-sft`. La comprobacion de cordura del autor indica que la generacion en llama-cli mantiene la estructura entre F16, Q8_0 y Q4_K_M (mismo prompt, mismo estilo de tool call), aunque los resultados numericos en runtime cuantizado difieren de transformers.

## Capacidades

- Generacion de texto conversacional en bosnio, croata y serbio con formato de chat `"Korisnik: ...\nAsistent:"`.
- Razonamiento basico y respuesta a preguntas de conocimiento general, segun los resultados de la rubrica held-out.
- Rechazo controlado de peticiones no validas (REFUSE 97,1% en la evaluacion del autor).
- Soporte de tool calling / function calling en los modelos de la familia (formato `<tool_call>Ellipsis</tool_call>`), condicionado a usar el system prompt exacto del dataset de SFT de herramientas.
- Formato de prompt multi-turno con turnos `Sistem:`, `Korisnik:` y `Asistent:`.
- Capacidad multilingue limitada a bs, hr y sr; no se declaran capacidades en otros idiomas.
- No se declaran capacidades de vision, audio, modo thinking ni agentes multi-paso autonomos.

## Casos de uso

- Atencion al cliente en lengua sud eslava: el modelo gestiona conversaciones cortas en bosnio, croata y serbio con el formato de prompt documentado, adecuado para FAQs y consultas moderadas.
- Autocompletado y redaccion asistida en aplicaciones locales: la cuantizacion Q4_K_M (~1,4 GB) permite ejecutar el modelo en portatil con RAM limitada usando llama.cpp u Ollama.
- Clasificacion y etiquetado de textos breves en bs/hr/sr: prompts de una o dos frases dentro de la ventana de 1024 tokens.
- Filtrado y moderacion con rechazo de peticiones no validas: el 97,1% de REFUSE lo hace adecuado como capa de rechazo en pipelines locales.
- Demos educativas y prototipos de IA en lengua materna: el modelo es from-scratch y Apache 2.0, lo que facilita su uso en formacion y experimentacion.
- Integracion en aplicaciones de escritorio mediante Ollama: el comando `ollama run hf.co/BH-Language-AI/gama-2p4b-general-v18kn-GGUF` permite desplegar el modelo sin infraestructura en la nube.
- Evaluacion de pipelines de tool calling en lengua local: usar el system prompt del dataset `gama-det-tool-sft` para pruebas de regression en llama.cpp.

## Benchmarks y rendimiento

Resultados reportados por el autor en la evaluacion held-out de 360 items con rubrica (numeros del repo base en transformers, no re-evaluados en llama.cpp):

| Metrica | Resultado |
|---|---|
| Rubrica held-out (micro) | 193/360 = 53,6 |
| Rubrica held-out (macro) | 54,0 |
| FACT | 8,6% |
| TOOL | 55% |
| REFUSE | 97,1% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor indica que la cuantizacion GGUF no se ha re-evaluado con el benchmark de herramientas y recomienda usarla como comprobacion de regresion.

## Requisitos de hardware

- VRAM estimada: Q4_K_M (~1,4 GB de pesos) cabe en ~2 GB de VRAM o RAM; Q8_0 (~2,3 GB) requiere ~3 GB.
- GPU recomendadas: cualquier GPU de consumo con 4 GB o mas (RTX 3060, RTX 4060, RTX 4090) y GPUs de datacenter (A100, H100) aunque estas ultimas son sobredimensionadas para el modelo.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 4 GB o mas; tambien en CPU.
- Opciones de despliegue: llama.cpp (`llama-cli`), Ollama (etiqueta `endpoints_compatible` en el Hub), y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponibles; el autor no publica mediciones. Como referencia, los parametros del comando de ejemplo usan `-n 64 --temp 0 -c 1024`.

## Comparativa con modelos similares

No se dispone de comparativas publicadas dentro de la informacion proporcionada. Se indican a continuacion las caracteristicas del modelo frente a referencias genericas de la misma categoria (modelos densos de ~2-3B con GGUF y licencia permisiva), sin datos de rendimiento para el modelo:

| Modelo | Parametros | Contexto | Licencia | Formato | Benchmark publicado |
|---|---|---|---|---|---|
| gama-2p4b-general-v18kn | ~2,4B | 1024 | Apache 2.0 | GGUF, safetensors | Rubrica propia 53,6/54,0 |
| Alternativas de ~2-3B en GGUF | ~2-3B | Variable | Variable | GGUF | No disponible en la informacion |

No disponible en la informacion proporcionada cualquier comparativa numerica directa con modelos de la misma categoria.

## Limitaciones y advertencias

- Ventana de contexto muy corta (1024 tokens): no apto para documentos largos ni conversaciones extensas.
- Idiomas limitados a bs, hr y sr; el rendimiento fuera de estas lenguas no esta documentado y probablemente sea pobre.
- Riesgo de alucinacion: el resultado FACT de 8,6% indica una fiabilidad muy baja en datos factuales; no debe usarse como fuente de conocimiento sin verificacion.
- Los resultados de benchmarks provienen de transformers y no se han re-evaluado en llama.cpp; el comportamiento numerico en cuantizado difiere del modelo base.
- El soporte de tool calling requiere el system prompt exacto del dataset `gama-det-tool-sft`; fuera de ese formato, el rendimiento no esta garantizado.
- Licencia Apache 2.0: permite uso comercial y modificaciones, sin restricciones adicionales declaradas.
- Modelo con 0 descargas y 0 likes en el Hub en el momento de la ficha: adopcion y madurez no demostradas.
- No se documentan sesgos, composicion del dataset de entrenamiento ni proceso de alineacion (RLHF/DPO), lo que dificulta evaluar riesgos de contenido.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/BH-Language-AI/gama-2p4b-general-v18kn-GGUF
- Modelo base: https://huggingface.co/BH-Language-AI/gama-2p4b-general-v18kn
- Codigo, recetas y benchmarks: https://github.com/gamai-io/gama-models
- Publicacion Zenodo v1.1: https://doi.org/10.5281/zenodo.25873825
- Dataset de SFT de herramientas (referenciado en la model card): BH-Language-AI/gama-det-tool-sft (ruta del Hub, sin enlace directo en la informacion proporcionada)

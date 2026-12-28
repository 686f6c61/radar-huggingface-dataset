# nbKPS/Inkling-2-Small-Lean-GGUF

## Resumen

Inkling 2 Small Lean es un derivado podado y cuantizado del modelo thinkingmachines/Inkling-2-Small, publicado por nbKPS bajo el nombre de release "Inkwell" v2. El autor conserva 10.053 de los 18.432 expertos originales por capa (media de unos 209 expertos por capa), lo que reduce los 594B de par&aacute;metros del modelo base a 326,81B totales con 18,85B activos por token, y cuantiza los expertos restantes a 2,37 bits por peso (96,74 GB). El objetivo es que el modelo completo quepa en una m&aacute;quina con memoria unificada de 128 GB, como un AMD Strix Halo o un Apple Silicon de 128 GB o m&aacute;s.

La arquitectura es un MoE h&iacute;brido de 48 capas que combina convoluciones causales depthwise de 4 tokens (ShortConv4) con atenci&oacute;n global, y activa 8 expertos por token. El modelo fue entrenado para una ventana de contexto de 1.048.576 tokens y se ha verificado en ejecuci&oacute;n real hasta 492.568 tokens en un Strix Halo de 128 GB. Es relevante ahora porque demuestra que un MoE de m&aacute;s de 300B de par&aacute;metros puede servir localmente en hardware de consumo de gama alta con un motor especializado (Annul) y un borrador especulativo opcional de 3,54 GB.

## Especificaciones t&eacute;cnicas

| Par&aacute;metro | Valor |
|---|---|
| Arquitectura | MoE h&iacute;brido de 48 capas: ShortConv4 (convoluci&oacute;n causal depthwise de 4 tokens) + atenci&oacute;n global; 8 expertos activos por token |
| Par&aacute;metros totales | 326,81B (10.053 expertos kept de 18.432; media ~209 por capa) |
| Par&aacute;metros activos | 18,85B |
| Longitud de contexto | 1.048.576 tokens entrenados; verificado en vivo hasta 492.568 tokens en 128 GB |
| Tipos de cuantizaci&oacute;n | IQ2_XXS (gate/up de expertos), IQ2_S (down de expertos), Q8_0 (atenci&oacute;n, embeddings, output head), F32 en blk.44..47.attn_output.weight; 2,37 bpw |
| Idiomas soportados | no disponible (la model card indica entrenamiento para ingl&eacute;s) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (96.743.408.896 bytes; 96,74 GB / 90,10 GiB) |
| Modelo base | thinkingmachines/Inkling-2-Small |
| Borrador especulativo opcional | dspark/Inkling-2-Small-DSpark-reap-r1.gguf (3,54 GB) |
| Motor de ejecuci&oacute;n | Annul (Apache-2.0, compilaci&oacute;n desde c&oacute;digo fuente) |

## Arquitectura y entrenamiento

El modelo parte de thinkingmachines/Inkling-2-Small y aplica tres transformaciones. Primero, una poda de expertos por capa guiada por un fichero keep.json, calibrada en tareas de programaci&oacute;n, ingenier&iacute;a de software, uso de herramientas, razonamiento y prosa: se mantienen 10.053 de 18.432 expertos con recuentos variables por capa, de modo que las capas m&aacute;s importantes conservan m&aacute;s capacidad y el cuerpo completo cabe en 128 GB junto con la cach&eacute; KV de contexto largo. Segundo, cuantizaci&oacute;n mixta: los expertos gate/up van a IQ2_XXS y los down a IQ2_S con matriz de importancia; embeddings, atenci&oacute;n y cabeza de salida permanecen en Q8_0. Tercero, un ajuste fino ligero de autodestilaci&oacute;n sobre 93 turnos correctos generados por el propio modelo podado (73 de razonamiento/prosa/formato y 20 de llamadas nativas a herramientas e ingenier&iacute;a de software; ning&uacute;n elemento del conjunto de evaluaci&oacute;n entr&oacute; en entrenamiento). Se entren&oacute; un LoRA de rango 8 (alpha=16) sobre attn_output de las capas 44..47 con kith-incubator en Apple Metal y se fusion&oacute; en F32 exacto en blk.44..47.attn_output.weight. El resto de tensores del GGUF son id&eacute;nticos byte a byte al modelo base podado y cuantizado. No hay ablaci&oacute;n de rechazos ni desensibilizaci&oacute;n.

La torre de visi&oacute;n original se elimina: el modelo es solo texto. La cuantizaci&oacute;n de expertos a 2 bits implica que las tareas muy alejadas de programaci&oacute;n, ingenier&iacute;a de software, uso de herramientas y razonamiento pueden degradarse.

## Capacidades

- Generaci&oacute;n de texto en ingl&eacute;s orientada a programaci&oacute;n, ingenier&iacute;a de software, matem&aacute;ticas, ciencia y razonamiento.
- Llamadas a herramientas nativas (tool calling) y tareas ag&eacute;nticas, seg&uacute;n la evaluaci&oacute;n interna del autor.
- Razonamiento multietapa con modo de esfuerzo de razonamiento configurable (reasoning_effort) y etiquetas think.
- Ventana de contexto de hasta 1M tokens (verificada hasta 492.568 en ejecuci&oacute;n real).
- Decodificaci&oacute;n especulativa opcional con el borrador DSpark de 3,54 GB.
- Cach&eacute; KV global comprimida en 4 bits (TQ4) y batching lockstep de varias peticiones en el motor Annul.
- Sin visi&oacute;n, sin audio y sin capacidades multimodales (torre de visi&oacute;n eliminada).
- Identidad "honest AI" heredada del modelo base; el autor declara que no est&aacute; hecho ni respaldado por Thinking Machines Lab.

## Casos de uso

- Asistente de programaci&oacute;n local en estaci&oacute;n de trabajo de 128 GB: el modelo mantiene 18,85B par&aacute;metros activos y contexto de hasta casi 500K tokens verificados, lo que permite cargar repositorios completos y mantener conversaciones largas sobre el c&oacute;digo sin salir a la nube.
- Agente de ingenier&iacute;a de software con tool calling: puede emitir llamadas nativas a herramientas (lectura de ficheros, ejecuci&oacute;n de tests) en bucles multietapa; el autor reporta 133/133 en tareas ag&eacute;nticas de su suite interna en un solo intento.
- Automatizaci&oacute;n de tareas de matem&aacute;ticas y ciencia en local: &uacute;til para investigadores que necesitan procesar problemas de forma privada; la suite interna reporta 171/171 en matem&aacute;ticas y 150/150 en ciencia (pass@1).
- Revisi&oacute;n y refactorizaci&oacute;n de c&oacute;digo con contexto largo: con 1M tokens de ventana entrenada puede analizar monorepos o ficheros de configuraci&oacute;n extensos; la evaluaci&oacute;n interna reporta 150/150 en ingenier&iacute;a de software.
- Servidor OpenAI-compatible en hardware de consumo: annul_vellum_serve expone una API compatible con OpenAI sobre Strix Halo o Apple Silicon, lo que permite integrar el modelo en pipelines existentes que ya hablan ese protocolo.
- Inferencia con batching lockstep en equipos compartidos: el motor Annul agrupa varias peticiones activas en lotes sincronizados de GPU, &uacute;til para servir a un peque&ntilde;o equipo de desarrollo desde una &uacute;nica m&aacute;quina de 128 GB.
- Aceleraci&oacute;n con borrador especulativo: el DSpark de 3,54 GB permite decodificaci&oacute;n especulativa en los mismos equipos, &uacute;til cuando la latencia por token es cr&iacute;tica en herramientas interactivas.

## Benchmarks y rendimiento

El autor publica una evaluaci&oacute;n interna propia de 904 preguntas (no es un benchmark p&uacute;blico), medida en un solo intento (pass@1) con temperature=0,85, top_p=1,0, top_k=0, min_p=0,05, reasoning_effort="low" y herramientas nativas en ventana.

| Categor&iacute;a | Un solo intento |
|---|---:|
| Global | 902 / 904 (99,8%) |
| Hard Tier | 60 / 60 (100,0%) |
| Agentic (tool calls nativas) | 133 / 133 (100,0%) |
| Ingenier&iacute;a de software | 150 / 150 (100,0%) |
| Matem&aacute;ticas | 171 / 171 (100,0%) |
| Ciencia | 150 / 150 (100,0%) |
| Programaci&oacute;n | 149 / 150 (99,3%) |
| Razonamiento | 149 / 150 (99,3%) |

No se han publicado resultados de benchmarks p&uacute;blicos (MMLU, HumanEval, GSM8K u otros) en la informaci&oacute;n disponible.

## Requisitos de hardware

- Memoria unificada: el fichero GGUF ocupa 96,74 GB (90,10 GiB), pensado para m&aacute;quinas de 128 GB de memoria unificada (AMD Strix Halo de 128 GB o Apple Silicon de 128 GB o superior) con margen para la cach&eacute; KV de contexto largo.
- GPU discreta: no disponible; el modelo est&aacute; dise&ntilde;ado para memoria unificada, no para GPU con VRAM dedicada.
- &iquest;Cabe en GPU de consumo? No en tarjetas de 24 GB como la RTX 4090; requiere el perfil de 128 GB unificados indicado.
- Motor de despliegue: Annul (Apache-2.0, compilaci&oacute;n desde fuente, GitHub de Kith Precision Services); servidor OpenAI-compatible annul_vellum_serve; el par antiguo annul_vellum_executor y annul_vellum_peer funciona en modo de verificaci&oacute;n de un solo turno (--tool-witness).
- Aceleraci&oacute;n: borrador especulativo DSpark de 3,54 GB; cach&eacute; KV global TQ4 de 4 bits compartida entre carriles; batching lockstep multiusuario.
- Latencia y throughput: no disponibles.
- Backends: AMD Strix Halo y Apple Silicon (Metal).

## Comparativa con modelos similares

| Modelo | Par&aacute;metros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Inkling 2 Small Lean (este modelo) | 326,81B totales / 18,85B activos | 1M entrenado; 492.568 verificado | Apache-2.0 | Hugging Face (GGUF, 96,74 GB) |
| thinkingmachines/Inkling-2-Small (base) | 594B | no disponible | no disponible | Hugging Face |
| Otros modelos comparables de misma categor&iacute;a | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos de la misma categor&iacute;a en la informaci&oacute;n proporcionada; la &uacute;nica comparaci&oacute;n directa documentada es con su modelo base, del que se reduce el tama&ntilde;o de 594B a 326,81B totales.

## Limitaciones y advertencias

- Solo texto: la torre de visi&oacute;n del original se ha eliminado; no procesa im&aacute;genes ni audio.
- Idiomas: la model card no declara la lista de idiomas soportados; el autor indica entrenamiento para ingl&eacute;s, por lo que el rendimiento en castellano u otros idiomas no est&aacute; garantizado.
- Degradaci&oacute;n por poda y cuantizaci&oacute;n: los expertos a 2 bits muy podados pueden fallar en tareas alejadas de programaci&oacute;n, ingenier&iacute;a de software, uso de herramientas y razonamiento.
- Riesgo de alucinaci&oacute;n: no cuantificado; los resultados de la evaluaci&oacute;n interna son del propio autor en su suite interna y con ajustes de muestreo concretos, no comparables con benchmarks p&uacute;blicos.
- Licencia Apache-2.0: permite uso comercial, pero el modelo base tiene su propia licencia que no se detalla en la informaci&oacute;n disponible; conviene verificar la del base antes de productos derivados.
- No es producto oficial de Thinking Machines Lab: el autor declara que no est&aacute; hecho ni respaldado por dicho laboratorio.
- Dependencia de motor: el fichero usa recuentos variables de expertos por capa (keep.json), por lo que requiere Annul compilado desde fuente; otros motores GGUF (llama.cpp, Ollama, vLLM, TGI) no est&aacute;n documentados como compatibles.
- Estado experimental: la versi&oacute;n v2 incluye un fine-tune de solo 93 turnos; el resto del modelo ya estaba podado y cuantizado, sin ablaci&oacute;n de rechazos ni ajustes de seguridad adicionales.
- El modelo conserva la identidad "honest AI" del base; no hay guardarra&iacute;les adicionales documentados.

## Enlaces

- [Hugging Face: nbKPS/Inkling-2-Small-Lean-GGUF](https://huggingface.co/nbKPS/Inkling-2-Small-Lean-GGUF)
- [Hugging Face: thinkingmachines/Inkling-2-Small (modelo base)](https://huggingface.co/thinkingmachines/Inkling-2-Small)
- [GitHub: Kith Precision Services / Annul](https://github.com/Kith-Precision-Services/annul)
- [GitHub: Kith Precision Services / kith-incubator](https://github.com/Kith-Precision-Services/kith-incubator)
- [Licencia Apache-2.0](https://www.apache.org/licenses/LICENSE-2.0)
- Borrador especulativo: `dspark/Inkling-2-Small-DSpark-reap-r1.gguf` (referenciado en la model card; URL no disponible en la informaci&oacute;n proporcionada)

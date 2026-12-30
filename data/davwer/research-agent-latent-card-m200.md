# davwer/research-agent-latent-card-m200

## Resumen

ResearchAgent Latent Card m=200 es un paquete de checkpoints (inner adapters y enlaces de empalme externos) para el modo de produccion "Latent card" de ResearchAgent, desarrollado por el usuario davwer. No contiene los pesos del modelo base: debe cargarse junto a Qwen/Qwen3.5-4B (revision fijada `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a`), que actua como backbone de 4.000 millones de parametros. El bundle pesa aproximadamente 197 MB y se distribuye bajo licencia Apache-2.0.

El sistema combina una ruta de empalme latente al estilo RecursiveMAS con una "tarjeta de relaciones" textual, con enlaces a fuentes, suministrada por el runtime. El propio autor advierte que no es comunicacion puramente latente y que la evaluacion publicada encontro practicamente paridad en calidad de articulo juzgada, no una mejora demostrada.

Es relevante para quien investigue orquestacion multiagente con adaptadores y comunicacion latente en un backbone abierto de 4B, aunque su caracter experimental (0 descargas, 0 likes, creado el 29 de diciembre de 2026) y la ausencia de benchmarks lo convierten en un artefacto de investigacion, no en una solucion de produccion validada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores (inner adapters) y enlaces de empalme (outer splice links) sobre el backbone transformer Qwen/Qwen3.5-4B; el bundle no incluye pesos del modelo base |
| Parametros totales | No disponible (el backbone base es Qwen/Qwen3.5-4B; el bundle pesa aproximadamente 197 MB en adaptadores y enlaces) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; el runtime fijado usa bfloat16 sin cuantizar |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | Ficheros `.pt` y `checkpoint.json` (adapter.pt y link.pt) |

## Arquitectura y entrenamiento

El bundle se organiza en dos grupos. Por un lado, `v20-paper-matched/inner` contiene tres adaptadores (`reader`, `paper_synthesizer` y `paper_critic`), cada uno con su `adapter.pt` y `checkpoint.json`. Por otro, `production-splice/outer` contiene tres enlaces (`reader_to_synthesizer`, `synthesizer_to_critic` y `critic_to_reader`), tambien con `link.pt` y `checkpoint.json`. Cada `checkpoint.json` registra identidad del modelo, configuracion, metadatos de entrenamiento y checksum SHA-256.

La configuracion de runtime fijada establece: backbone Qwen/Qwen3.5-4B en revision `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a`, bfloat16 sin cuantizar, atencion SDPA, modo pensamiento desactivado, longitud latente m=200, 3 rondas recursivas, politica de cache `use_cache`, enlaces externos `production-splice`, adaptadores internos `v20-paper-matched` y coincidencia de escala en `reader_to_synthesizer,critic_to_reader`. La implementacion de referencia de RecursiveMAS es el repositorio RecursiveMAS/RecursiveMAS, en el commit `38f7da45c1728747979c7a35bf5f66f17e67b1bb` (licencia MIT).

No se dispone de informacion sobre volumen de datos de entrenamiento, composicion del dataset, uso de RLHF o DPO, ni sobre innovaciones tecnicas adicionales mas alla del propio esquema de empalme latente y la tarjeta relacional textual con enlaces a fuentes.

## Capacidades

- Generacion de texto estructurada como ciclo de tres roles: lectura, sintesis de articulo y critica, con retorno al lector en tres rondas recursivas.
- Comunicacion latente entre agentes mediante empalme de representaciones (longitud latente m=200) combinada con una tarjeta de relaciones textual con enlaces a fuentes.
- Coincidencia de escala entre modulos (`reader_to_synthesizer` y `critic_to_reader`) para alinear tensores entre roles.
- Modo de pensamiento desactivado por configuracion en el runtime fijado.
- No se ha documentado soporte de tool calling, function calling, agentes genericos ni capacidades multimodales (vision o audio) en la informacion disponible.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Revision de literatura asistida: el modelo actua como lector, sintetizador y critico en un ciclo de tres rondas sobre un corpus de articulos, usando la tarjeta de relaciones para mantener trazabilidad de fuentes.
- Generacion de articulos de investigacion con critica iterativa: el rol `paper_critic` retroalimenta al `reader` mediante el enlace `critic_to_reader` para refinar el borrador antes de la sintesis final.
- Investigacion sobre comunicacion latente multiagente: permite experimentar con empalmes latentes de longitud m=200 sobre un backbone abierto de 4B y comparar frente a baselines textuales.
- Prototipos de orquestacion por adaptadores: sirve para evaluar el particionado de un modelo base en adaptadores especializados por rol sin reentrenar el backbone.
- Reproduccion de experimentos RecursiveMAS: el bundle fija revision del backbone, commit de referencia y checksums, lo que facilita replicar resultados en entornos controlados.
- Auditoria de pipelines de investigacion: los `checkpoint.json` con metadatos y SHA-256 permiten verificar integridad de cada adaptador antes de desplegar un preset.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica unicamente que la evaluacion publicada del modo Latent card encontro paridad cercana en calidad de articulo juzgada, sin mejora demostrada.

## Requisitos de hardware

- GPU NVIDIA obligatoria: el runtime de Latent card no tiene modo de respaldo a texto si faltan los activos o son invalidos.
- VRAM estimada: no disponible de forma explicita. Con un backbone de 4B en bfloat16, se requiere memoria suficiente para el modelo base completo; el bundle de adaptadores y enlaces anade aproximadamente 197 MB.
- Cuantizacion: el runtime fijado usa bfloat16 sin cuantizar; no se documentan opciones cuantizadas.
- GPUs recomendadas: no disponibles en la informacion proporcionada.
- Opciones de despliegue: runtime propio de ResearchAgent mediante `python -m research_agent.cli install-assets` y `check-assets`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible: el bundle no contiene pesos de un modelo autonomo y no se han proporcionado datos de rendimiento que permitan compararlo con alternativas como Qwen/Qwen3.5-4B sin adaptadores o RecursiveMAS en su configuracion original.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| davwer/research-agent-latent-card-m200 | No disponible (adaptadores sobre Qwen3.5-4B) | No disponible | No disponible | Apache-2.0 | Bundle de 197 MB en HF; requiere backbone |
| Qwen/Qwen3.5-4B | 4B | No disponible | No disponible | Apache-2.0 | Modelo base en HF |
| RecursiveMAS (referencia) | No disponible | No disponible | No disponible | MIT (implementacion) | Repositorio GitHub; commit fijado |

## Limitaciones y advertencias

- No es comunicacion puramente latente: el esquema depende de una tarjeta de relaciones textual con enlaces a fuentes generada en tiempo de ejecucion.
- Evaluacion sin ventaja demostrada: el autor reporta paridad cercana en calidad juzgada de articulo.
- Artefacto sin validacion externa: 0 descargas y 0 likes; creado y actualizado el 29 de diciembre de 2026.
- Dependencia estricta del backbone y de su revision exacta; cambiar la revision de Qwen/Qwen3.5-4B puede invalidar los adaptadores.
- Requiere GPU NVIDIA y no tiene fallback a modo texto ante activos ausentes o corruptos.
- Sin informacion sobre sesgos, alucinacion, idiomas soportados ni longitud de contexto.
- Uso comercial: el bundle es Apache-2.0 en linea con la licencia del modelo base, pero la model card recomienda verificar los terminos upstream antes de redistribuir.
- Los adaptadores son ficheros `.pt`, lo que implica cargar con `torch` y revisar procedencia antes de ejecutar en entornos no confiables.

## Enlaces

- Hugging Face: https://huggingface.co/davwer/research-agent-latent-card-m200
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Implementacion de referencia RecursiveMAS: https://github.com/RecursiveMAS/RecursiveMAS

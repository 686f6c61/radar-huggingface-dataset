# arbora-anon/arbora-qwen3-8b-online-v2

## Resumen

Arbora Qwen3-8B online v2 es un conjunto de pesos derivados de Qwen3-8B, publicados por el usuario arbora-anon como material complementario del articulo "Arbora: Candidate-Aware Mixture of Speculators for Block Diffusion Drafters", actualmente en revision anonima. No se trata de un modelo base autonomo, sino de un artefacto de decodificacion especulativa: contiene un drafter de difusion por bloques (DFlash2) y un conjunto de expertos que actuan como especuladores sobre el modelo objetivo Qwen3-8B.

El repositorio agrupa las ultimas versiones de pesos de tres ejecuciones de aprendizaje online sobre un flujo de 20.000 peticiones de ingenieria de software (SWE): DFlash2 con drafter y selector de ruta entrenados online, Arbora con un experto anadido (resto congelado) y Arbora con el experto y el path scorer entrenados. El entrenamiento se realizo sobre las propias respuestas de Qwen3-8B a las peticiones del flujo, con turnos de SWE-agent provenientes de SWE-smith.

Su relevancia es metodologica: documenta como adaptar online un sistema de especulacion (drafter mas mezcla de expertos mas selector de ruta) al trafico real de un modelo servido, sin reentrenar el modelo objetivo. El tamano del repositorio es de 3,0 GB y la licencia es Apache 2.0. No se publican parametros totales del sistema ni longitud de contexto en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de especuladores sobre Qwen3-8B: drafter de difusion por bloques (DFlash2), ocho expertos y path scorer (segun model card) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model.safetensors, selector.safetensors, experts.safetensors) |

## Arquitectura y entrenamiento

El sistema se compone de un modelo objetivo (Qwen3-8B, base z-lab/Qwen3-8B-DFlash-b16), un drafter de difusion por bloques denominado DFlash2, un conjunto de ocho expertos y un selector de ruta (path scorer) que decide que candidato de especulacion se utiliza. La innovacion descrita en el paper es una "mixture of speculators" consciente de candidatos: en lugar de un unico drafter, se combinan varios especuladores y un scorer selecciona la ruta de decodificacion. El repositorio incluye tres variantes de pesos: `dflash2/` (drafter y selector tras entrenamiento online), `new-expert/` (un experto anadido, con path scorer congelado) y `new-expert-and-path-scorer/` (experto y path scorer entrenados).

El entrenamiento es online sobre un flujo de 20.000 peticiones de ingenieria de software, usando como datos las respuestas generadas por el propio Qwen3-8B y turnos de SWE-agent de SWE-smith. En la variante DFlash2 se entrena el drafter completo y el selector con learning rate 1e-5; en las variantes Arbora se congela el drafter, los ocho expertos y el path scorer, y se entrena unicamente el experto anadido (y opcionalmente el scorer). Los pesos iniciales ya habian sido entrenados sobre respuestas del modelo objetivo. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Decodificacion especulativa sobre Qwen3-8B: acelera la generacion al proponer tokens candidatos que el modelo objetivo verifica.
- Mezcla de especuladores con seleccion de ruta mediante path scorer entrenado.
- Aprendizaje online: los pesos pueden actualizarse en caliente en un servidor en ejecucion mediante `POST /update_weights_from_disk` con `load_format: arbora_online`.
- Adaptacion al dominio de ingenieria de software: el entrenamiento se realizo sobre peticiones SWE y turnos de SWE-agent.
- Integracion con stacks de servicio concretos: `d2-chain-online` (DFlash2) y `d2-arbora-experts-online` (Arbora).
- No es un modelo de chat ni de instrucciones por si mismo: hereda las capacidades generativas de Qwen3-8B, pero su funcion es la especulacion, no la generacion directa.

## Casos de uso

- Aceleracion de inferencia de Qwen3-8B en produccion: desplegar el drafter y los expertos junto al modelo objetivo para reducir la latencia de decodificacion en un servidor de chat o de autocompletado.
- Servicio de asistencia a programadores: al estar entrenado sobre peticiones SWE, el sistema de especulacion esta ajustado al vocabulario y estructura de peticiones de codigo, lo que mejora la tasa de aceptacion de tokens propuestos en ese dominio.
- Actualizacion continua de un endpoint en produccion: usar `update_weights_from_disk` para reemplazar los pesos del drafter y del scorer sin reiniciar el servidor, adaptando el sistema al trafico cambiante.
- Investigacion en decodificacion especulativa: servir como referencia reproducible para comparar un drafter unico (DFlash2) frente a una mezcla de especuladores con selector de ruta.
- Experimentacion con mezcla de expertos para especulacion: evaluar el efecto de anadir un experto y de entrenar el path scorer sobre la tasa de aceptacion y el throughput.
- Entrenamiento online con datos propios: reutilizar el recipe y los scripts del release de codigo para construir datos de entrenamiento a partir de un fichero de prompts y adaptar el sistema a otro flujo de peticiones.
- Reproduccion de resultados del paper: cargar las tres variantes de pesos y medir diferencias de rendimiento entre DFlash2, Arbora con experto anadido y Arbora con experto y scorer entrenados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 3,0 GB, lo que corresponde a los pesos del drafter, los expertos y los selectores; no incluye el modelo objetivo Qwen3-8B, que debe desplegarse por separado.
- VRAM estimada: no disponible en la informacion proporcionada. Como referencia, el modelo objetivo Qwen3-8B requiere del orden de 16 GB en FP16, a lo que se suman los pesos de especulacion del repositorio.
- GPU recomendadas: no disponibles. El sistema esta pensado para servidores de inferencia; no se documenta compatibilidad con GPU de consumo.
- Opciones de despliegue: los stacks propios `d2-chain-online` y `d2-arbora-experts-online`, con carga mediante `POST /update_weights_from_disk` y `load_format: arbora_online`. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Sistema | Tipo | Modelo objetivo | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Arbora Qwen3-8B online v2 | Mezcla de especuladores (drafter + expertos + scorer) | Qwen3-8B (via z-lab/Qwen3-8B-DFlash-b16) | Online sobre 20.000 peticiones SWE | Apache 2.0 | Hugging Face, repo de 3,0 GB |
| DFlash2 (variante incluida en `dflash2/`) | Drafter unico de difusion por bloques | Qwen3-8B | Online, drafter y selector entrenados | Apache 2.0 | Incluido en el mismo repo |
| Qwen3-8B | Modelo generativo denso | no aplica | Preentrenamiento y postentrenamiento estandar | no disponible en esta ficha | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere el modelo objetivo Qwen3-8B y los stacks de servicio propios para funcionar; no puede cargarse en frameworks de inferencia convencionales sin adaptacion.
- La model card no documenta sesgos, tasas de alucinacion ni evaluaciones de calidad; el artefacto es un componente de aceleracion, no un modelo evaluado.
- El entrenamiento se limita al dominio de ingenieria de software (peticiones SWE y turnos de SWE-agent); el rendimiento fuera de ese dominio no esta caracterizado.
- Idiomas soportados no disponibles; el comportamiento multilingue depende del modelo objetivo y no se ha medido para el sistema de especulacion.
- Longitud de contexto no disponible; no se especifica como se comporta el drafter con secuencias largas.
- El paper esta en revision anonima; los resultados pueden cambiar y el identificador del autor (arbora-anon) sugiere una publicacion no definitiva.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion externa conocida.
- Aunque la licencia es Apache 2.0, deben revisarse los avisos de terceros en `NOTICE` antes de un uso comercial.
- Los enlaces de busqueda web encontrados (arbora.fr, Arbora Lumina, arbora.eco) no estan relacionados con este modelo y no deben considerarse documentacion tecnica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arbora-anon/arbora-qwen3-8b-online-v2
- Modelo base: https://huggingface.co/z-lab/Qwen3-8B-DFlash-b16
- Repositorio de codigo del paper (anonimo): https://anonymous.4open.science/r/arbora-7ABE
- Referencias citadas en la model card: `arbora-qwen3-8b-dflash2-drafter`, `arbora-qwen3-8b-experts`, `arbora-qwen3-8b-path-scorer` (repositorios de Hugging Face del mismo autor, no verificados en esta busqueda)
- Paper: "Arbora: Candidate-Aware Mixture of Speculators for Block Diffusion Drafters" (en revision anonima; sin enlace publico disponible)

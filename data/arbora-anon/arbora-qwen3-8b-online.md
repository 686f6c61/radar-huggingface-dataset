# arbora-anon/arbora-qwen3-8b-online

## Resumen

Arbora Qwen3-8B online es un conjunto de pesos derivados de Qwen3-8B orientados a decodificacion especulativa (speculative decoding) con aprendizaje online, publicado por el autor anonimo arbora-anon. No es un modelo base independiente: son los pesos finales de tres ejecuciones de aprendizaje online sobre un flujo de 20.000 peticiones de ingenieria de software (SWE), partiendo del modelo z-lab/Qwen3-8B-DFlash-b16.

El repositorio contiene tres variantes: DFlash2 (drafter completo y selector de ruta entrenados online, con learning rate de 1e-5 para el drafter), Arbora con un experto adicional entrenado (drafter, ocho expertos y path scorer congelados) y Arbora con el experto adicional y el path scorer entrenados. Forma parte de la publicacion de codigo del articulo "Arbora: Candidate-Aware Mixture of Speculators for Block Diffusion Drafters", actualmente en revision anonima.

Su relevancia es metodologica: documenta como se adaptan drafters de difusion por bloques y mezclas de especuladores a trafico real de agentes SWE mediante actualizacion de pesos en caliente, lo que interesa a quienes investigan aceleracion de inferencia y despliegue de modelos de razonamiento de codigo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Drafters de difusion por bloques con mezcla de especuladores (Arbora) sobre Qwen3-8B; el modelo objetivo es un transformer de Qwen3 |
| Parametros totales | No disponible (el repo ocupa 3,0 GB; el modelo objetivo Qwen3-8B tiene 8B, pero los pesos publicados son solo drafter, expertos y selectores) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model.safetensors, selector.safetensors, experts.safetensors) |

## Arquitectura y entrenamiento

Los pesos publicados corresponden a componentes de decodificacion especulativa, no al modelo generador completo. El drafter de DFlash2 es un drafter de difusion por bloques; Arbora anade una mezcla de especuladores con ocho expertos y un path scorer que selecciona candidatos de forma consciente del contexto. El modelo objetivo es Qwen3-8B, y el drafter se entrena para predecir bloques de tokens que luego valida el modelo grande.

El entrenamiento es online: los pesos se actualizan sobre las propias respuestas de Qwen3-8B a las peticiones del flujo, que consisten en turnos de agente SWE procedentes de SWE-smith. Las tres variantes difieren en que parametros se actualizan durante el flujo: DFlash2 entrena drafter y selector; la segunda variante entrena solo un experto adicional manteniendo congelados drafter, ocho expertos y path scorer; la tercera entrena el experto adicional y el path scorer. Los pesos de partida ya habian sido entrenados con respuestas del propio modelo objetivo.

## Capacidades

- Aceleracion de inferencia mediante decodificacion especulativa con drafters de difusion por bloques.
- Seleccion de candidatos mediante path scorer entrenado (variante con path scorer actualizado).
- Mezcla de especuladores con ocho expertos mas un experto adicional entrenado online.
- Aprendizaje online con actualizacion de pesos en caliente desde disco (`POST /update_weights_from_disk` con `load_format: arbora_online`).
- Integracion con stacks de servidor `d2-chain-online` (DFlash2) y `d2-arbora-experts-online` (Arbora).
- No es un modelo de proposito general: no genera respuestas por si mismo, sino que propone tokens para el modelo objetivo Qwen3-8B.

## Casos de uso

- Aceleracion de servidores de Qwen3-8B en produccion: cargar el drafter y los expertos junto al modelo objetivo para reducir la latencia por token en tareas de codigo, aprovechando que el drafter fue entrenado con respuestas del propio Qwen3-8B.
- Agentes SWE en entornos de edicion de codigo: el entrenamiento online se hizo sobre turnos de agente de SWE-smith, por lo que el drafter esta especializado en la distribucion de prompts y respuestas de ese tipo de flujo.
- Adaptacion continua a trafico cambiante: usar `POST /update_weights_from_disk` con `load_format: arbora_online` para sustituir pesos sin reiniciar el servidor cuando cambia la distribucion de peticiones.
- Investigacion en decodificacion especulativa: reproducir las tres configuraciones de entrenamiento online (DFlash2, experto adicional, experto mas path scorer) para comparar que parametros conviene actualizar.
- Evaluacion de mezclas de especuladores: comparar la variante con path scorer congelado frente a la actualizada para medir el impacto del selector en la tasa de aceptacion.
- Servicio de autocompletado o generacion asistida en IDE: el drafter propone bloques de tokens que Qwen3-8B verifica, adecuado para escenarios donde la latencia de decodificacion es el cuello de botella.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 3,0 GB, por lo que los pesos del drafter, expertos y selectores caben con holgura en GPU de consumo; el modelo objetivo Qwen3-8B debe cargarse aparte.
- VRAM estimada para el modelo objetivo Qwen3-8B: no disponible en la informacion proporcionada; depende de la cuantizacion elegida.
- GPU recomendadas: no disponible. El stack de servidor referenciado (`d2-chain-online`, `d2-arbora-experts-online`) no detalla hardware minimo en la model card.
- Cabe en GPU de consumo: los componentes publicados si (3,0 GB en safetensors); el modelo objetivo completo no se especifica.
- Opciones de despliegue: servidor propio de los stacks `d2-chain-online` y `d2-arbora-experts-online`, con actualizacion de pesos via `POST /update_weights_from_disk` y `load_format: arbora_online`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| arbora-qwen3-8b-online | No disponible (repo de 3,0 GB) | No disponible | Drafters de difusion por bloques con mezcla de especuladores y aprendizaje online sobre Qwen3-8B | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| z-lab/Qwen3-8B-DFlash-b16 | No disponible | No disponible | Modelo base del que derivan estos pesos (drafter DFlash) | No disponible en la informacion | Hugging Face |
| arbora-qwen3-8b-dflash2-drafter / arbora-qwen3-8b-experts / arbora-qwen3-8b-path-scorer | No disponible | No disponible | Componentes previos de Arbora referenciados en la model card | No disponible en la informacion | Hugging Face |

No se dispone de datos de rendimiento ni de contexto para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere Qwen3-8B como modelo objetivo y los stacks de servidor correspondientes; no puede usarse como generador independiente.
- El articulo asociado esta en revision anonima, por lo que los resultados y la revision por pares no estan confirmados.
- El entrenamiento online se hizo sobre un flujo concreto de 20.000 peticiones SWE de SWE-smith; el comportamiento fuera de esa distribucion no esta documentado.
- No se especifican idiomas soportados ni longitud de contexto; no hay datos para uso multilingue.
- Riesgo de alucinacion: no aplica de forma directa al no generar texto final, pero la calidad de las propuestas del drafter depende de la verificacion del modelo objetivo.
- La licencia Apache 2.0 permite uso comercial, pero deben respetarse los avisos de terceros recogidos en `NOTICE`.
- El repositorio tiene 0 descargas y 0 likes y fue creado en noviembre de 2026; no hay evidencia de uso en produccion.
- No se documentan sesgos conocidos ni evaluaciones de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/arbora-anon/arbora-qwen3-8b-online
- Modelo base: https://huggingface.co/z-lab/Qwen3-8B-DFlash-b16
- Codigo e instrucciones del articulo (revision anonima): https://anonymous.4open.science/r/arbora-7ABE

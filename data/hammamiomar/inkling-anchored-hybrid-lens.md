# hammamiomar/inkling-anchored-hybrid-lens

## Resumen

`hammamiomar/inkling-anchored-hybrid-lens` no es un modelo de lenguaje generativo, sino un conjunto de artefactos de interpretabilidad (lentes o *lenses*) publicados para el modelo base `thinkingmachines/Inkling-2-Mini` en el marco del NDIF Looped Lens Challenge (fase 1). El autor, hammamiomar, distribuye dos ficheros `safetensors` de pequeno tamano (4,43 MB y 1,89 MB) que codifican traductores residuales de bajo rango y vectores de calibracion para inspeccionar estados internos del modelo base.

El repositorio resuelve un problema concreto del analisis de mecanismos internos: mapear estados ocultos intermedios (en visitas o capas concretas) hacia un espacio de referencia interpretable, anclando las transformaciones en estados normalizados por RMS y validandolas mediante validacion cruzada Leave-One-Family-Out (LOTO) sobre 28 grupos. Es relevante para investigadores que trabajan con `nnsight` y la infraestructura NDIF para estudiar modelos con arquitecturas en bucle (*looped*).

No se trata de pesos de un modelo desplegable: no genera texto ni tiene contexto propio. Su utilidad es exclusivamente de investigacion en interpretabilidad y requiere el modelo base `thinkingmachines/Inkling-2-Mini` para funcionar. El tamano del repositorio es de 0,0 GB segun Hugging Face, coherente con los dos ficheros de pocos megabytes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo: artefactos de interpretabilidad (traductores residuales de bajo rango y vectores de calibracion) para el modelo base `thinkingmachines/Inkling-2-Mini` |
| Parametros totales | No aplica (ficheros de 4,4254 MB y 1,8864 MB) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible (depende del modelo base) |
| Tipos de cuantizacion | No disponible (los artefactos se publican en safetensors sin cuantizar) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (`anchored_hybrid_weights.safetensors`, `calibrated_coda_weights.safetensors`) |

## Arquitectura y entrenamiento

El artefacto `anchored_hybrid_weights.safetensors` contiene traductores residuales de bajo rango por visita (`visit_{v}.B_Dr`, `visit_{v}.C_2Dr`) con rango 32 o 64, anclados en estados `truncated_coda`, `Block 2` y `final_input` normalizados por RMS sin ponderacion. Estos traductores estan seleccionados mediante validacion cruzada Leave-One-Family-Out (LOTO) sobre 28 grupos, lo que aporta una garantia de generalizacion entre familias de ejemplos.

El artefacto `calibrated_coda_weights.safetensors` contiene vectores de calibracion estaticos de 12 pares que mapean las etiquetas `message_model` a `content_text` (`protocol.unit_msg_D`, `visit_{v}.delta_b_GD`, `visit_{v}.delta_h_D` para las visitas 26, 27, 28, 29, 40 y 41), emparejados con los traductores `anchored_hybrid` verificados por LOTO en las visitas 24, 36, 43 y 44. La procedencia incluye el commit del submodulo del reto `c595881` y el commit del repositorio `304fc38`. No se documentan datos de entrenamiento, numero de tokens ni procesos de RLHF/DPO, ya que no se trata de un modelo entrenado de forma convencional.

## Capacidades

- No genera texto ni realiza inferencia generativa: es un conjunto de pesos auxiliares para analisis de estados internos.
- Proporciona traduccion de estados residuales intermedios entre visitas del modelo base mediante transformaciones de bajo rango.
- Ofrece calibracion de etiquetas de mensaje (`message_model` a `content_text`) para 12 pares en visitas especificas.
- Integrable con `nnsight` y la infraestructura NDIF para inspeccion de modelos.
- Validacion estadistica incorporada mediante LOTO de 28 grupos para los traductores anclados.
- No soporta tool calling, agentes, vision, audio ni capacidades multilingues propias.

## Casos de uso

- Investigacion en interpretabilidad mecanicista: cargar los traductores en `nnsight` para mapear estados ocultos de visitas intermedias de `Inkling-2-Mini` a un espacio de referencia y estudiar como evoluciona la representacion a lo largo de las visitas del bucle.
- Analisis de arquitecturas looped: usar los pares de visitas documentados (24, 36, 43, 44 y 26-29, 40-41) para comparar estados entre iteraciones del bucle y detectar convergencia o divergencia representacional.
- Validacion de lentes alternativas: emplear los traductores anclados como linea base verificada por LOTO para contrastar nuevas propuestas de lentes en la fase 1 del reto.
- Calibracion de sondas de clasificacion: aplicar los vectores `delta_b_GD` y `delta_h_D` para alinear representaciones de etiquetas de mensaje antes de entrenar clasificadores lineales sobre estados internos.
- Reproducibilidad de experimentos: los hashes SHA-256 publicados permiten verificar la integridad de los artefactos en pipelines de investigacion colaborativa.
- Docencia y formacion: material de partida para explicar tecnicas de anclaje por RMS, validacion LOTO y traduccion residual en cursos de interpretabilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica a los artefactos (menos de 10 MB en disco); el consumo depende enteramente de cargar `thinkingmachines/Inkling-2-Mini`.
- GPU recomendadas: las que requiera el modelo base; los artefactos en si pueden procesarse en CPU.
- Cabe en cualquier GPU consumer y en CPU: los ficheros son de 4,43 MB y 1,89 MB.
- Opciones de despliegue: carga directa con `safetensors` y `nnsight`; no esta pensado para vLLM, llama.cpp, Ollama ni TGI, que sirven modelos generativos.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada otras lentes o artefactos de interpretabilidad comparables para el mismo modelo base o el mismo reto.

## Limitaciones y advertencias

- No es un modelo desplegable: no responde a prompts ni genera texto; usarlo como modelo en produccion es un error de categoria.
- Depende estrictamente de `thinkingmachines/Inkling-2-Mini` y de sus visitas concretas; no es portable a otros modelos ni a otras versiones del base sin recalibracion.
- Cobertura limitada a las visitas documentadas (24, 36, 43, 44 para traductores; 26, 27, 28, 29, 40, 41 para calibracion); fuera de ellas no hay garantia.
- La validacion LOTO de 28 grupos reduce el riesgo de sobreajuste, pero no lo elimina; el rendimiento en familias no vistas puede degradarse.
- Sin datos publicados de benchmarks, idiomas ni sesgos; no hay evidencia empirica de calidad mas alla de la validacion descrita en la model card.
- Licencia MIT permite uso comercial de los artefactos, pero el uso del modelo base queda sujeto a su propia licencia, no especificada en esta informacion.
- Repositorio con 0 descargas y 0 likes: sin comunidad que valide los resultados de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/hammamiomar/inkling-anchored-hybrid-lens
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- NDIF (infraestructura): https://ndif.us
- nnsight (libreria): https://nnsight.net
- Looped Lens Challenge: no disponible

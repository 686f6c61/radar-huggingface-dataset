# anyMODE/minimax-h3-fl2va-turbo-8step

## Resumen

`anyMODE/minimax-h3-fl2va-turbo-8step` es una coleccion de LoRAs de destilacion (pasos y CFG) para el modelo base MiniMax-H3 en su variante `fl2va`, orientada a generacion de video texto-a-video. El autor, anyMODE, empaqueta seis variantes de LoRA pensadas para ComfyUI que permiten muestrear en 8 pasos con `CFG=1.0`, reduciendo de forma drastica el coste computacional frente al muestreo estandar de un modelo de difusion de video.

El artefacto no es un modelo autonomo: es un adaptador (LoRA en formato safetensors) que se aplica sobre los pesos del modelo base MiniMax-H3-FL2VA, junto con un VAE de video concreto. El repo ocupa 8,5 GB en total y cada variante individual pesa entre 156 MB y 677 MB. Su relevancia practica esta en democratizar la generacion de video en GPUs de consumo, ya que 8 pasos con CFG desactivado reduce el numero de evaluaciones del modelo en un orden de magnitud respecto a un sampler clasico.

La ficha se centra en la informacion disponible en la model card y en los metadatos de Hugging Face; los datos de arquitectura del modelo base, licencia e idiomas no estan publicados en la fuente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (destilacion de pasos y CFG) sobre MiniMax-H3-FL2VA; arquitectura del base no disponible |
| Parametros totales | No disponible (LoRA de 156-677 MB por variante; base no disponible) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (generacion de video: 73 fotogramas a 30 fps, 22 fotogramas a 768p) |
| Tipos de cuantizacion | Base compatible con `int8` (`minimax_h3_fl2va_pruned_int8_convrot.safetensors`) y `bf16`; LoRAs en safetensors (precision no especificada) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (LoRA); VAE en safetensors fp16 |

## Arquitectura y entrenamiento

La model card describe un conjunto de LoRAs de destilacion que combinan destilacion de pasos y de CFG: el resultado es un muestreo de 8 pasos con `CFG=1.0`, sampler `euler` y scheduler `simple`, con un `MiniMaxH3SigmaShift` configurado a `shift_video = 6.0` y `shift_audio = 3.0`. La presencia de un desplazamiento sigma separado para video y audio indica que el modelo base maneja ambas modalidades de forma conjunta, aunque la arquitectura concreta (transformer de difusion, backbone hibrido, etc.) no se detalla en la informacion disponible.

Las variantes reflejan distintas estrategias de entrenamiento y compresion: `v2.3_balanced` como opcion por defecto, `v2.4_sharp_full` de rango completo, `v2.2_self_distill_soup_a115_full` (con alpha x 1.15, auto-destilacion tipo "soup"), `v2_full_quality` sin refuerzo, `v2_motion_soup_compact` podada al 90 % de energia de Frobenius, y `v1.0a_lora_stacking` orientada a apilamiento pesado de LoRAs con mitigacion de estroboscopia de 4 fotogramas. No se especifican el numero de tokens, la composicion del dataset ni si hubo RLHF o DPO; en un adaptador de difusion estos datos no aplican del mismo modo que en un LLM.

## Capacidades

- Generacion de video texto-a-video en 8 pasos con `CFG=1.0` sobre MiniMax-H3-FL2VA.
- Destilacion de pasos y de CFG integrada en el adaptador (no requiere CFG alto).
- Compatibilidad con ComfyUI mediante el nodo `MiniMaxH3SigmaShift` y el VAE de video recomendado.
- Resoluciones probadas: 480p, 1152x640 (73 fotogramas a 30 fps) y 768p (22 fotogramas).
- Apilamiento con LoRAs de sujeto o estilo, con orden recomendado (sujeto antes que turbo).
- Variante `v1.0a_lora_stacking` para reducir estroboscopia de 4 fotogramas al apilar LoRAs pesadas.
- No se documentan capacidades de tool calling, agentes, razonamiento multimodal de texto ni audio generativo, mas alla del desplazamiento sigma de audio en el nodo del sampler.

## Casos de uso

- Prototipado rapido de video generativo en ComfyUI: aplicar la LoRA `v2.3_balanced` sobre el base con 8 pasos y `CFG=1.0` permite iterar en segundos por clip a 480p, adecuado para explorar prompts antes de lanzar una generacion de mayor calidad.
- Generacion de clips cortos para redes sociales: con 73 fotogramas a 30 fps en 1152x640, el modelo produce clips de unos 2,4 segundos utiles para reels o stories sin necesidad de un sampler lento.
- Integracion en pipelines de produccion con presupuesto de VRAM limitado: la variante `v2_motion_soup_compact` (156 MB, podada al 90 % de energia de Frobenius) reduce el tiempo de carga y el peso del adaptador, util en entornos con carga frecuente de LoRAs.
- Apilamiento de LoRAs de sujeto o estilo: el flujo recomendado coloca primero la LoRA de sujeto y despues la turbo, permitiendo personalizar personajes o estilos sin perder el muestreo en 8 pasos; si aparece estroboscopia de 4 fotogramas, se cambia a `v1.0a_lora_stacking`.
- Evaluacion comparativa de variantes de destilacion: el repo ofrece seis variantes con distintas estrategias (rango completo, poda, soup, sin refuerzo), lo que permite hacer A/B testing de calidad y adherencia al prompt en un mismo entorno.
- Demostraciones y articulos tecnicos: la configuracion fija de sampler (`euler`), scheduler (`simple`) y sigma shift documentada en la model card facilita reproducir resultados en tutoriales y comparativas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Depende del modelo base MiniMax-H3-FL2VA, cuyo tamano no se indica; el repo del adaptador ocupa 8,5 GB en total.
- GPU recomendadas: no disponible. El modelo base admite pesos `int8` (`minimax_h3_fl2va_pruned_int8_convrot.safetensors`) y `bf16`, lo que sugiere que la variante `int8` esta pensada para GPUs con menos VRAM.
- Cabe en GPU de consumo: no confirmado en la informacion disponible; la existencia de una variante `int8` del base y de LoRAs compactas de 156 MB apunta a que el flujo esta disenado para entornos ComfyUI de gama consumer, pero no se especifica modelo de GPU ni VRAM minima.
- Opciones de despliegue: ComfyUI (flujo documentado con nodo `MiniMaxH3SigmaShift` y VAE `minimax_h3_video_vae_degrid_r4_fp16.safetensors`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de difusion de video.
- Latencia y throughput estimados: no disponibles. La reduccion a 8 pasos con `CFG=1.0` implica aproximadamente una decima parte de las evaluaciones del modelo respecto a un muestreo clasico de 20-30 pasos con CFG, pero no se publican cifras medidas.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (LoRAs turbo de destilacion para generacion de video texto-a-video) ni datos de rendimiento que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial del adaptador esta permitido; hay que verificar la licencia del modelo base MiniMax-H3-FL2VA antes de usarlo en produccion.
- El adaptador no funciona de forma autonoma: requiere el modelo base MiniMax-H3-FL2VA y el VAE de video recomendado, cuyas condiciones de uso no se detallan aqui.
- Solo se debe usar una LoRA turbo a la vez y con `strength = 1.0`; combinar varias turbo puede degradar la calidad.
- Al apilar LoRAs de sujeto o estilo puede aparecer estroboscopia de 4 fotogramas; la model card recomienda la variante `v1.0a_lora_stacking` o reducir la fuerza de la LoRA de sujeto.
- La configuracion de muestreo esta fijada (8 pasos, `CFG=1.0`, `euler`, `simple`, sigma shift 6.0/3.0); desviarse de estos valores puede producir resultados fuera de distribucion.
- Las resoluciones y duraciones probadas son limitadas (480p, 1152x640 con 73 fotogramas, 768p con 22 fotogramas); no hay datos sobre comportamiento fuera de ese rango.
- No hay informacion sobre sesgos, riesgo de alucinacion visual o calidad en dominios concretos (rostros, texto en video, movimiento rapido).
- El numero de descargas (149) y likes (0) es bajo, por lo que el ecosistema de validacion comunitaria es reducido.
- El repo se actualizo por ultima vez en diciembre de 2026; conviene comprobar compatibilidad con versiones recientes de ComfyUI y del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/anyMODE/minimax-h3-fl2va-turbo-8step
- Modelo base referenciado en la model card: MiniMax-H3-FL2VA (sin URL directa en la informacion disponible)
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la informacion proporcionada.

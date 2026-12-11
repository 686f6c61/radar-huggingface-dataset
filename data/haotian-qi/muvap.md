# Haotian-Qi/MuVAP

## Resumen

MuVAP (Multimodal Multiparty Voice Activity Projection for Turn-taking Prediction in the Wild) es un conjunto de pesos entrenados para la predicción de turnos de palabra en conversaciones multipartitas, presentado en Interspeech 2026 por Haotian-Qi. No es un modelo generativo de lenguaje, sino una familia de módulos especializados de visión y audio que proyectan la actividad de voz y el hablante activo hacia el futuro para anticipar cuándo alguien va a tomar la palabra. El repositorio agrupa tres bloques: módulos VAP (Voice Activity Projection), módulos ASD (Active Speaker Detection) y el módulo de fusión MuVAP que combina ambos.

Los módulos VAP son redes pequeñas (entre 2,79 M y 3,94 M de parámetros) que consumen representaciones de audio congeladas de dos frontends posibles, Mimi o CPC, y predicen la actividad de voz futura sobre una ventana de 2x4 frames. Los módulos ASD añaden la componente visual para la detección del hablante activo (18,62 M y 18,88 M de parámetros), y el módulo MuVAP fusiona las salidas congeladas de ambos para producir una predicción de turno relativa al rol del hablante (2,08 M de parámetros).

La relevancia práctica está en que permite construir sistemas de diálogo por voz con detección de turno de baja latencia (hasta 12,5 Hz), con pesos ligeros (8-76 MB por módulo) y licencia MIT, lo que facilita su integración en pipelines de agentes conversacionales y transcripción de reuniones sin depender de APIs propietarias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modulos especializados: VAP (proyeccion de actividad de voz), ASD (deteccion de hablante activo audio-visual) y MuVAP (fusion multipartita) |
| Parametros totales | VAP: 2,79 M a 3,94 M; ASD: 18,62 M a 18,88 M; MuVAP: 2,08 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana de proyeccion de 2x4 frames (1,4 s de cola sobre `p_future`); no disponible como contexto de texto |
| Tipos de cuantizacion | No disponible (pesos en `weights.pt`) |
| Idiomas soportados | No disponible (modelo acustico y audiovisual, no linguistico) |
| Licencia | MIT |
| Formato de pesos | `weights.pt` (PyTorch), con `config.yaml` y `provenance.json` por release |

## Arquitectura y entrenamiento

Cada release VAP es una red que opera sobre representaciones de audio congeladas de un frontend externo (Mimi, con salida a 25 Hz o latente a 12,5 Hz, o CPC, remuestreado a 25 o 50 Hz). La configuracion se identifica en el nombre del release con el patron `{module}-{codebook}-{frontend}`, con el sufijo `-mono-` cuando la entrada es un canal mezclado mas VAD y un sufijo de tasa cuando no opera a 25 Hz. El codebook define el significado de cada fila de la ventana de proyeccion: en el codebook de hablante cada fila es un canal de audio, lo que da 256 estados ordenados para el futuro 2x4; en el codebook de rol cada fila es el hablante actual frente al siguiente, lo que hace el par invariante al orden y colapsa esos 256 estados en 136 clases; la variante mono usa el codebook de hablante pero con un unico canal mezclado y actividad de voz causal en lugar del segundo canal.

Los pesos son el checkpoint de la ultima epoca de entrenamiento (4/4), sin estado de optimizador y sin copia del frontend congelado, que se descarga de su fuente preentrenada al construir el modelo. Los modulos ASD combinan audio y video para deteccion de hablante activo sobre AVA-ActiveSpeaker. El modulo MuVAP no se entrena de forma independiente: consume las salidas congeladas de un par VAP+ASD concreto y solo funciona con ese par, indicado en `provenance.json` bajo `pairs_with`. No se detalla en la informacion disponible el volumen de datos de entrenamiento ni el uso de RLHF o DPO (no aplicable a este tipo de modelo discriminativo).

## Capacidades

- Prediccion de turnos de palabra (turn-taking) en conversaciones multipartitas mediante proyeccion de actividad de voz futura.
- Deteccion de hablante activo audio-visual (ASD) con frontend Mimi o CPC.
- Proyeccion de actividad de voz con codebook de hablante (256 clases) o de rol (136 clases, invariante al orden).
- Operacion en modo mono con un canal mezclado mas VAD, o en modo estereo de dos canales.
- Tasas de frames soportadas: 12,5 Hz, 25 Hz y 50 Hz (esta ultima solo con CPC).
- Fusion multimodal de audio y video para conversaciones multipartitas (modulo MuVAP).
- No dispone de generacion de texto, razonamiento, codigo, matematicas, tool calling ni capacidades multilingues linguisticas.

## Casos de uso

- Prediccion de turno en agentes de voz: el modulo `vap-role-mimi` o `vap-speaker-mimi-12hz` estima la probabilidad de que un participante tome la palabra en la cola de 1,4 s, lo que permite al agente decidir si interrumpir o esperar con antelacion suficiente para una conversacion natural.
- Deteccion del hablante activo en videoconferencias: `asd-mimi` (mAP oficial 92,04 sobre AVA-ActiveSpeaker) identifica quien habla combinando audio y video, util para resaltar al hablante o generar subtitulos atribuidos.
- Segmentacion y diarizacion en transcripcion de reuniones: la salida del codebook de rol (136 clases) permite etiquetar transiciones de hablante sin depender de embeddings de voz externos.
- Sistemas de dialogo con latencia reducida: los releases a 12,5 Hz no pierden rendimiento medible frente a 25 Hz, lo que permite acoplarlos a pipelines downstream de baja frecuencia sin coste adicional.
- Analisis de interacciones en investigacion: el modelo es discriminativo y ligero, adecuado para experimentos de psicologia conversacional o analisis de dinámicas de grupo donde se requiere procesar muchas horas de audio.
- Despliegue en dispositivos con recursos limitados: los modulos VAP ocupan 11-16 MB y los de fusion 8 MB, lo que permite ejecutar la inferencia en CPU o GPUs de gama baja junto a un frontend Mimi o CPC congelado.
- Demostracion en vivo de fusion multimodal: el repositorio incluye `demo.server` que combina VAP, ASD y MuVAP con certificados TLS para servir una demo interactiva.

## Benchmarks y rendimiento

Resultados publicados en la model card. `f1_macro` corresponde a hold/shift zero-shot sobre eventos de turn-taking de Fisher, decodificado de logits sin probe ni ajuste. `probe f1` es una sonda logistica sobre el embedding del ultimo frame (libre de umbral).

| Release | Audio | Clases | Tasa (Hz) | Frontend | Parametros | f1_macro | bacc | probe f1 |
|---|---|---|---|---|---|---|---|---|
| `vap-speaker-mimi-12hz` | 2 ch | 256 | 12,5 | Mimi | 3,68 M | 0,7776 | 0,7495 | 0,7714 |
| `vap-speaker-mimi` | 2 ch | 256 | 25 | Mimi | 3,68 M | 0,7755 | 0,7464 | 0,7716 |
| `vap-role-mimi` | 1 ch | 136 | 25 | Mimi | 2,79 M | 0,7589 | 0,7698 | 0,7623 |
| `vap-role-mimi-12hz` | 1 ch | 136 | 12,5 | Mimi | 2,79 M | 0,7565 | 0,7663 | 0,7570 |
| `vap-speaker-mono-mimi` | 1 ch + VAD | 256 | 25 | Mimi | 2,83 M | 0,7517 | 0,7216 | 0,7619 |
| `vap-speaker-mono-mimi-12hz` | 1 ch + VAD | 256 | 12,5 | Mimi | 2,83 M | 0,7484 | 0,7183 | 0,7585 |
| `vap-speaker-cpc-50hz` | 2 ch | 256 | 50 | CPC | 3,75 M | 0,7444 | 0,7129 | 0,7520 |
| `vap-role-cpc-50hz` | 1 ch | 136 | 50 | CPC | 2,86 M | 0,7358 | 0,7378 | 0,7382 |
| `vap-speaker-cpc` | 2 ch | 256 | 25 | CPC | 3,94 M | 0,7310 | 0,6983 | 0,7508 |
| `vap-role-cpc` | 1 ch | 136 | 25 | CPC | 3,06 M | 0,7289 | 0,7303 | 0,7304 |
| `vap-speaker-mono-cpc-50hz` | 1 ch + VAD | 256 | 50 | CPC | 2,89 M | 0,7148 | 0,6823 | 0,7398 |

Modulos ASD y MuVAP:

| Release | Tipo | Parametros | Tamano | Metrica |
|---|---|---|---|---|
| `asd-mimi` | ASD con frontend Mimi | 18,62 M | 75 MB | mAP oficial 92,0429 (AVA-ActiveSpeaker) |
| `asd-cpc` | ASD con frontend CPC | 18,88 M | 76 MB | mAP oficial 90,4983 (AVA-ActiveSpeaker) |
| `muvap-role-mimi` | Fusion VAP+ASD (Mimi) | 2,08 M | 8 MB | No disponible |
| `muvap-role-cpc` | Fusion VAP+ASD (CPC) | 2,08 M | 8 MB | No disponible |

Observaciones del autor: el frontend es el unico efecto grande (Mimi sobre CPC: +0,045 en speaker y +0,030 en role a tasa igualada); la tasa de frames apenas importa (25 a 50 Hz en CPC: +0,013 speaker, +0,007 role; en Mimi, 25 a 12,5 Hz: +0,002, -0,002, -0,003 segun codebook). Las comparaciones entre codebooks miden tambien puntos de operacion distintos, porque el umbral de shift por defecto es 1,0 para speaker (0,5) y 2,0 para role (0,333).

## Requisitos de hardware

- VRAM estimada: minimos para los modulos VAP (11-16 MB de pesos) y MuVAP (8 MB); el coste dominante es el frontend congelado Mimi o CPC, cuyo requisito no se detalla en la informacion disponible.
- Los modulos ASD ocupan 75-76 MB de pesos, por lo que caben holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se especifican en la informacion disponible; dado el tamano, cualquier GPU consumer (por ejemplo, RTX 3060 o superior) es suficiente, y la inferencia en CPU es viable.
- Despliegue: el repositorio ofrece scripts de entrenamiento y evaluacion (`train_vap.py`) y un servidor de demo (`python -m demo.server`) con soporte TLS. No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de resultados comparativos con otros modelos de prediccion de turnos o deteccion de hablante activo. Como referencia interna, la propia familia permite comparar configuraciones: `vap-speaker-mimi-12hz` obtiene el mayor f1_macro (0,7776) con 3,68 M de parametros, mientras que `vap-role-mimi` reduce el tamano a 2,79 M y las clases a 136 con un f1_macro de 0,7589 y un bacc superior (0,7698). Para ASD, `asd-mimi` supera a `asd-cpc` en mAP oficial (92,04 frente a 90,50) con menos parametros (18,62 M frente a 18,88 M). La comparacion con alternativas externas queda como no disponible.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni responde a prompts; su uso esta limitado a prediccion de actividad de voz, turnos y hablante activo.
- Los modulos MuVAP solo funcionan con el par VAP+ASD exacto con el que se entrenaron, indicado en `provenance.json` (`pairs_with`); no son intercambiables.
- El modulo mono requiere un VAD en inferencia; los modulos estereo asumen dos canales separados.
- Las comparaciones entre codebooks no son estrictamente equivalentes: el umbral de shift por defecto difiere (0,5 en speaker, 0,333 en role), por lo que `bacc` refleja puntos de operacion distintos.
- El barrido del parametro `s` sobre el split de test eleva varias filas, pero es una cota superior medida sobre el propio conjunto evaluado, no un resultado held-out.
- Los pesos no incluyen el frontend congelado ni estado de optimizador; es necesario descargar Mimi o CPC de su fuente preentrenada.
- No se documentan sesgos, riesgos de alucinacion ni cobertura idiomatica en la informacion disponible; al ser un modelo acustico, el sesgo dependera del dataset de entrenamiento (Fisher, AVA-ActiveSpeaker), no descrito en detalle.
- Licencia MIT: permite uso comercial, pero conviene verificar las licencias de los frontends Mimi y CPC y de los datasets de evaluacion.

## Enlaces

- Hugging Face: https://huggingface.co/Haotian-Qi/MuVAP
- Repositorio de codigo: https://github.com/Haotian-Qi/MuVAP
- Paper: MuVAP: Multimodal Multiparty Voice Activity Projection for Turn-taking Prediction in the Wild (Interspeech 2026); enlace directo no disponible en la informacion proporcionada.
- Demo: instrucciones en `DEMO.md` del repositorio (`python -m demo.server` con certificados TLS).

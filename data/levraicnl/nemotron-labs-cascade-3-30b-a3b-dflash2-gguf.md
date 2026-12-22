# LeVraiCNL/Nemotron-Labs-Cascade-3-30B-A3B-DFlash2-GGUF

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B-DFlash2-GGUF es una conversión al formato GGUF del modelo borrador (draft model) DFlash2, cuantizado por el usuario LeVraiCNL a partir del repositorio `leventct/Nemotron-Labs-Cascade-3-30B-A3B-DFlash2`. No es un modelo generativo completo, sino un drafter especializado para decodificación especulativa que se empareja con el modelo objetivo `nvidia/Nemotron-Labs-Cascade-3-30B-A3B` (arquitectura MoE de 30B parámetros totales y 3B activos, según la nomenclatura del identificador).

Su relevancia radica en que permite acelerar la inferencia del modelo objetivo reduciendo el número de pasos de decodificación secuencial, mediante el tipo de especulación `draft-dflash2` implementado en llama.cpp. El repositorio ocupa 2,0 GB y contiene pesos en F16, Q8_0 y Q4_K_M, con 528.123.648 parámetros registrados en los metadatos del Hub para el conjunto de pesos. La licencia es OpenMDW-1.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo borrador para decodificacion especulativa, tipo dflash2) |
| Parametros totales | 528.123.648 (metadatos del Hub para los pesos del repositorio) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q4_K_M |
| Idiomas soportados | no disponible |
| Licencia | openmdw-1.1 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se ha publicado información detallada sobre la arquitectura interna del borrador DFlash2 en la información disponible. Por los tags del repositorio (`dflash2`, `speculative-decoding`, `draft-model`) y por el comando de uso documentado en la model card, se trata de un modelo borrador diseñado para ser consumido por llama.cpp con el tipo de especulación `draft-dflash2`, emparejado con el modelo objetivo `nvidia/Nemotron-Labs-Cascade-3-30B-A3B`.

La model card no documenta el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO. Tampoco se describe ninguna innovación técnica más allá del papel del modelo como drafter dentro del esquema de decodificación especulativa. La conversión GGUF se realizó con llama.cpp en el commit `3d945ca5d`, y el propio autor advierte que el taux d'acceptation (tasa de aceptación) de las versiones cuantificadas no ha sido medido.

## Capacidades

- Decodificación especulativa: actúa como modelo borrador que propone tokens candidatos para que el modelo objetivo los verifique en paralelo.
- Integración nativa con llama.cpp mediante el tipo de especulación `draft-dflash2` y el parámetro `--spec-draft-n-max` (valor sugerido: 7).
- Compatible con endpoints (tag `endpoints_compatible`) y con el pipeline conversacional según los tags del Hub.
- No se documentan capacidades de generación de código, matemáticas, visión, tool calling ni razonamiento multi-paso propias; dichas capacidades residen en el modelo objetivo, no en el borrador.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Aceleración de inferencia en producción con llama.cpp: desplegar `llama-server` con el modelo objetivo `nvidia/Nemotron-Labs-Cascade-3-30B-A3B` en GGUF y este borrador en Q8_0 o Q4_K_M, usando `--spec-type draft-dflash2 --spec-draft-n-max 7 -fa on --jinja`, para reducir la latencia por token en entornos con GPU limitada.
- Servidores de chat de baja latencia: al ser un borrador pequeño (528M parámetros), cabe en la misma GPU que el modelo objetivo y permite servir conversaciones interactivas con menor tiempo hasta el primer token efectivo por paso de verificación.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece F16, Q8_0 y Q4_K_M del mismo borrador, lo que permite medir empíricamente el impacto de la cuantización del drafter en la tasa de aceptación (el autor indica que no la ha medido).
- Entornos con VRAM ajustada: el borrador en Q4_K_M ocupa una fracción pequeña del presupuesto de memoria, dejando más VRAM para el modelo objetivo o para un contexto más largo.
- Investigación sobre decodificación especulativa: útil para reproducir y ajustar hiperparámetros (`--spec-draft-n-max`, `-fa on`) y estudiar el equilibrio entre tasa de aceptación y coste de verificación.
- Despliegue en estaciones de trabajo con una sola GPU consumer: combinando el objetivo cuantizado con este borrador cuantizado se puede mantener el modelo completo en memoria y obtener ganancias de throughput frente a la decodificación autoregresiva pura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que la tasa de aceptación de las versiones cuantificadas no ha sido medida.

## Requisitos de hardware

- VRAM estimada para el borrador: aproximadamente 1,1 GB en F16 (528M parámetros), unos 0,6 GB en Q8_0 y unos 0,35-0,4 GB en Q4_K_M; el repositorio completo ocupa 2,0 GB.
- La VRAM total debe sumar la del modelo objetivo `nvidia/Nemotron-Labs-Cascade-3-30B-A3B` en GGUF (30B parámetros totales, 3B activos según el identificador), que domina el presupuesto de memoria.
- GPU recomendadas: no disponibles de forma específica; el borrador es lo bastante pequeño para caber en cualquier GPU consumer (RTX 3060 en adelante), pero el requisito real lo marca el modelo objetivo.
- Cabe en GPU consumer: sí el borrador; el conjunto objetivo + borrador depende de la cuantización del objetivo.
- Opciones de despliegue: llama.cpp (`llama-server` con `-m` para el objetivo y `-md` para el borrador, `--spec-type draft-dflash2`, `--spec-draft-n-max 7`, `-fa on`, `--jinja`). No se documentan otras opciones (vLLM, TGI, Ollama) para este borrador.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rol | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-Labs-Cascade-3-30B-A3B-DFlash2-GGUF (este) | 528M (metadatos Hub) | no disponible | Borrador especulativo GGUF | openmdw-1.1 | Hugging Face (LeVraiCNL) |
| leventct/Nemotron-Labs-Cascade-3-30B-A3B-DFlash2 | no disponible | no disponible | Borrador original (formato no GGUF) | no disponible | Hugging Face |
| nvidia/Nemotron-Labs-Cascade-3-30B-A3B | 30B totales / 3B activos (según identificador) | no disponible | Modelo objetivo MoE | no disponible | Hugging Face |

No se dispone de datos de rendimiento ni de otros borradores comparables en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo autónomo: no debe usarse solo para generar texto; requiere el modelo objetivo `nvidia/Nemotron-Labs-Cascade-3-30B-A3B` en GGUF y un llama.cpp con soporte de `draft-dflash2`.
- La tasa de aceptación de las cuantizaciones (F16, Q8_0, Q4_K_M) no ha sido medida por el autor, por lo que el beneficio real de velocidad es incierto hasta validarlo en el caso de uso concreto.
- Licencia OpenMDW-1.1: conviene revisar sus términos antes de uso comercial, ya que no es una licencia permisiva estándar tipo Apache 2.0 o MIT.
- Sesgos conocidos, riesgo de alucinación y limitaciones de idioma o contexto: no disponibles en la información proporcionada.
- Al ser una conversión de terceros (LeVraiCNL) y no del autor original del modelo, la fidelidad respecto al borrador original no está verificada más allá de la conversión con llama.cpp en el commit indicado.
- El repositorio tiene pocas descargas (317) y ningún like, lo que reduce la evidencia comunitaria sobre su fiabilidad en producción.

## Enlaces

- Repositorio GGUF: https://huggingface.co/LeVraiCNL/Nemotron-Labs-Cascade-3-30B-A3B-DFlash2-GGUF
- Modelo base (borrador original): https://huggingface.co/leventct/Nemotron-Labs-Cascade-3-30B-A3B-DFlash2
- Modelo objetivo: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B

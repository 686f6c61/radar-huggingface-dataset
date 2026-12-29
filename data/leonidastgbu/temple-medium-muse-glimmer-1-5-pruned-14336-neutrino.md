# LeonidasTGBU/Temple-Medium-Muse-Glimmer-1.5-Pruned-14336-Neutrino

## Resumen
Temple-Medium-Muse-Glimmer-1.5-Pruned-14336-Neutrino es un checkpoint de la serie Temple-Models (variante SuperTern-v3.5 vq4d_256), publicado por LeonidasTGBU como un ajuste fino del modelo base mkurman/muse-glimmer-1.5-pruned-14336. Se distribuye con licencia Apache 2.0 y un total de 9.629.435.712 parametros segun los metadatos del Hub, con un tamano de repositorio de 13,5 GB.

El modelo se presenta como una version "v1" obtenida mediante un "soup" con alpha=0.70 sobre el modelo base, con cuantizacion NVFP4 y un formato propietario denominado SuperTern-v3.5 vq4d_256. La model card reporta mejoras marginales en tres benchmarks de conocimiento (ARC-Challenge, WinoGrande y MMLU-STEM) y una reduccion del 3,51x en tamano respecto al BF16 de 46,82 GB, hasta 13,32 GB, lo que permite su ejecucion en una sola RTX 3090.

Es relevante para desarrolladores que necesitan desplegar un modelo de ~9,6 B parametros en hardware consumer, aunque la ausencia de documentacion sobre arquitectura, datos de entrenamiento e idiomas limita una evaluacion completa en produccion.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta "muse_glimmer") |
| Parametros totales | 9.629.435.712 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (20,26 GB, cos=1.0000); SuperTern-v3.5 vq4d_256 (13,32 GB, cos=0.9471); BF16 de referencia (46,82 GB) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 13,5 GB) |

## Arquitectura y entrenamiento
La model card no detalla la arquitectura interna; las etiquetas indican "muse-glimmer", "pruned-14336" (procedente del modelo base), "supertern-v3.5", "nvfp4", "engram-v2" y "ws-loop". El autor describe un proceso de "soup" con alpha=0.70 sobre el modelo base ya podado a 14336 y la aplicacion de "levers" tecnicos: cuantizacion NVFP4 sobre 416 capas lineales, compresion SuperTern-v3.5, un modulo "engram-v2" y un mecanismo "WS-Loop" con K=1 y K=3.

No se especifican tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO. La model card incluye recibos (`s1_receipt.json` y `complete_all_levers_receipt.json`) y metricas de convergencia: NLL en un conjunto held-out Riemann-8K-SFT pasa de 1,53660 a 1,32681, y el drafter `dflash_drafter.pt` converge con MSE de 1,58963. La estabilidad del WS-Loop se reporta con KL de 0,00020 entre K=1 y K=3.

## Capacidades
- Generacion de texto y respuesta a preguntas de conocimiento general, evidenciada por benchmarks ARC-Challenge y MMLU-STEM.
- Razonamiento de sentido comun, evaluado con WinoGrande.
- Razonamiento matematico y cientifico a nivel STEM, segun MMLU-STEM.
- Capacidad multilingue: no disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales documentadas: cuantizacion NVFP4 y SuperTern-v3.5, modulo engram (memoria), WS-Loop y decodificacion con drafter (`dflash_drafter.pt`).
- Vision y audio: no disponible.

## Casos de uso
- Despliegue en una sola RTX 3090: el checkpoint SuperTern-v3.5 ocupa 13,32 GB y deja mas de 10 GB de margen para la cache KV, lo que permite servir el modelo en un equipo de gama alta de consumo.
- Prototipado de asistentes de conocimiento general: los resultados en ARC-Challenge (44,50 %) y MMLU-STEM (41,90 %) son suficientes para tareas de baja exigencia en un entorno de pruebas, no para produccion critica.
- Investigacion sobre cuantizacion NVFP4: el modelo publica 416 capas lineales convertidas a NVFP4 con una similitud coseno media de 1,0000 respecto al BF16, lo que lo hace util como caso de estudio reproducible.
- Evaluacion de tecnicas de "model soup": el checkpoint documenta el efecto de un soup con alpha=0.70 comparado con el base, con deltas medidos en tres benchmarks y en NLL, lo que sirve para validar metodologias de fusion de pesos.
- Experimentacion con decodificacion especulativa: el drafter `dflash_drafter.pt` converge con MSE de 1,58963, por lo que se puede integrar en pruebas de decodificacion acelerada.
- Investigacion sobre memoria en modelos (engram): el modulo engram-v2 se evalua con una distancia L2 entre estados "on" y "off" de 0,51969 y 539 aciertos, lo que permite estudiar mecanismos de memoria persistente.
- Pruebas de estabilidad de bucles: el WS-Loop con KL de 0,00020 entre K=1 y K=3 ofrece un escenario controlado para medir derivas en generaciones iterativas.

## Benchmarks y rendimiento
Resultados reportados por el autor (modelo antes/despues del soup alpha=0.70):

| Benchmark / Metrica | Base | v1 (alpha=0.70) | Delta |
|---|---|---|---|
| ARC-Challenge (200) | 44,00 % | 44,50 % | +0,50 pp |
| WinoGrande (200) | 62,50 % | 62,50 % | 0,00 pp |
| MMLU-STEM (210) | 41,43 % | 41,90 % | +0,47 pp |
| Macro de los 3 benchmarks | 49,31 % | 49,63 % | +0,32 pp |
| NLL en Riemann-8K-SFT held-out | 1,53660 | 1,32681 | -0,20979 |
| L2 de engram (on vs off) | 0,60817 | 0,51969 | mejora |
| MSE oculta del drafter | 4,58968 | 1,58963 | convergencia |
| KL de WS-Loop (K=1 vs K=3) | 0,00000 | 0,00020 | estable |

No se publican comparaciones con otros modelos de la misma categoria; los datos son antes/despues respecto al modelo base del mismo autor.

## Requisitos de hardware
- VRAM estimada: 13,32 GB en formato SuperTern-v3.5 vq4d_256; 20,26 GB en NVFP4; 46,82 GB en BF16.
- GPU recomendadas: una RTX 3090 (24 GB) puede ejecutar la variante SuperTern con mas de 10 GB para cache KV; la variante NVFP4 requiere aproximadamente 24 GB o mas; BF16 requiere 48 GB o mas (A6000, A100 80 GB, H100).
- Cabe en GPU consumer: si, en RTX 3090/4090 con la cuantizacion SuperTern-v3.5.
- Opciones de despliegue: no se documentan marcos soportados (vLLM, llama.cpp, Ollama, TGI) porque el formato propietario vq4d_256 y NVFP4 limitan la compatibilidad.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Temple-Medium-Muse-Glimmer-1.5-Pruned-14336-Neutrino | 9,63 B | no disponible | Macro 49,63 % (3 benchmarks) | Apache 2.0 | Hugging Face |
| mkurman/muse-glimmer-1.5-pruned-14336 (base) | no disponible | no disponible | Macro 49,31 % | no disponible | Hugging Face |
| Alternativas de ~9-10 B | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- La model card omite arquitectura, datos de entrenamiento, idiomas y contexto, por lo que no hay base documental para garantizar el comportamiento del modelo fuera de los benchmarks reportados.
- Los benchmarks se ejecutan con muestras pequenas (200 y 210 preguntas), por lo que los deltas de +0,47 a +0,50 pp quedan dentro del margen de ruido estadistico.
- El rendimiento absoluto (44,50 % en ARC-Challenge, 41,90 % en MMLU-STEM) es bajo para tareas de conocimiento en produccion.
- Riesgo de alucinacion no evaluado; no se publican pruebas de factualidad.
- La cuantizacion SuperTern-v3.5 (cos=0,9471) introduce una perdida de similitud frente al BF16, lo que puede degradar tareas no cubiertas por los benchmarks.
- El formato propietario "vq4d_256" y NVFP4 limitan la integracion con marcos estandar de inferencia.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base tiene licencia "no disponible" en los metadatos revisados, lo que conviene verificar antes de redistribuir.
- El repositorio tiene 0 descargas y 0 likes, sin comunidad que haya validado los resultados.
- No se documentan sesgos conocidos.

## Enlaces
- Hugging Face: https://huggingface.co/LeonidasTGBU/Temple-Medium-Muse-Glimmer-1.5-Pruned-14336-Neutrino
- Modelo base: https://huggingface.co/mkurman/muse-glimmer-1.5-pruned-14336
- Recibos incluidos: `s1_receipt.json`, `complete_all_levers_receipt.json` (en el repositorio)
- Otros enlaces (paper, blog, demo): no disponibles

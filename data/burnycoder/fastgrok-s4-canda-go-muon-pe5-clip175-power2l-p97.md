# BurnyCoder/fastgrok-s4-candA-go-muon-pe5-clip175-power2l-p97

## Resumen

BurnyCoder/fastgrok-s4-candA-go-muon-pe5-clip175-power2l-p97 es un checkpoint experimental de un transformer de juguete de 422.784 parametros entrenado para estudiar el fenomeno del grokking en la tarea de suma modular con modulo 97. Lo publica Libor "Burny" Burian (Hypercurious Lab) como parte del proyecto "Faster Grokking of Modular Addition in Toy Transformers", cuyo objetivo es reducir el tiempo de entrenamiento necesario para que un modelo pequeno pase de memorizar a generalizar (grokking) en aritmetica modular.

No es un modelo de proposito general: su unica funcion es predecir el resultado de `a + b (mod 97)` cuando se le presenta el prompt correspondiente. Es relevante ahora para la comunidad de interpretabilidad mecanistica porque documenta una receta de optimizacion concreta (Go-MUON con momentum, RowClip c=1.75, perdida log1p-CE y arquitectura power_2l) que alcanza el 100% de precision de test en unos 61 segundos de entrenamiento y sin colapsos posteriores al cruce de generalizacion, lo que lo convierte en una referencia reproducible para experimentos de grokking.

El checkpoint corresponde a la semilla 102 de una completacion de tres semillas del metodo CandA. La arquitectura es un transformer de 2 capas con d_model=128 y 4 cabezas de atencion. No se han publicado datos sobre cuantizacion, idiomas naturales ni despliegue en servidores de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 2 capas (`power_2l`), d_model=128, 4 cabezas de atencion |
| Parametros totales | 422.784 |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (tarea aritmetica; no es un modelo de lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | No disponible en la model card (repo de 0.0 GB; el autor referencia codigo PyTorch) |

## Arquitectura y entrenamiento

El modelo es un transformer encoder de 2 capas con dimension de modelo 128 y 4 cabezas de atencion, identificado en la model card como variante `power_2l` dentro de la configuracion de experimentos `stage4`, track `1A`. Se entrena sobre la tarea `mod_add_power` con modulo 97, una fraccion de entrenamiento de 0,5 y tamano de batch de 512. La perdida empleada es `log1p_ce` (cross-entropy con transformacion log1p) y el optimizador combina Go-MUON con momentum efectivo PE5 y K=4, learning rate 0.04, weight decay 0.25 y una tasa auxiliar de 1e-3. Ademas se aplica un recorte de filas RowClip con constante c=1.75.

Los resultados registrados en la model card indican que el modelo alcanza el 99% de precision de entrenamiento en el paso 130 (T_train99), cruza el 95% y el 99% de precision de test en los pasos 160 y 170 (T_first95/T_first99) y mantiene esas cotas de forma sostenida (T_sustained95=160, T_sustained99=680). El tiempo de pared hasta el 95% sostenido es de 14,14 segundos y hasta el 99% sostenido de 61,09 segundos, con 89,697 ms por paso. No se registran colapsos posteriores al cruce (minimo de precision de test tras el cruce: 98,53%) y la precision final de entrenamiento y de test es del 100,00%. El checkpoint corresponde a la semilla 102 y forma parte de una completacion de tres semillas para verificar la reproducibilidad de la receta.

## Capacidades

- Suma modular de dos enteros en el rango 0-96 con modulo 97, formatados en el prompt `a + b (mod 97) =`.
- Prediccion probabilistica del digito resultante con probabilidades top-1 que en los ejemplos publicados oscilan entre 0,9997 y 1,0000.
- Generalizacion fuera del conjunto de entrenamiento (held-out) con precision del 100% en test tras el grokking.
- No dispone de capacidades de generacion de texto libre, razonamiento general, codigo, matematicas fuera de la tarea de suma modular, vision, tool calling, agentes ni multilingues.

## Casos de uso

- Estudio de grokking reproducible: sirve como checkpoint de referencia para validar recetas de optimizacion (Go-MUON + RowClip + log1p-CE) en un entorno controlado de 422.784 parametros y menos de un minuto de entrenamiento por semilla.
- Interpretabilidad mecanistica: el modelo permite analizar circuitos neuronales responsables de la suma modular (por ejemplo, representaciones trigonometricas o Fourier) en una arquitectura pequeña y entrenable en CPU.
- Verificacion de estabilidad tras el cruce de generalizacion: la ausencia de colapsos posteriores (minimo 98,53% de precision de test) lo hace util como punto de partida para experimentos sobre dinamica de entrenamiento en tareas aritmeticas.
- Comparacion de algoritmos de optimizacion: benchmark de juguete para contrastar MUON, Adam, SGD y variantes sobre la misma tarea y arquitectura con tiempos de pared medidos.
- Docencia e investigacion: ejemplo didactico de transformer minimo con tokenizacion de digitos y una tarea verificable matematicamente (97^2 combinaciones posibles de entrada).
- Replicacion de experimentos: el repositorio del autor incluye el codigo PyTorch y las configuraciones de semilla, lo que facilita reproducir el checkpoint y las metricas.
- Prueba de pipelines de evaluacion: caso de prueba para validar harness de evaluacion de modelos pequenos con prompts estructurados y verificacion determinista de resultados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en el formato estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card si documenta metricas especificas de la tarea de suma modular:

| Metrica | Valor |
|---|---|
| T_train99 (pasos hasta 99% train) | 130 |
| T_first95 / T_first99 (primer cruce test) | 160 / 170 |
| T_sustained95 / T_sustained99 | 160 / 680 |
| Wall-clock a 95% sostenido | 14,14 s |
| Wall-clock a 99% sostenido | 61,09 s |
| Tiempo por paso | 89,697 ms |
| Colapsos post-cruce (<95%) | 0 |
| Minima precision de test post-cruce | 98,53% |
| Precision final train / test | 100,00% / 100,00% |

Ejemplos de salida en held-out documentados por el autor (prompt, prediccion, verdad, probabilidad top-1):

| Input | Prediccion | Ground truth | Top-1 prob |
|---|---|---|---|
| `87 + 62 (mod 97) =` | 52 | 52 | 1,0000 |
| `16 + 46 (mod 97) =` | 62 | 62 | 0,9999 |
| `39 + 30 (mod 97) =` | 69 | 69 | 1,0000 |
| `37 + 61 (mod 97) =` | 1 | 1 | 0,9999 |
| `93 + 0 (mod 97) =` | 93 | 93 | 0,9999 |
| `73 + 55 (mod 97) =` | 31 | 31 | 0,9998 |
| `82 + 9 (mod 97) =` | 91 | 91 | 0,9997 |
| `47 + 10 (mod 97) =` | 57 | 57 | 0,9999 |

No se dispone de datos de benchmarks que comparen este checkpoint con otros modelos publicados.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 10 MB en precision completa (422.784 parametros en float32), dado que el modelo cabe trivialmente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU dedicada; el entrenamiento completo se mide en decenas de segundos (89,697 ms por paso, 680 pasos hasta 99% sostenido), lo que sugiere ejecucion viable en GPU consumer o incluso CPU.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) y en memoria de sistema en CPU.
- Opciones de despliegue: el autor referencia codigo PyTorch (repositorio GitHub del proyecto). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la model card solo reporta el tiempo de entrenamiento por paso (89,697 ms).

## Comparativa con modelos similares

No disponible. La model card no incluye comparaciones con otros modelos y no se han localizado referencias en la informacion proporcionada a checkpoints comparables de la misma tarea y tamano.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en suma modular modulo 97: no generaliza a otros modulos, a otras operaciones aritmeticas ni a lenguaje natural.
- Vocabulario y tokenizacion restringidos a digitos y al formato de prompt del autor; cualquier desviacion de ese formato puede producir salidas invalidas.
- El repositorio de Hugging Face ocupa 0.0 GB y la model card no lista formato de pesos ni archivos de checkpoint, por lo que debe verificarse la disponibilidad real de los pesos antes de utilizarlo.
- No se documentan sesgos ni riesgos de alucinacion fuera de la tarea; el riesgo principal es que el modelo falle silenciosamente en prompts fuera de distribucion.
- Licencia MIT: permite uso comercial sin restricciones, pero al ser un artefacto de investigacion no hay soporte ni garantias.
- Los resultados reportados corresponden a una semilla (102) de una completacion de tres semillas; la variabilidad entre semillas no se detalla en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/BurnyCoder/fastgrok-s4-candA-go-muon-pe5-clip175-power2l-p97
- Repositorio de codigo: https://github.com/BurnyCoder/faster-grokking-of-modular-addition-in-toy-transformer
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada.

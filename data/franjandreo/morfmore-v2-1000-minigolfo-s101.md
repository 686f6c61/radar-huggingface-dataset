# FranJAndreo/morfmore-v2-1000-minigolfo-s101

## Resumen

MorfMoRE v2 (`morfmore-v2-1000-minigolfo-s101`) es un checkpoint de un modelo de lenguaje de arquitectura Mixture of Experts (MoE) con 257,5 millones de parametros totales y 46,5 millones activos, desarrollado por FranJAndreo para el benchmark Parámetro Golfo en su variante Minigolfo. El modelo esta entrenado sobre un prefijo secuencial estricto de 1.000 millones de tokens del dataset `rubenfb23/parametro-golfo-train` y cubre cuatro idiomas ibericos: castellano, catalan, gallego y euskera.

Su relevancia es principalmente experimental: se publica como referencia reproducible de un entrenamiento controlado (seed 101) con checkpoints intermedios en FP32 (`ck_010`, `ck_025`, `ck_050`, `ck_075`, `ck_100`), lo que permite estudiar la dinamica de entrenamiento y la eficiencia de parametros activos en un regimen de computo muy acotado (285,96 × 10^15 FLOPs operativos). La metrica principal reportada es el BPB ponderado de 0,978738, con desglose por idioma.

No es un modelo orientado a produccion: no se documentan capacidades de tool calling, agentes, vision ni instrucciones, y el pipeline no esta declarado en Hugging Face. Su valor esta en la evaluacion comparativa dentro del benchmark y en la reproducibilidad del codigo asociado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con Mixture of Experts (MoE), etiqueta `moe`; incluye tablas `TN-gram` |
| Parametros totales | 257.559.736 |
| Parametros activos | 46.533.816 |
| Longitud de contexto | No disponible (el benchmark evalua con `max_length=1000`) |
| Tipos de cuantizacion | No disponible (checkpoints publicados en FP32) |
| Idiomas soportados | Castellano (es), catalan (ca), gallego (gl), euskera (eu) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 5,2 GB) |

## Arquitectura y entrenamiento

MorfMoRE v2 es un modelo MoE de aproximadamente 258 millones de parametros totales, de los cuales 46,5 millones estan activos por token, lo que supone una ratio de activacion cercana al 18 %. El conteo de parametros incluye explicitamente todas las tablas `TN-gram`, un componente adicional de la arquitectura cuyo detalle interno no se describe en la informacion disponible. No se especifican el numero de capas, la dimension del modelo, el numero de expertos ni el mecanismo de enrutamiento.

El entrenamiento consume exactamente 1.000.000.000 tokens tomados como prefijo secuencial estricto del dataset `rubenfb23/parametro-golfo-train` en la revision `afaac338583a34e7437504a26f2bfb12f7424285`. El coste computacional reportado es de 285,96 × 10^15 FLOPs operativos, frente a los 279,20 × 10^15 FLOPs de una estimacion conservadora `6ND`. No se documenta el uso de RLHF, DPO ni tecnicas de alineacion. Se publican cinco checkpoints intermedios en FP32 (10 %, 25 %, 50 %, 75 % y 100 % del entrenamiento) para el benchmark Parámetro Golfo.

## Capacidades

- Modelado de lenguaje y generacion de texto en castellano, catalan, gallego y euskera.
- Evaluacion de perplejidad y BPB por idioma dentro del benchmark Parámetro Golfo.
- Capacidad de analisis de curva de entrenamiento mediante los checkpoints intermedios publicados.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multimodales (vision, audio): no disponible.
- Modo de razonamiento explicito (etiquetas think): no disponible.
- Ajuste por instrucciones: no disponible; el modelo se documenta como base de benchmark, no como modelo Instruct.

## Casos de uso

- Evaluacion comparativa en el benchmark Parámetro Golfo: el modelo sirve como punto de referencia con BPB ponderado de 0,978738 para comparar arquitecturas MoE de bajo coste computacional en lenguas ibericas.
- Estudio de eficiencia de parametros activos: con 46,5 M activos sobre 257,5 M totales, permite medir el impacto de la esparsidad MoE en calidad por FLOP dentro de un presupuesto de 285,96 × 10^15 FLOPs.
- Analisis de dinamica de entrenamiento: los checkpoints `ck_010` a `ck_100` permiten trazar la evolucion de la perdida y del BPB a lo largo del prefijo de 1.000 millones de tokens.
- Investigacion en lenguas de bajos recursos: la cobertura de gallego y euskera, con BPB de 1,029135 y 1,111875 respectivamente, ofrece una linea base cuantificada para experimentos de adaptacion o aumento de datos en esas lenguas.
- Reproduccion de experimentos: el codigo esta fijado a un commit concreto (PR #125 / PR #126), lo que facilita replicar el pipeline de entrenamiento con la misma semilla (101) y el mismo dataset.
- Pruebas de infraestructura de inferencia: su tamano reducido y su formato safetensors permiten validar cargas de modelos MoE en frameworks de servido antes de escalar a variantes mayores.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| BPB ponderado (`lm_eval 0.4.13`, `prefix_token_id=1`, `max_length=1000`) | 0,978738 |
| BPB castellano (ES) | 0,891766 |
| BPB catalan (CA) | 0,969148 |
| BPB gallego (GL) | 1,029135 |
| BPB euskera (EU) | 1,111875 |
| FLOPs operativos | 285,96 × 10^15 |
| FLOPs estimados (`6ND` conservador) | 279,20 × 10^15 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otras tareas downstream en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: el repo ocupa 5,2 GB, por lo que los pesos completos en FP32 requieren del orden de 5 GB de VRAM, mas la memoria del estado de KV y del runtime.
- GPU recomendadas: no disponible; el modelo no especifica requisitos ni se han publicado mediciones en A100, H100 o RTX 4090.
- Compatibilidad con GPU de consumo: por tamano de pesos (5,2 GB en FP32), cabe en GPUs de consumo con 8 GB o mas en FP32, y con margen amplio si se convierte a FP16/BF16; no se han publicado pesos cuantizados.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; el formato disponible es safetensors y el codigo de referencia esta en el repositorio de Parámetro Golfo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye resultados de modelos comparables dentro del benchmark Parámetro Golfo ni referencias a alternativas de tamano o tarea equivalentes.

## Limitaciones y advertencias

- Modelo de benchmark, no de produccion: no hay ajuste por instrucciones ni documentacion de comportamiento conversacional.
- Riesgo de alucinacion: no evaluado en la informacion disponible; con 1.000 millones de tokens de entrenamiento y 46,5 M de parametros activos, la cobertura factual es limitada.
- Sesgos: no se documenta analisis de sesgos ni composicion del dataset `parametro-golfo-train` mas alla del numero de tokens.
- Cobertura idiomatica restringida a es, ca, gl y eu; no se declara soporte de ingles ni de otras lenguas.
- Longitud de contexto no especificada; la evaluacion se realiza con `max_length=1000`, por lo que no hay garantia de comportamiento fiable por encima de esa ventana.
- Licencia Apache-2.0: permite uso comercial y modificacion con atribucion, pero el modelo no incluye garantias ni soporte.
- El pipeline no esta declarado en Hugging Face y el repo tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia de uso en produccion.
- No se han publicado pesos cuantizados, por lo que el despliegue en entornos con VRAM limitada exige conversion propia.

## Enlaces

- Hugging Face: https://huggingface.co/FranJAndreo/morfmore-v2-1000-minigolfo-s101
- Repositorio del benchmark Parámetro Golfo: https://github.com/cervanteslabs/parametro-golfo
- Codigo de entrenamiento (commit fijado): https://github.com/FranciscoAndreo/parametro-golfo/commit/fe10da0f0260f88b6439d36d9c3a7b59738e513d
- Dataset de entrenamiento: https://huggingface.co/datasets/rubenfb23/parametro-golfo-train

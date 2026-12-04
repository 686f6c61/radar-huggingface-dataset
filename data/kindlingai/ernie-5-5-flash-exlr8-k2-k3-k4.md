# kindlingai/ernie-5.5-flash-exlr8-k2-k3-k4

## Resumen

ERNIE-5.5-Flash-Preview exlr8 (K2/K3/K4, mul1) es una cuantizacion multi-anchura del modelo `baidu/ERNIE-5.5-Flash-Preview-BF16`, publicada por el usuario kindlingai. No se trata de un modelo nuevo entrenado desde cero, sino de una redistribucion de los pesos del modelo base de Baidu en el formato propietario "trellis" denominado exlr8, pensado para servir el modelo con un consumo de memoria drasticamente menor que el checkpoint BF16 original. El repositorio ocupa 326,4 GB e incluye tres anchuras de cuantizacion (K2, K3 y K4) seleccionables en tiempo de carga mediante manifiestos.

El modelo base es un transformer hibrido de atencion mas MoE latente (`Ernie5_5_MoeForCausalLM`) con 43 capas, 512 expertos enrutados por capa con routing top-10 y un experto compartido por capa. Solo los pesos de los expertos estan cuantizados; atencion, router, proyecciones latentes, embeddings y LM head se conservan verbatim en BF16/F32. La relevancia de esta publicacion reside en que permite desplegar un MoE de gran tamano en infraestructura mas modesta, a cambio de depender de un formato y un cargador no estandar (libreria `trellis` / `exlr8`).

La licencia es Apache 2.0, heredada del modelo base. Los idiomas declarados son ingles y chino. No se han publicado resultados de benchmarks de calidad en la informacion disponible; la model card se centra exclusivamente en la fidelidad numerica de la cuantizacion respecto a los pesos BF16 de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido de atencion + MoE latente (`Ernie5_5_MoeForCausalLM`), 43 capas |
| Parametros totales | no disponible |
| Parametros activos | no disponible (MoE con 512 expertos enrutados, top-10, mas 1 experto compartido por capa) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Trellis exlr8 en tres anchuras (K2, K3, K4) con codebook `mul1` y redondeo FP8 E4M3; pesos no experto en BF16/F32 |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (trellis `mul1` + BF16/F32 denso), manifiestos JSON `exlr8-v4-manifest` |

## Arquitectura y entrenamiento

El modelo base emplea 43 capas: una capa densa inicial (L0) con MLP de tamano intermedio 14.336, seguida de 42 capas MoE (L1-L42). Cada capa MoE contiene 512 expertos enrutados con routing top-10 y un experto compartido. Los expertos enrutados operan en un espacio latente de 2.048 dimensiones (`moe_latent_size = 2048`), mientras que el experto compartido opera en el espacio completo de `hidden_size = 4096`. La model card menciona ademas tensores de "hyper-connection" y proyecciones latentes (`fc1_latent_proj`, `fc2_latent_proj`, `latent_norm`), aunque no detalla su funcion. El checkpoint upstream fija `num_nextn_predict_layers: 0`, por lo que no se incluyen capas MTP.

Esta publicacion no entrena el modelo: cuantiza los 21.546 slots de experto (42 capas x 513 expertos) con la herramienta `exlr8enc`, usando rotacion Hadamard por bloques de 128, shrinkage hessiano `tau = 8000` en L5-L42 y calibracion `ernie55-calib-v1`. Cada pieza fue decodificada a FP32 y auditada contra la referencia BF16: 0 fallos duros, 0 inversiones de monotonia (K4 < K3 < K2) y error hessiano regularizado recomputado con p50 de 1,24e-09 y maximo global de 1,34e-06. El error relativo de Frobenius medio en expertos enrutados es 0,2862 (K2), 0,1448 (K3) y 0,0735 (K4), lo que da una idea cuantitativa de la perdida de fidelidad segun anchura.

## Capacidades

- Generacion de texto autoregresiva en ingles y chino.
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base, no verificadas con benchmarks en esta publicacion.
- Soporte de tool calling y function calling: no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multimodales (vision, audio): no documentadas; la model card solo declara `text-generation`.
- Modo "thinking": no documentado.
- Seleccion de anchura de cuantizacion en tiempo de carga (K2, K3 o K4) mediante manifiesto, lo que permite intercambiar calidad por memoria y velocidad sin cambiar de repositorio.
- Compatibilidad con tensor parallelism de grados 1 a 4 mediante indices pre-cortados (`index-slices/tp{1,2,3,4}`).

## Casos de uso

- Despliegue de un MoE de gran tamano en infraestructura limitada: las anchuras K2/K3 reducen el espacio de pesos de expertos respecto al BF16, permitiendo servir el modelo en nodos con menos VRAM a costa de mayor error de reconstruccion.
- Servicio de generacion de texto en ingles y chino: el modelo cubre ambos idiomas declarados, adecuado para asistentes bilingues o traduccion asistida.
- Inferencia con tensor parallelism en 2 o 4 GPUs: los indices pre-cortados por rango simplifican el reparto de expertos entre GPUs en despliegues multi-GPU.
- Experimentacion en investigacion sobre cuantizacion: la auditoria detallada por anchura y las metricas de error permiten estudiar el compromiso calidad/memoria de forma reproducible.
- Pipelines de evaluacion comparativa de cuantizaciones: al conservar los pesos densos en BF16 exacto, se puede aislar el efecto de la cuantizacion de expertos sobre la calidad final.
- Fine-tuning o destilado sobre pesos cuantizados: no recomendado directamente, pero util como referencia para estudiar la degradacion de un MoE cuantizado frente a su version BF16.
- Generacion de codigo y texto tecnico: si el modelo base rinde bien en estas tareas, la version K4 preserva mejor la fidelidad (error de Frobenius 0,0735) y es la opcion preferente para tareas sensibles a la precision.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo reporta metricas de fidelidad de cuantizacion:

| Grupo de expertos | Anchura | Error relativo de Frobenius (p50) | Error hessiano regularizado (p50) |
|---|---:|---|---|
| Enrutados (21.504) | K2 | 0,2862 | 0,03793 |
| Enrutados (21.504) | K3 | 0,1448 | 0,00950 |
| Enrutados (21.504) | K4 | 0,0735 | 0,00244 |
| Compartidos (42) | K2 | 0,2933 | 0,01616 |
| Compartidos (42) | K3 | 0,1484 | 0,00405 |
| Compartidos (42) | K4 | 0,0754 | 0,00104 |

## Requisitos de hardware

- VRAM estimada: no disponible de forma exacta. El repositorio completo ocupa 326,4 GB e incluye las tres anchuras; el consumo en inferencia depende de la anchura cargada (K2 < K3 < K4) y del grado de tensor parallelism.
- GPU recomendadas: no especificadas. Por el tamano del modelo base (MoE de 43 capas con 512 expertos), se requiere infraestructura de centro de datos (A100, H100, H200 o similar) o varias GPUs consumer de gran VRAM en TP.
- Cabe en GPU consumer: no confirmado; probablemente solo con la anchura K2 y tensor parallelism alto, sujeto a verificacion.
- Opciones de despliegue: la libreria `trellis` con el cargador `exlr8` es obligatoria; no hay soporte documentado en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| kindlingai/ernie-5.5-flash-exlr8-k2-k3-k4 | no disponible (MoE, 43 capas, 512 expertos) | no disponible | trellis exlr8 + BF16 denso | Apache 2.0 | Cuantizacion multi-anchura; requiere cargador propio |
| baidu/ERNIE-5.5-Flash-Preview-BF16 | no disponible (mismo modelo base) | no disponible | safetensors BF16 | Apache 2.0 | Checkpoint original; mayor precision y tamano |
| Otras cuantizaciones del mismo modelo base (GGUF, AWQ, GPTQ) | no disponible | no disponible | GGUF/AWQ/GPTQ | segun autor | No identificadas en la informacion disponible |

## Limitaciones y advertencias

- Dependencia de un formato no estandar: los pesos requieren la libreria `trellis` y el cargador `exlr8` con el codebook `mul1` (`0x83DCD12D`) y redondeo FP8 E4M3; no son compatibles con herramientas convencionales de inferencia.
- Perdida de fidelidad no trivial: incluso en K4 el error relativo de Frobenius medio es de 0,0735 en expertos enrutados; en K2 asciende a 0,2862. El impacto real en calidad no esta medido con benchmarks.
- Sin benchmarks de calidad publicados: no se puede afirmar el rendimiento en MMLU, HumanEval u otras tareas sin evaluacion propia.
- Idiomas limitados a ingles y chino; no se declara soporte de castellano.
- Riesgo de alucinacion: inherente al modelo base; no evaluado en esta cuantizacion.
- Sesgos: no documentados en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base de Baidu y de la herramienta `exlr8`.
- Ausencia de capas MTP (`num_nextn_predict_layers: 0`): no se puede usar decodificacion especulativa basada en MTP con este checkpoint.
- El autor del repositorio es un tercero (kindlingai), no Baidu; la responsabilidad de la cuantizacion y su auditoria recae en dicho autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kindlingai/ernie-5.5-flash-exlr8-k2-k3-k4
- Modelo base: https://huggingface.co/baidu/ERNIE-5.5-Flash-Preview-BF16
- Especificacion del formato exlr8: https://github.com/kindlingai/exlr8/blob/main/FORMAT.md
- Repositorio exlr8: https://github.com/kindlingai/exlr8

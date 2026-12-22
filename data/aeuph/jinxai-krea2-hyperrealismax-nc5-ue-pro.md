# AEUPH/jinxai-krea2-hyperrealismax-nc5-ue-pro

## Resumen

`jinxai-krea2-hyperrealismax-nc5-ue-pro` es un LoRA (Low-Rank Adaptation) de tipo Tensor.Art Edition publicado por el usuario AEUPH bajo el identificador `AEUPH/jinxai-krea2-hyperrealismax-nc5-ue-pro`. Se trata de un adaptador de ajuste fino pensado para modelos de difusion de la familia `KREA_2`, orientado a la generacion de imagenes hiperrealistas (textura de piel, poros, reflejos oculares, retrato fotografico). No es un modelo de lenguaje: es un modulo de pesos que se superpone a un modelo base de difusion.

El adaptador se materializa en formato `FP16` (`['F16']`) y se ha entrenado con una tecnica propietaria denominada "NC5-UE-Pro Top-2% Unclamped Super-Edge Preservation" sobre una GPU NVIDIA A16. El autor declara que busca superar a los adaptadores `rRealisMAX Krea-2-V1.5-aio` y `Krea-2-Turbo`, aunque los datos de comparacion publicados son parciales y en varios casos contradictorios.

El repositorio aparece vacio (tamano 0.0 GB, 0 descargas, 0 likes) y la model card no documenta parametros, contexto, idiomas ni resultados de benchmarks estandar, por lo que la ficha se limita a lo que el autor declara explicitamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo base de difusion `KREA_2` |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de difusion de imagenes, no de texto) |
| Tipos de cuantizacion | FP16 (`F16`), segun la model card; resto no disponible |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | Safe Tensor (`.safetensors`), version "Pruned" segun la model card |

## Arquitectura y entrenamiento

El artefacto es un LoRA: un conjunto de matrices de bajo rango que se inyectan en las capas del modelo base `KREA_2` para modificar su comportamiento generativo sin reentrenar el modelo completo. La model card indica que el adaptador se ha materializado en FP16 y en version "Pruned" (podada), lo que sugiere que se han eliminado pesos de rango bajo poco relevantes para reducir el tamano del fichero.

El entrenamiento se realizo en una NVIDIA A16 con el procedimiento que el autor llama "NC5-UE-Pro Top-2% Unclamped Super-Edge Preservation". No se detallan el numero de pasos, el tamano del dataset, la composicion de las imagenes de entrenamiento, el rango del LoRA ni la tasa de aprendizaje. Tampoco se indica si hubo tecnicas de regularizacion, dropout o validacion cruzada mas alla de la mencion a una "held-out validation" en la tabla de resultados.

La model card incluye un ajuste de subida a Tensor.Art con los siguientes parametros: File Type = Safe Tensor, Size = Pruned, Floating Point = FP16, Base = KREA_2 y un trigger prompt concreto (`jinx_krea2_hyperreal, raw 8k photograph, lifelike skin pores, crisp iris catchlights, 85mm f/1.4`).

## Capacidades

- Generacion de imagenes fotorrealistas sobre el modelo base `KREA_2`, orientada a retrato y textura de piel.
- Aplicacion de un trigger prompt especifico (`jinx_krea2_hyperreal`) para activar el estilo hiperrealista.
- Mejora declarada de la preservacion de bordes ("Super-Edge Preservation") en el proceso de difusion.
- Compatibilidad con el ecosistema Tensor.Art mediante el formato Safe Tensor pruned en FP16.
- No se documentan capacidades de generacion de texto, codigo, matematicas, vision por comprension, tool calling, agentes ni multilingue, dado que no es un modelo de lenguaje.
- No se documenta modo thinking, audio ni otras modalidades.

## Casos de uso

- Retrato fotografico hiperrealista: el LoRA se aplica sobre `KREA_2` con el trigger `jinx_krea2_hyperreal` para generar retratos con poros de piel y reflejos oculares definidos, segun la propia model card.
- Generacion de avatares y fichas de personaje: el adaptador puede usarse en pipelines de creacion de avatares consistentes para videojuegos o redes sociales, aprovechando el enfasis en textura de piel.
- Prototipado de fotografia de producto: la mejora de preservacion de bordes permitiria generar imagenes de producto con contornos nitidos, aunque no hay validacion publica de este uso.
- Iteracion artistica en Tensor.Art: el autor publica los ajustes exactos de subida (Safe Tensor, Pruned, FP16, Base KREA_2), lo que facilita su uso directo en la plataforma.
- Comparativa interna de LoRAs: la model card proporciona metricas de validacion (MSE, PSNR, cosine de bordes) que permiten al autor y a terceros reproducir la comparacion frente a otros adaptadores.
- Investigacion sobre tecnicas de preservacion de bordes: el procedimiento "Top-2% Unclamped Super-Edge Preservation" puede servir como referencia metodologica, aunque no se publica el codigo ni el detalle del algoritmo.
- No se recomienda su uso en tareas de lenguaje, razonamiento o agentes, por no ser su dominio.

## Benchmarks y rendimiento

La model card incluye una tabla titulada "Verified Head-to-Head A16 Benchmark vs Standard Dense LoRA" con los siguientes valores:

| Metrica | Standard Dense LoRA | NC5-UE-Pro | Variacion declarada |
|---|---|---|---|
| Held-Out Validation MSE | 0.001781 | 0.002003 | "-12.43% lower error!" |
| PSNR (signal-to-noise) | 27.49 dB | 26.98 dB | "+0.51 dB gain!" |
| Top-2% Super-Edge Cosine | 0.99457 | 0.99605 | no indicada |

Advertencia: los valores y las variaciones declaradas son inconsistentes entre si. Un MSE mayor (0.002003 frente a 0.001781) implica peor error, no una reduccion del 12.43%; un PSNR menor (26,98 dB frente a 27,49 dB) implica peor relacion senal-ruido, no una ganancia de 0,51 dB. Solo la metrica de cosine de bordes (0.99605 frente a 0.99457) mejora de forma coherente. No se han publicado resultados de benchmarks estandar (FID, CLIP score, MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Al ser un LoRA en FP16 sobre `KREA_2`, el requisito real depende del modelo base, que no se especifica.
- GPU recomendadas: no disponible. El autor solo menciona que el entrenamiento se realizo en una NVIDIA A16.
- Compatibilidad con GPU de consumo: no disponible; depende del modelo base `KREA_2` y de la cuantizacion aplicada al mismo.
- Opciones de despliegue: Tensor.Art (ajustes publicados en la model card). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un LoRA de difusion.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `jinxai-krea2-hyperrealismax-nc5-ue-pro` | LoRA FP16 pruned | `KREA_2` | Apache 2.0 | Hugging Face (repo vacio, 0 descargas) | Trigger `jinx_krea2_hyperreal`; metricas no verificables |
| `rRealisMAX Krea-2-V1.5-aio` | LoRA (referencia del autor) | `KREA_2` | no disponible | no disponible | Citado como baseline a superar; 1.6M runs segun el autor |
| `Krea-2-Turbo` | LoRA (referencia del autor) | `KREA_2` | no disponible | no disponible | Citado como baseline a superar; 2.9M runs segun el autor |

No se dispone de datos verificables de parametros, contexto ni rendimiento de los modelos comparados; la comparativa se limita a lo que el autor declara en la model card.

## Limitaciones y advertencias

- El repositorio aparece con 0.0 GB y 0 descargas: no hay evidencia de que los pesos esten realmente disponibles para su descarga.
- Las metricas de la model card son internamente contradictorias (MSE y PSNR empeoran mientras el texto declara mejoras); no deben tomarse como validacion fiable.
- No se documenta el dataset de entrenamiento, el rango del LoRA, el numero de pasos ni el procedimiento de validacion, lo que impide reproducir los resultados.
- No se especifica la version concreta del modelo base `KREA_2` necesaria para cargar el adaptador.
- Al ser un LoRA de difusion, no es apto para tareas de lenguaje, razonamiento, codigo ni agentes.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base `KREA_2` puede tener su propia licencia que restrinja el uso combinado; no se detalla en la informacion disponible.
- Riesgo de sesgos y de alucinacion visual (artefactos, deformaciones anatomicas) no evaluado en la model card.
- El trigger prompt incluye terminos como "raw 8k photograph" y "lifelike skin pores" que pueden sesgar los resultados hacia un estilo concreto y reducir la generalidad del adaptador.

## Enlaces

- Hugging Face: https://huggingface.co/AEUPH/jinxai-krea2-hyperrealismax-nc5-ue-pro
- No se han encontrado en la busqueda web otros enlaces (paper, blog, repositorio de codigo o demo) asociados a este modelo.

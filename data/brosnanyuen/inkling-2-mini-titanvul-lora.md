# brosnanyuen/inkling-2-mini-titanvul-lora

## Resumen

`brosnanyuen/inkling-2-mini-titanvul-lora` es un adaptador LoRA de PEFT sobre el modelo base `thinkingmachines/Inkling-2-Mini` (26,4 B parametros, arquitectura MoE con 128 expertos enrutados y nucleo con bucle de tres pasadas), especializado como clasificador binario vulnerable/fixed de funciones de codigo. Lo desarrolla el usuario `brosnanyuen` y resuelve un problema muy concreto de seguridad del software: determinar si una funcion dada contiene una vulnerabilidad o ya ha sido corregida, mediante puntuacion de verosimilitud bidireccional sobre las respuestas `Yes`/`No`.

El adaptador se entreno sobre la particion completa de entrenamiento de TitanVul (65.802 pares) y se evaluo sobre BenchVul (n = 2.099), obteniendo un MCC de 0,7048, una exactitud de 0,8523 y un ROC-AUC de 0,9159. Es relevante porque demuestra que un adaptador de solo 4,37 M parametros (0,03 % del total) puede alcanzar un rendimiento comparable a modelos mucho mayores en deteccion de vulnerabilidades, y porque documenta una receta completa de entrenamiento en 4 bits (expertos int4, lineales de atencion en fp8) sobre una unica GPU AMD Radeon AI PRO R9700.

El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, con un tamano de 0,0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE con bucle de 3 pasadas (`inkling2_loop`), 128 expertos enrutados |
| Parametros totales | 26,4 B en el modelo base; 4,37 M entrenables en el adaptador (0,03 %) |
| Parametros activos | no disponible (el modelo base es MoE de 128 expertos, pero no se especifica cuantos se activan por token) |
| Longitud de contexto | no disponible (el entrenamiento uso max-len 512 y max-code 400) |
| Tipos de cuantizacion | Entrenamiento en 4 bits: expertos int4 (grupo 128) y lineales de atencion/tronco en fp8; el adaptador es LoRA estandar en bf16 |
| Idiomas soportados | code, en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo base `thinkingmachines/Inkling-2-Mini` es un transformer de mezcla de expertos (MoE) de 26,4 B parametros con 128 expertos enrutados y un nucleo con bucle de tres pasadas (`inkling2_loop`). El adaptador LoRA se aplica con rango r = 8, alpha = 16 y dropout 0,05 sobre las proyecciones `q_proj.linear`, `k_proj.linear`, `v_proj.linear`, `o_proj.linear` y `o_proj.gate_proj`, lo que da 4,37 M parametros entrenables.

El entrenamiento se realizo sobre `tv_train.jsonl` (65.802 pares, 1 epoca, semilla 42) con optimizador lr 2e-5 coseno, warmup del 3 %, clip 1.0, batch 4 y grad-accum 1. La precision fue de 4 bits: expertos int4 con grupo 128 y lineales del tronco en fp8, con escala de activacion dinamica potencia de dos por tensor y `torch._scaled_mm` en copia unica. Se ejecutaron 16.451 pasos durante 57,4 horas (3.445,6 minutos) sobre 25,2 M tokens a 122 tok/s, con un pico de 25,1 GB de VRAM y cero lotes descartados. La perdida descendio de 13,5 a 0,337 y la norma de gradiente media fue de 4,81. El hardware fue una AMD Radeon AI PRO R9700 (gfx1201, 31,86 GiB) con ROCm.

## Capacidades

- Clasificacion binaria vulnerable/fixed de funciones de codigo mediante verosimilitud bidireccional sobre `Yes`/`No`.
- Puntuacion de secuencias: se renderiza el prompt de chat con la plantilla de Inkling, se anade `<|message_model|><|content_text|>` y se comparan `log p(Yes)` y `log p(No)` en la posicion siguiente; `p(vulnerable) = softmax([lp_Yes, lp_No])[0]`, con `Yes` = 4393 y `No` = 982.
- Hereda las capacidades de generacion de texto y codigo del modelo base `thinkingmachines/Inkling-2-Mini` (no se detallan en la model card).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas a codigo y ingles (`code`, `en`).
- Capacidades especiales: no se documentan modos de pensamiento, vision ni audio en la model card.

## Casos de uso

- Revision de codigo en pipelines de CI/CD: el adaptador puntua cada funcion modificada en un pull request y marca como sospechosas aquellas con `p(vulnerable)` por encima del umbral 0,5174, integrándose como paso previo a la revision humana.
- Triaje de hallazgos de analizadores estaticos: dado un aviso de SAST, se pasa la funcion afectada al modelo para reducir falsos positivos antes de abrir un ticket.
- Deteccion de regresiones de seguridad: comparar la puntuacion de una funcion antes y despues de un parche para verificar que la correccion elimina la vulnerabilidad.
- Etiquetado de datos para entrenamiento de otros modelos: usar el clasificador para pre-anotar grandes corpus de funciones y acelerar la construccion de datasets de seguridad.
- Analisis de dependencias de terceros: aplicar el modelo sobre codigo vendorizado o librerias externas para priorizar auditorias de seguridad.
- Investigacion en seguridad de software: reproducir la receta de entrenamiento en 4 bits sobre ROCm y comparar con modelos de referencia como gemma-4-12B o clef-flash en BenchVul.
- Clasificacion de parches historicos: procesar commits con pares vulnerable/fixed para construir estadisticas de vida de vulnerabilidades en un repositorio.

## Benchmarks y rendimiento

Resultados en BenchVul (n = 2.099, verosimilitud bidireccional Yes/No):

| Metrica | Valor |
|---|---:|
| MCC | 0,7048 |
| Exactitud | 0,8523 |
| F1 | 0,8507 |
| ROC-AUC | 0,9159 |
| PR-AUC | 0,9180 |
| ECE | 0,1088 |
| Umbral | 0,5174 |
| MCC mundo real (n = 379) | 0,6825 |
| MCC sintetico (n = 1.720) | 0,7238 |

Comparativa con modelos de referencia sobre los mismos 2.099 prompts:

| Modelo | Pares de entrenamiento | MCC | Exactitud | F1 | ROC-AUC |
|---|---:|---:|---:|---:|---:|
| Inkling-2-Mini 4-bit (este adaptador) | 65.802 | 0,7048 | 0,8523 | 0,8507 | 0,9159 |
| gemma-4-12B bf16 | 65.802 | 0,7065 | 0,8514 | 0,8586 | 0,9229 |
| clef-flash fp8 single-copy | 65.802 | 0,6360 | 0,8152 | 0,8018 | 0,8862 |

Con la misma receta pero solo 2.000 pares de entrenamiento, el MCC fue de 0,3548; el autor senala que el modelo esta fuertemente limitado por datos y que la particion completa aporta +0,350 de MCC.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Durante el entrenamiento con el tronco congelado en 4 bits el pico fue de 25,1 GB.
- GPU recomendadas: el entrenamiento se realizo en 1x AMD Radeon AI PRO R9700 (gfx1201, 31,86 GiB) con ROCm. Para inferencia no se especifican GPU recomendadas.
- Cabe en GPU de consumo: no disponible; el modelo base tiene 26,4 B parametros, por lo que en bf16 no cabe en GPUs de consumo tipicas, aunque la cuantizacion a 4 bits reduce el requisito.
- Opciones de despliegue: la model card muestra uso con `transformers` (`AutoModelForImageTextToText`) y `peft` (`PeftModel`); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 122 tok/s durante el entrenamiento en la R9700; no se proporcionan cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MCC (BenchVul) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini + TitanVul LoRA (este) | 26,4 B base; 4,37 M adaptador | no disponible | 0,7048 | apache-2.0 | Hugging Face (0 descargas) |
| gemma-4-12B bf16 | 12 B | no disponible | 0,7065 | no disponible | no disponible |
| clef-flash fp8 single-copy | no disponible | no disponible | 0,6360 | no disponible | no disponible |

Los tres modelos se evaluaron con los mismos 2.099 prompts de BenchVul. El adaptador de Inkling-2-Mini iguala practicamente a gemma-4-12B en MCC (0,7048 frente a 0,7065) y supera a clef-flash (0,6360), con un adaptador de solo 4,37 M parametros.

## Limitaciones y advertencias

- Semilla unica (42): no hay evidencia de varianza entre semillas.
- El umbral del JSON de evaluacion se ajusta sobre el propio conjunto de evaluacion, por lo que las cifras de exactitud y F1 son optimistas por construccion; MCC y ROC-AUC no dependen del umbral.
- max-len 512 y max-code 400 truncan funciones largas, lo que puede degradar la clasificacion de funciones extensas.
- El entrenamiento uso pesos de expertos en int4 y lineales de atencion en fp8; el adaptador es LoRA bf16 estandar y se carga contra el modelo base desquantizado a bf16.
- Fuertemente limitado por datos: con 2.000 pares el MCC cae a 0,3548, por lo que el rendimiento depende de disponer de un conjunto de entrenamiento amplio.
- Riesgo de alucinacion: no se documenta; al ser un clasificador por verosimilitud de `Yes`/`No`, el riesgo principal es la calibracion (ECE 0,1088) mas que la generacion libre.
- Idiomas limitados a codigo e ingles.
- Licencia apache-2.0: permite uso comercial, pero debe verificarse la licencia del modelo base `thinkingmachines/Inkling-2-Mini`, no detallada en la informacion proporcionada.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso en produccion ni de validacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/brosnanyuen/inkling-2-mini-titanvul-lora
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Codigo, parches y evaluador: https://github.com/BrosnanYuen/pytorch_clef_flash_fp8

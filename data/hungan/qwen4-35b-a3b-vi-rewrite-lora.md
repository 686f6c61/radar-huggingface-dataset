# HungAn/qwen4-35b-a3b-vi-rewrite-lora

## Resumen

`HungAn/qwen4-35b-a3b-vi-rewrite-lora` es un adaptador LoRA de PEFT desarrollado por el usuario HungAn sobre el modelo base `Qwen/Qwen4-35B-A3B-FP8`, orientado a la correccion ortografica y normalizacion de texto en vietnamita. Su funcion concreta es reescribir texto ruidoso (erratas, falta de diacriticos, teencode, filtraciones de telex y confusiones tipicas) hacia texto correcto, preservando contenido, cifras, nombres propios y terminos de dominio.

El adaptador emplea un rango LoRA de 16 con alpha 32 y entrena unicamente las proyecciones de atencion (q/k/v/o de las capas de atencion completa y `in_proj_qkv` / `in_proj_z` / `out_proj` de las capas Gated DeltaNet), dejando congelados expertos, router y embeddings, con un total de 14,25 millones de parametros entrenables. El modelo base Qwen4-35B-A3B es un modelo MoE de 35B parametros totales y 3B activos, aunque la informacion disponible de este adaptador no detalla la longitud de contexto del base.

Es relevante porque cubre un nicho muy especifico y poco atendido: la limpieza de texto vietnamita en dominios como prensa general, atencion al cliente, telecomunicaciones, economia, finanzas, salud y legal, con metricas reportadas de preservacion de numeros del 100 % en la mayoria de conjuntos y una tasa de sobrecorreccion del 0,0 % sobre texto ya correcto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre modelo base MoE Qwen4-35B-A3B-FP8; atencion completa + capas Gated DeltaNet |
| Parametros totales | 14,25 M entrenables en el adaptador (el base no se detalla en la informacion disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (max_seq_length de entrenamiento: 1024) |
| Tipos de cuantizacion | Base en FP8; adaptador en safetensors (bf16 durante el entrenamiento) |
| Idiomas soportados | vietnamita (vi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |
| Rango LoRA / alpha | r=16, alpha=32 |
| Tamano del repositorio | 0,1 GB |
| Libreria | peft |

## Arquitectura y entrenamiento

El adaptador se entrena con Unsloth LoRA sobre las proyecciones de atencion del modelo base: q/k/v/o de las capas de atencion completa y `in_proj_qkv`, `in_proj_z` y `out_proj` de las capas Gated DeltaNet. Los expertos, el router y los embeddings permanecen congelados. El entrenamiento se realizo sobre el checkpoint FP8 en precision bf16, con `max_seq_length` de 1024, empaquetado (packing) y una unica GPU RTX PRO 6000 de 96 GB.

El proceso consta de dos etapas. La etapa A emplea 145 000 pares (correccion general mas identidad), 1 epoca, learning rate 1e-4 con decaimiento coseno. La etapa B se inicializa desde la etapa A y usa una mezcla SFT completa de 250 000 ejemplos (general, dominio sintetico e identidad), 1 epoca, learning rate 5e-5 con decaimiento coseno. El adaptador se usa con un mensaje de sistema en vietnamita que instruye a devolver solo el texto corregido sin explicaciones, con el modo de razonamiento desactivado.

## Capacidades

- Correccion ortografica y normalizacion de texto en vietnamita: erratas, diacriticos ausentes, teencode, filtraciones de telex y confusiones.
- Preservacion de contenido: mantiene cifras, nombres propios y terminos de dominio segun las metricas reportadas.
- Dominios cubiertos: prensa general, ventas y atencion al cliente, telecomunicaciones, economia, finanzas, salud y legal.
- Modo identidad: devuelve el texto sin cambios cuando ya es correcto (0,0 % de sobrecorreccion reportada).
- Generacion de texto en formato chat con mensaje de sistema especifico.
- No se reportan capacidades de tool calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Limpieza de mensajes de atencion al cliente: el adaptador normaliza texto escrito rapido por usuarios (teencode, sin diacriticos) antes de pasarlo a un sistema de tickets o a un clasificador, con F0.5 de 0,968 en el conjunto `sales`.
- Normalizacion de transcripciones de call center: se aplica a texto de entrada de agentes humanos o formularios para homogeneizar terminos de telecomunicaciones (`vsec`, F0.5 0,877) y mantener cifras intactas.
- Preprocesado de noticias y contenidos editoriales: corrige titulares y cuerpos de texto con F0.5 de 0,928 en el conjunto general (`chung`), preservando numeros al 100 %.
- Limpieza de documentos financieros y economicos: aplica correccion con F0.5 de 0,975 en `tai_chinh` y 0,948 en `kinh_te`, manteniendo terminos tecnicos con precision superior al 99 %.
- Normalizacion de textos legales y sanitarios: util en pipelines de ingestion documental donde se requiere preservar terminologia (`phap_ly` F0.5 0,936, `y_te` F0.5 0,947) antes de indexar o resumir.
- Servido como adaptador LoRA en vLLM con `--enable-lora`: permite atender peticiones de correccion junto al modelo base sin duplicar pesos, util en entornos con varios adaptadores por dominio.
- Filtro de identidad en pipelines de reescritura: evita reescrituras innecesarias de texto ya correcto gracias a la tasa de sobrecorreccion del 0,0 % reportada.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre los primeros 200 elementos de cada conjunto de test (test_v2 auditado en etiquetas):

| Test | F0.5 | Precision | Recall | Preservacion de numeros | Precision de terminos |
|---|---|---|---|---|---|
| asr | 0,082 | 0,272 | 0,022 | 0,707 | - |
| chung | 0,928 | 0,931 | 0,917 | 1,000 | - |
| identity | 1,000 | 1,000 | 1,000 | 1,000 | 1,000 |
| kinh_te | 0,948 | 0,949 | 0,944 | 1,000 | 1,000 |
| owennn | 0,947 | 0,948 | 0,945 | 1,000 | - |
| phap_ly | 0,936 | 0,938 | 0,928 | 1,000 | 0,989 |
| sales | 0,968 | 0,974 | 0,948 | 1,000 | 1,000 |
| tai_chinh | 0,975 | 0,976 | 0,974 | 1,000 | 0,993 |
| vsec | 0,877 | 0,890 | 0,827 | 1,000 | - |
| y_te | 0,947 | 0,949 | 0,940 | 1,000 | 0,995 |

Sobrecorreccion sobre texto ya correcto (conjunto identity): 0,0 %. El conjunto ASR (referencias en minusculas, sin puntuacion y con errores de transcripcion) queda fuera del alcance del adaptador.

## Requisitos de hardware

- El adaptador pesa 0,1 GB; el requisito de VRAM depende del modelo base Qwen4-35B-A3B-FP8, no detallado en la informacion disponible.
- Entrenamiento realizado en una RTX PRO 6000 (96 GB) con bf16 sobre el checkpoint FP8.
- No se detalla si el modelo base cabe en GPU de consumo; con 35B parametros totales y 3B activos en FP8, la informacion disponible no permite confirmar requisitos de VRAM para inferencia.
- Despliegue: PEFT sobre el modelo base o vLLM con `--enable-lora`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Alcance restringido al vietnamita; no se reporta soporte para otros idiomas.
- El conjunto ASR queda explicitamente fuera de alcance (F0.5 de 0,082), por lo que no debe usarse para corregir transcripciones automaticas con errores de reconocimiento.
- Requiere el mensaje de sistema exacto del autor y el modo de razonamiento desactivado; desviarse del formato de entrenamiento puede degradar el resultado.
- El adaptador depende del modelo base `Qwen/Qwen4-35B-A3B-FP8`; no es un modelo autonomo.
- El repositorio registra 0 descargas y 0 likes en la informacion disponible, sin validacion externa de la comunidad.
- Licencia Apache 2.0, permisiva para uso comercial, pero conviene revisar las condiciones del modelo base.
- No se reportan sesgos conocidos ni tasas de alucinacion en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/HungAn/qwen4-35b-a3b-vi-rewrite-lora
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8

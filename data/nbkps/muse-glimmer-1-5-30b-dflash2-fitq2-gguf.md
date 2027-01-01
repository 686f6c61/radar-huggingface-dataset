# nbKPS/Muse-Glimmer-1.5-30B-DFlash2-FITQ2-GGUF

## Resumen

Muse-Glimmer-1.5-30B-DFlash2-FITQ2-GGUF es un repositorio de cuantizaciones GGUF en formato FITQ2 del modelo borrador (draft) DFlash-2 de Meta, pensadas para decodificacion especulativa sobre el modelo objetivo Muse-Glimmer-1.5-30B. El autor es nbKPS y las cuantizaciones se han generado en Rust puro con la herramienta kith-incubator, sin PyTorch, a partir de los pesos originales del asistente de 5 capas de Meta (meta-models/Muse-Glimmer-1.5-30B-assistant).

El problema que resuelve es el coste de memoria del borrador de decodificacion especulativa: frente al borrador oficial MXFP4 con KV en FP16, estas variantes FITQ2 reducen la huella del draft para 48 carriles concurrentes de 3,86 GiB a entre 1,00 y 1,15 GiB, devolviendo entre 2,71 y 2,86 GiB a la cache KV del modelo principal y mejorando el rendimiento medido (hasta 74,12 tok/s en un solo flujo frente a 61,95 tok/s del MXFP4).

Es relevante ahora porque permite ejecutar el par completo (modelo objetivo de 8,90 GiB y borrador de 836 MiB) dentro de una GPU de 12 GB, algo que con el borrador oficial no era viable en ese presupuesto de VRAM. La licencia es Apache 2.0 y el repo ocupa 3,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Borrador DFlash-2 para decodificacion especulativa sobre el transformer Muse-Glimmer-1.5-30B (asistente de 5 capas) |
| Parametros totales | 876.723.616 (metadatos del Hub); el modelo objetivo Muse-Glimmer-1.5-30B no tiene parametros activos publicados |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventana deslizante del borrador configurable; se recomienda 2048 tokens (ventana propia del drafter) y se reportan mediciones con 512 |
| Tipos de cuantizacion | FITQ2 a 3,12 bpw (3,5 bits en fusion de taps, atencion Q/O y convoluciones causales dinamicas; 3 bits en K/V y MLP, 41 matrices) y FITQ2 a 2,63 bpw (3 bits en atencion, fusion y convoluciones; 2,5 bits en MLP) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (overlays de draft FTQ2) |

## Arquitectura y entrenamiento

Los archivos son cuantizaciones puras de los pesos originales del asistente Muse-Glimmer-1.5-30B de Meta, un modelo de 5 capas que actua como borrador de decodificacion especulativa. La arquitectura del borrador incluye fusion de taps, atencion con proyecciones de query/output y convoluciones causales dinamicas, ademas de matrices K/V y MLP. La cuantizacion FITQ2 se aplica de forma selectiva: mayor precision en las capas mas sensibles a la aceptacion (fusion, atencion, convoluciones) y menor precision en MLP.

No hay fine-tuning ni ablation: la verificacion de tokens candidatos la realiza el modelo objetivo sin modificar (verificacion greedy exacta a temperatura 0 y muestreo de rechazo acoplado Gumbel-Max a temperatura mayor que 0). La identidad, el comportamiento de seguridad y la plantilla de chat provienen exclusivamente del modelo objetivo. En tiempo de carga, el motor Annul lee solo 4,58 MiB de normas 1D y parametros base de convolucion del directorio del asistente, saltando por completo el bloque de pesos MXFP4 de 1,52 GiB.

## Capacidades

- Decodificacion especulativa de tokens candidatos para acelerar la inferencia del modelo objetivo Muse-Glimmer-1.5-30B.
- Aceptacion media de 3,03 tokens por paso con la variante de 3,12 bpw y de 2,82 tokens por paso con la de 2,63 bpw (frente a 2,69 del MXFP4 oficial).
- Verificacion greedy exacta a temperatura 0 y muestreo de rechazo Coupled Gumbel-Max a temperatura mayor que 0.
- Cache KV del borrador cuantizada a 4 bits con ventana deslizante (opciones `--dflash-kv-quant tq4` y `--dflash-swa-window`).
- Escalado a concurrencia alta: 48 carriles simultaneos con huella de borrador de 1,00-1,15 GiB (ventana 512) o 1,42-1,57 GiB (ventana 2048, calculado a partir de los tamanos de buffer de Annul).
- No es un modelo generativo autonomo: no se le deben atribuir capacidades propias de chat, codigo o razonamiento; estas dependen del modelo objetivo.

## Casos de uso

- Servicio de inferencia de alto rendimiento con decodificacion especulativa: desplegar el par objetivo mas borrador en Annul para obtener hasta 74,12 tok/s en un flujo y 272,16 tok/s con 4 usuarios sobre una AMD Radeon AI PRO R9700 de 32 GB.
- Despliegue en GPU de consumo de 12 GB: la combinacion del objetivo FITQ2 a 2,74 bpw (8,90 GiB) con el borrador de 2,63 bpw (836 MiB) suma unos 9,72 GiB de pesos y cabe en una GPU de 12 GB.
- Servidores multiusuario con muchos carriles concurrentes: con 48 ranuras activas, el borrador FITQ2 consume 1,00-1,15 GiB (ventana 512) frente a 3,86 GiB del MXFP4 oficial, liberando 2,71-2,86 GiB para la cache KV del objetivo.
- Generacion de salida JSON para herramientas: el pico medido en salida de herramienta JSON es de 195,64 tok/s con la variante de 3,12 bpw, adecuado para pipelines de agentes que emiten llamadas a funciones estructuradas.
- Edicion de codigo en produccion: la variante de 2,63 bpw alcanza 110,60 tok/s en tareas de edicion de codigo, util para asistentes de refactorizacion o generacion de parches.
- Razonamiento sobre memoria de GPU y planes de despliegue: la suite HTTP de 4 prompts incluye razonamiento sobre memoria de GPU y planes JSON de despliegue, con una media de 102,11 tok/s en la variante de 2,63 bpw.
- Evaluacion comparativa de motores de inferencia: sirve como referencia reproducible para medir el impacto de la cuantizacion del borrador en la aceptacion y el throughput.

## Benchmarks y rendimiento

Mediciones del autor en una AMD Radeon AI PRO R9700 de 32 GB, con el mismo modelo objetivo (Muse-Glimmer-1.5-30B-FITQ2-3.03bpw.gguf), cache KV TurboQuant balanceada de 4 bits (`--kv-quant tq4 --kv-blendq balanced --prefill-iu4 --graphs`) y verificacion en arbol de 32 nodos (`--verify-bucket 32 --coupled-gumbel`). La suite HTTP de 4 prompts genera 256 tokens por prompt a temperatura 0,0.

| Configuracion del borrador | Un flujo (t=0,0) | 4 usuarios (t=0,0) | Media HTTP 4 prompts | Pico JSON tool | Huella 48 carriles |
|---|---|---|---|---|---|
| MXFP4 oficial + KV FP16 (ventana 2048) | 61,95 tok/s (2,69/paso) | 241,61 tok/s | 93,11 tok/s | 185,91 tok/s | 3,86 GiB |
| FITQ2 3,12 bpw + KV 4 bits (ventana 512) | 74,12 tok/s (+19,6 %, 3,03/paso) | 272,16 tok/s (+12,6 %) | 97,54 tok/s (+4,8 %) | 195,64 tok/s | 1,15 GiB (-2,71 GiB) |
| FITQ2 2,63 bpw + KV 4 bits (ventana 512) | 68,24 tok/s (+10,2 %, 2,82/paso) | 260,99 tok/s (+8,0 %) | 102,11 tok/s (+9,7 %) | no disponible | 1,00 GiB (-2,86 GiB) |

## Requisitos de hardware

- VRAM del borrador: 991 MiB (variante 3,12 bpw) y 836 MiB (variante 2,63 bpw); el repositorio completo ocupa 3,1 GB.
- VRAM del modelo objetivo: 8,90 GiB con Muse-Glimmer-1.5-30B-FITQ2-2,74bpw.gguf; la combinacion de pesos ronda 9,72 GiB.
- GPU medidas: AMD Radeon AI PRO R9700 de 32 GB.
- GPU de consumo: la combinacion objetivo 2,74 bpw mas borrador 2,63 bpw cabe en una GPU de 12 GB.
- Memoria del borrador con concurrencia: 1,57 GiB (3,12 bpw) o 1,42 GiB (2,63 bpw) para 48 carriles con ventana 2048, calculado a partir de los tamanos de buffer de Annul y no medido.
- Despliegue: requiere el motor Annul (`annul_muse_serve`, commit c3d4946 o posterior, C++20). Las compilaciones estandar de llama.cpp no cargan estos overlays FTQ2 personalizados.
- Ajustes de rendimiento recomendados: `--dflash-kv-quant tq4`, `--dflash-swa-window 2048` (ventana propia del drafter; con 512 se observo ralentizacion en torno a 32.000 tokens en un modelo Loomed), `--verify-bucket 32` y `--coupled-gumbel`, junto con `--kv-quant tq4 --kv-blendq balanced --prefill-iu4 --graphs`.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Prestaciones | Licencia |
|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-DFlash2-FITQ2-3.12bpw (este repo) | Borrador DFlash-2 cuantizado | 991 MiB | 74,12 tok/s en un flujo; 3,03 tok/paso; 1,15 GiB en 48 carriles | Apache 2.0 |
| Muse-Glimmer-1.5-30B-DFlash2-FITQ2-2.63bpw (este repo) | Borrador DFlash-2 cuantizado | 836 MiB | 68,24 tok/s en un flujo; 2,82 tok/paso; 1,00 GiB en 48 carriles | Apache 2.0 |
| Borrador oficial MXFP4 DFlash-2 | Borrador DFlash-2 MXFP4 | no disponible | 61,95 tok/s en un flujo; 2,69 tok/paso; 3,86 GiB en 48 carriles | no disponible |
| Muse-Glimmer-1.5-30B-FITQ2-GGUF (nbKPS) | Cuantizacion del modelo objetivo | 8,90 GiB (2,74 bpw) o 3,03 bpw | No es borrador; se usa como objetivo en las mediciones | Apache 2.0 (segun el repo citado) |

## Limitaciones y advertencias

- No es un modelo independiente: solo funciona como overlay de borrador en Annul y necesita el modelo objetivo Muse-Glimmer-1.5-30B para verificar candidatos.
- Incompatible con llama.cpp estandar; requiere `annul_muse_serve` commit c3d4946 o posterior.
- Solo entrada en ingles; no se declara soporte multilingue.
- Los resultados de rendimiento proceden de una unica configuracion de hardware (R9700 32 GB) y de una suite de 4 prompts a temperatura 0,0; no hay validaciones independientes publicadas.
- Las cifras de 1,42-1,57 GiB para 48 carriles con ventana 2048 son calculadas, no medidas.
- Con ventana de 512 se observo degradacion a partir de unos 32.000 tokens en un modelo Loomed; se recomienda 2048.
- Existe una politica de uso de Meta en `USAGE_POLICY.md`, adicional a la licencia Apache 2.0, que debe revisarse antes del uso comercial.
- El uso de verificado greedy o Coupled Gumbel-Max garantiza consistencia estadistica con el objetivo, pero la calidad real de salida (sesgos, alucinaciones) depende del modelo objetivo y no se documenta aqui.
- Repositorio con 362 descargas y 0 likes en el momento de la ficha; comunidad de usuarios muy reducida.

## Enlaces

- Hugging Face: https://huggingface.co/nbKPS/Muse-Glimmer-1.5-30B-DFlash2-FITQ2-GGUF
- Modelo objetivo: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Asistente base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Cuantizacion FITQ2 del modelo objetivo: https://huggingface.co/nbKPS/Muse-Glimmer-1.5-30B-FITQ2-GGUF
- Modelo Loomed con sidecar de bucle: https://huggingface.co/nbKPS/Muse-Glimmer-1.5-30B-Loomed-FITQ2-GGUF
- Herramienta de cuantizacion kith-incubator: https://github.com/Kith-Precision-Services/kith-incubator
- Motor Annul: https://github.com/Kith-Precision-Services/annul
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0

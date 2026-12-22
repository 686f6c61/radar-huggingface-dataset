# florian862-art/Hy4-flash-STQ-Basalt

## Resumen

Hy4-flash-STQ-Basalt es un paquete de cuantizacion experimental del modelo multimodal tencent/Hy4-flash, publicado por el usuario florian862-art y empaquetado para el motor de inferencia Basalt. Se trata de una cuantizacion STQ (PAIR1 v8) de 4.000 bits por peso aplicada a los 41 x 512 expertos enrutados del modelo base, con un tronco denso mantenido en Q8_0/BF16, un codificador de vision SigLIP2 y un borrador especulativo DFly2.

El modelo base es un MoE multimodal de Tencent con capacidad image-text-to-text y soporte para ingles, chino, aleman y otros idiomas. El pack reduce el peso activo a 79,6 GiB (69,55 GiB de expertos y 10,03 GiB de tronco denso, vision y DFly2), lo que permite ejecutarlo en estaciones de trabajo con 96-128 GB de RAM y GPU de 16 GB o 32 GB o mas, mientras que los 59,01 GiB del Engram en formato F8_E4M3_RAW se transmiten desde NVMe sin ocupar RAM.

Su relevancia radica en que ofrece una alternativa cuantizada con menor divergencia KL respecto a BF16 que la version oficial NVFP4 (-23,4% de KLD, +1,68 puntos porcentuales de Top-1) y un tamano en disco 9,2 GiB menor, con soporte nativo delegado en una pull request de Basalt pendiente de fusion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (transformer con expertos enrutados) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | STQ PAIR1 v8 a 4.000 bpw en expertos; tronco denso 100% Q8_0/BF16; Engram F8_E4M3_RAW sin perdida |
| Idiomas soportados | en, zh, de, multilingual |
| Licencia | tencent-hy-license (Tencent Hy License v1.0) |
| Formato de pesos | .basalt (formato propio del motor Basalt) |

Otros datos tecnicos: el pack ocupa 138,59 GiB en disco, de los cuales 59,01 GiB corresponden al Engram; el peso activo en RAM+VRAM es de 79,58 GiB. El modelo base es tencent/Hy4-flash.

## Arquitectura y entrenamiento

El modelo base es una arquitectura MoE con 41 x 512 expertos enrutados, segun la model card del pack. El autor ha cuantizado esos expertos directamente desde los pesos oficiales en BF16 mediante un proceso de calibracion multi-dominio con Hessian y compensacion de error de activacion de extremo a extremo, generando pesos uniformes STQ PAIR1 v8 a 4.000 bpw. El tronco denso se mantiene en Q8_0/BF16, se conserva el codificador de vision SigLIP2 y se incluye un borrador especulativo DFly2 para decodificacion especulativa.

El pack incorpora ademas un Engram en formato F8_E4M3_RAW de 59,01 GiB declarado sin perdida, que se transmite desde NVMe mediante la opcion `--ple-io direct` sin consumir RAM ni VRAM adicional. El autor indica que la cuantizacion corrige el bucle de etiquetas think en modo greedy (T=0) que presentaba la version v1, con cero bucles severos en las ocho pruebas realizadas con el loop-breaker desactivado.

## Capacidades

- Generacion de texto y conversacion multimodal image-text-to-text.
- Razonamiento y capacidades de agente segun el modelo base.
- Soporte multilingue: ingles, chino, aleman y otros idiomas.
- Modo de razonamiento con etiquetas think (el pack reporta correccion de bucles en modo greedy).
- Decodificacion especulativa mediante el borrador DFly2 incluido en el pack.
- Compatibilidad con el motor Basalt en CUDA y AVX2, con modo multi-GPU `--gpu-mode peer` y `--gpu-mode split`.
- Capacidades concretas de tool calling, function calling y matematica: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente multimodal en estacion de trabajo: el modelo procesa imagenes y texto en local sobre una maquina con 96-128 GB de RAM y GPU de 16 GB o 32 GB, gracias al peso activo de 79,6 GiB y al Engram transmitido desde NVMe sin ocupar memoria.
- Analisis documental con imagenes: al conservar el codificador de vision SigLIP2 y el tronco denso en Q8_0/BF16, el pack mantiene la calidad de percepcion visual y permite extraer informacion de capturas, diagramas y documentos escaneados.
- Atencion al cliente multilingue en ingles, chino y aleman: el modelo base declara soporte para esos idiomas y otros, lo que permite desplegar una unica instancia para varios mercados.
- Generacion de codigo asistida en local: el modelo base es un MoE de gran escala y el pack reduce el requisito de memoria para ejecutarlo en hardware de estacion de trabajo sin depender de la nube.
- Investigacion sobre cuantizacion de MoE: el pack publica metricas de KLD frente a BF16 y comparativas con NVFP4 y cuantizaciones Q4_K/Q5_K, lo que lo convierte en una referencia reproducible para estudiar el impacto de STQ en modelos MoE multimodales.
- Despliegue en configuraciones multi-GPU economicas: el soporte `--gpu-mode split` permite repartir el modelo entre dos GPU de 16 GB, ampliando el acceso a hardware de gama media.
- Evaluacion comparativa de decodificacion especulativa: al incluir DFly2 y publicar tasas de decodificacion por tipo de contenido (conversacional, estructurado y prosa), sirve para medir el rendimiento de tecnicas especulativas en produccion.

## Benchmarks y rendimiento

| Metrica | STQ PAIR1 v2 | STQ v1 | NVFP4 oficial | Q5_K/Q4_K Hybrid |
|---|---|---|---|---|
| BF16 KLD-100 mediana | 0,1601 | 0,1741 | 0,2090 | 0,1444 |
| BF16 KLD-100 p99 | 2,559 | 2,870 | no disponible | no disponible |
| BF16 Top-1 | 87,82% | 87,05% | 86,14% | 88,86% |
| Multi-Domain KLD (Top-1) | 0,0135 (97,05%) | 0,0155 (96,85%) | no disponible | no disponible |
| Prefill pp8k / pp16k | 1.441 / 1.801 t/s | 1.266 / no disponible t/s | no disponible | no disponible |
| Decode conv / struct / prose | 52,0 / 95,9 / 51,9 t/s | 58,4 / 102,5 / 61,9 t/s | no disponible | no disponible |
| RAM+VRAM activa | 79,6 GiB | 79,6 GiB | 87,8 GiB | 100,7 GiB |
| Tamano en disco | 138,59 GiB | 138,59 GiB | 147,8 GiB | 159,7 GiB |

Frente a NVFP4 oficial, el pack reporta un 23,4% menos de KLD respecto a BF16, 1,68 puntos porcentuales mas de Top-1 y 9,2 GiB menos en disco. Frente a v1, mejora un 8,0% el KLD de Wiki, un 10,8% el p99 y un 13,3% el KLD multi-dominio, a costa de un descenso en la tasa de decodificacion. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM activa estimada: 79,6 GiB en total (69,55 GiB de expertos y 10,03 GiB de tronco denso, vision y DFly2), con 59,01 GiB adicionales de Engram en NVMe sin consumo de RAM.
- Configuracion recomendada por el autor: 96-128 GB de RAM de sistema y GPU de 16 GB o 32 GB o mas, con 0% de spill a disco.
- Multi-GPU: soporte para dos GPU de 16 GB mediante `--gpu-mode split` y para `--gpu-mode peer`.
- GPU concretas (A100, H100, RTX 4090): no disponibles en la informacion proporcionada.
- Opciones de despliegue: motor Basalt, compilado desde la pull request #2593 (pendiente de fusion) para soporte nativo hy4flash STQ PAIR1 v8. Como alternativa con Basalt upstream estandar, el autor recomienda los packs Hy4-flash-Hybrid-Q4_K-Q3_K-Basalt o Hy4-flash-Hybrid-Q6_K-NVFP4-Basalt.
- Latencia y throughput: prefill de 1.441 t/s en pp8k y 1.801 t/s en pp16k; decodificacion de 52,0 t/s en conversacional, 95,9 t/s en estructurado y 51,9 t/s en prosa con DFly2.

## Comparativa con modelos similares

| Modelo | Parametros activos | Contexto | Rendimiento (KLD/Top-1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy4-flash-STQ-Basalt (este pack) | no disponible | no disponible | 0,1601 KLD / 87,82% Top-1 | tencent-hy-license | Publicado en HF, requiere PR #2593 de Basalt |
| Hy4-flash NVFP4 oficial | no disponible | no disponible | 0,2090 KLD / 86,14% Top-1 | tencent-hy-license | Publicado por Tencent |
| Hy4-flash Hybrid Q5_K/Q4_K | no disponible | no disponible | 0,1444 KLD / 88,86% Top-1 | tencent-hy-license | Publicado por florian862-art, Basalt upstream |
| Hy4-flash Hybrid Q6_K/NVFP4 | no disponible | no disponible | no disponible | tencent-hy-license | Publicado por florian862-art, Basalt upstream |

La comparativa se limita a variantes del mismo modelo base, ya que la informacion proporcionada no incluye modelos de otros autores de la misma categoria. El pack STQ ocupa un punto intermedio: mejor fidelidad que NVFP4 oficial con menor huella, pero peor fidelidad que la cuantizacion hibrida Q5_K/Q4_K, que a cambio requiere 100,7 GiB activos frente a 79,6 GiB.

## Limitaciones y advertencias

- Caracter experimental: el pack esta etiquetado como experimental y su soporte nativo en Basalt depende de la pull request #2593, aun pendiente de fusion; sin ella no se puede ejecutar en Basalt upstream estandar.
- Requiere compilar el motor desde una rama no fusionada, lo que implica riesgo de cambios de API y menor soporte de la comunidad.
- Licencia tencent-hy-license: es una licencia propia de Tencent con condiciones que deben revisarse antes de cualquier uso comercial; no es una licencia open source estandar.
- El Engram de 59,01 GiB debe residir en NVMe y transmitirse en cada inferencia; el rendimiento dependera de la velocidad del almacenamiento.
- La decodificacion es mas lenta que en la version v1 (52,0 frente a 58,4 t/s en conversacional), por lo que en escenarios de baja latencia puede ser preferible otra variante.
- La cuantizacion introduce divergencia respecto a BF16 (KLD mediano de 0,1601 y p99 de 2,559); en tareas sensibles a la precision conviene validar contra el modelo original.
- No se dispone de datos sobre sesgos, riesgo de alucinacion, longitud de contexto ni rendimiento en benchmarks estandar, por lo que deben evaluarse antes de llevar el modelo a produccion.
- El autor declara haber corregido el bucle de etiquetas think en modo greedy de v1, pero la correccion se ha verificado solo en ocho pruebas internas.

## Enlaces

- Hugging Face: https://huggingface.co/florian862-art/Hy4-flash-STQ-Basalt
- Modelo base: https://huggingface.co/tencent/Hy4-flash
- Licencia: https://huggingface.co/tencent/Hy4-flash/blob/main/LICENSE
- Pull request de Basalt #2593: https://github.com/jesdga95/basalt/pull/2593
- Pull request de Basalt #1793: https://github.com/jesdga95/basalt/pull/1793
- Pull request de Basalt #1887: https://github.com/jesdga95/basalt/pull/1887
- Pull request de Basalt #2215: https://github.com/jesdga95/basalt/pull/2215
- Pull request de Basalt #2422: https://github.com/jesdga95/basalt/pull/2422
- Contribuciones del autor en Basalt: https://github.com/jesdga95/basalt/pulls?q=is%3Apr+is%3Amerged+author%3Aflorian862-art
- Repositorio Basalt: https://github.com/jesdga95/basalt
- Pack alternativo Q4_K/Q3_K: https://huggingface.co/florian862-art/Hy4-flash-Hybrid-Q4_K-Q3_K-Basalt
- Pack alternativo Q6_K/NVFP4: https://huggingface.co/florian862-art/Hy4-flash-Hybrid-Q6_K-NVFP4-Basalt
- Version v1 archivada: https://huggingface.co/florian862-art/Hy4-flash-STQ-Basalt/tree/v1
- Perfil del autor: https://huggingface.co/florian862-art
- Apoyo al autor: https://ko-fi.com/florian862art

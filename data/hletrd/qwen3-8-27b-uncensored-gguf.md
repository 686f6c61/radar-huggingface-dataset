# hletrd/Qwen3.8-27B-Uncensored-GGUF

## Resumen

Qwen3.8-27B-Uncensored-GGUF es una cuantizacion en formato GGUF del modelo Qwen/Qwen3.8-27B, un transformer multimodal de 27.320.697.856 parametros (27,3 mil millones) desarrollado originalmente por el equipo Qwen de Alibaba. El autor de esta variante, hletrd, ha aplicado una tecnica de "abliteration" (eliminacion de la direccion de rechazo de los pesos) y ha publicado el resultado en diez niveles de cuantizacion distintos, desde Q8_0 (29,0 GB) hasta Q2_K (9,9 GB), junto con dos proyectores de vision (mmproj) en F16 y Q8_0.

El modelo resuelve un problema concreto: permitir la ejecucion local de un modelo de 27B con capacidades de vision y lenguaje en hardware de consumo, manteniendo la mayor parte de la calidad del original. La variante "uncensored" reduce los rechazos del modelo base, de modo que responde a solicitudes que el original declina, algo relevante para investigacion sobre alineamiento, generacion creativa sin restricciones y entornos donde el filtrado previo resulta problematico.

Es relevante ahora porque combina tres factores poco habituales: pesos abiertos con licencia Apache 2.0 (uso comercial permitido), soporte multimodal imagen-texto y una matriz de importancia (imatrix) de 512 tokens publicada junto con los archivos, lo que permite cuantizaciones de baja precision con perdida de calidad medida y documentada. El contexto maximo soportado segun la tabla de hardware del autor es de 256K tokens, aunque no se especifica en la model card la longitud de contexto nativa del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); no se detalla en la informacion disponible si es denso o MoE |
| Parametros totales | 27.320.697.856 (27,3B) |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 256K segun la tabla de hardware del autor; contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M, IQ3_M, IQ3_S, Q2_K; proyectores de vision en F16 y Q8_0 |
| Idiomas soportados | Ingles (en) y coreano (ko) declarados en la model card |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); incluye archivos mmproj para vision e imatrix |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Qwen3.8-27B (si es un transformer denso, un MoE o una arquitectura hibrida), ni los datos de entrenamiento, el numero de tokens, la composicion del dataset o las fases de RLHF/DPO. Lo que si se documenta es el proceso de post-procesado aplicado por hletrd: se ha eliminado la "direccion de rechazo" de los pesos (abliteration), se han convertido a GGUF y se han cuantizado con llama.cpp en el commit `cd959bae99ff4bed22bef2604f45241c09bbb8c8`.

Las cinco cuantizaciones nuevas (Q2_K, IQ3_S, IQ3_M, Q3_K_M, IQ4_XS, Q4_K_S) emplean mapas de tipo por tensor obtenidos de una "escalera de precision mixta" buscada especificamente para Qwen3.8-27B, calibrada con la matriz de importancia publicada `Qwen3.8-27B-Uncensored.imatrix` (512 tokens, 27,30 MB). Los pesos MTP (multi-token prediction) no estan calibrados, por lo que el autor recomienda decodificacion plana con MTP desactivado. La model card menciona que el modelo base dispone de modo de razonamiento (thinking) activable o desactivable mediante `enable_thinking`, y que la variante uncensored conserva esa capacidad.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y coreano.
- Entrada de imagenes (pipeline image-text-to-text) mediante los proyectores mmproj incluidos; permite describir, analizar y razonar sobre imagenes.
- Modo de razonamiento (thinking) activable o desactivable por peticion mediante `--chat-template-kwargs '{"enable_thinking":false}'`.
- Respuestas a solicitudes que el modelo base rechaza, gracias a la eliminacion de la direccion de rechazo.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se documenta en la informacion disponible soporte explicito de tool calling, function calling ni capacidades de agente multi-paso; tampoco se confirman capacidades de audio.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: el modelo permite estudiar como cambia el comportamiento al eliminar la direccion de rechazo, comparando respuestas contra el Qwen3.8-27B original en el mismo hardware.
- Generacion creativa sin filtros: escritura de ficcion, guiones o narrativa que aborde temas sensibles sin las negativas del modelo base, ejecutandose en local con Q4_K_M en una RTX 4090.
- Analisis de imagenes en local: con el mmproj F16 y un Q4_K_M, se pueden procesar capturas, diagramas o fotografias en una estacion de trabajo con 24 GB de VRAM sin enviar datos a la nube.
- Despliegue en hardware de consumo: la cuantizacion Q4_K_M (16,6 GB) cabe en una RTX 4090 o RTX 3090 con 32K de contexto, lo que permite servir un modelo de 27B multimodal en una sola GPU de gama alta para consumo.
- Procesamiento de documentos largos: con Q8_0 en una H100 o en un Mac Studio con memoria unificada, se alcanzan 256K de contexto para resumir o extraer informacion de expedientes extensos.
- Entornos con requisitos de privacidad: al ejecutarse integramente en llama.cpp sobre hardware propio, es adecuado para datos medicos, legales o internos que no pueden salir de la organizacion.
- Evaluacion comparativa de cuantizaciones: la publicacion de la imatrix y de las metricas KL/top-1 por archivo permite a un equipo elegir el nivel de cuantizacion segun su presupuesto de memoria y su tolerancia a la perdida de calidad.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.). Si publica metricas de fidelidad de cuantizacion: divergencia KL y acuerdo top-1 frente a los pesos BF16 del propio modelo.

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 | 29,047 GB | 0,001064 | 98,593% | 0,000521 | 99,091% | 0,001092 | 98,725% |
| Q6_K | 22,431 GB | 0,002484 | 97,652% | 0,001347 | 98,737% | 0,003059 | 97,931% |
| Q4_K_M | 16,564 GB | 0,011575 | 95,127% | 0,010301 | 97,379% | 0,019801 | 94,529% |
| IQ4_XS | 15,309 GB | 0,019903 | 93,534% | 0,014817 | 96,595% | 0,031508 | 93,441% |
| Q3_K_M | 13,501 GB | 0,055710 | 89,775% | 0,031113 | 94,672% | 0,088113 | 89,088% |

Las metricas KL y top-1 de los cinco niveles nuevos (Q2_K, IQ3_S, IQ3_M, Q4_K_S, Q5_K_M) estan pendientes segun el autor. No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: desde 9,9 GB (Q2_K) hasta 29,0 GB (Q8_0), mas el proyector de vision (0,629 GB en Q8_0 o 0,928 GB en F16) si se usa entrada de imagen.
- GPU recomendadas segun el autor:
  - RTX 4090 / RTX 3090 (24 GB): Q4_K_M con 32K de contexto.
  - RTX 5090 (32 GB): Q6_K con 32K de contexto.
  - RTX 6000 Ada o 2 x 24 GB: Q8_0 con 128K de contexto.
  - H100 (80 GB): Q8_0 con 256K de contexto.
  - RTX PRO 6000 Blackwell (96 GB), DGX Spark (128 GB unificada), Mac Studio M5 Max (128 GB), H200 (141 GB), B200 (192 GB), Mac Studio M5 Ultra (256/512 GB), B300 (288 GB): Q8_0 con 256K de contexto.
- Cabe en GPU de consumo: si, en RTX 3090/4090 con Q4_K_M y en RTX 5090 con Q6_K; los niveles IQ3 y Q2_K permiten incluso GPUs de 12 GB.
- Opciones de despliegue: llama.cpp (commit `cd959bae99ff4bed22bef2604f45241c09bbb8c8` o posterior), con `llama-cli` y `llama-server`; tambien es compatible con Ollama y otros frontends que consuman GGUF, aunque el autor solo verifica llama.cpp.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hletrd/Qwen3.8-27B-Uncensored-GGUF | 27,3B | hasta 256K (segun hardware) | Si (mmproj) | Apache 2.0 | GGUF en HF |
| Qwen/Qwen3.8-27B (base) | 27,3B | no disponible | Si (image-text-to-text) | Apache 2.0 | Pesos originales en HF |
| Otras cuantizaciones GGUF del Qwen3.8-27B | 27,3B | hasta 256K | Si | Apache 2.0 | GGUF en HF |

No se dispone en la informacion proporcionada de datos de rendimiento de tareas para comparar con alternativas de la misma categoria; la comparativa se limita a parametros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- La eliminacion de la direccion de rechazo puede degradar capacidades de razonamiento o coherencia en tareas que dependen del alineamiento original; el autor no publica comparativa de capacidades frente al modelo base ("pendiente").
- Riesgo elevado de generar contenido danino, ilegal o sexualmente explicito: no es apto para aplicaciones orientadas al publico sin filtros adicionales.
- Sesgos conocidos del modelo base no documentados en la informacion disponible; se heredan los del Qwen3.8-27B original.
- Riesgo de alucinacion propio de un modelo de 27B, especialmente en contextos largos (256K) donde la atencion se diluye.
- Idiomas declarados limitados a ingles y coreano; el rendimiento en castellano no esta verificado.
- Los pesos MTP no estan calibrados: es necesario usar decodificacion plana con MTP desactivado, lo que puede reducir el throughput frente a configuraciones con MTP.
- Requiere el commit exacto de llama.cpp indicado o posterior; versiones anteriores pueden no cargar los archivos correctamente.
- Licencia Apache 2.0 permite uso comercial, pero el aviso NOTICE debe conservarse y la modificacion de pesos debe declararse.
- La model card no documenta soporte de tool calling ni de agentes; no asumir su disponibilidad en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Licencia: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-GGUF/blob/main/LICENSE
- Benchmarks detallados: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-GGUF/blob/main/BENCHMARKS.md
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp/tree/cd959bae99ff4bed22bef2604f45241c09bbb8c8
- Grafico de KL media: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-GGUF/resolve/main/accuracy-mean-kl-dark.png
- Grafico de precision top-1: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-GGUF/resolve/main/accuracy-top1-dark.png

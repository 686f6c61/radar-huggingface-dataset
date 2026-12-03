# AEON-7/Aeon3.8-Flash-Next-ULTIMATE-UNCENSORED-NVFP4-XS

## Resumen

Aeon3.8-Flash-Next-ULTIMATE-UNCENSORED-NVFP4-XS es una cuantizacion de 4 bits en formato NVFP4 del modelo Aeon3.8-Flash-Next-Ultimate-Uncensored-BF16, publicado por el usuario AEON-7 sobre la arquitectura abierta Qwen3.8-Flash-Next de Alibaba. Se trata de una variante "abliterated" (refusals eliminados mediante tecnicas de abliteracion) de un modelo MoE multimodal de 180.000 millones de parametros, con 512 expertos por capa y 10 activos por token, mas una tabla n-grama de 51.000 millones de parametros. El objetivo declarado es reducir el peso desde 360 GB en BF16 hasta 98 GiB para que quepa en una unica NVIDIA DGX Spark (GB10) manteniendo contexto largo e entrada de imagen.

La relevancia practica del artefacto es la ingenieria de despliegue: incluye recetas validadas para servir el modelo con Strata o con una build propia de vLLM ("AEON vLLM Ultimate"), soporte de decodificacion especulativa DFlash2 y MTP, y una API compatible con OpenAI. El autor reporta 60,6 tok/s en un solo Spark y 748 tok/s agregados en cuatro Sparks, con contexto de 131K a 256K tokens segun la configuracion.

Conviene tratar las cifras y capacidades de la model card con cautela: el repositorio mezcla metadatos contradictorios (los safetensors declaran 4.947.698.560 parametros reales frente a los 180B anunciados, y el tag `180b` no se corresponde con el tamano del repo de 214,1 GB). Ademas, los identificadores "Qwen3.8-Flash-Next" y "Qwen4" no corresponden a ninguna familia publica verificable de Qwen, por lo que la trazabilidad del modelo base es dudosa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text), 512 expertos por capa, 10 activos por token, mas tabla n-grama de 51B parametros |
| Parametros totales | 180B segun la model card; 4.947.698.560 segun los safetensors del repo (dato contradictorio) |
| Parametros activos | 10 de 512 expertos por token (numero exacto de parametros activos no disponible) |
| Longitud de contexto | 131K tokens (configuraciones 1, 2, 3 y 5); 256K tokens (configuracion 4) |
| Tipos de cuantizacion | NVFP4 (4 bits, formato NVIDIA), GPTQ; el repo incluye tambien safetensors y GGUF |
| Idiomas soportados | en, zh, multilingual (segun la model card); lista detallada no disponible |
| Licencia | qwen-community-1.0 (declarada como `other` en los metadatos) |
| Formato de pesos | safetensors y GGUF; cuantizacion NVFP4 y GPTQ |

## Arquitectura y entrenamiento

La arquitectura es un transformer de mezcla de expertos (MoE) con 512 expertos por capa y enrutamiento a 10 expertos por token, acompanado de una tabla n-grama de 51.000 millones de parametros que actua como memoria de consulta para secuencias cortas de tokens. El modelo base es multimodal (procesa imagen y texto) y esta disenado para contexto largo. El pipeline declarado en Hugging Face es `image-text-to-text`.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF, DPO o etapas de alineacion posteriores. La unica intervencion documentada sobre el modelo base es la abliteracion (eliminacion de comportamientos de rechazo) y la cuantizacion a 4 bits NVFP4. El artefacto incorpora decodificacion especulativa mediante DFlash2 y MTP (multi-token prediction), y el autor publica una build propia de vLLM optimizada para DGX Spark. No se detalla la metodologia exacta de abliteracion ni el impacto medido sobre capacidades distintas del rechazo.

## Capacidades

- Generacion de texto conversacional y razonamiento multi-paso, con modo "thinking" configurable (activado o desactivado en las mediciones).
- Entrada de imagen (VLM): lectura de facturas, graficos y diagramas segun la model card.
- Tool calling y function calling, con soporte declarado para agentes.
- Contexto largo: recuperacion de hechos en documentos de hasta 128K tokens (28 de 28 hechos ocultos recuperados, segun el autor).
- Multilingue: ingles, chino y otros idiomas (lista completa no disponible).
- API compatible con OpenAI mediante Strata o vLLM.
- Comportamiento sin rechazos: 0 de 56 peticiones rechazadas frente a 29 de 56 del modelo stock, segun el autor.

## Casos de uso

- Asistente personal en estacion de trabajo: desplegado en un unico DGX Spark con Strata, ofrece 60,6 tok/s en un solo stream, adecuado para un desarrollador que necesita un modelo grande local sin depender de la nube.
- Servidor de equipo para agentes: con dos Sparks en tensor-parallel y vLLM se alcanzan 359 tok/s agregados en 16 streams, util para varios agentes concurrentes sobre el mismo backend compatible con OpenAI.
- Procesamiento de documentos largos: con 256K de contexto en la configuracion de dos Sparks, permite introducir libros completos o expedientes extensos y hacer preguntas sobre ellos, apoyandose en la recuperacion de hechos medida hasta 128K.
- Extraccion de datos de facturas y formularios: la entrada de imagen permite pasar documentos escaneados y obtener campos estructurados mediante tool calling hacia sistemas de contabilidad.
- Analisis de graficos y diagramas tecnicos: el modelo puede describir o interpretar figuras en informes, util en pipelines de documentacion tecnica o auditoria.
- Razonamiento sin restricciones de contenido para investigacion: la variante abliterated esta pensada para escenarios de red teaming, evaluacion de seguridad y generacion de contenido que el modelo stock rechaza; requiere supervision y cumplimiento normativo.
- Despliegue por departamentos: cuatro Sparks con dos replicas y balanceador alcanzan 748 tok/s en 32 streams, una opcion para servir a un equipo grande con hardware local.

## Benchmarks y rendimiento

Los datos disponibles son mediciones propias del autor (21-25 de noviembre de 2026), no benchmarks estandarizados.

| Metrica | Resultado declarado |
|---|---|
| Throughput, 1 Spark, 1 usuario (Strata + DFlash2) | 60,6 tok/s |
| Throughput, 1 Spark, 4 streams (Strata) | 73 tok/s agregados |
| Throughput, 1 Spark, 4 streams (vLLM Ultimate) | 97,5 tok/s agregados |
| Throughput, 2 Sparks, 16 streams | 359 tok/s agregados |
| Throughput, 4 Sparks, 32 streams | 748 tok/s agregados |
| Recuperacion en contexto largo | 28 de 28 hechos ocultos hasta 128K tokens |
| Razonamiento dificil | 26 de 28 problemas resueltos (igual que el modelo stock sin cuantizar) |
| Rechazos | 0 de 56 peticiones (stock: 29 de 56) |
| Tamano en disco | 98 GiB |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandarizados en la informacion disponible.

## Requisitos de hardware

- VRAM/disco: 98 GiB de pesos en NVFP4; cabe en una unica DGX Spark (GB10) con contexto de 131K y margen de memoria.
- GPU validadas: NVIDIA DGX Spark (GB10) en configuraciones de 1, 2 y 4 unidades. No se documenta soporte en A100, H100 ni RTX 4090.
- Consumer GPU: no cabe en GPUs de consumo convencionales por el tamano de los pesos; el hardware objetivo es el DGX Spark.
- Motores de despliegue: Strata + DFlash2 (mejor single-stream) y AEON vLLM Ultimate (mejor concurrencia), este ultimo con tensor-parallel para multiples Sparks. Tambien hay pesos GGUF en el repo, aunque no se detallan recetas con llama.cpp u Ollama.
- Latencia y throughput: 60,6 tok/s por usuario en un Spark; 38,9 tok/s en la configuracion vLLM de un Spark; hasta 748 tok/s agregados en cuatro Sparks.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Aeon3.8-Flash-Next-ULTIMATE-UNCENSORED-NVFP4-XS | 180B declarados (4,95B en safetensors) | 131K-256K | 60,6 tok/s en 1 Spark; 26/28 razonamiento | qwen-community-1.0 | Hugging Face, 9.371 descargas |
| Aeon3.8-Flash-Next-Ultimate-Uncensored-BF16 (base) | 180B | 131K-256K | Referencia sin cuantizar; 26/28 razonamiento | qwen-community-1.0 | Hugging Face |
| Qwen3.8-Flash-Next (stock) | 180B | 131K-256K | 29/56 rechazos; mismas cifras de razonamiento que la version abliterated | qwen-community-1.0 | Hugging Face (referenciado en la model card) |

No se dispone de datos verificables de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Metadatos contradictorios: la model card anuncia 180B parametros, pero los safetensors declaran 4.947.698.560 parametros reales; el tag `180b` no cuadra con el tamano del repo (214,1 GB). Verificar antes de planificar hardware.
- Trazabilidad dudosa: los identificadores "Qwen3.8-Flash-Next" y "Qwen4" no corresponden a familias publicas verificables de Qwen; el modelo base podria no existir como se describe.
- Abliteracion: la eliminacion de rechazos puede degradar la utilidad en dominios sensibles y aumenta el riesgo de generar contenido danino; requiere filtros externos en produccion.
- Alucinacion: no hay datos publicados sobre tasas de alucinacion; un modelo sin alineacion de rechazos no implica mayor veracidad.
- Idiomas: la lista detallada no esta disponible; solo se confirman en, zh y "multilingual".
- Licencia: qwen-community-1.0 con terminos adicionales; revisar el archivo LICENSE antes de uso comercial, especialmente por la clausula de la variante abliterated.
- Benchmarks no estandarizados: todas las cifras provienen del autor y no se han replicado de forma independiente.
- Hardware especifico: las recetas estan validadas solo para DGX Spark; el rendimiento en otras GPUs no esta documentado.
- Fecha de publicacion (2026) y cifras de descargas (9.371): verificar la vigencia del artefacto antes de integrarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AEON-7/Aeon3.8-Flash-Next-ULTIMATE-UNCENSORED-NVFP4-XS
- Modelo base: https://huggingface.co/AEON-7/Aeon3.8-Flash-Next-Ultimate-Uncensored-BF16
- Qwen3.8-Flash-Next (referenciado): https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Repositorio GitHub de recetas: https://github.com/AEON-7/Aeon3.8-Flash-Next-Ultimate-Uncensored
- Build de vLLM para DGX Spark: https://github.com/AEON-7/vllm-ultimate-dgx-spark
- Instrucciones para agentes (AGENTS.md): https://huggingface.co/AEON-7/Aeon3.8-Flash-Next-ULTIMATE-UNCENSORED-NVFP4-XS/blob/main/AGENTS.md
- Paper referenciado en tags (arXiv:2210.17323): https://arxiv.org/abs/2210.17323

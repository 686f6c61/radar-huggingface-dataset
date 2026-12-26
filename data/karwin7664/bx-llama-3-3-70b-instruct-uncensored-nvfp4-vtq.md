# karwin7664/BX-Llama-3.3-70B-Instruct-Uncensored-NVFP4-VTQ

## Resumen

BX-Llama-3.3-70B-Instruct-Uncensored-NVFP4-VTQ es una distribucion de pesos cuantizados en formato GGUF del modelo Llama-3.3-70B-Instruct en su variante abliterated (sin los rechazos de seguridad del modelo original), publicada por el usuario karwin7664 y orientada al motor de inferencia BlackwellXceed-Dense. El modelo resuelve un caso de nicho: ejecutar el modelo denso de 70B de Llama 3.3 con precisión NVFP4 (FP4 E2M1 nativa) y cuantizacion hibrida VTQ sobre GPU Blackwell (RTX 50, RTX PRO 6000, B200, DGX Spark), incluyendo decodificacion especulativa con un drafter Llama-3.2-1B en NVFP4.

Es relevante porque combina tres piezas poco habituales en un mismo repositorio: una variante abliterated de Llama-3.3-70B, una cuantizacion hibrida que reduce el peso de los archivos a 27,95 GiB para caber en una sola RTX 5090 de 32 GB, y un ecosistema de ejecucion propio (CUDAXceed / BlackwellXceed-Dense) con ficheros de integridad SHA256. El repositorio pesa 70,4 GB e incluye el drafter de 671 MiB.

Se trata de un modelo derivado, no entrenado desde cero, y su uso queda condicionado por la licencia Llama 3.3 y por las implicaciones de la abliteration. La informacion publicada por el autor es escasa en cuanto a datos de entrenamiento y benchmarks generales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Llama-3.3-70B-Instruct); el formato de cuantizacion se denomina blackwellxceed-dense |
| Parametros totales | no disponible (el autor no declara parametros verificados; el modelo base se denomina 70B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de arranque usa `--ctx 16384` |
| Tipos de cuantizacion | NVFP4 nativo (FP4 E2M1) y variante hibrida Win32G (NVFP4 en atencion/cabezas + VTQ_T3 en FFN) |
| Idiomas soportados | no disponible; el autor reporta verificacion de generacion coherente en ingles y coreano |
| Licencia | llama3.3 (Llama 3.3 Community License) |
| Formato de pesos | GGUF v3 (cuantizacion vectorial/lattice VTQ 1.0), con SHA256SUMS.txt |

## Arquitectura y entrenamiento

El modelo es un derivado cuantizado de `huihui-ai/Llama-3.3-70B-Instruct-abliterated`, que a su vez parte de Llama-3.3-70B-Instruct de Meta. La arquitectura subyacente es un transformer denso con atencion por softmax agrupada, tal como corresponde a la familia Llama 3.3; el autor no documenta cambios estructurales respecto al base. La abliteration es una tecnica de edicion de pesos que elimina o reduce direcciones de activacion asociadas a los mecanismos de rechazo, sin reentrenamiento ni ajuste por RLHF adicional documentado en esta ficha.

La innovacion principal esta en la cuantizacion: el autor aplica NVFP4 nativo (formato de 4 bits con bloque de escala E2M1) y una variante hibrida denominada Win32G, que mantiene NVFP4 en atencion y cabezas y usa VTQ_T3 (cuantizacion vectorial/lattice sin calibracion) en las capas FFN, reduciendo el archivo de 36,97 GiB a 27,95 GiB. Ademas, incluye un drafter de 671 MiB (Llama-3.2-1B-Instruct en NVFP4) para decodificacion especulativa con verificacion lossless; el autor reporta E[tau] de 5,61 en codigo y 6,89 en estructurado, verificado en V100 32 GB. No hay informacion sobre el dataset de entrenamiento original ni sobre el proceso de abliteration en la model card.

## Capacidades

- Generacion de texto en ingles y coreano (verificacion reportada por el autor); multilingue amplio presumible por herencia de Llama 3.3, pero no documentado.
- Razonamiento, generacion de codigo y matematicas heredados de Llama-3.3-70B-Instruct.
- Respuestas sin rechazos de seguridad por la abliteration, lo que permite contenido que el modelo base filtraria.
- Decodificacion especulativa con drafter Llama-3.2-1B incluido, con verificacion lossless.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags).
- Sin soporte documentado de vision, audio, tool calling especifico ni modo de pensamiento.

## Casos de uso

- Inferencia local de 70B en una sola GPU de consumo: el archivo Win32G (27,95 GiB) cabe al 100% en VRAM en una RTX 5090 de 32 GB, permitiendo ejecutar un 70B sin recurrir a CPU.
- Investigacion sobre abliteration y seguridad de modelos: comparar el comportamiento de Llama-3.3-70B original frente a la variante abliterated en tareas de clasificacion de contenido.
- Generacion de codigo en entorno controlado: el autor valida E[tau] de 5,61 en prompts de codigo con decodificacion especulativa, adecuado para asistencia de codigo offline.
- Evaluacion de cuantizacion NVFP4 y VTQ: los archivos SHA256SUMS y las dos variantes permiten medir perdida de calidad frente a NVFP4 puro y a los pesos originales.
- Datasets sinteticos no sujetos a rechazos de filtro: indicado para generar corpus en dominios donde el modelo base declina responder.
- Procesamiento de salida estructurada (JSON, esquemas): el E[tau] de 6,89 en prompts estructurados sugiere buen rendimiento en tareas de parseo.
- Traduccion y generacion bilingue ingles-coreano: el autor verifica coherencia en ambos idiomas en hardware real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor solo reporta metricas de eficiencia de decodificacion especulativa y throughput:

| Configuracion | Suite | Temp | Rendimiento | Notas |
|---|---|---|---|---|
| Blackwell sm_120a, Win32G NVFP4-VTQ + Companion | 1x RTX 5090 32 GB, 100% VRAM | 0,0 / 0,7 | Full-VRAM native FP4 + VTQ | E[tau]=5,61 (codigo) / 6,89 (estructurado), verificado en V100 32 GB |

No hay cifras de throughput en tok/s publicadas.

## Requisitos de hardware

- Archivo `llama3_3_70b_instruct_uncensored_nvfp4.gguf`: 36,97 GiB; requiere RTX PRO 6000 96 GB, B200 o configuracion PCIe hibrida con 32 GB+ y offload.
- Archivo `llama3_3_70b_instruct_uncensored_win32g_nvfp4_vtq.gguf`: 27,95 GiB; cabe al 100% en una RTX 5090 de 32 GB junto con el drafter de 671 MiB.
- Drafter `llama3_2_1b_instruct_nvfp4.gguf`: 671 MiB, incluido en el repo.
- GPUs objetivo: Blackwell (RTX 5090 / RTX 50, RTX PRO 6000, B200, DGX Spark, sm_120a/121a); compatibilidad con Ada Lovelace (RTX 40, L40S, RTX 6000 Ada) mediante puente NVFP4 a FP8 QMMA.
- El autor menciona verificacion en V100 32 GB para el calculo de E[tau].
- Motor de ejecucion: BlackwellXceed-Dense (`bxd serve --model ... --drafter ... --ctx 16384 --port 8080`) o CUDAXceed como hub unificado; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no publicados en tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BX-Llama-3.3-70B-Instruct-Uncensored-NVFP4-VTQ | no disponible (~70B base) | no disponible (~16K en ejemplo) | solo metricas de decodificacion especulativa | llama3.3 | repo Hugging Face, 897 descargas |
| Llama-3.3-70B-Instruct (Meta) | 70B | 128K (segun Meta) | estandares publicados por Meta (no disponibles en esta info) | llama3.3 | oficial, ampliamente disponible |
| huihui-ai/Llama-3.3-70B-Instruct-abliterated | 70B | ~128K | mismo modelo base sin rechazos; sin benchmarks en esta info | llama3.3 | Hugging Face |
| Llama-3.2-1B-Instruct | ~1,2B | 128K | modelo pequeno, usado aqui solo como drafter | llama3.2 | Hugging Face |

No hay comparativa con otros cuantizados NVFP4 ni con modelos equivalentes de otros autores en la informacion disponible.

## Limitaciones y advertencias

- La abliteration no garantiza correccion ni seguridad: puede producir salidas daninas o inexactas y degradar tareas donde el modelo base rechazaba correctamente.
- El autor no publica evaluaciones de calidad: no hay datos de MMLU, HumanEval ni perdida de precision por cuantizacion frente a los pesos originales.
- Sesgos conocidos: hereda los de Llama-3.3-70B-Instruct, no documentados en esta ficha.
- Riesgo de alucinacion: presente por herencia y no evaluado; la cuantizacion NVFP4 de 4 bits puede aumentarlo.
- Restricciones de licencia: la licencia Llama 3.3 impone limites de uso, politica de uso aceptable y condiciones de redistribucion; hay que consultar el documento oficial antes de uso comercial.
- Dependencia fuerte del ecosistema del autor (CUDAXceed/BlackwellXceed-Dense): sin soporte documentado para llama.cpp, vLLM u Ollama, la portabilidad es muy limitada.
- No hay parametros declarados ni contexto documentado en la model card; el ejemplo de ejecucion usa 16384 tokens.
- Los idiomas soportados no estan documentados; solo se verifica generacion coherente en ingles y coreano.
- El repositorio es reciente (creado 2026-12-21) y con 0 likes; la validacion externa es nula.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/karwin7664/BX-Llama-3.3-70B-Instruct-Uncensored-NVFP4-VTQ
- Modelo base: https://huggingface.co/huihui-ai/Llama-3.3-70B-Instruct-abliterated
- Drafter: https://huggingface.co/unsloth/Llama-3.2-1B-Instruct
- CUDAXceed (hub unificado): https://github.com/wjsghk7664/CUDAXceed
- BlackwellXceed-Dense: https://github.com/wjsghk7664/BlackwellXceed-Dense
- AdaXceed-Dense: https://github.com/wjsghk7664/AdaXceed-Dense
- BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- AdaXceed: https://github.com/wjsghk7664/AdaXceed
- VTQ (cuantizador): https://github.com/wjsghk7664/VTQ
- Simulador de configuracion GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- X (Twitter): https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664

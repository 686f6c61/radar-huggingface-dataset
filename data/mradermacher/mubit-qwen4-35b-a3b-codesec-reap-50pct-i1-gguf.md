# mradermacher/Mubit-Qwen4-35B-A3B-CodeSec-REAP-50pct-i1-GGUF

## Resumen

Mubit-Qwen4-35B-A3B-CodeSec-REAP-50pct es un modelo de lenguaje de tipo Mixture of Experts (MoE) especializado en generacion de codigo y ciberseguridad, desarrollado por MubitLabs. La ficha que nos ocupa es la cuantizacion GGUF con imatrix realizada por mradermacher sobre el modelo base, publicada bajo licencia Apache 2.0. El nombre indica una arquitectura derivada de la familia Qwen4 con 35B de parametros totales y 3B activos por token, aunque el recuento real de parametros en safetensors asciende a 39.401.452.672.

El sufijo "REAP-50pct" sugiere una reduccion de expertos del 50 por ciento mediante la tecnica REAP (Router-weighted Expert Activation Pruning), orientada a recortar el coste de inferencia manteniendo la calidad en las tareas objetivo. La especializacion "CodeSec" apunta a un ajuste fino sobre codigo y seguridad informatica. El modelo base admite vision segun la model card del cuantizador, lo que amplia su aplicabilidad a tareas multimodales.

Esta publicacion es relevante para desarrolladores que necesitan desplegar un modelo MoE de gran tamano en hardware modesto: la disponibilidad de cuantizaciones desde IQ1_S (16,7 GB) hasta Q5_K_S (29,1 GB) permite ejecutarlo en GPUs de consumo y en configuraciones multi-GPU. La licencia Apache 2.0 facilita el uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (derivada de Qwen4), con poda de expertos REAP al 50 por ciento |
| Parametros totales | 39.401.452.672 (39,4B) |
| Parametros activos | 3B (segun nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S (imatrix i1) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo es un transformer de tipo Mixture of Experts con 39,4B parametros totales y aproximadamente 3B activos por token, lo que reduce el coste computacional por inferencia respecto a un denso de tamano equivalente. El sufijo REAP-50pct indica que se ha aplicado una poda del 50 por ciento de los expertos guiada por la activacion ponderada del router, una tecnica que elimina expertos poco utilizados para disminuir el uso de memoria y acelerar la decodificacion manteniendo la calidad en las tareas de destino.

El ajuste CodeSec sugiere un entrenamiento adicional sobre dominios de programacion y ciberseguridad, aunque la informacion proporcionada no detalla el volumen de tokens, la composicion del dataset ni si hubo etapas de RLHF o DPO. La model card del cuantizador menciona que se trata de un modelo de vision, con ficheros mmproj disponibles en el repositorio estatico, lo que implica un encoder visual integrado en el modelo base. No se dispone de datos sobre innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles.
- Generacion y comprension de codigo, con especializacion declarada en programacion.
- Tareas de ciberseguridad: analisis de codigo, deteccion de vulnerabilidades y asistencia en seguridad ofensiva y defensiva (segun la etiqueta "cybersecurity").
- Capacidades de vision, al tratarse de un modelo multimodal segun la model card del cuantizador.
- Razonamiento multi-paso y soporte de agentes, implícito en la naturaleza conversacional del modelo.
- Compatibilidad con endpoints (tag "endpoints_compatible").
- Soporte de tool calling: no disponible en la informacion proporcionada.

## Casos de uso

- Revision de codigo en pipelines de CI/CD: el modelo puede analizar diffs y parches en busca de patrones inseguros, inyecciones SQL, uso incorrecto de criptografia o manejo deficiente de secretos, integrándose como paso de validacion automatizada.
- Asistente de desarrollo en el IDE: con 3B parametros activos, la generacion por token es rapida, lo que lo hace adecuado para autocompletado y explicacion de funciones en entornos interactivos.
- Analisis de vulnerabilidades: dado su ajuste en ciberseguridad, puede priorizar hallazgos de escaneres SAST/DAST y proponer mitigaciones concretas sobre el codigo afectado.
- Generacion de pruebas de seguridad: el modelo puede redactar casos de prueba unitarios y de fuzzing orientados a cubrir rutas de entrada no confiables.
- Despliegue en hardware de consumo: las cuantizaciones IQ4_XS (22,5 GB) y Q4_K_M (26,3 GB) permiten ejecutarlo en una RTX 4090 de 24 GB con offload parcial o en dos GPUs de 16 GB, habilitando asistentes de codigo locales sin dependencia de la nube.
- Documentacion tecnica de seguridad: puede redactar informes de auditoria y guias de hardening a partir de fragmentos de codigo y configuraciones.
- Formacion interna: util como tutor de programacion segura en ingles, respondiendo dudas sobre practicas de codificacion defensiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: IQ1_S 16,7 GB; IQ2_M 18,8 GB; IQ3_M 20,8 GB; IQ4_XS 22,5 GB; Q4_K_M 26,3 GB; Q5_K_S 29,1 GB. Anadir margen para el contexto KV cache y, si se usa vision, para los ficheros mmproj.
- GPU recomendadas: A100 40/80 GB o H100 para las cuantizaciones mayores y contextos largos; RTX 4090 (24 GB) para IQ4_XS con contexto moderado; RTX 3090 (24 GB) en la misma franja.
- Cabe en GPU de consumo: si, en RTX 4090/3090 con cuantizaciones IQ4_XS o inferiores; en GPUs de 16 GB (RTX 4080, 4070 Ti Super) solo con IQ3 o menores y contexto reducido.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y servidores compatibles con GGUF; vLLM y TGI requeririan los pesos safetensors del modelo base, no estos GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Al ser MoE con 3B activos, se espera un throughput sensiblemente superior al de un denso de 39B, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Mubit-Qwen4-35B-A3B-CodeSec-REAP-50pct (esta ficha) | 39,4B | 3B | no disponible | Apache 2.0 | GGUF, safetensors |
| Qwen2.5-Coder-32B | 32B | denso | 128K (segun version) | Apache 2.0 | safetensors, GGUF |
| DeepSeek-Coder-V2-Lite | 16B | 2,4B | 128K | DeepSeek License | safetensors, GGUF |
| Codestral-22B | 22B | denso | 32K | MNPL (no comercial) | safetensors |

La comparativa es orientativa: no se dispone de resultados de benchmarks de este modelo que permitan una comparacion cuantitativa. Frente a los densos, la ventaja del MoE es el menor coste por token; frente a Codestral, la licencia Apache 2.0 elimina la restriccion no comercial.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al entrenarse principalmente en ingles, puede presentar sesgos culturales y linguisticos propios de ese corpus.
- Riesgo de alucinacion: presente como en cualquier LLM; en ciberseguridad, una recomendacion incorrecta sobre mitigacion o deteccion puede tener consecuencias graves, por lo que requiere validacion humana.
- Limitaciones de idioma: solo se declara ingles; el rendimiento en castellano no esta garantizado.
- Limitaciones de contexto: la longitud de contexto no esta publicada; conviene verificarla en el modelo base antes de disenar aplicaciones con ventanas largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base puede arrastrar terminos adicionales; conviene revisar la licencia de MubitLabs/Mubit-Qwen4-35B-A3B-CodeSec-REAP-50pct.
- Caveat de produccion: las cuantizaciones IQ1 e IQ2 degradan notablemente la calidad; para uso real se recomienda IQ4_XS o superior. La poda REAP al 50 por ciento puede afectar al rendimiento en dominios fuera de codigo y seguridad.
- El modelo esta marcado como de vision, pero los ficheros mmproj viven en el repositorio estatico; sin ellos, las capacidades visuales no estan disponibles en la variante i1.

## Enlaces

- Repositorio Hugging Face (esta ficha): https://huggingface.co/mradermacher/Mubit-Qwen4-35B-A3B-CodeSec-REAP-50pct-i1-GGUF
- Modelo base: https://huggingface.co/MubitLabs/Mubit-Qwen4-35B-A3B-CodeSec-REAP-50pct
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Mubit-Qwen4-35B-A3B-CodeSec-REAP-50pct-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Mubit-Qwen4-35B-A3B-CodeSec-REAP-50pct-i1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF

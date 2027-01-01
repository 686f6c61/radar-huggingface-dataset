# 0xref/Agnes-3.1-Flash-FiskQ-GGUF

## Resumen

Agnes-3.1-Flash-FiskQ-GGUF es una coleccion de cuantizaciones GGUF del modelo base Agnes-AI/Agnes-3.1-Flash, publicadas por el usuario 0xref. El modelo original es un transformer hibrido MoE con arquitectura Gated DeltaNet, atencion global QSA, Hyper-Connections de 4 flujos y una tabla PLE (n-gram embedding) en BF16 sin perdida, con 48 capas y 256 expertos. Esta ficha describe la variante cuantizada orientada a inferencia local con llama.cpp y Strata.

La relevancia de esta publicacion radica en que ofrece cuantizaciones de varios niveles (IQ2_S, IQ3_XXS, IQ3_S, IQ4_XS, Q4_K, Q5_K) generadas con la herramienta FiskQ V22.6, que aplica Hessian Qronos completo, recuperacion KL end-to-end en dos etapas y ecualizacion SwiGLU. El objetivo es reducir el peso del modelo desde decenas de GiB hasta rangos de 17-28 GiB manteniendo una divergencia KL minima frente a la referencia BF16, lo que permite ejecutar un MoE de gran tamano en GPUs de consumo o estaciones de trabajo con VRAM limitada.

La cuantizacion NearLossless (22,64 GiB) ya esta completada y el resto de niveles estan en construccion o en cola de subida. Los pesos se distribuyen en formato GGUF compatible con llama.cpp estandar, sin forks personalizados, y la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido MoE: Gated DeltaNet + atencion global QSA + Hyper-Connections de 4 flujos + PLE (48 capas, 256 expertos) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 65536 tokens (segun el ejemplo de arranque con `-c 65536`) |
| Tipos de cuantizacion | IQ2_S, IQ3_XXS, IQ3_S, IQ4_XS, IQ4_NL, Q4_K, Q5_K, Q5_0, Q6_K, Q8_0; PLE en BF16 sin perdida |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp / Strata) |

## Arquitectura y entrenamiento

El modelo base Agnes-3.1-Flash emplea una arquitectura hibrida que combina capas Gated DeltaNet (un mecanismo de atencion lineal con estado recurrente) con atencion global QSA, Hyper-Connections de 4 flujos y una tabla PLE (n-gram embedding) en BF16 sin perdida de 160M x 128 entradas. El trunk tiene 48 capas y 256 expertos, lo que lo situa en la categoria MoE de gran escala. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO.

La innovacion tecnica destacable de esta publicacion es el pipeline de cuantizacion FiskQ V22.6, que aplica Hessian Qronos completo, V15 Scale/Code CD, V11 SwiGLU equalization y una etapa 2 de recuperacion KL end-to-end. El resultado son cuantizaciones GGUF de stock para llama.cpp y Strata (variante qwen4exp) sin necesidad de forks personalizados. La tabla PLE se mantiene en BF16 como fichero separado (`Agnes-3.1-Flash-ngram-BF16.gguf`, 38,15 GiB) y se carga con el flag `--ple`.

## Capacidades

- Generacion de texto autoregresiva en el pipeline text-generation.
- Razonamiento y generacion de codigo segun el modelo base (no se documentan capacidades especificas en la model card).
- Soporte de contexto largo: el ejemplo de arranque usa `-c 65536`, es decir, 64K tokens.
- Compatibilidad con el servidor llama.cpp (`llama-server`) y el flag `--jinja` para plantillas de chat.
- Carga separada de la tabla PLE en BF16 sin perdida mediante `--ple`.
- Cuantizaciones con perdida controlada: la variante NearLossless reporta una KL media ciega de 0,04539 frente a la referencia BF16.
- No se documentan capacidades de vision, audio, tool calling ni modo thinking en la informacion disponible.

## Casos de uso

- Inferencia local de un MoE de gran tamano en estaciones de trabajo con 24-32 GB de VRAM: la cuantizacion NearLossless (22,64 GiB) permite cargar el modelo completo con `-ngl 99` y contexto de 64K en una unica GPU consumer de gama alta.
- Servicio de generacion de texto autoalojado: `llama-server` expone una API compatible con OpenAI y permite desplegar el modelo en infraestructura propia sin depender de servicios en la nube.
- Procesamiento de documentos largos: la ventana de 65536 tokens permite resumir, extraer informacion o responder preguntas sobre contratos, informes o codigo de gran extension en una sola pasada.
- Evaluacion de calidad de cuantizaciones: los datos de KL y PPL en FineWeb y WT2 OOD permiten a investigadores comparar el impacto de cada nivel de cuantizacion sobre el modelo base.
- Integracion en pipelines de Strata (qwen4exp): los GGUF generados son compatibles con el runtime Strata, lo que facilita su uso en entornos que ya emplean esa variante de llama.cpp.
- Prototipado de agentes y asistentes de codigo en local: al ejecutarse con llama.cpp y `--jinja`, el modelo puede integrarse en herramientas de desarrollo que consuman endpoints locales sin enviar datos a terceros.
- Experimentacion academica con arquitecturas hibridas: la combinacion de Gated DeltaNet, atencion global QSA y Hyper-Connections permite estudiar el comportamiento de modelos hibridos MoE en condiciones de cuantizacion agresiva.

## Benchmarks y rendimiento

| Cuantizacion | Tamano | FineWeb KL↓ | FineWeb PPL (ref. 9,882) | WT2 OOD KL↓ | WT2 OOD PPL (ref. 8,315) | KL media ciega↓ |
|---|---:|---:|---:|---:|---:|---:|
| FiskQ NearLossless (S1+S2) | 22,64 GiB | 0,04396 | 9,897 (Δ +0,014) | 0,04682 | 8,297 (Δ -0,018) | 0,04539 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos son las metricas de fidelidad de cuantizacion frente a la referencia BF16 en FineWeb y WT2 OOD.

## Requisitos de hardware

- VRAM estimada para inferencia segun el tamano de cada cuantizacion: IQ2_S ~17,5 GiB, IQ3_XXS ~19,1 GiB, IQ3_S (Compact) ~20,3 GiB, NearLossless 22,64 GiB, MaxQuality ~25,2 GiB, Q5_K ~28,2 GiB. A esto hay que sumar la tabla PLE BF16 de 38,15 GiB si se carga con `--ple`, salvo que se use una variante sin PLE.
- GPU recomendadas: A100 40/80 GB, H100 80 GB o RTX 4090 24 GB para las cuantizaciones de menor tamano (IQ2_S a NearLossless). Para MaxQuality y Q5_K se recomienda al menos 32 GB de VRAM.
- Cabe en GPU consumer: las cuantizaciones IQ2_S (~17,5 GiB), IQ3_XXS (~19,1 GiB), IQ3_S (~20,3 GiB) y NearLossless (22,64 GiB) caben en una RTX 4090 de 24 GB si no se carga la tabla PLE completa en la misma GPU. La PLE BF16 de 38,15 GiB excede la VRAM de cualquier GPU consumer.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-cli`), Strata (variante qwen4exp) y cualquier runtime que consuma GGUF estandar. El ejemplo oficial usa `llama-server -m ... --ple ... -ngl 99 -fa on -c 65536 --jinja`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Agnes-3.1-Flash-FiskQ-GGUF (esta ficha) | MoE 48L x 256E (totales no disponibles) | 65536 | Apache 2.0 | GGUF | Cuantizaciones FiskQ V22.6, PLE BF16 separada |
| Agnes-AI/Agnes-3.1-Flash (base) | MoE 48L x 256E (totales no disponibles) | no disponible | no disponible | no disponible | Modelo original sin cuantizar |
| Otros MoE GGUF de llama.cpp | no disponible | no disponible | no disponible | GGUF | No se han identificado alternativas concretas en la informacion proporcionada |

No se dispone de datos suficientes para establecer una comparativa cuantitativa con modelos de la misma categoria. Las unicas referencias son el modelo base Agnes-AI/Agnes-3.1-Flash y la inspiracion metodologica ISTA-DASLab.

## Limitaciones y advertencias

- Solo esta completada y verificada la cuantizacion NearLossless (22,64 GiB); el resto de niveles (IQ2_S, IQ3_XXS, Compact, MaxQuality, Q5_K) estan en construccion o en cola de subida, por lo que su disponibilidad inmediata no esta garantizada.
- La tabla PLE en BF16 sin perdida ocupa 38,15 GiB adicionales y se carga como fichero aparte con `--ple`; sin ella el modelo no reproduce el comportamiento completo del base.
- Las metricas de fidelidad (KL y PPL) solo cubren FineWeb y WT2 OOD; no hay evaluaciones de tareas downstream que confirmen que la cuantizacion preserva capacidades de razonamiento, codigo o matematicas.
- No se documentan idiomas soportados ni sesgos conocidos del modelo base.
- No se documentan capacidades de tool calling, agentes, vision ni audio; no deben asumirse en produccion.
- La licencia Apache 2.0 del modelo base se hereda en la cuantizacion, pero conviene verificar los terminos del modelo original Agnes-AI/Agnes-3.1-Flash antes de uso comercial.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha; no existe validacion comunitaria independiente.
- Riesgo de alucinacion no cuantificado en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/0xref/Agnes-3.1-Flash-FiskQ-GGUF
- Modelo base: https://huggingface.co/Agnes-AI/Agnes-3.1-Flash
- Repositorio FiskQ: https://github.com/daboisadasd/fiskq
- ISTA-DASLab (inspiracion metodologica): https://huggingface.co/ISTA-DASLab

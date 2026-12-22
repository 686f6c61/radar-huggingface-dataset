# INSAIT-Institute/BgGPT-4-Q3.8-27B-GGUF

## Resumen

BgGPT-4-Q3.8-27B-GGUF es la version cuantizada en formato GGUF del modelo BgGPT-4-Q3.8-27B, desarrollado por INSAIT Institute como parte de la familia BgGPT 4 de modelos de lenguaje para bulgaro. Se trata de la variante basada en Qwen3.8-27B adaptada al bulgaro, con 27.320.697.856 parametros, y esta pensada para su uso con llama.cpp en entornos de inferencia local.

El modelo incorpora una cabeza de multi-token-prediction (MTP) que llama.cpp aprovecha para acelerar la generacion mediante decodificacion especulativa. Los archivos son solo de texto y no incluyen el proyector de vision. La relevancia de esta publicacion radica en que ofrece cuantizaciones de 3 a 4 bits con metricas de divergencia KL y acuerdo top-1 frente al modelo BF16, lo que permite desplegar un modelo de 27B en GPUs de consumo con perdidas de calidad acotadas y medibles.

La licencia es Apache 2.0, igual que Qwen3.8-27B, lo que facilita su uso comercial. El modelo soporta bulgaro e ingles y expone modos de razonamiento configurables (off, low, medium y xhigh).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (variante Qwen3.8-27B), con cabeza MTP |
| Parametros totales | 27.320.697.856 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (ejemplo de despliegue con cache q8); maximo no disponible |
| Tipos de cuantizacion | Q4_K_XL, Q4_K_M, IQ4_XS, IQ3_S, IQ3_XXS |
| Idiomas soportados | bulgaro (bg), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de Qwen3.8-27B, un transformer de 27.320.697.856 parametros, adaptado por INSAIT al bulgaro. Incluye una cabeza de multi-token-prediction (MTP) que permite decodificacion especulativa en llama.cpp mediante la opcion `--spec-type draft-mtp`, con un maximo de 5 tokens de borrador (`--spec-draft-n-max 5`). Los archivos GGUF conservan esta cabeza MTP, pero no el proyector de vision del modelo base.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card solo documenta el proceso de cuantizacion: las metricas de divergencia KL y acuerdo top-1 se midieron sobre 35.190 tokens por idioma con un contexto de 512 tokens, comparando cada cuantizacion contra el modelo BF16.

## Capacidades

- Generacion de texto conversacional en bulgaro e ingles.
- Modos de razonamiento configurables mediante `chat_template_kwargs`: `enable_thinking: false` para desactivarlo, o `reasoning_effort` con valores `low`, `medium` y `xhigh` (activo por defecto en `xhigh`).
- Decodificacion especulativa mediante la cabeza MTP integrada, compatible con llama.cpp.
- API compatible con OpenAI a traves de `llama-server` en el puerto 8080, con el razonamiento devuelto en el campo `reasoning_content`.
- Soporte de plantilla de chat Jinja (`--jinja`).
- Capacidades de vision: no incluidas en esta version GGUF (solo texto).
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agentes y razonamiento multi-paso: el modo de razonamiento extendido (`xhigh`) permite cadenas de pensamiento largas, pero no se documenta soporte explicito de agentes.

## Casos de uso

- Atencion al cliente en bulgaro: el modelo puede gestionar conversaciones multi-turno con hasta 32K tokens de contexto en el ejemplo de despliegue, con modos de razonamiento ajustables por peticion para equilibrar latencia y calidad.
- Generacion de contenido en bulgaro: redaccion de textos, resumenes y traduccion bulgaro-ingles con un modelo de 27B cuantizado a 4 bits que cabe en GPUs de consumo.
- Despliegue local con llama.cpp: integracion en aplicaciones de escritorio o servidores privados mediante `llama-server`, con API compatible con OpenAI y sin dependencia de servicios en la nube.
- Procesamiento de documentos largos: con 32K tokens de contexto y cache q8 (aproximadamente 1,1 GiB adicionales), es adecuado para analizar contratos, informes o articulos extensos en bulgaro.
- Razonamiento asistido con modo thinking: tareas que requieren cadenas de razonamiento largas (problemas matematicos, analisis logico) usando `reasoning_effort: xhigh`, con la advertencia de reservar suficiente espacio de contexto.
- Evaluacion e investigacion en PLN bulgaro: punto de partida cuantizado para experimentos de comparacion de calidad frente al modelo BF16, gracias a las metricas KL y top-1 publicadas por cuantizacion.
- Servicio de inferencia con decodificacion especulativa: entornos donde la latencia importa y se puede activar el borrador MTP para acelerar la generacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo incluye metricas de fidelidad de la cuantizacion frente al modelo BF16:

| Archivo | Tamano | KL (bulgaro) | KL (ingles) | Top-1 (bulgaro) | Top-1 (ingles) |
|---|---|---|---|---|---|
| Q4_K_XL | 17,53 GB | 0,0101 | 0,0125 | 98,0% | 95,6% |
| Q4_K_M | 16,36 GB | 0,0154 | 0,0184 | 97,4% | 94,7% |
| IQ4_XS | 14,21 GB | 0,0252 | 0,0322 | 96,4% | 92,7% |
| IQ3_S | 11,99 GB | 0,0525 | 0,0794 | 94,6% | 88,5% |
| IQ3_XXS | 10,34 GB | 0,0994 | 0,1424 | 92,2% | 85,0% |

Medido sobre 35.190 tokens por idioma con contexto de 512 tokens. Menor KL es mejor; top-1 indica la coincidencia con el token mas probable del modelo BF16.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 10,34 GB (IQ3_XXS) y 17,53 GB (Q4_K_XL) solo para los pesos; anadir aproximadamente 1,1 GiB por cada 32K de contexto con cache q8.
- GPU recomendadas: RTX 4090 (24 GB) puede ejecutar Q4_K_XL con 32K de contexto; GPUs de 16 GB pueden usar IQ4_XS o IQ3_S con contexto reducido; A100 y H100 permiten contextos mayores y mayor throughput.
- Cabe en GPU de consumo: si, en tarjetas de 16 GB o mas con cuantizaciones IQ4_XS o inferiores; Q4_K_XL requiere 24 GB para contexto completo.
- Opciones de despliegue: llama.cpp (`llama-server`), con API compatible con OpenAI; el modelo base BF16 esta pensado para vLLM y Transformers.
- Latencia y throughput estimados: no disponibles; la decodificacion especulativa con MTP (`--spec-type draft-mtp --spec-draft-n-max 5`) esta pensada para acelerar la generacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| BgGPT-4-Q3.8-27B-GGUF (este) | 27,32B | 32K (ejemplo) | bg, en | Apache 2.0 | GGUF |
| BgGPT-4-Q3.8-27B | 27,32B | no disponible | bg, en | Apache 2.0 | BF16 (vLLM, Transformers) |
| BgGPT-4-G4-31B | 31B (Gemma 4) | no disponible | bg, en | no disponible | BF16 |
| Qwen3.8-27B | 27B | no disponible | no disponible | Apache 2.0 | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce perdida de calidad medible: IQ3_XXS reduce el acuerdo top-1 al 85,0% en ingles y 92,2% en bulgaro frente al BF16.
- El modelo solo cubre bulgaro e ingles; no se documenta soporte de otros idiomas.
- Esta version GGUF no incluye el proyector de vision, por lo que no puede procesar imagenes.
- El modo de razonamiento `xhigh` puede generar decenas de miles de tokens en problemas dificiles; hay que reservar contexto suficiente o el modelo truncara el razonamiento.
- No se recomienda ejecutar razonamiento largo con temperaturas muy bajas, ya que aumenta la repeticion.
- No se documentan sesgos conocidos, tasas de alucinacion ni restricciones adicionales de licencia mas alla de Apache 2.0.
- No se dispone de informacion sobre tool calling ni soporte de agentes, por lo que no debe asumirse en produccion sin verificacion previa.

## Enlaces

- Repositorio GGUF: https://huggingface.co/INSAIT-Institute/BgGPT-4-Q3.8-27B-GGUF
- Modelo base BF16: https://huggingface.co/INSAIT-Institute/BgGPT-4-Q3.8-27B
- Variante Gemma 4 31B: https://huggingface.co/INSAIT-Institute/BgGPT-4-G4-31B
- GGUF de la variante Gemma 4 31B: https://huggingface.co/INSAIT-Institute/BgGPT-4-G4-31B-GGUF
- Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- INSAIT: https://insait.ai

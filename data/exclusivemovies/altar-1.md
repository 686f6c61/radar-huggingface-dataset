# ExclusiveMovies/altar-1

## Resumen

Altar-1 es un modelo de lenguaje de tipo mixture-of-experts (MoE) obtenido a partir de GLM-5.3 (753B parametros, desarrollado por Z.AI / zai-org) mediante poda de expertos con REAP (Router-weighted Expert Activation Pruning) y cuantizacion INT4 W4A16. La poda elimina el 34 % de los expertos enrutados —de 256 a 168 por capa— sin reentrenamiento, reduciendo el tamano del repositorio a 328 GB. El modelo conserva la arquitectura `GlmMoeDsaForCausalLM` (78 capas, hidden size 6144) y una activacion de 8 expertos por token, con ~40B parametros activos.

La version publicada en este repositorio es una redistribucion/derivacion de AikidoSec/altar-1, construida sobre la base cuantizada cyankiwi/GLM-5.3-AWQ-INT4. Esta pensado para servirse en 4 GPU H200 (Hopper) con vLLM y contexto de hasta 131 072 tokens, lo que lo hace relevante para despliegues de codigo, razonamiento, ciberseguridad y tool calling a gran escala sin el coste completo del modelo original de 753B.

El autor del repositorio en Hugging Face es ExclusiveMovies y la licencia declarada es `proprietary-exclusive-movies-ltd`, si bien la model card indica que los pesos se redistribuyen bajo la GLM-5.3 License de Z.AI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (GlmMoeDsaForCausalLM, `model_type` glm_moe_dsa), 78 capas, hidden size 6144 |
| Parametros totales | 504B (504B tras poda; 753B en GLM-5.3 original) |
| Parametros activos | ~40B (8 de 168 expertos enrutados por token) |
| Longitud de contexto | 131 072 tokens configurados en el ejemplo de servicio vLLM con `--max-model-len 131072` |
| Tipos de cuantizacion | W4A16 INT4 sobre expertos enrutados (compressed-tensors, AWQ); atencion, experto compartido, capas densas y head en BF16 |
| Idiomas soportados | No disponible (calibrado con trazas de ciberseguridad, codigo, tool calling, razonamiento, ingles y articulos de Wikipedia multilingues) |
| Licencia | `other` / `proprietary-exclusive-movies-ltd` declarada en el repo; model card indica redistribucion bajo GLM-5.3 License (Z.AI) |
| Formato de pesos | safetensors (39 ficheros), pack-quantized W4A16 compressed-tensors |

## Arquitectura y entrenamiento

Altar-1 parte de GLM-5.3, un MoE de 753B con 256 expertos enrutados por capa y 8 activos por token (~40B activos). Sobre la build cuantizada cyankiwi/GLM-5.3-AWQ-INT4 se aplica REAP (Router-weighted Expert Activation Pruning, arXiv:2510.13999), que puntua cada experto por su mayor cuota de trabajo enrutado en un dominio concreto y elimina los menos utiles, conservando especialistas de dominio (codigo, idiomas raros, salida estructurada). No hay reentrenamiento: la poda reduce a 168 expertos por capa y deja intacto el enrutamiento de 8 expertos por token.

Solo los expertos enrutados estan en 4 bit; atencion, experto compartido, capas densas y head permanecen en BF16. vLLM selecciona automaticamente el kernel Marlin MoE. La calibracion/observacion se hizo con trazas de ciberseguridad, codigo, tool calling, razonamiento, ingles y Wikipedia multilingue. La fidelidad medida frente al GLM-5.3 BF16 completo es de KL = 0,506 nats en un panel sellado de 25 prompts con vocabulario completo de 154k (un build EXL3 del mismo corte mide 0,511). No se reportan datos sobre datos de entrenamiento previo (tokens, RLHF/DPO) del modelo base.

## Capacidades

- Generacion de texto y razonamiento multi-paso en contexto largo (hasta 131 072 tokens).
- Generacion y analisis de codigo, calibrado especificamente con trazas de programacion.
- Tool calling / function calling (calibrado con trazas de tool use).
- Tareas de ciberseguridad (calibracion con trazas de seguridad; base de productos Aikido Attack, AI Code Analysis y Deep Review).
- Salida estructurada y especialistas por dominio conservados gracias al criterio de poda por dominio.
- Capacidades multilingues parciales (calibracion con Wikipedia multilingue); el conjunto de idiomas no esta declarado.
- No se documenta soporte de vision, audio ni modo de pensamiento explicito (etiquetas think) en la model card.

## Casos de uso

- Analisis de seguridad de codigo y revision automatica: el modelo puede procesar repositorios completos y fragmentos largos gracias a sus 131k tokens de contexto, y fue calibrado con trazas de ciberseguridad, adecuado para pipelines de auditoria como AI Code Analysis.
- Asistente de programacion en IDE o CI/CD: soporta tool calling y puede orquestar llamadas a funciones dentro de flujos de generacion de codigo en produccion.
- Automatizacion de agentes multi-paso: con 8 expertos activos por token y contexto largo puede mantener estado en tareas agenticas largas con razonamiento intermedio.
- Generacion de salida estructurada en backends: la poda por dominio conserva especialistas de salida estructurada, util para APIs que devuelven JSON validado.
- Atencion al cliente o soporte tecnico multi-turno: ventana de 131k tokens permite conversaciones largas con historial y documentos adjuntos.
- Analisis de documentos tecnicos extensos (informes, logs, trazas): capacidad de contexto que cubre varios cientos de paginas, adecuado para resumenes y Q&A sobre corpus grandes.
- Procesado multilingue de contenido tipo enciclopedia: calibrado con Wikipedia multilingue, util para pipelines de extraccion y clasificacion de textos en varios idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es fidelidad frente al modelo BF16 original:

| Metrica | Valor |
|---|---|
| KL divergence vs GLM-5.3 BF16 completo | 0,506 nats (panel sellado de 25 prompts, vocab 154k) |
| KL divergence build EXL3 del mismo corte (referencia) | 0,511 nats |

## Requisitos de hardware

- VRAM estimada para inferencia: ~328 GB de pesos en INT4 W4A16, mas cache KV para 128k tokens; se recomienda repartir en 4 GPU H200.
- GPU recomendadas: 4 x NVIDIA H200 (Hopper) segun el ejemplo oficial; requiere Hopper (H100/H200), no se documenta soporte en Ampere.
- No cabe en GPU de consumo: 328 GB de pesos exceden cualquier RTX 4090/5090 o configuracion consumer.
- Opciones de despliegue: vLLM con `--tensor-parallel-size 4 --trust-remote-code --max-model-len 131072`; vLLM selecciona el kernel Marlin MoE. No se documenta soporte en llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Altar-1 (esta ficha) | 504B | ~40B | 131 072 | other / proprietary-exclusive-movies-ltd (redistribucion Z.AI GLM-5.3) | Poda REAP (168/256 expertos) + W4A16, 328 GB |
| 0xSero/GLM-5.3-569B-W4A16 | 569B | ~40B | No disponible | No disponible | Mismo corte REAP, build W4A16 con mas expertos conservados |
| 0xSero/GLM-5.3-500B-EXL3-3.0bpw | 500B | ~40B | No disponible | No disponible | Mismo corte en EXL3, KL 0,511 |
| GLM-5.3 (zai-org) | 753B | ~40B | No disponible | GLM-5.3 License (Z.AI) | Modelo base original, formato FP8 |
| cyankiwi/GLM-5.3-AWQ-INT4 | 753B | ~40B | No disponible | No disponible | Base cuantizada W4A16 sin poda |

## Limitaciones y advertencias

- La licencia declarada en el repositorio es `proprietary-exclusive-movies-ltd`, mientras que la model card afirma que los pesos se redistribuyen bajo GLM-5.3 License (Z.AI). La cadena de derivacion (AikidoSec/altar-1 -> cyankiwi/GLM-5.3-AWQ-INT4 -> zai-org/GLM-5.3) esta registrada en MIRROR-NOTICE.md; conviene revisar el termino antes de uso comercial.
- Este repositorio es una derivacion declarada, no un mirror byte a byte: no comparte nombre ni sha256 con los ficheros de GLM-5.3. La identidad byte a byte no es verificable.
- La cuantizacion W4A16 y la poda intrducen degradacion acumulada: KL 0,506 nats frente al modelo BF16.
- La poda elimina 88 expertos por capa; aunque el criterio por dominio preserva especialistas, dominios poco representados en la calibracion pueden degradarse.
- Requiere hardware Hopper (H100/H200) y 4 GPU para operar con contexto de 128k; fuera de ese entorno no es desplegable de forma practica.
- Riesgo de alucinacion y sesgos: no documentados de forma especifica; aplican los del modelo base GLM-5.3.
- Idiomas soportados no declarados formalmente: la calibracion incluye Wikipedia multilingue, pero no hay garantia de calidad por idioma.
- No se documenta soporte en runtimes distintos de vLLM.
- El recuento de parametros no ha sido verificado; el tamano de pesos declarado es 328 GB y no debe inferirse de otros datos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ExclusiveMovies/altar-1
- Licencia: https://huggingface.co/ExclusiveMovies/altar-1/blob/main/altar-1-LICENSE-ZAI.txt
- MIRROR-NOTICE: https://huggingface.co/ExclusiveMovies/altar-1/blob/main/MIRROR-NOTICE.md
- Modelo base cuantizado: https://huggingface.co/cyankiwi/GLM-5.3-AWQ-INT4
- Modelo base original: https://huggingface.co/zai-org/GLM-5.3
- Repositorio de REAP: https://github.com/CerebrasResearch/reap
- Paper REAP: https://arxiv.org/abs/2510.13999
- Build 569B W4A16: https://huggingface.co/0xSero/GLM-5.3-569B-W4A16
- Build 500B EXL3: https://huggingface.co/0xSero/GLM-5.3-500B-EXL3-3.0bpw
- Dataset de observaciones: https://huggingface.co/datasets/0xSero/glm-5.3-reap-observations-v1
- Dataset de fidelidad: https://huggingface.co/datasets/0xSero/glm-5.3-reap-fidelity-study
- Perfil del autor: https://huggingface.co/ExclusiveMovies
- Aikido Attack: https://www.aikido.dev/platform/attack
- Aikido AI Code Analysis: https://www.aikido.dev/code/code-audit
- Aikido Deep Review: https://help.aikido.dev/deep-review/how-deep-review-works

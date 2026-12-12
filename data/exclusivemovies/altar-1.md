# ExclusiveMovies/altar-1

## Resumen

Altar-1 es una poda del modelo de mezcla de expertos GLM-5.3 de Z.AI, publicada por ExclusiveMovies (con el trabajo tecnico de 0xSero y el soporte de Aikido). Parte de la version cuantizada W4A16 de cyankiwi y elimina 88 de los 256 expertos enrutados por capa mediante REAP (Router-weighted Expert Activation Pruning), sin reentrenamiento. El resultado conserva 168 expertos por capa y unos 500.800 millones de parametros totales, con unos 40.000 millones activos por token.

La relevancia practica esta en el empaquetado: los pesos ocupan 328 GB y estan pensados para servirse en 4 GPU Hopper (H100/H200) con vLLM, dejando espacio para una cache KV de 128k tokens en lotes de produccion. La poda selectiva por dominio busca preservar especialistas de codigo, idiomas poco frecuentes y salida estructurada, en lugar de conservar solo los expertos globalmente mas frecuentes.

El modelo hereda la licencia de GLM-5.3 de Z.AI, con una restriccion especifica para negocios de Model-as-a-Service con ingresos agregados superiores a 10.000 millones de dolares en doce meses consecutivos. No se han publicado resultados de benchmarks estandar en la informacion disponible; la unica metrica de fidelidad es una divergencia KL de 0,506 nats frente al modelo BF16 completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion DSA (`GlmMoeDsaForCausalLM`, `model_type` `glm_moe_dsa`) |
| Parametros totales | 500.825.296.352 (aprox. 500,8B) |
| Parametros activos | Aprox. 40B por token (8 de 168 expertos enrutados por capa) |
| Longitud de contexto | 131.072 tokens (configurado en el ejemplo de servicio vLLM) |
| Tipos de cuantizacion | W4A16 INT4 (compressed-tensors, AWQ) solo en expertos enrutados; atencion, experto compartido, capas densas y cabeza en BF16 |
| Idiomas soportados | No disponible (calibrado con Wikipedia multilingue, sin lista oficial) |
| Licencia | Other (hereda la licencia de GLM-5.3 de Z.AI) |
| Formato de pesos | Safetensors (compressed-tensors pack-quantized) |

## Arquitectura y entrenamiento

Altar-1 mantiene la arquitectura del GLM-5.3 original: 78 capas ocultas, `hidden_size` de 6144, vocabulario de 154.880 tokens, `moe_intermediate_size` de 2048 y 8 expertos activados por token. La unica diferencia estructural es `n_routed_experts`: 168 frente a 256 del modelo base. El enrutamiento no se ha modificado, de modo que cada token sigue seleccionando 8 expertos, ahora entre los 168 supervivientes.

La poda se realizo con REAP (arXiv:2510.13999) de Cerebras Research, que puntua la contribucion real de cada experto ponderada por el router y elimina los menos utiles sin reentrenamiento. En lugar de conservar los expertos globalmente mas frecuentes, el criterio usado puntua cada experto por su mayor cuota de trabajo enrutado dentro de un unico dominio, de forma que cada area (codigo, idiomas raros, salida estructurada) mantiene sus especialistas. La calibracion se hizo con trazas de ciberseguridad, codigo, tool calling, razonamiento, ingles y articulos de Wikipedia multilingue. La cuantizacion W4A16 procede del build AWQ de cyankiwi; vLLM selecciona automaticamente el kernel Marlin MoE.

## Capacidades

- Generacion de texto y razonamiento multi-paso, heredados del GLM-5.3 base.
- Generacion de codigo y analisis de codigo, area reforzada en la calibracion de la poda.
- Tool calling y function calling, con calibracion especifica sobre trazas de llamadas a herramientas.
- Razonamiento agentico y flujos de varios pasos.
- Capacidades multilingues derivadas del corpus de calibracion (Wikipedia en varios idiomas); no hay lista oficial de idiomas.
- Contexto largo de hasta 131.072 tokens para conversaciones y documentos extensos.
- Capacidades especiales de seguridad (ciberseguridad) por la calibracion del autor.
- No se documentan capacidades de vision ni audio en la informacion disponible.

## Casos de uso

- Analisis de codigo y auditoria de seguridad: el modelo fue calibrado con trazas de ciberseguridad y codigo, y alimenta productos como AI Code Analysis y Deep Review de Aikido; encaja en revisiones automatizadas de repositorios con contexto largo.
- Asistente de desarrollo en pipelines de CI/CD: con tool calling puede invocar linters, ejecutar tests o consultar APIs internas dentro de un flujo de integracion continua.
- Atencion al cliente con contexto largo: sus 131.072 tokens permiten mantener historiales multi-turno extensos y documentacion de producto en la misma ventana.
- Agentes autonomos de varias etapas: el enrutamiento de 8 expertos por token y el soporte de function calling lo hacen adecuado para tareas que requieren planificacion y ejecucion de herramientas encadenadas.
- Generacion y transformacion de salida estructurada (JSON, esquemas): la poda preserva especificamente los expertos especializados en salida estructurada.
- Procesamiento de documentacion multilingue: la calibracion con Wikipedia en varios idiomas permite resumir y clasificar documentos en lenguas distintas del ingles.
- Despliegue self-hosted en infraestructura Hopper: organizaciones con 4x H100/H200 pueden servirlo con vLLM y mantener los datos en su propia infraestructura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La unica metrica publicada es de fidelidad frente al modelo completo:

| Metrica | Altar-1 (W4A16, 168 expertos) | Referencia |
|---|---|---|
| Divergencia KL vs GLM-5.3 BF16 completo | 0,506 nats | 0 = identico |
| Divergencia KL de build EXL3 del mismo corte | No disponible | 0,511 nats |

## Requisitos de hardware

- Pesos: 328 GB en safetensors, mas cache KV. El autor indica que 4x H200 dejan espacio para 128k de contexto en lotes de produccion.
- GPU recomendadas: 4x NVIDIA H100 o H200 (arquitectura Hopper obligatoria; el kernel Marlin MoE y la configuracion lo requieren).
- No cabe en GPU de consumo: 328 GB de pesos exceden cualquier RTX 4090 o similar, incluso con cuantizacion adicional.
- Despliegue: vLLM con `--tensor-parallel-size 4 --trust-remote-code --max-model-len 131072`. No se documentan opciones con llama.cpp, Ollama ni TGI.
- El prune se construyo en 8x NVIDIA RTX PRO 6000 Blackwell, pero la inferencia objetivo es Hopper.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Expertos por capa | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Altar-1 | 500,8B (aprox. 40B activos) | 168 de 256 | 131.072 | W4A16 INT4 (expertos) | Other (GLM-5.3) | Hugging Face, 328 GB |
| GLM-5.3 (zai-org) | 753B | 256 de 256 | No disponible | FP8 en el original | GLM-5.3 | Hugging Face |
| cyankiwi/GLM-5.3-AWQ-INT4 | 753B | 256 de 256 | No disponible | W4A16 INT4 | GLM-5.3 | Hugging Face |
| 0xSero/GLM-5.3-500B-EXL3-3.0bpw | Aprox. 500B (mismo corte) | 168 de 256 | No disponible | EXL3 3.0 bpw | GLM-5.3 | Hugging Face |

## Limitaciones y advertencias

- La poda elimina el 34% de los expertos; aunque la KL es baja (0,506 nats), hay degradacion respecto al modelo completo, especialmente en dominios poco representados en la calibracion.
- Riesgo de alucinacion inherente a los modelos generativos; no se documentan evaluaciones de veracidad.
- Sesgos: no se documenta ninguna evaluacion de sesgo ni de seguridad.
- Idiomas: la lista oficial no esta disponible; el soporte fuera de ingles depende de la calibracion multilingue y puede ser desigual.
- Licencia: hereda la de GLM-5.3. La condicion 2 restringe el uso como Model-as-a-Service a negocios con ingresos agregados superiores a 10.000 millones de dolares en doce meses consecutivos; conviene revisar el texto completo en `altar-1-LICENSE-ZAI.txt`.
- Hardware: requiere Hopper y 4 GPU; no es desplegable en infraestructura de consumo ni en GPUs Ampere sin verificar compatibilidad del kernel.
- El autor del prune es 0xSero y el repositorio lo publica ExclusiveMovies; el nombre usado en el comando de vLLM (`aikido/altar-1`) no coincide con el ID del repositorio, lo que puede causar confusion en el despliegue.
- No hay benchmarks estandar publicados, por lo que la comparacion con alternativas se limita a la divergencia KL.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ExclusiveMovies/altar-1
- Modelo base cuantizado: https://huggingface.co/cyankiwi/GLM-5.3-AWQ-INT4
- GLM-5.3 original: https://huggingface.co/zai-org/GLM-5.3
- Organizacion Z.AI: https://huggingface.co/zai-org
- Perfil de cyankiwi: https://huggingface.co/cyankiwi
- Perfil de 0xSero: https://huggingface.co/0xSero
- Build de 569B del mismo corte: https://huggingface.co/0xSero/GLM-5.3-569B-W4A16
- Build EXL3 de 500B: https://huggingface.co/0xSero/GLM-5.3-500B-EXL3-3.0bpw
- Paper REAP: https://arxiv.org/abs/2510.13999
- Repositorio REAP de Cerebras Research: https://github.com/CerebrasResearch/reap
- Estudio de fidelidad: https://huggingface.co/datasets/0xSero/glm-5.3-reap-fidelity-study
- Observaciones del prune: https://huggingface.co/datasets/0xSero/glm-5.3-reap-observations-v1
- Aikido Attack: https://www.aikido.dev/platform/attack
- AI Code Analysis: https://www.aikido.dev/code/code-audit
- Deep Review: https://help.aikido.dev/deep-review/how-deep-review-works

# ggufvault/Phi-4-mini-reasoning-GGUF

## Resumen

Phi-4-mini-reasoning-GGUF es la version cuantizada en formato GGUF del modelo microsoft/Phi-4-mini-reasoning, publicada por el usuario ggufvault. El modelo base es un transformer de 3,84 mil millones de parametros con arquitectura Phi3ForCausalLM, disenado especificamente para tareas de razonamiento matematico y generacion de codigo, con una ventana de contexto de hasta 131.072 tokens. Esta version GGUF permite ejecutar el modelo en local mediante llama.cpp, Ollama, LM Studio, Jan y Open WebUI, sin necesidad de GPU de datacenter.

El repositorio ofrece cuatro niveles de cuantizacion estatica K-Quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M) generados con llama.cpp, con tamanos que van de 2,64 GB a 4,08 GB, lo que lo hace accesible para GPU de consumo y equipos con RAM moderada. La licencia MIT del modelo base facilita su uso comercial y su integracion en productos.

Su relevancia actual radica en que ofrece capacidades de razonamiento de un modelo de la familia Phi-4 en un paquete de menos de 5 GB, con soporte completo de plantilla de chat Phi, etiquetas think para modo de razonamiento y compatibilidad con endpoints estandar de la API de transformers. Es una opcion practica para desarrolladores que quieren desplegar un modelo de razonamiento en local o en entornos sin acceso a la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Phi3ForCausalLM (transformer decoder-only) |
| Parametros totales | 3.836.021.856 (~3,84B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estaticos K-Quant) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura Phi3ForCausalLM, un transformer decoder-only de 3,84B de parametros. La ficha del repositorio GGUF no detalla la composicion del dataset de entrenamiento original ni si se aplicaron tecnicas de RLHF o DPO, por lo que esos datos deben consultarse en la model card de microsoft/Phi-4-mini-reasoning. Si se documenta la plantilla de chat Phi y la presencia de etiquetas think, lo que indica un modo de razonamiento explicito (chain-of-thought) pensado para tareas matematicas y de codigo.

La cuantizacion se realizo con conversion estatica K-Quant mediante llama.cpp. El corpus de calibracion empleado es bartowski_v6, descrito como GGUFVault v6 Hybrid, que combina Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. Esta mezcla estratificada busca preservar la calidad en conversaciones multi-turno, function calling, razonamiento matematico (CoT) y fragmentos de codigo, dominios clave del modelo. El repositorio tambien remite a una variante separada con cuantizaciones ponderadas iMatrix (IQ4_NL, IQ4_XS, IQ3_M) en ggufvault/Phi-4-mini-reasoning-i1-GGUF.

## Capacidades

- Generacion de texto conversacional en ingles con plantilla de chat Phi (`<|system|>`, `<|user|>`, `<|assistant|>`, `<|end|>`).
- Razonamiento matematico con modo de pensamiento explicito (etiquetas think) y resolucion de problemas paso a paso.
- Generacion de codigo, con enfasis en Python segun la composicion del corpus de calibracion.
- Soporte de function calling y tool calling mediante el bloque `<|tool|>...<|/tool|>` de la plantilla Jinja.
- Compatibilidad con plantilla `--jinja` en llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- Contexto largo de hasta 131.072 tokens, adecuado para documentos extensos y conversaciones multi-turno prolongadas.
- Idoneo para razonamiento multi-paso y tareas de tipo agente por su modo de chain-of-thought.
- Tokens de parada/EOS: `<|end|>` y `<|endoftext|>`.

## Casos de uso

- Asistente de resolucion de problemas matematicos en local: el modelo puede generar razonamiento paso a paso con las etiquetas think y mostrar el resultado final, adecuado para tutoria educativa o verificacion de calculos sin enviar datos a la nube.
- Generacion de codigo Python en entornos de desarrollo: con 128K de contexto puede analizar archivos completos y generar funciones o scripts, integrandose en editores mediante llama.cpp o LM Studio.
- Pipelines de CI/CD con function calling: la plantilla Phi soporta bloques de herramientas, lo que permite invocar funciones estructuradas en tareas de automatizacion y revision de codigo.
- Atencion al cliente automatizada en ingles: el modelo gestiona conversaciones multi-turno con contexto largo gracias a sus 131.072 tokens, manteniendo el historial completo de la interaccion.
- Analisis de documentos largos: con la ventana de 128K puede resumir, extraer informacion o responder preguntas sobre contratos, informes o articulos extensos en una sola pasada.
- Despliegue en entornos air-gapped o con requisitos de privacidad: la licencia MIT y el formato GGUF permiten ejecutar el modelo completamente en local en hardware de consumo, sin dependencia de servicios externos.
- Prototipado de agentes de razonamiento: el modo de pensamiento explicito y el soporte de herramientas lo hacen util como componente de agentes que descomponen tareas complejas en pasos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del repositorio GGUF describe el corpus de calibracion y las cuantizaciones, pero no incluye metricas de evaluacion (MMLU, HumanEval, GSM8K u otras). Para datos de rendimiento debe consultarse la model card del modelo base microsoft/Phi-4-mini-reasoning.

## Requisitos de hardware

- VRAM/RAM minima segun cuantizacion: Q4_K_M ~3,2 GB, Q5_K_M ~3,7 GB, Q6_K ~4,0 GB, Q8_0 ~5,0 GB.
- GPU de consumo: el modelo cabe en GPU con 6-8 GB de VRAM (RTX 3060, RTX 4060, RTX 4070 y superiores); Q4_K_M puede ejecutarse incluso en GPUs de 4 GB con margen ajustado.
- GPU de datacenter: A100, H100 y similares no son necesarias para este tamano; el modelo se ejecuta con holgura en cualquier GPU profesional.
- Despliegue en CPU: viable con llama.cpp u Ollama en equipos con 8-16 GB de RAM, con latencia mayor que en GPU.
- Opciones de despliegue: llama.cpp (`llama serve -hf ggufvault/Phi-4-mini-reasoning-GGUF:Q4_K_M -ngl 99 -fa auto --jinja`), Ollama, LM Studio, Jan y Open WebUI.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen del hardware, la cuantizacion y la longitud de contexto activa (el contexto de 128K incrementa el consumo de memoria KV cache).
- Tamano total del repo en el Hub: 13,0 GB (incluye todas las cuantizaciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Phi-4-mini-reasoning-GGUF (este) | 3,84B | 131.072 | MIT | GGUF | Cuantizaciones Q8_0 a Q4_K_M, solo ingles |
| microsoft/Phi-4-mini-reasoning | 3,84B | 131.072 | MIT | safetensors | Modelo base sin cuantizar |
| ggufvault/Phi-4-mini-reasoning-i1-GGUF | 3,84B | 131.072 | MIT | GGUF | Misma base con cuantizaciones iMatrix (IQ4_NL, IQ4_XS, IQ3_M) |
| Otros modelos de ~3-4B con GGUF | no disponible | no disponible | no disponible | GGUF | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- Idioma: el modelo solo soporta ingles segun la model card; su rendimiento en castellano u otros idiomas no esta garantizado.
- Riesgo de alucinacion: como todo modelo de lenguaje, puede generar contenido factualmente incorrecto, especialmente en razonamiento matematico o de codigo con problemas ambiguos.
- Sesgos: no se documentan analisis de sesgos en la informacion disponible; el corpus de calibracion (OpenHermes, GSM8K, code instructions) puede introducir sesgos de dominio.
- Contexto largo: aunque soporta 131.072 tokens, el uso de contextos muy largos incrementa el consumo de memoria KV cache y reduce el throughput; no hay datos publicados de rendimiento con contexto extendido.
- Licencia MIT: permite uso comercial sin restricciones significativas, pero se recomienda verificar la licencia del modelo base y los terminos de los datasets de calibracion.
- Cuantizacion: las cuantizaciones Q4_K_M y Q5_K_M pueden degradar ligeramente la precision en tareas de razonamiento complejo respecto a Q8_0 o BF16; para maxima fidelidad se recomienda Q8_0.
- Repositorio de terceros: el autor es ggufvault, no Microsoft; la calidad de las cuantizaciones depende de su proceso y no esta respaldada oficialmente por el creador del modelo base.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Phi-4-mini-reasoning-GGUF
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-reasoning
- Variante con cuantizaciones iMatrix: https://huggingface.co/ggufvault/Phi-4-mini-reasoning-i1-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Descarga directa Q4_K_M: https://huggingface.co/ggufvault/Phi-4-mini-reasoning-GGUF/resolve/main/Phi-4-mini-reasoning-Q4_K_M.gguf

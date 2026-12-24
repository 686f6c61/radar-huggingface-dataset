# AjelixAI/prelude-9b-agent-GGUF

## Resumen

Prelude-9B-Agent-GGUF es la distribucion cuantizada en formato GGUF del modelo AjelixAI/prelude-9b-agent, desarrollado por AjelixAI. Se trata de un modelo de lenguaje de 9.093.567.488 parametros orientado a agentes, razonamiento y tool calling, construido sobre la arquitectura Qwen3 segun las etiquetas de la model card. Su proposito es ofrecer un modelo de ~9B con ventana de contexto de 64K que pueda ejecutarse en hardware de consumo mediante llama.cpp, Ollama o LM Studio.

La relevancia de esta publicacion (version v1.1 / revision 2312) radica en el parcheo de metadatos del tokenizer y de la plantilla de chat: los archivos incorporan una plantilla multi-turno corregida para llama.cpp (sin `<bos>` redundante) y metadatos de tokenizer adaptados para que las etiquetas think y tool_call funcionen de forma nativa en llama.cpp, Ollama y LM Studio en UTF-8. Esto elimina ajustes manuales que habitualmente son necesarios al portar modelos de razonamiento a motores GGUF.

El modelo base es Apache 2.0, soporta solo ingles de forma declarada y ha recibido 1.814 descargas y 2 likes en el repositorio. El repo GGUF ocupa 91,3 GB debido a la multiplicidad de archivos y revisiones, aunque cada cuantizacion individual pesa entre 5,3 GB y 9,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (segun tag `qwen3` de la model card) |
| Parametros totales | 9.093.567.488 (9,09B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 64K tokens (segun la model card del repo GGUF y el benchmark RULER 8K-60K) |
| Tipos de cuantizacion | Q4_K_M, Q6_K, Q8_0 |
| Idiomas soportados | Ingles (declarado: `en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |
| Modelo base | AjelixAI/prelude-9b-agent |
| Pipeline | text-generation |
| Version | v1.1 / revision 2312 en `main`; v1.0 preservada en tag `v1.0` |
| Tamano de archivos | Q4_K_M: 5,3 GB; Q6_K: 7,0 GB; Q8_0: 9,1 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3, tal como indica la etiqueta de la model card y el codigo de ejemplo (`--reasoning-format deepseek`). No se dispone de informacion detallada en la documentacion proporcionada sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. El modelo base de referencia tiene version BF16 y soporta modo de razonamiento controlable mediante `enable_thinking=True/False`.

La innovacion tecnica destacable de esta version GGUF no esta en el modelo en si, sino en el proceso de cuantizacion y ajuste de metadatos: todos los archivos embeben una plantilla de chat multi-turno de llama.cpp corregida (sin doble `<bos>`) y un tokenizer parcheado, en el que los 256 tokens `<0x00>..<0xFF>` se marcan como `BYTE` y las etiquetas think y tool_call (`<think>`, `</think>`, `<tool_call>`, `</tool_call>`, `<tool_response>`, `</tool_response>`) se marcan como `USER_DEFINED`. Esto garantiza que los motores de inferencia locales detecten correctamente los bloques de razonamiento y llamadas a herramientas sin configuracion adicional.

## Capacidades

- Generacion de texto en ingles con razonamiento explicito en bloques think, activable o desactivable mediante `enable_thinking`.
- Soporte de tool calling y function calling, con etiquetas dedicadas para llamadas y respuestas.
- Modo de razonamiento (thinking) configurable; la model card advierte de que con `temperature=0.0` pueden producirse bucles de pensamiento.
- Capacidades agenticas y de razonamiento multi-paso, reflejadas en los buenos resultados de BFCL v3 Live Multiple (94,0%).
- Razonamiento matematico y cuantitativo: 79,6% en MATH-500 y 23,3% en AIME 2024 (v1.1 BF16).
- Capacidades de codigo evaluadas en LiveCodeBench v5+v6 (30,4% en v1.1 BF16).
- Razonamiento cientifico evaluado en GPQA Diamond (39,9% en v1.1 BF16).
- Ventana de contexto extendida de 64K tokens, con buen rendimiento en RULER 8K-60K (91,67%) y NIAH 64K (100%).
- Multilingue: no soportado de forma declarada; solo se lista ingles.

## Casos de uso

- Agentes locales de desarrollo: el modelo puede ejecutarse en un portatil con GPU de 8 GB (cuantizacion Q4_K_M) y usarse como asistente de codigo con tool calling nativo sobre el editor, gracias a la plantilla de chat parcheada para llama.cpp.
- Automatizacion de flujos de trabajo con herramientas: la buena puntuacion en BFCL v3 Live Multiple (94,0%) lo hace adecuado para orquestar funciones a traves de APIs en pipelines de agentes multi-paso.
- Analisis de documentos largos: los 64K tokens de contexto permiten cargar contratos, informes o repositorios completos y hacer preguntas sobre ellos; el rendimiento de 100% en NIAH a 64K indica que recupera informacion enterrada incluso en los extremos de la ventana.
- Razonamiento matematico asistido: en entornos donde la resolver de problemas cuantitativos es el objetivo, con modo thinking activado y samplig recomendado (temp 0,6, top_p 0,95), el modelo alcanza 79,6% en MATH-500.
- Integracion en local con Ollama y LM Studio: gracias a los metadatos corregidos, el modelo funciona sin ajustes manuales de plantilla en aplicaciones de escritorio, lo que reduce el coste de integracion para desarrolladores individuales.
- Servidor de inferencia privado con llama-server: el ejemplo oficial (`llama-server -hf ... --ctx-size 32768 --jinja --reasoning-format deepseek`) permite desplegar un endpoint local compatible con OpenAI para equipos que no quieren enviar datos a la nube.
- Evaluacion comparativa de modelos de razonamiento en tamano 9B: investigadores pueden reproducir benchmarks locales (MATH-500, AIME, GPQA) con la cuantizacion Q8_0, que conserva casi la fidelidad de BF16.

## Benchmarks y rendimiento

Resultados publicados en la model card del modelo base (AjelixAI/prelude-9b-agent, version v1.1 BF16). La model card del repo GGUF referencia estas cifras; no incluye resultados especificos de las cuantizaciones GGUF.

| Benchmark | v1.1 BF16 | v1.0 BF16 |
|---|---:|---:|
| MATH-500 | 79,6% | 77,0% |
| AIME 2024 | 23,3% | 20,0% |
| GPQA Diamond | 39,9% | 29,8% |
| LiveCodeBench v5+v6 | 30,4% | 25,7% |
| BFCL v3 Live Multiple | 94,0% | no disponible |
| RULER 8K-60K | 91,67% | no disponible |
| NIAH 64K | 100% | no disponible |
| MMLU (5-shot) | 70,40% | no disponible |

No se han publicado en la informacion disponible resultados de benchmarks medidos especificamente sobre los archivos GGUF (Q4_K_M, Q6_K, Q8_0). Las cifras anteriores corresponden al modelo base en BF16.

## Requisitos de hardware

- VRAM estimada: entre 5,3 GB (Q4_K_M) y 9,1 GB (Q8_0) solo para los pesos; sumando la KV cache para 32K-64K de contexto hay que anadir 2-4 GB adicionales dependiendo del motor y de la precision.
- Segun la propia model card:
  - Q4_K_M (5,3 GB): recomendado para GPU de 8 GB / Apple Silicon de 16 GB.
  - Q6_K (7,0 GB): recomendado para GPU de 12 GB / Apple Silicon de 16 GB.
  - Q8_0 (9,1 GB): recomendado para GPU de 16 GB+ / Apple Silicon de 24 GB+ (proximidad al BF16).
- Cabe en GPU de consumo tipo RTX 3060 12 GB, RTX 4060 Ti 16 GB y RTX 4090 (con cualquier cuantizacion y contexto extendido). En Apple Silicon funciona desde 16 GB (Q4_K_M, Q6_K) hasta 24 GB+ (Q8_0).
- Opciones de despliegue: llama.cpp (`llama-server`), Ollama y LM Studio (mencionados explicitamente en la model card); no se mencionan vLLM ni TGI para la version GGUF.
- Parametros de muestreo recomendados por el autor para razonamiento: `temp=0.6, top_p=0.95, top_k=20, presence_penalty=0.3`. Aviso: no usar `temperature=0.0` (greedy) para evitar bucles de razonamiento.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos comparativos frente a modelos competidores como Qwen2.5-7B, Llama 3.1-8B o Mistral-7B. Se puede mencionar que:

- La arquitectura Qwen3 y la licencia Apache 2.0 lo situan en la misma categoria que Qwen3-8B (Apache 2.0, ventana extendida), pero no hay comparativa publicada en la documentacion.
- El rendimiento en BFCL v3 (94,0%) y NIAH 64K (100%) son cifras que pueden compararse con modelos similares si el lector dispone de sus resultados; no se incluyen en la fuente.

No disponible comparativa detallada con alternativas.

## Limitaciones y advertencias

- Multilingue limitado: solo ingles declarado; no garantiza comportamiento en castellano ni en otros idiomas.
- Bucles de razonamiento: la model card advierte de que `temperature=0.0` en modo thinking induce bucles, por lo que hay que usar sampling no trivial.
- Fidelidad reducida en cuantizaciones: Q4_K_M y Q6_K pueden perder puntos en benchmarks frente a Q8_0 y BF16; no hay evaluaciones publicadas de los GGUF para verificar el impacto.
- Riesgo de alucinacion: como todo LLM de 9B sin datos de mitigacion especificos, existe; no se documentan tecnicas adicionales de calibracion.
- Sesgos: no se documenta ningun analisis de sesgos en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base (tambien Apache 2.0) y las dependencias de la arquitectura Qwen3.
- El repo presenta 91,3 GB de tamano total, lo que puede suponer un coste de descarga importante si se clona sin filtrar archivos q4/q6/q8.
- Las marcas de tool calling requieren que el cliente respete las etiquetas `<tool_call>`, `<tool_response>` y, en general, la convencion Qwen3; integraciones con clientes genericos pueden necesitar ajustes.

## Enlaces

- Repositorio GGUF: https://huggingface.co/AjelixAI/prelude-9b-agent-GGUF
- Modelo base (BF16): https://huggingface.co/AjelixAI/prelude-9b-agent
- Web del autor: https://ajelix.com
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada.

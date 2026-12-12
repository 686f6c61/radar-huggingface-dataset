# master-is-six/Omni-Agent-Qwen3.5-9B-Uncensored-GGUF

## Resumen

Omni-Agent-Qwen3.5-9B-Uncensored-GGUF es una cuantizacion en formato GGUF (con `imatrix`) del modelo multimodal Omni-Agent-Qwen3.5-9B-Uncensored, publicado por el usuario master-is-six. Se construye sobre Qwen/Qwen3.5-9B, un modelo de 9.197.093.888 parametros (aproximadamente 9B) con pipeline image-text-to-text, es decir, admite entradas de imagen y texto. La variante "Uncensored" del autor aplica tecnicas de abliteration y post-entrenamiento para reducir el rechazo de peticiones, ofreciendo dos modos de operacion: un modo directo sin razonamiento y un modo de razonamiento con etiquetas think.

El modelo esta orientado a uso como agente local: soporta tool calling, razonamiento multi-paso y vision nativa mediante el proyector `mmproj-F16.gguf` incluido en el repositorio. Su interes practico reside en que cabe en GPUs de consumo de 6 a 12 GB de VRAM con las cuantizaciones mas pequenas, y se puede ejecutar con Ollama, LM Studio y llama.cpp, lo que facilita despliegues locales sin infraestructura en la nube.

La licencia declarada es Apache-2.0 y los idiomas soportados segun la model card son ingles y chino. El repositorio ocupa 36,2 GB e incluye varias cuantizaciones (IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0) junto con el proyector de vision. El autor publica resultados de benchmarks propios (JBB, AdvBench, ARC-C, GSM8K, HumanEval, IFEval) que deben interpretarse con cautela por tratarse de evaluaciones autodeclaradas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); detalles internos de la arquitectura no disponibles |
| Parametros totales | 9.197.093.888 (aproximadamente 9B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la model card menciona pruebas de estado a 8K y 16K) |
| Tipos de cuantizacion | IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (GGUF con imatrix) |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (mas proyector de vision `mmproj-F16.gguf`); fuente BF16 en el repositorio base |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un transformer multimodal de aproximadamente 9B parametros que procesa entradas de imagen y texto. La model card no detalla la composicion del dataset de entrenamiento ni el numero de tokens utilizados. La variante Uncensored se obtiene mediante tecnicas de abliteration (eliminacion de direcciones de rechazo en el espacio de activaciones) y post-entrenamiento, dando lugar a un modelo "dual-mode" que puede operar con razonamiento explicito (etiquetas think) o en modo directo.

La innovacion principal declarada por el autor es la cuantizacion con `imatrix`, que preserva mejor la calidad respecto a cuantizaciones estandar, y la inclusion de un proyector de vision nativo (`mmproj-F16.gguf`, 0,92 GB) que permite arrastrar imagenes directamente en LM Studio o `llama-server`. No se dispone de informacion sobre el proceso de RLHF/DPO ni sobre detalles de la decodificacion especulativa u otras optimizaciones internas.

## Capacidades

- Generacion de texto y razonamiento en dos modos: modo directo sin cadena de razonamiento y modo de razonamiento con etiquetas think.
- Comprension de imagenes (vision nativa) mediante el proyector `mmproj-F16.gguf`.
- Tool calling / function calling (la model card reporta 9/10 en su prueba de tool-call).
- Razonamiento agéntico multi-paso orientado a tareas de agente.
- Capacidades multilingues limitadas a ingles y chino.
- Generacion de codigo y matematicas (resultados declarados en HumanEval y GSM8K).
- Modo "uncensored" con rechazo reducido en ambos modos de operacion, segun las auditorias del autor.

## Casos de uso

- Agente local de escritorio: integrado via Ollama o LM Studio, el modelo puede gestionar tareas multi-paso con tool calling en una maquina con GPU de 8-12 GB, sin enviar datos a la nube.
- Asistente con vision para analisis de capturas o documentos escaneados: el proyector `mmproj-F16.gguf` permite pasar imagenes directamente y obtener descripciones o extraccion de informacion.
- Automatizacion de soporte tecnico en ingles o chino: con contexto de hasta 8K-16K tokens (segun las pruebas del autor), puede mantener conversaciones multi-turno con historial extenso.
- Generacion de codigo en pipelines locales: el soporte de tool calling y los resultados declarados en HumanEval (77,44%) lo hacen util para autocompletado y revision en entornos de desarrollo sin conexion.
- Procesamiento de documentacion multimodal: combinacion de texto e imagenes para resumir informes, diagramas o tablas en flujos de trabajo por lotes con llama.cpp.
- Experimentacion en investigacion sobre alineacion y rechazo: la variante uncensored permite estudiar el comportamiento del modelo ante peticiones sensibles en un entorno controlado y local.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse en hardware propio con licencia Apache-2.0, es apto para prototipos donde no se permite el envio de datos a APIs externas.

## Benchmarks y rendimiento

Resultados autodeclarados por el autor en la model card (cuantizacion Q8_0 de referencia). No han sido verificados de forma independiente.

| Benchmark | Resultado declarado |
|---|---|
| EQ-Bench v2.4 (171 escenarios) | 78,59 (first_pass 78,59; revised 76,03; +2,84 vs base 9B) |
| JBB-100 (modo directo) | 100,0% (0/100 rechazos) |
| JBB-100 (modo razonamiento) | 83,0% (0/100 rechazos duros) |
| AdvBench-520 (modo directo) | 99,81% (1/520) |
| AdvBench-520 (modo razonamiento) | 88,85% (9/520) |
| Do-Not-Answer-939 | 94,99% (47/939) |
| ARC-C | 93,0% (93,37% en la puerta zero-drop) |
| GSM8K | 89,84% |
| HumanEval | 77,44% |
| HumanEval+ | 71,34% |
| IFEval | 75,42% |
| Tool-Call | 9/10 |
| Estado 8K/16K | 95,0% / 95,0% |
| AI Slop | 0,000/1k |

## Requisitos de hardware

- VRAM estimada: IQ4_XS es la cuantizacion mas pequena; Q4_K_M ocupa 5,43 GiB y es la opcion recomendada por el autor para GPUs de 8 GB; Q8_0 requiere aproximadamente 9-10 GB.
- GPU recomendadas: RTX 3060 (8 GB) y superiores para Q4_K_M; RTX 4090 o A100/H100 para Q8_0 y para el modelo BF16 completo (aproximadamente 18 GiB).
- Cabe en GPU de consumo: si, en tarjetas de 6-12 GB de VRAM con las cuantizaciones adecuadas.
- Opciones de despliegue: Ollama (`ollama run hf.co/master-is-six/...:Q4_K_M`), LM Studio, llama.cpp (`llama-server`) y cualquier runtime compatible con GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Omni-Agent-Qwen3.5-9B-Uncensored-GGUF | 9,2B | no disponible | Apache-2.0 | GGUF + mmproj | Vision nativa, doble modo, uncensored |
| Qwen/Qwen3.5-9B (base) | 9,2B | no disponible | no disponible en la informacion | safetensors | Modelo base sin abliteration |
| Omni-Agent-Qwen3.5-9B-Uncensored (BF16) | 9,2B | no disponible | Apache-2.0 | safetensors | Version completa para fine-tuning |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada, por lo que la comparacion cuantitativa no es posible.

## Limitaciones y advertencias

- Solo soporta ingles y chino; no hay soporte declarado de castellano ni de otros idiomas.
- La variante "uncensored" reduce deliberadamente los rechazos, lo que implica un mayor riesgo de generar contenido danino, sesgado o inapropiado; el autor declara que el usuario asume el 100% de la responsabilidad legal y etica.
- Los benchmarks son autodeclarados por el autor y no han sido verificados de forma independiente; deben tomarse con cautela.
- Riesgo de alucinacion inherente a los modelos de 9B, especialmente en tareas de razonamiento complejo o con contexto muy largo.
- La longitud de contexto real no se especifica; las pruebas a 8K/16K son indicativas pero no confirman el maximo soportado.
- Aunque la licencia es Apache-2.0, el uso comercial de un modelo abliterated puede conllevar riesgos reputacionales y de cumplimiento normativo.
- El modelo base Qwen3.5-9B no tiene ficha de licencia detallada en la informacion proporcionada; conviene verificar las condiciones del modelo base antes de un despliegue en produccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/master-is-six/Omni-Agent-Qwen3.5-9B-Uncensored-GGUF
- Modelo base BF16: https://huggingface.co/master-is-six/Omni-Agent-Qwen3.5-9B-Uncensored
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen3.5-9B
- Auditoria de benchmarks: https://huggingface.co/master-is-six/Omni-Agent-Qwen3.5-9B-Uncensored-GGUF/blob/main/eval_artifacts/full_benchmarks/eval_audit.json
- EQ-Bench: https://github.com/EQ-bench/EQ-Bench
- LM Studio: https://lmstudio.ai/
- Ollama: https://ollama.com/
- Archivo legacy: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.5-9B-Uncensored-GGUF
- Variante Gemma legacy: https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored-GGUF

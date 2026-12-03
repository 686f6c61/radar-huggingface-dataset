# maternion/MiniCPM5-15B-A2.5B-GGUF

## Resumen

MiniCPM5-15B-A2.5B es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) disperso desarrollado por OpenBMB dentro de la familia MiniCPM5, disenado especificamente para agentes que se ejecutan en dispositivo (on-device agents). Cuenta con 15.002.556.640 parametros totales y activa aproximadamente 2.500 millones por token, lo que le permite ofrecer inferencia local eficiente en telefonos y PCs manteniendo capacidades de nivel agente general y de codigo. Esta ficha describe la version cuantizada en GGUF publicada por el usuario maternion, que reproduce y amplia las cuantizaciones oficiales para su uso con llama.cpp.

El modelo se posiciona como la propuesta de mayor densidad de capacidad por debajo de 20B de parametros totales, superando en rendimiento agregado a Qwen3.6-35B-A3B con menos de la mitad de parametros totales. Destaca por su entrenamiento orientado a prefetch de expertos (LES 1.0 con prefetch-routing nativo), que mejora la precision de prediccion de expertos en torno a un 11% y habilita velocidades de decodificacion de 52 tokens/s en un iPhone 18 Pro Max sin restriccion de memoria, y de 30 tokens/s con unos 3 GB de uso de memoria.

La relevancia actual del modelo radica en su enfoque hacia la privacidad y el despliegue local: al ejecutarse en dispositivo, mantiene los datos del usuario fuera de la nube. Ademas, reporta capacidades de razonamiento matematico de nivel medalla de oro, con una certificacion oficial en la Olimpiada Matematica China (CMO 2026) de 123 sobre 126 y una puntuacion de 32 en la IMO 2026, por encima del corte de oro de 29. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) disperso, familia MiniCPM5 |
| Parametros totales | 15.002.556.640 (aprox. 15B) |
| Parametros activos | aprox. 2.5B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q3_K_M |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La arquitectura es un transformer de tipo Mixture-of-Experts disperso, con unos 15B de parametros totales y aproximadamente 2.5B activos por token. El modelo base es openbmb/MiniCPM5-15B-A2.5B, y la innovacion tecnica mas destacada es el entrenamiento nativo de prefetch-routing, construido sobre LES 1.0, que mejora la precision de prediccion de expertos en un promedio de aproximadamente un 11%. Este mecanismo permite precargar los expertos necesarios antes de que se requieran, lo que resulta critico para la inferencia en dispositivo con memoria limitada.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplicaron tecnicas de RLHF o DPO. La model card enlaza al informe tecnico de MiniCPM (arXiv:2506.07900) y a una referencia adicional (arXiv:2602.09003) para obtener mas detalles. La version descrita aqui es una cuantizacion independiente realizada con llama-quantize estandar a partir del GGUF BF16 oficial, sin imatrix ni conjunto de calibracion.

## Capacidades

- Generacion de texto y razonamiento general de nivel agente.
- Capacidades de agente de codigo (coding-agent) y de agente de trabajo general (work-agent).
- Compatibilidad con arneses de agente como Codex, Claude Code, DeepSeek Harness y WorkBuddy.
- Razonamiento matematico de alto nivel: certificacion de medalla de oro en CMO 2026 (123/126) y puntuacion de 32 en IMO 2026, por encima del corte de oro de 29.
- Inferencia local en dispositivo con velocidades de decodificacion de 52 tokens/s sin restriccion de memoria y 30 tokens/s con unos 3 GB de uso de memoria en iPhone 18 Pro Max.
- Capacidad de ejecucion con cuantizaciones de 3 a 8 bits segun el equilibrio entre calidad y memoria.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo de razonamiento extendido (thinking mode): no disponible en la informacion proporcionada.

## Casos de uso

- Agentes de codigo en local: el modelo puede integrarse en arneses como Codex o Claude Code para asistir en tareas de programacion directamente en el portatil del desarrollador, manteniendo el codigo y los datos del proyecto fuera de servicios en la nube gracias a su ejecucion on-device.
- Asistentes personales en telefono: con cuantizaciones Q4_K_M (9.12 GB) o Q3_K_M (7.23 GB) y el modo de bajo consumo de memoria (unos 3 GB con 30 tokens/s), puede ejecutar conversaciones y tareas de agente en un movil de gama alta sin conexion.
- Razonamiento matematico asistido: su rendimiento de nivel olimpiada permite usarlo como tutor o verificador de demostraciones y problemas de competicion, con capacidad de razonamiento multi-paso.
- Procesamiento de documentos privados en PC: al ejecutarse con llama.cpp en local, puede resumir, extraer y clasificar documentacion sensible sin enviar datos a terceros, usando cuantizaciones Q5_K_M o Q6_K para mayor fidelidad.
- Automatizacion de flujos de trabajo de agente: su compatibilidad con arneses de agente y su capacidad de trabajo general permiten orquestar tareas multi-paso como busqueda, edicion de ficheros y ejecucion de comandos en entornos controlados.
- Prototipado y evaluacion de modelos MoE: investigadores pueden desplegar las distintas cuantizaciones (de Q3_K_M a Q8_0) para medir el impacto de la cuantizacion en calidad y latencia sobre hardware de consumo, sin necesidad de GPUs de datacenter.
- Despliegue en entornos con requisitos de privacidad: sectores como sanidad, legal o finanzas pueden usar el modelo en estaciones de trabajo locales donde la normativa impide el envio de datos a la nube.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| AA-Index | 11 | Primero entre modelos de menos de 20B |
| CMO 2026 (Olimpiada Matematica China) | 123 / 126 | Certificacion oficial de medalla de oro |
| IMO 2026 (autoevaluacion) | 32 | Por encima del corte de oro de 29 |
| Decodificacion en iPhone 18 Pro Max (sin restriccion de memoria) | 52 tokens/s | Inferencia on-device |
| Decodificacion en iPhone 18 Pro Max (unos 3 GB de memoria) | 30 tokens/s | Inferencia on-device |
| Mejora de precision de prefetch de expertos | aprox. +11% | Frente a LES 1.0 |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estandar.

## Requisitos de hardware

- VRAM/RAM estimada segun cuantizacion: Q3_K_M 7.23 GB, Q4_K_M 9.12 GB, Q5_K_M 10.68 GB, Q6_K 12.34 GB, Q8_0 15.97 GB, BF16 30.03 GB.
- GPU recomendadas: no disponible de forma explicita; para las cuantizaciones menores cabe en GPUs de consumo con 12-16 GB de VRAM (por ejemplo, RTX 4070 Ti, RTX 4080, RTX 4090). Las cuantizaciones Q6_K y Q8_0 requieren 16 GB o mas; BF16 requiere alrededor de 30 GB, lo que apunta a A100 40 GB, H100 o configuraciones multi-GPU.
- Cabe en GPU de consumo: si, con Q4_K_M y Q3_K_M en tarjetas de 12 GB o mas; Q5_K_M en 16 GB.
- Opciones de despliegue: llama.cpp (llama-cli y llama-server), y por compatibilidad de formato GGUF tambien Ollama y otros runners basados en llama.cpp. vLLM y TGI no estan confirmados para este formato en la informacion disponible.
- Latencia y throughput: 52 tokens/s en iPhone 18 Pro Max sin restriccion de memoria y 30 tokens/s con unos 3 GB; no se proporcionan cifras para GPU.
- Requisito de build: cualquier version reciente de llama.cpp con soporte GGUF estandar; no se necesitan tensores de escala externos ni builds especificos.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B | aprox. 15B | aprox. 2.5B | no disponible | AA-Index 11; oro CMO 2026; 32 en IMO 2026 | Apache 2.0 | GGUF en HF |
| Qwen3.6-35B-A3B | aprox. 35B | aprox. 3B | no disponible | Superado por MiniCPM5 en capacidad global segun la model card | no disponible | no disponible |
| Qwen3.5-35B-A3B | aprox. 35B | aprox. 3B | no disponible | Incluido en el radar comparativo de la model card | no disponible | no disponible |
| Gemma-4-26B-A4B-it | aprox. 26B | aprox. 4B | no disponible | Incluido en el radar comparativo de la model card | no disponible | no disponible |

La comparativa se basa en los modelos citados en la model card del autor; no se dispone de cifras detalladas por benchmark para las alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion es independiente y no oficial: no esta afiliada ni respaldada por OpenBMB.
- Las cuantizaciones Q5_K_M, Q4_K_M y Q3_K_M son mezclas estandar sin imatrix ni conjunto de calibracion, por lo que puede haber perdida de calidad respecto al BF16, especialmente en Q3_K_M.
- Los sesgos conocidos del modelo no se detallan en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; como todo modelo generativo, puede producir contenido incorrecto, especialmente en tareas de agente con datos externos.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no estan disponibles en la informacion proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse el cumplimiento de las condiciones del modelo base.
- El rendimiento on-device reportado se ha medido en un iPhone 18 Pro Max; en hardware inferior las velocidades de decodificacion pueden ser considerablemente menores.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, por lo que la validacion comunitaria es practicamente inexistente.
- Para produccion conviene validar la calidad de cada cuantizacion frente al BF16 en las tareas concretas antes de desplegar.

## Enlaces

- Repositorio GGUF: https://huggingface.co/maternion/MiniCPM5-15B-A2.5B-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- GGUF oficial: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B-GGUF
- Demo online: https://huggingface.co/spaces/openbmb/MiniCPM5-15B-A2.5B-Demo
- Informe tecnico MiniCPM: https://arxiv.org/pdf/2506.07900
- Referencia adicional: https://arxiv.org/abs/2602.09003
- Repositorio GitHub: https://github.com/OpenBMB/MiniCPM
- Wiki MiniCPM (chino): https://modelbest.feishu.cn/wiki/UtWxwcERfiRIpIkBOjuc3h9tn1D
- UltraData: https://openbmb.cn/ultradata/
- llama.cpp: https://github.com/ggml-org/llama.cpp

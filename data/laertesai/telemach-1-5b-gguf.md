# LaertesAI/Telemach-1.5B-GGUF

## Resumen

Telemach-1.5B-GGUF es el repositorio de cuantizaciones oficiales en formato GGUF del modelo LaertesAI/Telemach-1.5B, un modelo de generacion de codigo de 1.543.714.304 parametros desarrollado por LaertesAI y afinado con tecnicas de RLVR (RL con verificacion de recompensa) y GRPO. El modelo se presenta como un "trabajador local de codigo" orientado a ejecutarse en hardware de consumo con llama.cpp, Ollama y LM Studio, reduciendo de forma notable el uso de tokens en la nube.

La ficha original describe el modelo como derivado de Qwen2.5-Coder-1.5B y cuantizado oficialmente por el propio autor para su uso con el harness de agentes Penelope, escrito en Rust. El repositorio incluye cuatro cuantizaciones (F16, Q8_0, Q6_K y Q4_K_M) cuyo tamano en disco va de 2,88 GB a 940 MB.

Su relevancia actual radica en la combinacion de tamano minimo, licencia Apache 2.0 permisiva y soporte nativo de flujos de agente y generacion de codigo local, lo que permite desplegar un worker de codigo autonomo en maquinas sin GPU de datacenter.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2.5-Coder-1.5B) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q4_K_M |
| Idiomas soportados | ingles (en), aleman (de) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el repositorio base BF16) |

Tamano de cada cuantizacion disponible:

| Archivo | Cuantizacion | Tamano |
|---|---|---:|
| Telemach-1.5B-F16.gguf | F16 | 2,88 GB |
| Telemach-1.5B-Q8_0.gguf | Q8_0 | 1,53 GB |
| Telemach-1.5B-Q6_K.gguf | Q6_K | 1,19 GB |
| Telemach-1.5B-Q4_K_M.gguf | Q4_K_M | 940 MB |

## Arquitectura y entrenamiento

La model card del repositorio de cuantizaciones identifica como base del modelo a Qwen2.5-Coder-1.5B, por lo que la arquitectura subyacente es un transformer decoder-only de tipo Qwen2, con 1.543.714.304 parametros segun los metadatos del Hub. Esta ficha cubre la version GGUF, que no anade cambios arquitectonicos respecto al original en BF16: solo aplica compresion de pesos mediante el formato de cuantizacion de llama.cpp.

Segun la descripcion del autor, el afinado se realizo mediante RLVR y GRPO (Group Relative Policy Optimization) sobre el modelo base, un esquema de aprendizaje por refuerzo con verificacion automatica de recompensa orientado a tareas de codigo. El repositorio forma parte de un ecosistema compuesto por tres modelos (Nostos 0.6B, Telemach 1.5B y Telemach 7B) y por el harness de agentes Penelope, implementado en Rust. No se han publicado en la informacion disponible datos sobre volumen de tokens de entrenamiento, composicion del dataset, uso de RLHF o DPO, ni innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto y codigo: modelo orientado a tareas de programacion, con la etiqueta code-generation y coding en la model card.
- Soporte de agentes: el repositorio menciona agent-harness y el harness de agentes Penelope, lo que indica integracion con flujos de agente y ejecucion multi-paso.
- Tool calling: la existencia de una demo de tool calling en el ecosistema LaertesAI y la etiqueta endpoints_compatible sugieren soporte de llamada a herramientas, aunque la model card de la version GGUF no detalla el formato exacto.
- Multilingue: ingles y aleman segun los idiomas declarados.
- Modo conversacional: etiqueta conversational en los metadatos del Hub.
- Ejecucion local: compatible con llama.cpp, Ollama y LM Studio, lo que permite su uso sin conexion.

## Casos de uso

- Asistente de codigo local en el editor: el modelo puede generar autocompletado y explicaciones de fragmentos de codigo ejecutandose con la cuantizacion Q4_K_M (940 MB), lo que permite integrarlo en entornos de desarrollo sobre portatiles sin GPU dedicada.
- Worker de agente en pipelines de CI: gracias a la integracion con el harness Penelope en Rust, se puede usar como agente que resuelve tareas acotadas de refactorizacion o generacion de tests en un contenedor generico, con el aliciente de un consumo estimado de recursos de memoria inferior a 2 GB.
- Revisoria de codigo automatizada: el modelo puede consumir diffs y producir comentarios de revision, ejecutado con Q8_0 (1,53 GB) para preservar la mayor fidelidad respecto al BF16.
- Generacion de scripts de automatizacion: tareas de escritura de scripts de shell o Python de dominio acotado, donde el modelo se lanza mediante Ollama y la API de linea de comandos de llama.cpp.
- Chat de ayuda tecnica en aplicaciones de escritorio: el modelo puede sostener conversaciones multi-turno gracias a la etiqueta conversational y a su soporte de ingles y aleman.
- Evaluacion comparativa de codigo en entornos research locales: investigadores pueden desplegar F16 (2,88 GB) para reproducir experimentos de RLVR o comparar el efecto del afinado GRPO frente a Qwen2.5-Coder-1.5B sin necesidad de infraestructura en la nube.
- Pruebas de concepto de tool calling en llama.cpp: el modelo puede probarse como endpoint local con llamadas a funciones, aprovechando la etiqueta endpoints_compatible y el harness Penelope del ecosistema LaertesAI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card de este repositorio remite a la ficha del modelo base (LaertesAI/Telemach-1.5B) para obtener los benchmarks completos, pero dichos datos no estan incluidos en la informacion proporcionada. La unica cifra numerica que aparece en la descripcion es la referencia de marketing del modelo base a "-91,4% cloud tokens", sin detallar la metodologia ni el comparador empleado.

## Requisitos de hardware

- VRAM estimada en funcion de la cuantizacion: aproximadamente 2,9-3,5 GB con F16, 1,6-2,1 GB con Q8_0, 1,2-1,7 GB con Q6_K y 1,0-1,5 GB con Q4_K_M, considerando pesos y ventana de contexto adicional.
- Cabe en GPU de consumo: es compatible con tarjetas de 4 GB o superiores (por ejemplo, NVIDIA GTX 1650 o superiores); tambien puede ejecutarse en CPU exclusivamente, aunque la longitud de contexto disponible y el rendimiento efectivo no estan documentados en la model card.
- GPU recomendadas: no disponible, porque la ficha no publica metricas para modelos concretos (A100, H100, RTX 4090, etc.).
- Opciones de despliegue: llama.cpp (llama-cli), Ollama (ollama run hf.co/LaertesAI/Telemach-1.5B-GGUF:Q8_0), LM Studio (busqueda directa del repo) y el harness de agentes Penelope en Rust.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Telemach-1.5B-GGUF | 1,54 B | no disponible | en, de | Apache 2.0 | GGUF |
| Qwen2.5-Coder-1.5B | 1,5 B | no disponible | en, multilingue (segun la ficha oficial) | Apache 2.0 en su publicacion oficial | safetensors, GGUF |
| Nostos 0.6B (LaertesAI) | 0,6 B | no disponible | no disponible | no disponible | BF16, GGUF |
| Telemach 7B (LaertesAI) | 7 B (aproximado, no documentado) | no disponible | no disponible | no disponible | BF16, GGUF |

La comparativa tecnica con cifras de benchmarks no esta disponible en la informacion proporcionada. Telemach-1.5B comparte base con Qwen2.5-Coder-1.5B y se presenta como su variante afinada con RLVR/GRPO y empaquetada con el harness Penelope.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; por herencia de un modelo base de codigo en ingles, es esperable un sesgo hacia contenido tecnico en ese idioma, pero no hay evidencia publicada en esta ficha.
- Riesgo de alucinacion: con 1,54 B de parametros y orientado a generacion de codigo, el riesgo de producir APIs o llamadas inexistentes es relevante en el uso sin verificacion; el autor propone un esquema con verificacion automatica (RLVR) durante el entrenamiento, pero no detalla la tasa de error en produccion.
- Limitaciones de idioma: solo se declaran ingles y aleman; el resto de idiomas no estan soportados de forma oficial.
- Longitud de contexto: la model card no publica el valor, lo que supone una limitacion importante para planificar tareas de agente que requieran ventanas largas.
- Restricciones de licencia: licencia Apache 2.0, permisiva para uso comercial con las obligaciones habituales (mantener avisos de copyright y de licencia).
- Caveats de produccion: no se han publicado benchmarks, no hay datos de estabilidad ni de latencia; la integracion de tool calling no esta detallada en el repositorio, por lo que requiere validacion empirica en cada despliegue antes de llevarlo a produccion.

## Enlaces

- Repositorio Hugging Face (esta ficha): https://huggingface.co/LaertesAI/Telemach-1.5B-GGUF
- Modelo base BF16: https://huggingface.co/LaertesAI/Telemach-1.5B
- Harness Penelope (Rust): https://github.com/LaertesAI/Penelope
- Demo de tool calling en Hugging Face Spaces: https://huggingface.co/spaces/LaertesAI/Nostos-0.6B-Tool-Calling-Demo
- Nostos 0.6B BF16: https://huggingface.co/LaertesAI/Nostos-0.6B
- Nostos 0.6B GGUF: https://huggingface.co/LaertesAI/Nostos-0.6B-GGUF
- Telemach 7B BF16: https://huggingface.co/LaertesAI/Telemach-7B
- Telemach 7B GGUF: https://huggingface.co/LaertesAI/Telemach-7B-GGUF
- Imagen de portada del autor: https://huggingface.co/LaertesAI/Telemach-1.5B-GGUF/resolve/main/assets/telemach-1.5b-hero.png

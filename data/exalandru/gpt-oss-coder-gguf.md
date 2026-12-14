# exalandru/GPT-OSS-Coder-GGUF

## Resumen

GPT-OSS-Coder es un ajuste fino de openai/gpt-oss-120b orientado a mejorar el comportamiento como agente de programacion en tareas de ingenieria de software a nivel de repositorio. Lo publica el desarrollador independiente exalandru bajo licencia Apache 2.0, y se distribuye principalmente en formato GGUF cuantizado en MXFP4 para poder ejecutarse en llama.cpp, LM Studio y Ollama. El modelo base es un transformer de tipo Mixture of Experts con 116.829.156.672 parametros totales (aproximadamente 117 mil millones), y el repositorio ocupa 130,7 GB.

El problema que aborda es concreto: los agentes de codigo tienden a detenerse en el primer parche que parece plausible, emiten llamadas a herramientas que el harness rechaza, generan JSON malformado en los argumentos y cierran los turnos con resumenes vacios o truncados. Este ajuste busca corregir esos habitos mediante supervision sobre trayectorias reales de agentes que resolvieron efectivamente sus incidencias, no sobre intentos fallidos.

Es relevante ahora porque el ecosistema de agentes de codigo locales (Codex, Cline, OpenHands, SWE-agent) necesita modelos que respeten protocolos de herramientas y mantengan coherencia de razonamiento entre turnos. El autor acompana el modelo con un servidor propio de integracion nativa con Codex y un paquete de skills y reglas denominado Adversarial Agent Engineering.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), basado en openai/gpt-oss-120b |
| Parametros totales | 116.829.156.672 |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens en la invocacion de ejemplo de llama.cpp (`-c 32768`); maximo nativo del modelo base no disponible en la informacion |
| Tipos de cuantizacion | MXFP4 en los expertos MoE + atencion en bf16; el autor indica que la conversion reempaqueta los mismos bloques MXFP4 sin recuantizar |
| Idiomas soportados | ingles (etiqueta `language: en` en la model card); resto no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (principal); existe una version MLX para Apple Silicon |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del gpt-oss-120b de OpenAI: un transformer con capas de expertos mezclados, cuyos pesos de expertos se almacenan en MXFP4 y la atencion en bf16, lo que da un fichero GGUF de aproximadamente 63 GB. El ajuste fino se aplica como una actualizacion de bajo rango sobre las ultimas capas, consolidada despues en los pesos, con la intencion explicita de modificar el comportamiento sin sobrescribir el conocimiento previo del modelo base. El autor afirma que los pesos de los expertos del GGUF son identicos bit a bit a los de la release MLX con la que se entreno y evaluo.

El entrenamiento consistio en supervised fine-tuning sobre aproximadamente 10.000 pasos extraidos de sesiones reales de agentes de codigo: sesiones propias con modelos de referencia, trayectorias publicas de SWE-agent, OpenHands, SWE-smith y otras, filtrando unicamente las ejecuciones que resolvieron su incidencia. Cada ejemplo es un estado real de repositorio junto con la siguiente accion que tomo el agente exitoso, de modo que se aprende el bucle observar-editar-ejecutar-leer-corregir. No se menciona RLHF ni DPO en la informacion disponible. La validacion se hizo con benchmarks internos propios, no publicados, en los que segun el autor fallaron Qwen3.6, DeepSeek v4 Flash y otras variantes destiladas de gpt-oss, usando modelos de referencia para comprobar que las tareas eran resolubles.

## Capacidades

- Generacion de codigo y reparacion de errores en repositorios: rastrea el defecto real en lugar de parchear el primer sintoma visible.
- Comportamiento agentico multi-paso: inspecciona mas ficheros antes de editar, vuelve a ejecutar tests despues del cambio y revisa archivos cuando aparece evidencia nueva.
- Emision de llamadas a herramientas validas para el harness, con reduccion significativa de llamadas rechazadas y de argumentos JSON malformados segun el autor.
- Razonamiento sobre estado e invariantes entre componentes del sistema.
- Escritura de tests de regresion que fallan sobre el codigo sin corregir y pasan tras el arreglo.
- Iteracion mas alla de la primera suite en verde para detectar defectos acoplados.
- Respeto de las convenciones de cierre de cada harness: informe final en tareas de Codex, llamada `attempt_completion` en tareas de Cline.
- Soporte del template de chat Harmony mediante la flag `--jinja` de llama.cpp, que es el mecanismo por el que las declaraciones de herramientas llegan al modelo.
- Capacidades multilingues: no disponible; la model card solo declara ingles.

## Casos de uso

- Reparacion automatica de incidencias en repositorios: se integra en un bucle de agente que recibe el estado del repositorio y el informe de error, y el modelo alterna lecturas, ediciones y ejecuciones de tests hasta que la correccion se sostiene, aprovechando su tendencia a buscar la causa raiz.
- Integracion nativa con Codex en local: mediante el servidor Codex-GPT-OSS-Server del mismo autor, el modelo actua como backend local preservando el protocolo Responses, el manejo de Harmony y la continuidad de razonamiento entre turnos con herramientas.
- Agente de terminal en Cline u OpenHands: el modelo cierra las tareas con la convencion de cada harness y emite llamadas que el entorno puede ejecutar, lo que reduce los rechazos en bucles largos.
- Generacion de tests de regresion en pipelines de CI: el modelo escribe primero un test que reproduce el fallo y lo valida contra el arreglo, un flujo util para reforzar la cobertura antes de fusionar cambios.
- Refactorizacion guiada por evidencia: al razonar sobre invariantes entre componentes y revisar ficheros ante nueva informacion, encaja en tareas donde un cambio afecta a varios modulos acoplados.
- Auditoria de codigo en local con requisitos de privacidad: al ejecutarse en llama.cpp, LM Studio u Ollama sobre hardware propio, permite analizar repositorios sin enviar codigo a servicios externos.
- Laboratorio de investigacion en agentes: el autor pide explicitamente informes de fallo en bucles reales, por lo que sirve para estudiar modos de fallo de agentes de codigo con un modelo de pesos abiertos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor menciona unicamente benchmarks internos propios, sin cifras, y afirma que Qwen3.6, DeepSeek v4 Flash y otras variantes destiladas de gpt-oss fallaron esas pruebas.

## Requisitos de hardware

- VRAM/RAM estimada: aproximadamente 63 GB para los pesos GGUF en MXFP4, mas el espacio adicional para el contexto; el autor indica que funciona con unos 64 GB de RAM o VRAM mas contexto.
- GPU recomendadas: no disponible en la informacion; por el volumen de pesos, requiere aceleradores con al menos 64 GB de memoria o configuraciones con offload a memoria del sistema.
- GPU de consumo: no cabe en tarjetas de 24 GB o menos sin offload parcial a RAM, lo que degrada la latencia; no se detallan configuraciones probadas.
- Opciones de despliegue: llama.cpp con `llama-server -m GPT-OSS-Coder-MXFP4_MOE.gguf --jinja -c 32768`, LM Studio y Ollama (consumen el GGUF directamente), ademas de la release MLX para Apple Silicon y el servidor Codex-GPT-OSS-Server (actualmente solo Apple Silicon/MLX).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GPT-OSS-Coder (este) | 116,8 mil millones (MoE) | 32.768 en el ejemplo de llama.cpp | Ajuste fino para agentes de codigo sobre gpt-oss-120b | apache-2.0 | GGUF y MLX en Hugging Face |
| openai/gpt-oss-120b (base) | 116,8 mil millones (MoE) | no disponible | Modelo generalista de razonamiento | apache-2.0 | Pesos abiertos de OpenAI |
| Variantes destiladas de gpt-oss | no disponible | no disponible | Destilacion del modelo base | no disponible | no disponible |
| Qwen3.6 | no disponible | no disponible | Modelo generalista y de codigo | no disponible | no disponible |
| DeepSeek v4 Flash | no disponible | no disponible | Modelo generalista y de codigo | no disponible | no disponible |

Los tres ultimos se incluyen porque el autor los cita como referencia de comparacion en sus pruebas internas; no se dispone de datos de parametros, contexto ni rendimiento en la informacion proporcionada.

## Limitaciones y advertencias

- El ajuste esta entrenado y optimizado para Codex segun el autor; su comportamiento fuera de ese harness puede diferir.
- El modelo solo declara soporte de ingles en la model card; el rendimiento en castellano no esta documentado.
- La validacion se apoya en benchmarks internos no publicados, sin cifras verificables ni comparaciones reproducibles.
- Riesgo de alucinacion inherente a los modelos de lenguaje, agravado en contextos de repositorio donde el modelo puede asumir APIs o ficheros inexistentes.
- Sesgos conocidos: no disponible.
- El contexto practico documentado es de 32.768 tokens; repositorios grandes pueden requerir estrategias de recuperacion o troceado.
- El requisito de aproximadamente 64 GB de memoria limita el despliegue a estaciones de trabajo o servidores; no es viable en GPU de consumo sin offload.
- La integracion nativa con Codex solo esta disponible para Apple Silicon/MLX segun la model card; no hay version Linux/Windows anunciada.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y los datos de entrenamiento pueden arrastrar condiciones adicionales no detalladas.
- El autor solicita informes de fallo en bucles reales, lo que sugiere que el comportamiento en produccion aun se esta caracterizando.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/exalandru/GPT-OSS-Coder-GGUF
- Version MLX para Apple Silicon: https://huggingface.co/exalandru/GPT-OSS-Coder-MLX
- Modelo base: https://huggingface.co/openai/gpt-oss-120b
- Servidor Codex para GPT-OSS: https://github.com/exalandru/Codex-GPT-OSS-Server
- Pack Adversarial Agent Engineering: https://github.com/exalandru/Adversarial-Agent-Engineering
- Perfil del autor: https://github.com/exalandru

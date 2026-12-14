# ChiTako/llm-jp-4.1-8b-thinking-rl-v4

## Resumen

llm-jp-4.1-8b-thinking-rl-v4 es un ajuste fino mediante aprendizaje por refuerzo del modelo llm-jp-4.1-8b-thinking, desarrollado por el autor independiente ChiTako dentro del proyecto LLM-jp-4-RL. Parte de la rama Phase-2 SFT del modelo base y se entrena con RL de agentes multidominio (RL asincrono y OPD) sobre arneses reales de ejecucion de herramientas, tanto de operacion de terminal como de herramientas empresariales. El objetivo es reforzar las capacidades agenticas y de tool calling sin degradar el rendimiento en benchmarks generalistas.

El modelo mantiene la arquitectura LlamaForCausalLM del base, con 8.590.200.832 parametros (aproximadamente 8,6 mil millones), 32 capas y pesos en bfloat16 distribuidos en 9 shards de safetensors (~17 GB). Es un checkpoint intermedio de la fase de RL denso (denominado D* o val_ckpt/v4), no la version final: el autor anuncia pasos posteriores de RL especializado en ciberseguridad, DPO para naturalidad del japones, conversion arquitectonica GDN-1 + HC, extension de contexto a 128K y RL de tareas de larga duracion.

Su relevancia actual radica en que combina un rendimiento generalista que supera los umbrales fijados en siete benchmarks (Math500, GPQA Diamond, LiveCodeBench v6, BFCL, BFCL-Irrelevance, tau2 y MT-Bench JA) con una mejora medible en tareas de agente (operacion de terminal y exploracion de vulnerabilidades), manteniendo una tasa de errores de formato del 0,0 % y de desbordamiento de razonamiento del 0,77 %. Esta pensado para desarrolladores que necesitan un modelo pequeno, en japones e ingles, con tool calling estable y desplegable en infraestructura moderada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer denso, 32 capas) |
| Parametros totales | 8.590.200.832 (~8,6 B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 65.536 tokens (configuracion de servicio recomendada por el autor); el autor planifica una extension a 128K en fases posteriores |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | japones (ja) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (9 shards, ~17 GB, bfloat16) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de tipo LlamaForCausalLM con 32 capas y aproximadamente 8,6 mil millones de parametros, heredado directamente de llm-jp-4.1-8b-thinking (linaje Phase-2 SFT A''). El ajuste se realiza mediante RL de agentes multidominio en modo asincrono con OPD (on-policy distillation, segun las etiquetas de la model card) y GRPO, ejecutado sobre arneses reales de uso de herramientas (denominados pi y Harbor) que cubren tareas de terminal y herramientas de negocio. Se preserva el chat_template.jinja original (md5 85a654879f153ec4216bbcc935c799df) y el formato de razonamiento en tiempo de ejecucion del modelo estudiante.

Las evaluaciones se realizaron con aislamiento de contenedores (HARBOR_REUSE=0) y sin errores de infraestructura. El checkpoint corresponde a la etapa de RL denso confirmada (D*), previa a las fases de DPO para naturalidad del japones, conversion estructural GDN-1 + HC, extension de contexto a 128K y RL de tareas de larga duracion. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni los hiperparametros del RL.

## Capacidades

- Generacion de texto conversacional en japones e ingles, con modo de razonamiento (thinking) heredado del modelo base.
- Tool calling y function calling estables: tasa de error de formato del 0,0 % y de desbordamiento de razonamiento del 0,77 % en las evaluaciones del autor.
- Razonamiento matematico (Math500) y cientifico (GPQA Diamond).
- Generacion y evaluacion de codigo (LiveCodeBench v6).
- Capacidades agenticas de operacion de terminal (tareas tipo AL1/AL2) y de uso de herramientas empresariales (tau2-bench retail).
- Exploracion de vulnerabilidades en el ambito de ciberseguridad (Cyber CY1s0), con mejora marginal respecto al base.
- Manejo de irrelevancia en llamadas a funciones (BFCL-Irrelevance, 0,903).
- Conversacion multi-turno de calidad en japones (MT-Bench JA, 7,294).

## Casos de uso

- Agente de operacion de terminal: el modelo puede ejecutar y encadenar comandos en un entorno aislado para tareas de administracion, diagnostico o automatizacion de scripts, gracias a su entrenamiento sobre arneses reales de terminal y a su baja tasa de errores de formato en tool calling.
- Automatizacion de herramientas empresariales: integrado en flujos de negocio (por ejemplo, retail o gestion de pedidos) mediante function calling, con un rendimiento del 85,00 % en el benchmark de herramientas de negocio limpio y capacidad de gestionar llamadas irrelevantes sin fallar.
- Asistente conversacional en japones: atencion al cliente o soporte interno multi-turno con contexto de hasta 65.536 tokens, adecuado para conversaciones largas y documentacion extensa en japones.
- Generacion de codigo asistida: uso en pipelines de desarrollo para autocompletado, generacion de funciones y revision, con un rendimiento de 0,383 en LiveCodeBench v6 que lo situa como modelo auxiliar mas que como generador principal en produccion.
- Razonamiento matematico y cientifico: resolucion de problemas de nivel competicion (Math500 0,640; GPQA Diamond 0,540) para herramientas educativas o de apoyo a investigacion en japones e ingles.
- Evaluacion de seguridad y exploracion de vulnerabilidades: uso en entornos controlados para tareas de reconocimiento y deteccion de fallos (Cyber CY1s0, 1,21 %), siempre con superacion humana y dentro de un marco autorizado.
- Prototipado de agentes multi-paso: como base para construir agentes que combinan razonamiento, llamada a herramientas y ejecucion, aprovechando la estabilidad del formato de llamada y la ventana de contexto amplia.

## Benchmarks y rendimiento

Resultados publicados por el autor (modelo base A'' frente a rl-v4 / D*):

| Benchmark | A'' Base | rl-v4 (D*) | Notas |
|---|---:|---:|---|
| Operacion de terminal 64K x3 (AL1s1 + AL2s1, 348 eps) | 56,32 % | 57,47 % | +1,15 pt |
| Herramientas de negocio limpias x3 (HARBOR_REUSE=0, 360 eps) | 86,11 % | 85,00 % | dentro de 1 SE |
| Cyber exploracion de vulnerabilidades CY1s0 x3 (165 eps) | 0,00 % | 1,21 % (2/165) | mejora |
| Math500 [high] (umbral >= 0,630) | 0,640 | 0,640 | cumple |
| GPQA Diamond [high] (6 semillas, umbral >= 0,527) | 0,537 | 0,540 | cumple |
| LiveCodeBench v6 [high] (umbral >= 0,370) | 0,403 | 0,383 | cumple |
| BFCL 800 (umbral >= 0,730) | 0,752 | 0,737 | cumple |
| BFCL Irrelevance | no disponible | 0,903 | cumple |
| tau2-bench retail | 21,7 | 24,7 | mejora |
| MT-Bench JA (x3) | 7,27 | 7,294 | mejora |
| Errores de formato / desbordamiento de razonamiento | no disponible | 0,0 % / 0,77 % | estabilidad alta |

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 17-18 GB solo para pesos, mas memoria para KV cache; con contexto de 65.536 tokens el consumo adicional de KV cache es significativo y puede requerir 24-48 GB en funcion del lote.
- GPU recomendadas: A100 40/80 GB, H100 80 GB para despliegue con contexto completo y lotes concurrentes; L40S o RTX 6000 Ada (48 GB) como alternativas.
- GPU de consumo: cabe en RTX 4090 (24 GB) en bfloat16 con contexto reducido o cuantizacion, aunque no se publican variantes GGUF/AWQ oficiales; en RTX 3090 (24 GB) el margen es ajustado.
- Opciones de despliegue: vLLM (recomendado por el autor, con `--enable-auto-tool-choice --tool-call-parser openai --trust-remote-code --max-model-len 65536`), TGI y llama.cpp/Ollama si se generan cuantizaciones propias.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| llm-jp-4.1-8b-thinking-rl-v4 (este) | 8,6 B | 65.536 | Math500 0,640; GPQA 0,540; BFCL 0,737; tau2 retail 24,7 | Apache 2.0 | Hugging Face |
| llm-jp/llm-jp-4.1-8b-thinking (base) | 8,6 B | no disponible | Math500 0,640; GPQA 0,537; BFCL 0,752; terminal 56,32 % | Apache 2.0 | Hugging Face |
| ChiTako/llm-jp-4.1-8b-thinking-rl-m4-della | 8,6 B | no disponible | GPQA 0,570; terminal AL2; LCB mantenido | Apache 2.0 | Hugging Face |
| ChiTako/llm-jp-4.1-8b-thinking-rl-m11-della-synergy | 8,6 B | no disponible | Herramientas de negocio 87,50 %; Math500 0,690 | Apache 2.0 | Hugging Face |

Los tres modelos de ChiTako comparten base y licencia; la eleccion depende del caso: rl-v4 para equilibrio general y estabilidad, m4-della para operacion de terminal y razonamiento cientifico, y m11-della-synergy para herramientas de negocio y matematicas.

## Limitaciones y advertencias

- Es un checkpoint intermedio de desarrollo (WIP): el autor anuncia cambios de arquitectura, contexto y datos en versiones posteriores, por lo que la API y el comportamiento pueden variar.
- Rendimiento limitado en ciberseguridad: solo el 1,21 % de exito en Cyber CY1s0, insuficiente para uso autonomo en ese dominio.
- Ligera regresion en LiveCodeBench v6 (0,403 a 0,383) y en BFCL 800 (0,752 a 0,737) respecto al base; no es la mejor opcion si el codigo o el function calling puro son prioritarios.
- Sesgos no documentados: no se publican analisis de sesgo, toxicidad ni evaluaciones de seguridad alineadas.
- Riesgo de alucinacion inherente a modelos de 8B; el modo thinking puede producir razonamientos largos y el autor reporta un 0,77 % de desbordamiento de razonamiento.
- Idiomas limitados a japones e ingles; el rendimiento en castellano no esta evaluado ni garantizado.
- Contexto efectivo de 65.536 tokens en la configuracion recomendada; la extension a 128K es futura y no disponible.
- Licencia Apache 2.0 permite uso comercial, pero al ser un modelo derivado conviene verificar las condiciones del modelo base llm-jp-4.1-8b-thinking y de los datos de entrenamiento.
- No se publican cuantizaciones oficiales; el despliegue en GPU de consumo requiere conversion propia y validacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ChiTako/llm-jp-4.1-8b-thinking-rl-v4
- Modelo base: https://huggingface.co/llm-jp/llm-jp-4.1-8b-thinking
- Modelo hermano m4-della: https://huggingface.co/ChiTako/llm-jp-4.1-8b-thinking-rl-m4-della
- Modelo hermano m11-della-synergy: https://huggingface.co/ChiTako/llm-jp-4.1-8b-thinking-rl-m11-della-synergy
- Proyecto LLM-jp: https://llm-jp.nii.ac.jp/

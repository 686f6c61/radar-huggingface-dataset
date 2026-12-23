# mradermacher/Telemach-1.5B-GGUF

## Resumen

Telemach-1.5B es un modelo de lenguaje pequeno (SLM) de 1.543.714.304 parametros (~1,5B) desarrollado por LaertesAI, orientado a generacion de codigo y uso como agente en entornos locales. La version documentada aqui es `mradermacher/Telemach-1.5B-GGUF`, una cuantizacion estatica en formato GGUF del modelo base `LaertesAI/Telemach-1.5B`, publicada por mradermacher el 23 de diciembre de 2026.

El modelo se entrena con tecnicas de refuerzo (GRPO con recompensas verificables, RLVR) y esta pensado para integrarse en un "agent harness" con soporte de tool calling, lo que lo hace adecuado para tareas de codigo asistido, evaluacion tipo EvalPlus y despliegue en entornos con recursos limitados. Su licencia Apache 2.0 y su tamano compacto lo hacen atractivo para ejecucion local en GPU de consumo.

La informacion disponible no incluye la longitud de contexto, la arquitectura exacta ni los datos de entrenamiento del modelo base; estos datos se marcan como "no disponible" a lo largo de la ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalle no disponible) |
| Parametros totales | 1.543.714.304 (~1,5B) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en, de |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base en transformers |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo base, mas alla de que se distribuye bajo la libreria `transformers` y que la version GGUF es una conversion de `LaertesAI/Telemach-1.5B`. Los tags indican el uso de GRPO (Group Relative Policy Optimization) y RLVR (Reinforcement Learning with Verifiable Rewards), tecnicas de aprendizaje por refuerzo que suelen emplearse para mejorar el razonamiento y la generacion de codigo verificable. Tambien aparecen los tags `agent-harness`, `evalplus` y `penelope`, lo que sugiere que el entrenamiento o la evaluacion se han orientado a tareas de agente y a benchmarks de codigo.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO adicionales. La cuantizacion GGUF la realiza mradermacher con cuantizaciones estaticas (sin imatrix/weighted disponibles en el momento de la publicacion).

## Capacidades

- Generacion de codigo y asistencia a la programacion (tags `code-generation`, `coding`).
- Razonamiento reforzado mediante RLVR/GRPO, orientado a tareas con recompensa verificable.
- Soporte de agente y tool calling dentro de un "agent harness" (tag `agent-harness`, `agent`).
- Evaluacion en benchmarks de codigo tipo EvalPlus (tag `evalplus`).
- Capacidades conversacionales (tag `conversational`).
- Multilingue limitado: ingles y aleman.
- Compatible con endpoints y despliegue local (tags `endpoints_compatible`, `local-llm`, `ollama`, `lm-studio`, `vllm`).

## Casos de uso

- Asistente de codigo local en el IDE: el modelo puede completar y generar funciones en ingles o aleman, ejecutandose en una GPU de consumo gracias a sus ~1-1,7 GB en cuantizaciones Q4-Q8, sin depender de la nube.
- Agente de automatizacion de tareas de desarrollo: su soporte de tool calling y su orientacion a "agent harness" permiten integrarlo en pipelines que invocan herramientas (ejecucion de tests, edicion de ficheros) en un bucle multi-paso.
- Evaluacion y generacion de parches de codigo: el tag `evalplus` indica que el modelo esta pensado para tareas de generacion de codigo verificable, util en pipelines de CI/CD que generan y validan parches automaticamente.
- Chatbot tecnico bilingue (en/de): puede gestionar conversaciones tecnicas en ingles y aleman con el tag `conversational`, adecuado para soporte interno en equipos germanoparlantes.
- Prototipado rapido en entornos sin GPU dedicada: las cuantizaciones Q2_K (0,8 GB) y Q3_K (0,9-1,0 GB) permiten ejecutarlo en CPU o GPUs de gama baja con llama.cpp u Ollama.
- Despliegue en vLLM/LM Studio para servicios internos: el tag `endpoints_compatible` y `vllm` facilitan servirlo como endpoint compatible con OpenAI en infraestructura propia.
- Educacion y experimentacion en RL para codigo: al ser un modelo pequeno con entrenamiento GRPO/RLVR, es util como base para experimentos de fine-tuning y estudio de tecnicas de refuerzo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona el tag `evalplus`, pero no incluye cifras de rendimiento.

## Requisitos de hardware

- VRAM estimada para inferencia (segun tamano de fichero GGUF):
  - Q2_K: ~0,8 GB de pesos, ~1-1,5 GB de VRAM total con overhead.
  - Q4_K_M: ~1,1 GB de pesos, ~1,5-2 GB de VRAM total.
  - Q8_0: ~1,7 GB de pesos, ~2-2,5 GB de VRAM total.
  - f16: ~3,2 GB de pesos, ~3,5-4 GB de VRAM total.
- GPU recomendadas: cualquier GPU con >=4 GB de VRAM es suficiente; cabe en RTX 3060, RTX 4060, RTX 4090, A100, H100 (en estas ultimas sobradamente).
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 4 GB o mas; tambien en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, vLLM (tags `ollama`, `lm-studio`, `vllm`, `endpoints_compatible`).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de contexto que permitan una comparativa rigurosa. Se indica "no disponible" para la comparativa con alternativas de la misma categoria (SLM de ~1,5B orientados a codigo).

## Limitaciones y advertencias

- Idiomas limitados a ingles y aleman; no hay soporte declarado de castellano.
- Longitud de contexto no disponible; no se puede garantizar el manejo de contextos largos.
- Riesgo de alucinacion inherente a modelos de ~1,5B, especialmente en tareas de codigo complejas o fuera de dominio.
- Las cuantizaciones de baja precision (Q2_K, Q3_K) degradan la calidad; la propia model card marca Q3_K_M como "lower quality" y recomienda Q4_K_S/Q4_K_M para uso rapido.
- No hay cuantizaciones weighted/imatrix disponibles en el momento de la publicacion.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones copyleft, pero conviene revisar los terminos del modelo base `LaertesAI/Telemach-1.5B`.
- El modelo es una cuantizacion de terceros (mradermacher); para produccion conviene validar el comportamiento frente al modelo base en f16.
- Sesgos conocidos: no disponibles en la informacion proporcionada.

## Enlaces

- Hugging Face (esta cuantizacion): https://huggingface.co/mradermacher/Telemach-1.5B-GGUF
- Modelo base: https://huggingface.co/LaertesAI/Telemach-1.5B
- Pagina de descargas de mradermacher: https://hf.tst.eu/model#Telemach-1.5B-GGUF
- FAQ / peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9

# muaaziqbal/AURION

## Resumen

AURION es un modelo de lenguaje publicado por Muaaz Iqbal (Kasur, Punjab, Pakistán) bajo el paraguas de la plataforma Mizanora. Se distribuye principalmente como pesos GGUF cuantizados para su uso con Ollama y está orientado a un asistente personal multilingüe, con especial énfasis en urdu, roman-urdu, hindi y árabe, además de otras diez lenguas declaradas. El repositorio incluye una familia de variantes de distinto tamaño (desde 0,6B hasta 235B según la model card) y un conjunto de utilidades de agente, gestión de suite de modelos y entrenamiento propio.

El modelo base real, según los metadatos de safetensors, tiene 8.190.735.360 parámetros (aproximadamente 8B), lo que lo sitúa en la categoría de modelos densos de tamaño medio aptos para ejecución local. La model card describe capacidades muy amplias (visión, generación de imagen y vídeo, TTS, STT, razonamiento médico-quirúrgico, control del PC, memoria persistente, tool calling con 30 herramientas), si bien no se aportan detalles técnicos verificables sobre cómo se implementan esas capacidades ni benchmarks que las respalden.

Su relevancia actual radica en la propuesta de un asistente completamente local y offline, con licencia Apache 2.0, empaquetado para Ollama y con soporte nativo de un conjunto de idiomas poco cubiertos por los modelos mainstream (urdu, roman-urdu, pastún, persa). No obstante, la ficha debe leerse con cautela: la documentación es fundamentalmente promocional y muchos datos técnicos no están disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (la model card no especifica transformer, MoE ni híbrida) |
| Parámetros totales | 8.190.735.360 (≈8B, dato de safetensors) |
| Parámetros activos | no disponible (no se declara MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF; se menciona explícitamente Q4_K_M (≈5 GB para el 8B) |
| Idiomas soportados | ur, en, hi, ar, zh, es, fr, tr, ps, fa, ru, de, bn (13 declarados; la model card afirma "119+") |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (librería gguf, listo para Ollama); se mencionan safetensors en los metadatos del repo |

## Arquitectura y entrenamiento

No se dispone de información verificable sobre la arquitectura interna del modelo. La model card no indica si se trata de un transformer denso, un MoE o una arquitectura híbrida, ni detalla la composición del dataset de entrenamiento, el número de tokens procesados o si se aplicaron fases de RLHF, DPO o SFT. Tampoco se documenta la ventana de contexto nativa ni innovaciones técnicas como atención lineal o decodificación especulativa.

Lo que sí se describe es un ecosistema de herramientas alrededor del modelo: un agente (`aurion_agent.py`) con enrutador de velocidad (`--speed auto|fast|deep|off`) que decide entre un "cerebro pequeño" para conversación trivial y un "cerebro grande" con herramientas y memoria para tareas complejas; una capa de fiabilidad con reintentos, reparación de JSON de tool calls, guardas anti-bucle y verificación opcional; y un script de ajuste fino (`aurion_train.py`) basado en QLoRA con Unsloth que produce GGUF con la marca AURION. También se menciona un conjunto de datos de 106 ejemplos (`train/aurion_dataset.jsonl`) y un cuaderno de Colab para entrenar en una T4 gratuita. Estos elementos describen el *framework*, no el preentrenamiento del modelo.

## Capacidades

- Generación de texto conversacional multilingüe, con foco declarado en urdu, roman-urdu, hindi, árabe, pastún y persa, además de inglés, chino, español, francés, turco, ruso, alemán y bengalí.
- Tool calling y uso de funciones: la model card menciona un agente v3.0 con "30 tools + memory".
- Razonamiento multi-paso y modo agente con planificación, ejecución por pasos y verificación opcional (`--verify`).
- Memoria persistente entre sesiones (según la descripción del agente).
- Capacidades multimodales declaradas: visión, text-to-image, image-to-image, edición de imagen, text-to-video, text-to-speech, speech-to-text y text-to-audio (apoyadas, según la card, en Piper, Whisper y Stable Diffusion como componentes externos de la suite, no necesariamente en el propio modelo de 8B).
- Dominio médico y quirúrgico declarado como vertical de especialización.
- Gestión de documentos de oficina y tareas de productividad.
- Control del PC y planificación consciente del hardware (suite manager).
- Entrenamiento y ajuste fino sobre datos propios del usuario (QLoRA + Unsloth).

## Casos de uso

- Asistente personal local en urdu y roman-urdu: el modelo está entrenado y empaquetado específicamente para estas lenguas y se ejecuta offline con Ollama, lo que lo hace adecuado para usuarios que necesitan privacidad y no quieren depender de APIs en la nube.
- Atención al cliente en mercados del sur de Asia: con soporte declarado de urdu, hindi, bengalí y árabe, puede gestionar conversaciones multi-turno en la lengua del usuario; la ventana de contexto no está documentada, por lo que habría que validarla empíricamente antes de desplegarlo en producción.
- Automatización de tareas de oficina: la card menciona gestión de documentos y tareas de productividad, lo que permitiría integrarlo en flujos de resumen, extracción y clasificación de documentos, siempre que se verifiquen las capacidades reales del modelo base.
- Agente con tool calling en pipelines internos: el agente incluido (`aurion_agent.py`) permite conectar herramientas externas, con guardas anti-bucle y reparación de JSON, lo que facilita su integración en automatizaciones de empresa.
- Despliegue en hardware de consumo: al distribuirse en GGUF Q4_K_M (≈5 GB para el 8B), cabe en GPUs de consumo con 8 GB o más de VRAM y en CPU con suficiente RAM, lo que lo hace viable para prototipos y uso personal.
- Ajuste fino sobre datos propios: el script `aurion_train.py` permite adaptar el modelo con QLoRA a un dominio concreto (por ejemplo, terminología médica o administrativa) y reempaquetarlo como GGUF para Ollama.
- Escenarios de privacidad estricta (gobierno, sanidad): la propuesta de ejecución totalmente local y offline encaja con entornos donde no se permite enviar datos a servicios externos, aunque la licencia Apache 2.0 y la falta de auditoría técnica obligan a validar el modelo antes de usarlo en producción regulada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para el 8B en Q4_K_M: aproximadamente 5 GB de pesos, más overhead de contexto; en la práctica, entre 6 y 8 GB de VRAM para una ventana de contexto moderada.
- La model card menciona una "escalera de cerebros" desde 0,6B (≈0,6 GB) hasta 235B (≈233 GB), lo que implica requisitos muy dispares según la variante elegida.
- GPU recomendadas: no especificadas por el autor. Por tamaño, el 8B en Q4 cabe en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090; variantes mayores requerirían A100/H100 o múltiples GPU.
- Cabe en GPU de consumo: sí, la variante 8B en Q4_K_M.
- Opciones de despliegue: Ollama (soporte nativo declarado), llama.cpp por el formato GGUF; no se mencionan vLLM ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| AURION (8B) | ≈8,19B | no disponible | Apache 2.0 | GGUF / safetensors | Foco multilingüe urdu/roman-urdu; ecosistema de agente propio |
| Llama 3.1 8B | 8B | 128K | Llama 3.1 Community | safetensors, GGUF | Referencia densa 8B con contexto largo documentado y benchmarks públicos |
| Qwen2.5 7B | 7,6B | 128K | Apache 2.0 | safetensors, GGUF | Multilingüe (29 idiomas), benchmarks publicados, tool calling |
| Mistral 7B | 7,3B | 32K | Apache 2.0 | safetensors, GGUF | Denso 7B con amplia adopción y ecosistema de cuantizaciones |

La comparación es orientativa: para AURION no hay benchmarks públicos ni contexto declarado, por lo que la comparación se limita a tamaño, licencia y formato. Los tres alternativos cuentan con documentación técnica y evaluaciones reproducibles de las que AURION carece en la información disponible.

## Limitaciones y advertencias

- Ausencia total de benchmarks públicos: no hay datos de MMLU, HumanEval, GSM8K ni evaluaciones multilingües que permitan verificar las capacidades declaradas.
- La model card es fundamentalmente promocional e incluye afirmaciones no verificables (visión, generación de vídeo, TTS, STT, razonamiento médico-quirúrgico) sin detallar qué componente las implementa ni cómo se integran con el modelo de 8B.
- No se documenta la arquitectura, el dataset de entrenamiento ni el proceso de alineación, lo que impide evaluar sesgos y riesgos de alucinación de forma rigurosa.
- Longitud de contexto no disponible: limita la planificación de casos de uso con documentos largos o conversaciones extensas.
- El soporte multilingüe se declara para 13 idiomas en los metadatos, pero la card afirma "119+"; la discrepancia sugiere que la cifra amplia corresponde a la suite de modelos, no al modelo base.
- Licencia Apache 2.0 permite uso comercial, pero la falta de auditoría técnica y de documentación de procedencia de datos aconseja precaución en despliegues regulados (sanidad, gobierno, finanzas).
- El repositorio mezcla pesos del modelo con scripts de agente, suite manager, entrenamiento y una app de escritorio; conviene separar qué es modelo y qué es herramienta de software antes de evaluarlo.
- Riesgo de sobreajuste a la identidad del autor: el dataset de entrenamiento incluye ejemplos sobre "identidad, fundador" del proyecto, lo que puede sesgar las respuestas del modelo hacia la promoción del propio producto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/muaaziqbal/AURION
- Licencia: https://huggingface.co/muaaziqbal/AURION/blob/main/LICENSE
- Pesos GGUF Q4_K_M: https://huggingface.co/muaaziqbal/AURION/blob/main/AURION-8B-Q4_K_M.gguf
- Perfil del autor en GitHub: https://github.com/muaaz-iqbal
- Plataforma Mizanora: https://mizanoraorg.web.app
- Ollama: https://ollama.com
- Tráiler AURION 4.0 (Google Drive): https://drive.google.com/file/d/1waRWDgCwHPFc_hMz4VoD1asu9GvZ7av4/view
- Tráiler AURION 3.1 (Google Drive): https://drive.google.com/file/d/1dJuz0r8Bs3arl_WxcrybM6FQ0zs-mVr1/view
- App de escritorio (referencia en el repo): https://huggingface.co/muaaziqbal/AURION/tree/main/desktop

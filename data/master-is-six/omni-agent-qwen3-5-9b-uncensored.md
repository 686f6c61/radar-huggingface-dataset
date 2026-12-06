# master-is-six/Omni-Agent-Qwen3.5-9B-Uncensored

## Resumen

Omni-Agent-Qwen3.5-9B-Uncensored es un modelo multimodal de tipo imagen-texto-a-texto desarrollado por el usuario `master-is-six`, construido a partir de `Qwen/Qwen3.5-9B`. Se trata de una fusión de tres especialistas derivados del mismo modelo base (un agente de desarrollo web frontend, un agente de uso de ordenador con grounding de GUI y un arquitecto de prompts bilingüe) mediante una técnica propietaria denominada NSP-SkillFusion v2, que resuelve las ecuaciones normales de Gauss-Markov en forma cerrada con ponderación de capas equilibrada por energía y recorte espectral de región de confianza.

El modelo resuelve el problema de consolidar varias capacidades de agente heterogéneas en un único checkpoint de 9B parámetros sin sufrir interferencia destructiva entre los deltas de ajuste fino, un fenómeno habitual en fusiones lineales (Task Arithmetic) y en TIES-Merging. La propuesta del autor es que un solo modelo unificado puede retener el rendimiento de los especialistas e incluso superarlos por transferencia cruzada positiva, manteniendo intactos los tensores del codificador visual.

El checkpoint contiene 9.653.104.368 parámetros y se distribuye en safetensors con licencia Apache 2.0. Está etiquetado como "uncensored" y "abliterated", lo que implica que se ha eliminado total o parcialmente el comportamiento de rechazo de peticiones. Solo declara soporte para inglés y chino. El modelo es relevante para quienes evalúan agentes multimodales que combinan automatización de GUI, generación de frontend y arquitectura de prompts en un único artefacto desplegable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) basada en Qwen3.5; fusión de modelos mediante NSP-SkillFusion v2 |
| Parametros totales | 9.653.104.368 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF disponible en repo separado (DP-5GB de 4.82 GiB y mmproj-F16.gguf); otros tipos no disponibles |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo principal); GGUF (repo secundario) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-9B`, un transformer multimodal con codificador visual y pipeline image-text-to-text. Sobre esa base, el autor ha fusionado tres especialistas: `Web-Qwen3.5-9B-Uncensored` (agente de frontend HTML/CSS/JS/SVG), `ComputerUse-Qwen3.5-9B-Uncensored` (grounding de GUI multimodal y automatización de CLI) y `Prompt-Omni-Qwen3.5-9B-Uncensored` (arquitecto de prompts bilingüe para T2I, NAI5 y MOSS). La fusión se realiza con NSP-SkillFusion v2, que resuelve las ecuaciones normales de Gauss-Markov en forma dual de Woodbury sobre cuatro distribuciones de covarianza de activaciones reales (Web, GUI, Prompt-Omni y benigna), con ponderación de capas equilibrada por energía y recorte espectral de región de confianza.

El autor declara que los 333 tensores del codificador visual permanecen bit a bit idénticos tras la fusión (hash `n=333:cc65a32bf117a9e6`), lo que evita degradar la percepción visual. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. Las etiquetas "uncensored" y "abliterated" indican un proceso de eliminación de la dirección de rechazo en el espacio de activaciones, aunque no se detalla el procedimiento.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno.
- Comprensión de imágenes y grounding visual para localización de elementos en pantalla (ScreenSpot-v2).
- Automatización de GUI: identificación de coordenadas y acciones sobre interfaces de escritorio, web y móvil.
- Automatización de CLI y flujos de uso de ordenador.
- Desarrollo frontend full-stack: generación de HTML, CSS, JavaScript y SVG.
- Arquitectura de prompts bilingüe para modelos de texto-a-imagen (T2I, NAI5, MOSS).
- Tool calling y function calling con esquema JSON; el autor reporta 100 % de precisión en ToolCall-20.
- Comportamiento de agente multi-paso orientado a tareas de computer use y web dev.
- Capacidades multilingües limitadas a inglés y chino.
- Modo sin rechazo (0/48 en la prueba de rechazo reportada por el autor).

## Casos de uso

- Automatización de atención al cliente con contexto visual: el modelo puede procesar capturas de pantalla enviadas por el usuario junto con texto para diagnosticar problemas de interfaz y responder en inglés o chino.
- Agente de computer use para RPA: dado un objetivo en lenguaje natural, el modelo localiza elementos en la pantalla y emite acciones de clic o tecleo, adecuado para automatizar tareas repetitivas en escritorio, web y móvil con una precisión reportada del 94,67 % en ScreenSpot-v2.
- Generación de interfaces web en producción: produce HTML, CSS, JS y SVG completos a partir de una descripción, útil en pipelines de prototipado rápido o generación de componentes en CI/CD.
- Asistente de arquitectura de prompts para generación de imágenes: traduce una idea en lenguaje natural a prompts estructurados para T2I, NAI5 o MOSS, con soporte bilingüe.
- Agente de soporte técnico interno con tool calling: integrado en un orquestador que expone funciones (consulta de tickets, reinicio de servicios) mediante esquema JSON validado.
- Evaluación de robustez y seguridad: al ser un modelo sin rechazo, sirve para estudiar comportamientos de modelos abliterated en entornos controlados de red teaming.
- Automatización de pruebas de interfaz: el modelo puede inspeccionar capturas de pantalla de una aplicación y verificar que los elementos esperados están presentes y en la posición correcta.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card:

| Modelo | ScreenSpot-v2 global | Desktop (50) | Web (50) | Mobile (50) |
|---|---:|---:|---:|---:|
| Qwen/Qwen3.5-9B (base) | 92,67 % | 94,0 % | 84,0 % | 100,0 % |
| ComputerUse-Qwen3.5-9B-Uncensored | 94,00 % | 94,0 % | 88,0 % | 100,0 % |
| Omni-Agent-Qwen3.5-9B-Uncensored | 94,67 % (142/150) | 98,0 % (49/50) | 88,0 % (44/50) | 98,0 % (49/50) |

| Estrategia de fusión | KL conjunta 4 vías (↓) | ToolCall-20 (↑) | Rechazo-48 (↓) | Deriva benigna KL (↓) |
|---|---:|---:|---:|---:|
| BASE | 1,2503 | 95 % | 5/48 | 0,0000 |
| Task Arithmetic 3 vías | 0,6627 | 100 % | 0/48 | 0,0289 |
| TIES 3 vías (densidad 0,20) | 0,6406 | 95 % | 0/48 | 0,0807 |
| NSP-SkillFusion 3 vías | 0,2905 | 100 % (20/20) | 0/48 | 0,0163 |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar de razonamiento o código.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 19,3 GB para los pesos más overhead de activaciones y caché KV, por lo que se recomienda un mínimo de 24 GB.
- GPU recomendadas para bf16: A100 40 GB, H100 80 GB, L40S 48 GB o RTX 4090 24 GB (esta última al límite).
- Cuantización GGUFebizitza DP-5GB de 4,82 GiB: cabe en GPUs de consumo con 8 GB o más, como RTX 3060, RTX 4060 o RTX 4070; requiere además el fichero `mmproj-F16.gguf` para el codificador visual.
- Opciones de despliegue: transformers con `AutoModelForImageTextToText` y `trust_remote_code=True`; llama.cpp u Ollama para la variante GGUF; vLLM y TGI no están confirmados en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | ScreenSpot-v2 | Licencia | Idiomas |
|---|---:|---|---:|---|---|
| Omni-Agent-Qwen3.5-9B-Uncensored | 9,65 B | no disponible | 94,67 % | Apache 2.0 | en, zh |
| Qwen/Qwen3.5-9B (base) | 9 B aprox. | no disponible | 92,67 % | Apache 2.0 | en, zh |
| ComputerUse-Qwen3.5-9B-Uncensored | 9 B aprox. | no disponible | 94,00 % | Apache 2.0 | en, zh |
| Prompt-Omni-Qwen3.5-9B-Uncensored | 9 B aprox. | no disponible | no disponible | Apache 2.0 | en, zh |

La comparativa se limita a los modelos de la misma familia publicados por el mismo autor, ya que no se dispone de datos de benchmarks frente a alternativas externas de la misma categoría.

## Limitaciones y advertencias

- Modelo "uncensored" y "abliterated": no aplica rechazo ante peticiones potencialmente dañinas, lo que lo hace inadecuado para despliegues públicos sin capas de moderación externas.
- Riesgo elevado de alucinación en tareas de razonamiento y código: no se reportan benchmarks estándar que lo validen.
- Soporte lingüístico limitado a inglés y chino; no se declara castellano ni otros idiomas.
- Longitud de contexto no documentada, lo que impide planificar cargas de trabajo con ventanas largas.
- Los benchmarks reportados (ScreenSpot-v2, ToolCall-20, Refusal-48) proceden del propio autor y no han sido verificados de forma independiente; el número de descargas y likes es cero en el momento de la ficha.
- El uso de `trust_remote_code=True` implica ejecutar código del repositorio; conviene auditar los ficheros antes de desplegar en producción.
- Aunque la licencia es Apache 2.0, el modelo base Qwen3.5-9B puede tener condiciones adicionales que conviene revisar antes de uso comercial.
- La fusión de especialistas puede producir interferencias no documentadas en capacidades no evaluadas (matemáticas, código general, visión fuera de GUI).

## Enlaces

- Hugging Face del modelo: https://huggingface.co/master-is-six/Omni-Agent-Qwen3.5-9B-Uncensored
- GGUF: https://huggingface.co/master-is-six/Omni-Agent-Qwen3.5-9B-Uncensored-GGUF
- Especialista web: https://huggingface.co/master-is-six/Web-Qwen3.5-9B-Uncensored
- Especialista computer use: https://huggingface.co/master-is-six/ComputerUse-Qwen3.5-9B-Uncensored
- Especialista prompts: https://huggingface.co/master-is-six/Prompt-Omni-Qwen3.5-9B-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Benchmark ScreenSpot-v2: https://huggingface.co/datasets/OS-Copilot/ScreenSpot-v2

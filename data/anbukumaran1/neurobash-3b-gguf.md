# Anbukumaran1/neurobash-3b-gguf

## Resumen

NeuroBash 3B GGUF es una cuantización en formato GGUF (`Q4_K_M`) de `Qwen/Qwen2.5-Coder-3B-Instruct`, publicada por el usuario Anbukumaran1 bajo el identificador `Anbukumaran1/neurobash-3b-gguf`. El objetivo declarado del proyecto NeuroBash es actuar como planificador local de operaciones Linux en lenguaje natural, integrado en un broker determinista de ejecución con política de seguridad, simulación de impacto y registro transaccional en SQLite (`nbash undo`). El modelo no ejecuta comandos: genera propuestas que el broker valida y confirma.

El modelo base es un transformer denso de Qwen con 3.085.938.688 parámetros (aproximadamente 3,09 mil millones) y una ventana de contexto de 32.768 tokens, según las especificaciones públicas de Qwen2.5-Coder-3B-Instruct. El repositorio pesa 1,9 GB y contiene un único archivo GGUF cuantizado más un `Modelfile` genérico de Qwen2.5 con plantilla de herramientas.

Su relevancia práctica es acotada pero concreta: permite ejecutar un planificador de comandos de shell completamente en local en equipos con poca VRAM y sin conexión, a cambio de aceptar un modelo pequeño con las limitaciones propias de un 3B cuantizado a 4 bits. La model card del autor está en estado de borrador y contiene campos sin medir (`TODO_MEASURE`), además de una discrepancia documentada entre el modelo de 3B subido a Hugging Face y el de 7B referenciado en el repositorio de GitHub del proyecto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen2, decoder-only) |
| Parámetros totales | 3.085.938.688 (según metadatos del Hub) |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (heredada de Qwen2.5-Coder-3B-Instruct) |
| Tipos de cuantización | Q4_K_M (GGUF) |
| Idiomas soportados | inglés (declarado en la model card y en los metadatos) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`Qwen2.5-Coder-3B-Instruct.Q4_K_M.gguf`) y `Modelfile` para Ollama |

## Arquitectura y entrenamiento

La arquitectura corresponde a Qwen2.5-Coder-3B-Instruct: un transformer decoder-only denso con normalización RMSNorm, atención con RoPE y mecanismo GQA, entrenado por el equipo de Qwen sobre corpus de código y texto. En este repositorio no se ha publicado información sobre datos adicionales de ajuste fino: la model card menciona un conjunto sintético de planificación de comandos generado con `data_engine/generator.py`, pero el tamaño, la partición y el método de generación figuran como `TODO_MEASURE`.

La configuración de entrenamiento tampoco está documentada de forma verificable. La model card señala que deberían confirmarse los hiperparámetros exactos de QLoRA con Unsloth utilizados para la variante de 3B frente a la de 7B. En consecuencia, no se puede afirmar que el archivo GGUF publicado incorpore un ajuste fino de dominio sobre instrucciones de bash, ni el proceso de RLHF/DPO aplicado más allá del que ya trae el modelo base.

La innovación declarada del proyecto no reside en la arquitectura del modelo, sino en el envoltorio: NeuroBash trata al modelo como un planificador no confiable y delega la seguridad en `src/command_policy.py`, un simulador de radio de impacto y un broker que ejecuta con `shell=False`. La cuantización Q4_K_M reduce el tamaño de los pesos a aproximadamente 1,9 GB, lo que permite inferencia en CPU y en GPU consumer con poca memoria.

## Capacidades

- Generación de texto y código, con especialización heredada en código fuente por parte del modelo base Qwen2.5-Coder-3B-Instruct.
- Generación de comandos de shell y planes de operaciones en Linux expresados en JSON según el esquema documentado en el repositorio de GitHub (ocho claves).
- Soporte de tool calling y function calling: el `Modelfile` incluido en el repositorio de Hugging Face emplea la plantilla genérica `<tools>` de Qwen2.5. Los tags de metadatos incluyen compatibilidad con endpoints (`endpoints_compatible`).
- Conversación multi-turno (tag `conversational`).
- Modo de razonamiento explícito: la model card no lo menciona; no disponible.
- Capacidades de visión o audio: no disponibles.
- Capacidades multilingües: limitadas al inglés según los metadatos; no se declaran otros idiomas.

## Casos de uso

- Planificación de comandos de administración en local: el modelo traduce una petición en inglés como "muéstrame cuánta RAM y espacio en disco me queda" a un comando de shell, que luego se somete a la política determinista de `command_policy.py` antes de ejecutarse. Es adecuado porque el tamaño de 3B en Q4_K_M cabe en portátiles y no requiere conexión.
- Automatización de diagnóstico de sistema con confirmación humana: el planificador propone una secuencia de comandos de lectura (estado de discos, procesos, servicios), el simulador de impacto muestra el efecto y el usuario confirma. El modelo solo interviene como generador de intenciones.
- Operaciones con registro y deshacer: gracias al diario SQLite (`nbash undo`) del broker, se pueden encadenar operaciones propuestas por el modelo y revertirlas. El modelo es apropiado para este flujo porque su salida es estructurada en JSON y validable.
- Integración en agentes locales con tool calling: el `Modelfile` con plantilla `<tools>` permite exponer el modelo a través de Ollama y conectar herramientas de lectura del sistema, manteniendo el broker como capa de ejecución.
- Asistencia a desarrolladores en entornos sin red: para generar fragmentos de bash, scripts cortos o explicaciones de comandos en máquinas aisladas, donde la cuantización Q4_K_M de 1,9 GB es viable sin GPU dedicada.
- Base para experimentos de ajuste fino de dominio: al derivar de Qwen2.5-Coder-3B-Instruct con licencia Apache-2.0, sirve como punto de partida reproducible para conjuntos sintéticos de planificación de comandos generados con el `data_engine/generator.py` del proyecto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que la evaluación (cumplimiento del esquema JSON de ocho claves, precisión de rechazo en la política, latencia, tamaño de muestra `n`, línea base y resultados por categoría) figura como `TODO_MEASURE`.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,2-2,8 GB con Q4_K_M, considerando pesos (~1,9 GB) más caché KV para una ventana moderada.
- GPU recomendadas: cualquier GPU con 3-4 GB o más de VRAM; tarjetas como RTX 3060, RTX 4060, RTX 4090, A100 o H100 pueden ejecutarlo sobradamente, aunque las dos últimas están muy dimensionadas para este tamaño.
- Cabe en GPU consumer: sí, en modelos con 4 GB de VRAM o más; también es viable en CPU.
- Opciones de despliegue: `llama.cpp` (`llama-cli -hf Anbukumaran1/neurobash-3b-gguf`) y Ollama mediante `ollama create neurobash-3b -f Modelfile`; no se documentan recetas para vLLM ni TGI.
- Latencia y throughput estimados: no disponibles. No se han publicado medidas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| NeuroBash 3B GGUF (este) | ~3,09 B | 32.768 | Apache-2.0 | Hugging Face, GGUF Q4_K_M | Publicado por Anbukumaran1; sin evaluación publicada |
| Qwen2.5-Coder-3B-Instruct | ~3,09 B | 32.768 | Apache-2.0 | Hugging Face (formato safetensors y GGUF oficiales) | Modelo base; referencias de evaluación públicas de Qwen |
| Qwen2.5-Coder-7B-Instruct | ~7,6 B | 32.768 | Apache-2.0 | Hugging Face | Versión referenciada en el repositorio de GitHub de NeuroBash (`Modelfile` de 7B) |
| Llama-3.2-3B-Instruct | ~3,2 B | 131.072 | Llama Community License | Hugging Face | Alternativa generalista; su licencia impone restricciones comerciales más estrictas |

La comparativa precisa de rendimiento no está disponible porque este repositorio no publica mediciones. Frente a Qwen2.5-Coder-3B-Instruct, la única diferencia verificable es la cuantización y la plantilla de Ollama; frente a la variante de 7B mencionada en GitHub, el trade-off es memoria (1,9 GB frente a aproximadamente 4-5 GB en Q4) con capacidad de razonamiento menor, no cuantificada en la documentación.

## Limitaciones y advertencias

- El modelo debe tratarse como un planificador no confiable: nunca debe ejecutar comandos directamente sin pasar por `src/command_policy.py` y sin confirmación explícita del usuario.
- Riesgo de alucinación de comandos, opciones y rutas, especialmente en un modelo de 3B cuantizado a 4 bits; no hay ejemplos de fallo publicados para calibrar este riesgo.
- Idioma: solo inglés declarado; peticiones en castellano no están cubiertas por los metadatos.
- Suposiciones de sistema operativo: el proyecto está afinado para Ubuntu 26.10 según la model card; comandos válidos en otras distribuciones no están garantizados.
- Inconsistencia de artefactos: el repositorio de Hugging Face usa un `Modelfile` genérico con plantilla `<tools>` de Qwen2.5, mientras que el repositorio de GitHub especifica un prompt `SYSTEM` JSON de ocho claves y un modelo de 7B; el usuario debe verificar qué prompt y qué tamaño está usando.
- Licencia: el repositorio declara Apache-2.0 en línea con el modelo base, pero la API de GitHub devolvió `NOASSERTION` para `anbukumaran1/NeuroBash/LICENSE`; conviene verificar el archivo antes de uso comercial.
- Documentación incompleta: campos `TODO_MEASURE` en datos de entrenamiento, configuración, evaluación y fallos; no hay resultados de benchmarks.
- Popularidad y mantenimiento: 17 descargas y 0 likes en el momento de la consulta; el proyecto se encuentra en estado de borrador.

## Enlaces

- [Hugging Face: Anbukumaran1/neurobash-3b-gguf](https://huggingface.co/Anbukumaran1/neurobash-3b-gguf)
- [Modelo base: Qwen/Qwen2.5-Coder-3B-Instruct](https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct)
- [Repositorio de GitHub del proyecto: anbukumaran1/NeuroBash](https://github.com/anbukumaran1/NeuroBash) (referenciado en la model card)

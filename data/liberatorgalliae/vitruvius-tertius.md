# LiberatorGalliae/Vitruvius-Tertius

## Resumen
Vitruvius-Tertius es un adaptador LoRA de generación de texto orientado a la creación de mods para Age of Empires II: Definitive Edition. Lo desarrolla el usuario LiberatorGalliae y se publica sobre el modelo base unsloth/Qwen2.5-Coder-7B-Instruct, del que hereda la arquitectura Transformer y la ventana de contexto de 32.768 tokens (según la información disponible del modelo base, no del propio adaptador).

El adaptador se presenta como un asistente de modding que escribe scripts de mapa, scripts XS y scripts de IA con un estilo de "arquitecto romano". Su uso previsto depende de una librería externa alojada en un repositorio de GitHub que consulta hechos antes de responder y valida los scripts generados a posteriori, lo que reduce las alucinaciones técnicas propias de un dominio específico.

Su relevancia es limitada y experimental: es la tercera ejecución de entrenamiento del autor, con 0 descargas y 0 likes en el momento de la consulta, tamaño de repositorio de 0,2 GB y licencia no especificada, lo que impide su uso comercial sin aclaración previa.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2.5-Coder-7B-Instruct) con adaptador LoRA (PEFT) |
| Parametros totales | 7B en el modelo base; peso del adaptador no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card (heredada del base: 32.768 tokens) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors) |
| Idiomas soportados | Inglés (en) |
| Licencia | No disponible |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento
El modelo es un adaptador PEFT de tipo LoRA acoplado a Qwen2.5-Coder-7B-Instruct, un modelo Transformer dense de 7B parámetros afinado para código. El autor indica que este adaptador corresponde a la "tercera ejecución" (third run) de entrenamiento, pero no se detallan hiperparámetros, número de tokens de entrenamiento, rango del LoRA ni la composición exacta del dataset.

El flujo previsto combina el adaptador con una librería externa que recupera datos antes de generar la respuesta y ejecuta una comprobación programática de los scripts producidos. Esa validación se realiza fuera del modelo, no dentro del juego, y el propio autor advierte que los scripts deben probarse antes de confiar en ellos. No se documenta el uso de RLHF, DPO ni ninguna técnica de decodificación especulativa o atención lineal.

## Capacidades
- Generación de texto técnico en inglés orientado a Age of Empires II: Definitive Edition.
- Escritura de scripts de mapa (map scripts) para el juego.
- Escritura de scripts XS y scripts de IA de la IA de la civilización o escenario.
- Mantenimiento de un tono conversacional con "modales de arquitecto romano" (Part F de la evaluación, valorada por un humano).
- Integración con una librería externa para consulta de hechos y validación posterior de scripts.
- Tosco soporte de generación de código y razonamiento estructural heredado del modelo base Qwen2.5-Coder-7B-Instruct.
- No se documentan capacidades de visión, audio, tool calling nativo ni agentes multi-paso.

## Casos de uso
- Generación de scripts de mapa para mods propios: el modelo redacta el script a partir de una descripción del escenario y el desarrollador lo valida con la librería del autor antes de cargarlo en el juego.
- Asistencia a modders noveles: un modder puede describir la mecánica que quiere implementar y obtener un borrador de script XS o de IA que luego ajusta manualmente.
- Revisión y depuración de scripts existentes: se puede pegar un script y pedir correcciones de sintaxis; conviene usar la comprobación programática del proyecto para detectar errores que el modelo no vea.
- Documentación y explicación de mecánicas del editor: el modelo, con la librería de apoyo, puede explicar cómo funciona una función XS concreta o el formato de un script de IA.
- Prototipado rápido en talleres con varios escenarios: al ser un LoRA de 0,2 GB sobre un base 7B, permite iterar sobre el mismo modelo con y sin adaptador para comparar resultados.
- Formación de nuevos modders: el tono didáctico de "arquitecto" y la estructura de respuesta permiten usarlo como tutor en talleres de modding, siempre que el alumnado sepa que los scripts no están garantizados por el juego.
- Evaluación comparativa de LoRA sobre Qwen2.5-Coder: útil como caso de estudio de adaptación de dominio con validación externa en un blog de IA open source.

## Benchmarks y rendimiento
La model card aporta una evaluación interna propia con cuatro partes (A a D) y una sección adicional de "mapas no solicitados", comparando cuatro configuraciones. No se ofrecen benchmarking estándar (MMLU, HumanEval, GSM8K).

| Métrica | Base sin entrenar (memoria) | Segunda ejecución (memoria) | Segunda ejecución + librería | Tercera ejecución + librería |
|---|---|---|---|---|
| Parte A | 6 de 23 | 4 de 23 | 17 de 23 | 15 de 23 |
| Parte B | 6 de 15 | 5 de 15 | 11 de 15 | 11 de 15 |
| Parte C | 1 de 21 | 6 de 21 | 13 de 21 | 15 de 21 |
| Parte D | 0 de 34 | 16 de 34 | 25 de 34 | 23 de 34 |
| Total | 13 de 93 | 31 de 93 | 66 de 93 | 64 de 93 |
| Mapas no solicitados | 0 de 26 | 2 de 26 | 1 de 26 | 2 de 26 |

La Parte F (modales) se deja a juicio humano y la Parte E (proyectos completos) no se evaluó. La tercera ejecución con librería rinde ligeramente por debajo de la segunda con librería en el total (64/93 frente a 66/93), y significativamente por encima del modelo base en la Parte D (0/34 a 23/34).

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la model card. Como referencia general, un adaptador LoRA sobre un base 7B en fp16 requiere del orden de 14-16 GB de VRAM; en int4/cuantizado, entre 5 y 7 GB. El adaptador en sí ocupa unos 0,2 GB en disco.
- GPU recomendadas: no especificadas. Para el base 7B bastan A10, L4, RTX 3090/4090 o superior; H100/A100 solo tienen sentido para varias sesiones concurrentes.
- Encaja en GPU de consumo: sí, con cuantización int4/int8 de 7B el modelo puede cargarse en RTX 3060 12 GB o superior; en fp16 haría falta una RTX 4090 (24 GB) o una 3080 Ti con cuantización.
- Opciones de despliegue: el adaptador es PEFT/LoRA, por lo que puede servirse con vLLM o TGI mediante la opción de adaptadores; llama.cpp y Ollama permiten cargar el LoRA si antes se fusiona con el base. La integración con la librería externa descrita por el autor no está documentada en la model card.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares
No se han publicado comparativas formales; se incluyen referencias de la misma familia de tamaño y tarea.

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vitruvius-Tertius | 7B (base) + LoRA | No disponible (base: 32.768) | LoRA de dominio para AoE2 DE | No disponible | Hugging Face, 0 descargas |
| Qwen2.5-Coder-7B-Instruct | 7B | 32.768 | Instrucción generalista en código | Apache 2.0 (según el autor del base) | Amplia |
| Modelos de modding de la comunidad AoE2 | No disponible | No disponible | LoRA/fine-tunes para scripts de juego | Variable | Variable |

No se conocen alternativas públicas comparables del mismo nicho; la model card no cita ninguna.

## Limitaciones y advertencias
- Sesgos conocidos: no documentados. Al ser un LoRA entrenado sobre un modelo base inglés, hereda los sesgos del base.
- Riesgo de alucinación: alto en un dominio técnico específico; el propio autor advierte que los scripts se validan con un programa externo y no con el juego, y que conviene probarlos antes de confiar en ellos.
- Limitaciones de idioma: solo inglés según la model card; no se ha verificado el comportamiento en castellano ni en otros idiomas.
- Limitaciones de contexto: la longitud de contexto no se declara en la model card del adaptador; depende de la ventana heredada del modelo base.
- Restricciones de licencia: la licencia no está indicada, lo que impide dar por hecho el uso comercial o la redistribución del adaptador. Conviene verificar también la licencia del modelo base antes de usarlo en productos.
- Caveats de producción: 0 descargas, 0 likes, versión experimental tercera ejecución, dependencia de una librería externa mantenida por el autor, y evaluación interna con rendimiento ligeramente inferior a la segunda ejecución en el total (64/93 frente a 66/93). No es un modelo para producción sin validación.

## Enlaces
- Hugging Face: https://huggingface.co/LiberatorGalliae/Vitruvius-Tertius
- Repositorio del autor (librería, lecciones, fuentes y créditos): https://github.com/theogjc123-lang/Vitruvius
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-Coder-7B-Instruct

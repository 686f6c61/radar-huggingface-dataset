# biggestlocal/hycean12B

## Resumen

Hycean 12B (v2.2) es un ajuste fino del modelo Gemma 4 12B de Google (`unsloth/gemma-4-12b-it`), desarrollado por el usuario biggestlocal y publicado bajo licencia Apache 2.0. El modelo esta orientado a generacion de codigo, razonamiento estructurado y comportamiento agentico autonomo, con un enfasis explicito en la mitigacion de bucles repetitivos y alucinaciones en entornos de ejecucion de codigo. Cuenta con 11.907.350.576 parametros totales y se distribuye principalmente en formato GGUF cuantizado (Q4_K_M), lo que facilita su despliegue local con Ollama o LM Studio.

La propuesta tecnica del modelo se apoya en un pipeline de entrenamiento en tres fases: destilacion de trayectorias de razonamiento de modelos frontera, ajuste supervisado con RSLoRA sobre 25.000 muestras agenticas, y refinamiento mediante Fast-GRPO con diez recompensas verificables. Incluye soporte para etiquetas think, llamadas a herramientas en JSON y bloques de verificacion, y esta orientado a flujos de trabajo multi-paso con citas y abstenccion calibrada.

Su relevancia actual radica en que ofrece un modelo de ~12B con licencia permisiva (Apache 2.0, con las condiciones adicionales de Gemma) y capacidad agentica, ejecutable en hardware de consumo mediante cuantizacion, lo que lo posiciona como alternativa local a modelos de mayor tamano para tareas de codigo y automatizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (LM) basado en Gemma 4 12B |
| Parametros totales | 11.907.350.576 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (Q4_K_M recomendada); el repo incluye pesos en safetensors y GGUF |
| Idiomas soportados | Turco (tr), Ingles (en) |
| Licencia | Apache 2.0 (sujeta ademas a los terminos de uso de Google Gemma) |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura de Gemma 4 12B y se ajusta mediante un pipeline de tres fases documentado por el autor. La primera fase consiste en destilacion de trayectorias de razonamiento generadas por modelos frontera (Kimi K3.1 Pro, DeepSeek V4.1 Flash y Qwen 3.8 Max) para alinear estilos de razonamiento estructurado. La segunda fase aplica ajuste supervisado anti-alucinacion con RSLoRA (rango 64, alpha 64, `use_rslora=True`) y `neftune_noise_alpha=5.0` sobre 25.000 muestras agenticas estructuradas. La tercera fase emplea Fast-GRPO (Group Relative Policy Optimization) con un plan de estudios estratificado.

Una innovacion destacada es la preservacion de la plantilla nativa de Gemma en lugar de ChatML, mapeando los delimitadores de turno (`<turn|>` y `<end_of_turn>`) como tokens atomicos unicos para evitar que el modelo genere prompts de usuario virtuales y entre en alucinaciones multi-turno. El entrenamiento GRPO utiliza diez recompensas verificables: formato de etiquetas think y llamadas a herramientas, verificacion de ejecucion de codigo Python, verificacion obligatoria de codigo, precision numerica en matematicas, cumplimiento multilingue, citas web validas, calibracion de abstenccion, puerta verificador-critico, alcance estricto de prompt y penalizacion de repeticion de 4-gramas.

## Capacidades

- Generacion de texto y razonamiento estructurado con etiquetas think.
- Generacion de codigo con verificacion de sintaxis Python ejecutable.
- Soporte de tool calling / function calling mediante bloques JSON `<tool_call>`.
- Comportamiento agentico multi-paso con bloques de verificacion `<verify>...</verify>`.
- Razonamiento matematico con verificacion de respuesta exacta.
- Capacidades multilingues limitadas a turco e ingles, con cumplimiento estricto del idioma solicitado.
- Citas web con tokens `[1]`, `[2]` cuando se consultan motores de busqueda en tiempo real.
- Abstenccion calibrada ante consultas fuera de distribucion o sin conocimiento.
- Mecanismos anti-bucle orientados a evitar repeticiones de 4-gramas y logica duplicada.
- Plantilla nativa de Gemma 4 con delimitadores de turno atomicos.

## Casos de uso

- Generacion de codigo en produccion: el modelo puede integrarse en pipelines de CI/CD para generar y validar fragmentos de Python, ya que incorpora recompensas de verificacion de ejecucion y sintaxis.
- Agentes autonomos de ejecucion: adecuado para tareas multi-paso donde el modelo planifica, llama a herramientas mediante `<tool_call>` y verifica resultados en bloques `<verify>`, con penalizacion explicita de bucles.
- Atencion al cliente automatizada en turco e ingles: gestiona conversaciones multi-turno gracias a la plantilla nativa de Gemma, que evita la generacion de prompts de usuario virtuales.
- Asistentes de investigacion con citas: el modelo puede emitir citas `[1]`, `[2]` al consultar buscadores en tiempo real, con recompensa especifica de citacion web.
- Automatizacion de tareas matematicas y analiticas: la recompensa de respuesta numerica exacta lo hace util para calculos verificables en flujos de datos.
- Despliegue local en estaciones de trabajo: al distribuirse en GGUF Q4_K_M, puede ejecutarse con Ollama o LM Studio en equipos sin GPU de datacenter, con parametros recomendados de temperatura 0.3 y top_p 0.9.
- Sistemas de abstenccion controlada: en entornos con informacion incompleta, la recompensa de calibracion de abstenccion favorece respuestas "no lo se" en lugar de inventar datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; para un modelo de ~11,9B en Q4_K_M se situa tipicamente en el rango de 7-9 GB, aunque el autor no publica cifras.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: el formato GGUF Q4_K_M y la integracion con Ollama y LM Studio indican que esta pensado para ejecucion local en hardware de consumo, sin modelos concretos especificados.
- Opciones de despliegue: Ollama (con Modelfile proporcionado), LM Studio (plantilla nativa Gemma 4 / Jinja), transformers, text-generation-inference y llama.cpp por el formato GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Hycean 12B (v2.2) | 11,9B | no disponible | Apache 2.0 (+ terminos Gemma) | Hugging Face, GGUF, Ollama |
| Gemma 4 12B IT (base) | ~12B | no disponible | Terminos Gemma | Hugging Face |
| Alternativas de ~12B agenticas | no disponible | no disponible | no disponible | no disponible |

El modelo base `unsloth/gemma-4-12b-it` es la referencia directa; Hycean 12B anade ajuste agentico, RSLoRA y Fast-GRPO con recompensas verificables. No se dispone de datos de benchmarks comparativos publicados en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; al derivar de Gemma 4 hereda los sesgos del modelo base.
- Riesgo de alucinacion: el autor declara mitigaciones especificas (SFT anti-alucinacion, recompensa de abstenccion), pero no se aportan metricas que cuantifiquen la reduccion.
- Limitaciones de contexto e idioma: solo se declaran turco e ingles; la longitud de contexto no esta documentada.
- Restricciones de licencia: Apache 2.0, pero el uso debe cumplir ademas los terminos de uso de Google Gemma, incluidas sus politicas de seguridad y restricciones de redistribucion.
- Caveats para produccion: el modelo depende de la plantilla nativa de Gemma 4; usar ChatML u otras plantillas puede degradar el comportamiento. Se recomienda temperatura 0.3 y repeat_penalty 1.1 para tareas de codigo estructurado.
- El repositorio ocupa 68,7 GB e incluye pesos en safetensors y GGUF; conviene seleccionar solo los artefactos necesarios para el despliegue.
- No hay datos publicados de benchmarks, latencia ni throughput que permitan validar el rendimiento en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/biggestlocal/hycean12B
- Modelo base: https://huggingface.co/unsloth/gemma-4-12b-it
- Beta Android (Google Play): https://play.google.com/apps/testing/com.biggestlocal.hycean
- Grupo de testers: mailto:hycean-testers@googlegroups.com
- Contacto de feedback: mailto:omerercelep381@gmail.com

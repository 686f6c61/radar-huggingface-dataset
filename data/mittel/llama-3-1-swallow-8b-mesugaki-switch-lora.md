# mittel/Llama-3.1-Swallow-8B-Mesugaki-Switch-LoRA

## Resumen
Llama-3.1-Swallow-8B-Mesugaki-Switch-LoRA es un adaptador LoRA experimental publicado por el usuario `mittel` sobre el modelo base japonés `tokyotech-llm/Llama-3.1-Swallow-8B-Instruct-v0.5`. No es un modelo completo: se distribuye en formato PEFT (safetensors) con un tamaño de repositorio de 0,2 GB, lo que corresponde únicamente a los pesos del adaptador y no a los 8.000 millones de parámetros del modelo base. El modelo base combina la arquitectura Llama 3.1/3.3 con el entrenamiento japonés de Swallow (Tokyo Tech LLM) y está orientado a generación de texto conversacional en japonés.

El adaptador denominado "Mesugaki-Switch" se presenta como una experimentación para modular el estilo o el registro de las respuestas del modelo base, probablemente introduciendo un modo de personaje o tono concreto que puede activarse o desactivarse ("switch"). No se proporciona en la model card información sobre datos de entrenamiento del adaptador, método de entrenamiento (SFT, DPO, etc.), hiperparámetros ni evaluación rigurosa. Es relevante únicamente como referencia técnica para demostrar el uso de LoRA para manipular el estilo de modelos japoneses de 8B con coste de adaptación mínimo, pero no como modelo listo para producción.

El interés actual radica en dos factores: la disponibilidad del adaptador como artefacto PEFT pequeño (0,2 GB) que puede cargarse sobre el modelo base en una GPU consumer mediante herramientas como `peft` y `bitsandbytes`, y la licencia heredada del modelo base (Llama 3.3 Community License más los términos de Gemma), que establece restricciones relevantes para uso comercial y que conviene revisar antes de cualquier despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA PEFT sobre modelo base transformer Llama 3.1/3.3 (Swallow 8B Instruct v0.5) |
| Parametros totales | 0,2 GB de adaptador (los 8.000 millones de parametros del modelo base no estan incluidos en el repo) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la model card; el modelo base Llama 3.1/3.3 admite hasta 128.000 tokens |
| Tipos de cuantizacion | No disponible en la model card; el modelo base puede cuantizarse con bitsandbytes (4 y 8 bits) o convertirse a GGUF mediante llama.cpp |
| Idiomas soportados | Japones (ja) |
| Licencia | Llama 3.3 Community License + Gemma Terms of Use (etiqueta `llama3.3-gemma` con nombre `other`) |
| Formato de pesos | Safetensors (PEFT LoRA), biblioteca `peft` |
| Tamano del repositorio | 0,2 GB |
| Pipeline | text-generation |
| Creacion / actualizacion | 2026-12-24 / 2026-12-24 |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento
El artefacto publica únicamente los pesos LoRA del adaptador, pensados para superponerse al modelo base `tokyotech-llm/Llama-3.1-Swallow-8B-Instruct-v0.5`. El modelo base es un transformer autoregresivo de 8.000 millones de parámetros de la familia Llama 3.1, afinado por Tokyo Tech LLM (Swallow) con datos principalmente japoneses y con instrucción. La arquitectura del adaptador es la estándar de LoRA: matrices de bajo rango insertadas en las proyecciones de atención y MLP, que se cargan con la librería `peft`.

No se han publicado en la model card datos sobre el dataset de entrenamiento, el número de tokens, el método de ajuste (SFT, DPO, RLHF) ni los hiperparámetros empleados (rango, alfa, módulos objetivo). Tampoco hay información sobre el procedimiento de activación/desactivación del "Switch" o de la variante "Mesugaki". El nombre del repositorio y la referencia al código en GitHub (`mittel-miteru/llama-3.1-swallow-mesugaki-switch`) sugieren una experimentación sobre el estilo de respuesta, pero no se documenta evidencia de entrenamiento. El modelo base Swallow 8B Instruct v0.5 incorpora el alineamiento conversacional de Llama 3.1/3.3 adaptado al japonés.

## Capacidades
- Generación de texto conversacional en japonés (hereda las capacidades del modelo base Swallow 8B Instruct).
- Respuestas instruccionales y de estilo modulable (presuntamente, mediante el adaptador LoRA; no documentado).
- Razonamiento multi-turno en japonés con el modelo base.
- Capacidad potencial de seguir instrucciones complejas y diálogo de contexto largo (hasta 128.000 tokens según el modelo base Llama 3.1/3.3).
- No se documenta soporte específico de tool calling, function calling ni agentes en la model card; cualquier capacidad de este tipo depende del modelo base Swallow 8B Instruct v0.5.
- No se documenta soporte de visión, audio ni otras modalidades.
- Idiomas: únicamente japonés declarado; el comportamiento en inglés u otros idiomas no está validado en esta ficha.

## Casos de uso
- Experimentación con LoRA sobre modelos japoneses: el adaptador sirve para estudiar cómo un ajuste de bajo rango (0,2 GB) puede modular el estilo de un modelo de 8B sin reentrenar el modelo completo, útil en investigación de personalización de asistentes conversacionales japoneses.
- Prototipado de personajes conversacionales en japonés: cargar el adaptador sobre el modelo base permite simular un asistente con un tono específico en demostraciones y pruebas de concepto, aunque requiere evaluar su calidad real antes de uso.
- Evaluación de la activación/desactivación de estilos en aplicaciones de chat: el "Switch" permite comparar respuestas con y sin adaptador para analizar cambios de registro, útil en estudios de evaluación de alineamiento subjetivo.
- Generación de texto japonés en pipelines educativos: como ejemplo de integración PEFT + transformers para alumnos que quieren aprender a entrenar y desplegar adaptadores sobre modelos de 8B.
- Comparación de técnicas de adaptación: permite contrastar el rendimiento de LoRA frente a fine-tuning completo sobre el modelo Swallow 8B Instruct en tareas de estilo japonés, siempre que se realicen evaluaciones propias (no hay benchmarks publicados).
- Integración en aplicaciones de chat con GPU consumer: al ser un adaptador pequeño que puede combinarse con el modelo base cuantizado a 4 bits, es viable en tarjetas como RTX 4090 para demos locales de un asistente japonés.
- Investigación sobre sesgos y estilos en modelos japoneses: útil para estudiar cómo ajustes pequeños modifican el comportamiento lingüístico en japonés (registro, género gramatical, formalidad).

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card no incluye evaluaciones (MMLU, HumanEval, GSM8K, JGLUE, etc.) ni comparaciones cuantitativas con otros modelos. Cualquier afirmación de rendimiento requeriría evaluaciones propias sobre el modelo base Swallow 8B Instruct v0.5 y sobre el adaptador cargado.

## Requisitos de hardware
- VRAM estimada para inferencia (modelo base Swallow 8B Instruct v0.5 en BF16/FP16): aproximadamente 16 GB de VRAM. El adaptador LoRA añade menos de 1 GB adicional.
- VRAM estimada con cuantización 4-bit (bitsandbytes o GGUF Q4): aproximadamente 5-6 GB, viable en GPUs consumer de gama alta y media-alta.
- Cuantización 8-bit: aproximadamente 9-10 GB de VRAM.
- GPU recomendadas: A100 (40/80 GB), H100 (80 GB), L40S, RTX 4090 (24 GB) para FP16/BF16; RTX 4080, RTX 4070 Ti, RTX 3090 para cuantización 4-bit.
- Cabe en consumer GPU: sí, en RTX 4090 en BF16 (16 GB) y en RTX 4080 o RTX 3090 con cuantización 4/8 bits.
- Opciones de despliegue: `transformers` + `peft` (obligatorio para cargar el adaptador LoRA), `bitsandbytes` para cuantización on-the-fly, `vLLM` si se fusiona el adaptador en los pesos (requiere merge LoRA con `peft` antes), `llama.cpp`/`Ollama` si se convierte el modelo fusionado a GGUF. No se ha publicado integración directa con TGI ni Ollama para el adaptador.
- Latencia y throughput estimados: no disponibles en la model card; dependerán del modelo base, la cuantización y el hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.1-Swallow-8B-Mesugaki-Switch-LoRA (adaptador) | 0,2 GB adaptador sobre base 8B | No disponible (base hasta 128k) | Japonés | Llama 3.3 + Gemma Terms | Hugging Face (PEFT, 0 descargas) |
| tokyotech-llm/Llama-3.1-Swallow-8B-Instruct-v0.5 | 8B | Hasta 128k tokens | Japonés | Llama 3.3 + Gemma Terms | Hugging Face |
| Llama-3.1-8B-Instruct (Meta) | 8B | Hasta 128k tokens | Multilingüe | Llama 3.1 Community License | Hugging Face |
| Qwen2.5-7B-Instruct | 7B | Hasta 128k tokens | Multilingüe (incluye japonés) | Apache 2.0 | Hugging Face |

La principal diferencia frente a los modelos completos es que este repositorio solo contiene un adaptador LoRA experimental sin evaluar; la comparativa de rendimiento no está disponible porque no hay benchmarks publicados del adaptador.

## Limitaciones y advertencias
- No se han publicado evaluaciones objetivas del adaptador; su calidad real es desconocida.
- El adaptador es experimental ("experimental LoRA adapter" según la model card) y no debe asumirse su funcionamiento en producción.
- No se documenta dataset ni método de entrenamiento, lo que impide auditar sesgos o comportamientos adquiridos.
- Riesgo de alucinación y de deriva de estilo: al modificar el comportamiento del modelo base, sus respuestas factuales pueden degradarse o sesgarse, sin datos para cuantificarlo.
- Idioma declarado únicamente japonés; el comportamiento en castellano u otros idiomas no está validado.
- Licencia condicionada: hereda la Llama 3.3 Community License más los términos de Gemma; el uso comercial está sujeto a restricciones y a la política de marca "Built with Llama".
- La licencia del repositorio aparece como `other` con nombre `llama3.3-gemma`; conviene leer el archivo `NOTICE` y la licencia del modelo base antes de cualquier uso.
- El contexto del adaptador no está documentado de forma explícita; asumir 128.000 tokens depende por completo del modelo base.
- Repositorio con 0 descargas y 0 likes; no hay comunidad ni soporte que valide el artefacto.
- Requiere pipeline `peft` + `transformers` con el modelo base descargado por separado; no es autónomo.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/mittel/Llama-3.1-Swallow-8B-Mesugaki-Switch-LoRA
- Código: https://github.com/mittel-miteru/llama-3.1-swallow-mesugaki-switch
- Modelo base: https://huggingface.co/tokyotech-llm/Llama-3.1-Swallow-8B-Instruct-v0.5
- Licencia del modelo base: https://huggingface.co/tokyotech-llm/Llama-3.1-Swallow-8B-Instruct-v0.5
- Librería PEFT: no disponible enlace específico en la información proporcionada.

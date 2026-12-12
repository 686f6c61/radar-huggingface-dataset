# musofa120/silva

## Resumen

Silva es un modelo de generación de texto derivado de Qwen/Qwen3-4B-Instruct-2507, publicado por el usuario independiente musofa120 en Hugging Face. Se presenta como una "persona" de asistente conversacional con indonesio como idioma principal e inglés como secundario, orientada a respuestas serenas, didácticas y que declaren incertidumbre en lugar de inventar datos. El repositorio incluye un system prompt específico (`silva_system_prompt.txt`), documentación de persona y utilidades de contexto externo.

El aspecto técnico más relevante es que, según la propia model card, el system prompt de Silva "no modifica los pesos de la red neuronal" y no se reclama ningún fine-tuning sobre el checkpoint publicado. Es decir, el modelo subyacente es el Qwen3-4B-Instruct-2507 original (4.022.468.096 parámetros en safetensors) y la contribución del autor reside en el empaquetado de la persona, la documentación y el andamiaje de despliegue, no en un entrenamiento adicional.

Por tanto, esta ficha describe principalmente las capacidades heredadas del modelo base Qwen3-4B-Instruct-2507 (arquitectura transformer causal, contexto nativo de 262.144 tokens, licencia Apache 2.0), con las salvedades propias de un proyecto de persona construido sobre pesos sin modificar. Es útil para quien busque un asistente conversacional en indonesio/inglés con instrucciones de comportamiento predefinidas, pero conviene no confundirlo con un modelo afinado o evaluado de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen3 causal language model) |
| Parametros totales | 4.022.468.096 (4,0 mil millones) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens nativos (según model card del modelo base) |
| Tipos de cuantizacion | No disponible en la información proporcionada; pesos publicados en BF16 según configuración del modelo fuente |
| Idiomas soportados | Indonesio (id) e inglés (en) declarados; capacidades multilingües heredadas del modelo base no detalladas |
| Licencia | Apache 2.0 |
| Formato de pesos | SafeTensors (BF16 según configuración del modelo fuente) |

## Arquitectura y entrenamiento

El modelo es un transformer causal denso de 4,0 mil millones de parámetros, correspondiente a la familia Qwen3 en su variante Instruct-2507. La model card de Silva no documenta ningún proceso de entrenamiento propio: no se reclama fine-tuning, RLHF, DPO ni ajuste de instrucciones adicional sobre el checkpoint base. El repositorio incluye infraestructura LoRA y ejemplos de datos en `training/`, pero el autor aclara explícitamente que esos ejemplos solo ilustran el formato, no constituyen un dataset de producción y no se han usado para entrenar el checkpoint publicado.

La innovación declarada es de naturaleza aplicativa, no arquitectónica: un system prompt de persona (`silva_system_prompt.txt`), un fichero de configuración (`silva_config.json`) y un documento de identidad (`SILVA_PERSONA.md`) que definen tono, estilo de explicación y política de honestidad epistémica. Además, se documenta un mecanismo de contexto externo (`documentation/EXTERNAL_CONTEXT.md`) por el que el host puede inyectar títulos, fechas, resúmenes, citas y URL reales para que el modelo compare fuentes y cite sin inventar. No hay detalles sobre número de tokens de entrenamiento, composición del dataset ni técnicas como decodificación especulativa o atención lineal más allá de lo que aporte el modelo base.

## Capacidades

- Generación de texto conversacional multi-turno en indonesio e inglés, con tono sereno y didáctico definido por el system prompt.
- Seguimiento de instrucciones y comprensión de texto heredados de Qwen3-4B-Instruct-2507.
- Razonamiento, matemáticas, ciencia y programación según las capacidades del modelo base (sin evaluación independiente publicada para Silva).
- Uso de herramientas (tool calling) heredado del modelo base, según declara la model card.
- Manejo de contexto largo: ventana nativa de 262.144 tokens, con la advertencia de que requiere memoria considerable.
- Integración de contexto externo: el host puede proporcionar fuentes, fechas y URL reales para que el modelo las compare y cite.
- Política de honestidad epistémica: instrucción explícita de declarar incertidumbre en lugar de fabricar respuestas.
- No dispone de acceso a internet integrado; cualquier información actual debe inyectarse como contexto externo.

## Casos de uso

- Asistencia conversacional en indonesio: el modelo puede gestionar diálogos multi-turno con un tono predefinido y coherente, adecuado para atención al usuario en productos dirigidos al mercado indonesio, gracias al system prompt de persona y a la ventana de contexto amplia.
- Explicación didáctica de temas complejos: el prompt de Silva orienta a simplificar conceptos (como en el ejemplo de la card sobre por qué el cielo es azul), útil en plataformas educativas o de divulgación.
- Atención al cliente con contexto documental: inyectando manuales, políticas o FAQ como contexto externo, el modelo puede responder citando las fuentes proporcionadas en lugar de improvisar.
- Resumen y comparación de fuentes: el mecanismo de contexto externo permite pasar varios documentos con metadatos y pedir al modelo que compare y cite URL reales, útil en flujos de investigación ligera.
- Generación y revisión de código en pipelines de desarrollo: hereda el soporte de programación y tool calling de Qwen3-4B, por lo que puede integrarse en asistentes de IDE o scripts de CI/CD con verificación humana posterior.
- Prototipado rápido de asistentes bilingües id/en: al ser un paquete con system prompt, configuración y documentación listos, sirve para levantar demos de chatbot sin necesidad de diseñar la persona desde cero.
- Base para fine-tuning con LoRA: el repositorio incluye infraestructura de entrenamiento y ejemplos de formato, lo que facilita adaptar el modelo a dominios concretos partiendo de los pesos de Qwen3-4B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de Silva no incluye métricas de MMLU, HumanEval, GSM8K ni comparativas cuantitativas, y no se han realizado evaluaciones independientes del checkpoint empaquetado. Cualquier cifra de rendimiento debería consultarse en la model card del modelo base Qwen/Qwen3-4B-Instruct-2507, no en este repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: en torno a 8 GB solo para pesos, más memoria para KV cache y activaciones; con contexto largo la demanda crece de forma significativa.
- VRAM estimada en cuantización de 8 bits: aproximadamente 4-5 GB para pesos, más overhead.
- VRAM estimada en cuantización de 4 bits: aproximadamente 2,5-3 GB para pesos, más overhead.
- GPU recomendadas para BF16: A100, H100, L40S o RTX 4090 (24 GB) para contextos moderados.
- GPU de consumo: cabe en RTX 4090, RTX 4080, RTX 3090 y, con cuantización agresiva, en GPUs de 8-12 GB; el contexto de 262.144 tokens requiere hardware de gama alta y gestión cuidadosa del KV cache.
- Opciones de despliegue: Transformers con `accelerate` (documentado en la card), y por compatibilidad con el formato SafeTensors y la arquitectura Qwen3, también vLLM, TGI, llama.cpp y Ollama previa conversión a GGUF (no documentado explícitamente en el repositorio).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Silva (musofa120) | 4,0 B | 262.144 tokens (heredado) | Apache 2.0 | Persona sobre Qwen3-4B sin fine-tuning declarado |
| Qwen/Qwen3-4B-Instruct-2507 | 4,0 B | 262.144 tokens | Apache 2.0 | Modelo base oficial; referencia para benchmarks y comportamiento |
| Qwen3-4B (versión previa) | 4,0 B | No disponible en esta ficha | Apache 2.0 | Variante anterior de la familia; comparar según caso de uso |
| Otros asistentes de 4B (p. ej. Llama 3.2 3B Instruct) | ~3 B | 128.000 tokens (típico) | Licencia comunitaria Llama | Alternativa de tamaño similar con licencia más restrictiva |

La comparación principal es con el propio modelo base: Silva no aporta mejoras de pesos verificables frente a Qwen3-4B-Instruct-2507, por lo que en términos de rendimiento puro debe considerarse equivalente. La diferencia está en el empaquetado de persona y documentación.

## Limitaciones y advertencias

- No hay evidencia de fine-tuning: el autor declara que el system prompt no modifica los pesos, por lo que el modelo no está especializado más allá de lo que aporte el prompt.
- Riesgo de alucinación: la propia card advierte que el modelo puede equivocarse, generar código que requiera pruebas y no garantiza exactitud matemática o factual.
- Conocimiento potencialmente desactualizado: sin acceso a internet, la información reciente debe inyectarse como contexto externo verificado.
- Sesgos: no se documentan evaluaciones de sesgo; al heredar el comportamiento de Qwen3-4B, arrastra los sesgos del modelo base y de sus datos de entrenamiento.
- Cobertura idiomática limitada declarada a indonesio e inglés; el rendimiento en castellano no está evaluado y no debería asumirse.
- Contexto de 262.144 tokens: la card advierte que no todas las máquinas pueden procesar esa longitud; requiere memoria elevada y puede degradar la calidad en extremos.
- Licencia Apache 2.0 permite uso comercial, pero obliga a conservar el fichero `LICENSE` y la atribución a Qwen; el proyecto no está afiliado ni respaldado oficialmente por Qwen.
- Madurez del proyecto: 0 descargas y 1 like en el momento de la consulta, sin evaluaciones independientes; no recomendable como dependencia crítica en producción sin validación propia.
- El repositorio incluye infraestructura de entrenamiento con datos de ejemplo que no son un dataset de producción; revisar licencias y calidad antes de reutilizarlos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/musofa120/silva
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Documentación de contexto externo (referenciada en la card): `documentation/EXTERNAL_CONTEXT.md`
- Documentación de entrenamiento (referenciada en la card): `documentation/TRAINING.md`
- Ficheros de persona y configuración en el repositorio: `silva_system_prompt.txt`, `silva_config.json`, `SILVA_PERSONA.md`
- Infraestructura LoRA y ejemplos: carpeta `training/` del repositorio

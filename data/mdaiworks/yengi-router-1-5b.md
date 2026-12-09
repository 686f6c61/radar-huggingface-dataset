# mdaiworks/yengi-router-1.5b

## Resumen

Yengi Router 1.5B es un modelo especializado en enrutamiento local de intenciones y tareas, desarrollado por mdaiworks para su asistente de programación Yengi IDE. Se trata de un ajuste fino del modelo Qwen2.5-Coder-1.5B-Instruct de Alibaba, distribuido exclusivamente en formato GGUF cuantizado a Q4_K_M (4 bits). Su función no es generar código ni texto de forma general, sino analizar el prompt del usuario y decidir en milisegundos qué proveedor de IA, herramienta o modo de programación debe atender la petición, todo ello de forma local.

El modelo hereda la arquitectura transformer decoder-only de Qwen2.5 con 1.543.714.304 parámetros (aproximadamente 1,5 mil millones), un tamaño que le permite ejecutarse en hardware de consumo sin GPU dedicada de gama alta. Al estar basado en Qwen2.5-Coder, conserva el tokenizador y la estructura de atención del modelo original, lo que facilita su integración en pipelines existentes que ya usan la familia Qwen2.5.

Su relevancia radica en que resuelve un problema concreto de los asistentes de código con múltiples backends: la selección de proveedor y modo de operación sin enviar el prompt a un servicio externo. Al ejecutarse en local, reduce la latencia de decisión, evita costes de API por consultas de enrutamiento y mantiene la privacidad del prompt del usuario. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), ajuste fino para enrutamiento |
| Parametros totales | 1.543.714.304 (~1,5B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (4 bits) segun model card; el repo GGUF puede contener otras variantes no documentadas |
| Idiomas soportados | Turco (tr) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-1.5B-Instruct, un transformer decoder-only con atención causal estándar, normalización RMSNorm y activación SwiGLU, propio de la familia Qwen2.5. Sobre esa base, mdaiworks ha realizado un ajuste fino orientado a una tarea de clasificación/enrutamiento: dado un prompt de usuario, el modelo debe producir una decisión sobre el proveedor, herramienta o modo de codificación adecuado. No se han publicado detalles sobre el dataset de ajuste, el número de tokens de entrenamiento, la composición de los datos ni si se emplearon técnicas de RLHF o DPO.

La innovación principal no está en la arquitectura, sino en el propósito: convertir un modelo de código de propósito general en un clasificador de intenciones ligero que se ejecuta íntegramente en local. La cuantización Q4_K_M reduce el peso a aproximadamente 1 GB, lo que permite inferencia en CPU con latencias de milisegundos, tal como afirma el autor. No se documentan técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Enrutamiento de intenciones: clasifica el prompt del usuario y determina qué proveedor de IA, herramienta o modo de programación debe gestionarlo.
- Decisión local de baja latencia: el autor indica que opera en milisegundos, adecuado para integración en el bucle de un IDE.
- Soporte multilingüe limitado a turco e inglés.
- Integración con Ollama mediante Modelfile, y descarga automática desde Yengi IDE.
- Compatibilidad con endpoints (tag `endpoints_compatible`), lo que sugiere uso a través de APIs compatibles con OpenAI.
- Conversacional (tag `conversational`), aunque su función principal es la clasificación, no el diálogo abierto.
- No se documentan capacidades de tool calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido (thinking mode).

## Casos de uso

- Enrutamiento de peticiones en un IDE con múltiples backends: el modelo recibe el prompt del desarrollador y decide si debe enviarse a un proveedor en la nube, a un modelo local o a una herramienta específica (linter, generador de tests, refactorizador), evitando llamadas innecesarias a APIs de pago.
- Selección de modo de codificación: clasifica si la petición requiere generación de código, explicación, depuración o búsqueda en documentación, y activa el modo correspondiente en Yengi IDE.
- Filtrado previo de consultas: descarta o redirige peticiones que no son de programación antes de consumir cuotas de modelos grandes, reduciendo costes operativos.
- Asistente de código en entornos con requisitos de privacidad: al ejecutarse en local con cuantización Q4_K_M, el prompt del usuario no sale de la máquina durante la fase de decisión, lo que encaja en entornos corporativos con datos sensibles.
- Despliegue en estaciones de trabajo sin GPU: al pesar aproximadamente 1 GB en Q4_K_M, puede correr en CPU mediante llama.cpp u Ollama, lo que permite integrarlo en portátiles de desarrollo estándar.
- Componente de un pipeline de agentes: actúa como primer eslabón que decide qué agente o herramienta invocar, reduciendo el número de llamadas a modelos grandes en arquitecturas multi-agente.
- Prototipado de sistemas de clasificación de intenciones en turco e inglés: sirve como base para experimentar con enrutamiento semántico en aplicaciones conversacionales en esos dos idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1 GB para la variante Q4_K_M; el repo completo ocupa 3,9 GB, lo que sugiere que puede contener varias cuantizaciones.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; también funciona en CPU.
- Cabe en GPU de consumo: sí, en tarjetas como GTX 1650, RTX 3050, RTX 4060 y superiores, así como en iGPU con memoria unificada suficiente.
- Opciones de despliegue: Ollama (método documentado por el autor mediante Modelfile), llama.cpp y cualquier runtime compatible con GGUF; el tag `endpoints_compatible` sugiere servidores compatibles con la API de OpenAI.
- Latencia y throughput: el autor afirma latencias de milisegundos para la decisión de enrutamiento, pero no se publican cifras concretas de tokens por segundo ni de latencia medida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Proposito |
|---|---|---|---|---|---|
| Yengi Router 1.5B | ~1,5B | No disponible | GGUF (Q4_K_M) | Apache 2.0 | Enrutamiento de intenciones local |
| Qwen2.5-Coder-1.5B-Instruct | ~1,5B | 32.768 tokens (modelo base) | Safetensors, GGUF | Apache 2.0 | Generacion de codigo general |
| Qwen2.5-1.5B-Instruct | ~1,5B | 32.768 tokens (modelo base) | Safetensors, GGUF | Apache 2.0 | Instrucciones generales |
| SmolLM2-1.7B-Instruct | ~1,7B | 8.192 tokens | Safetensors, GGUF | Apache 2.0 | Instrucciones generales ligeras |

La comparativa se limita a modelos de tamaño similar porque no se dispone de datos de benchmarks del Yengi Router que permitan comparar rendimiento en enrutamiento. El contexto del modelo base Qwen2.5-Coder-1.5B-Instruct es de 32.768 tokens, pero no se confirma que el ajuste fino conserve esa ventana.

## Limitaciones y advertencias

- Modelo altamente especializado: no está pensado para generación de código o texto general; su uso fuera del enrutamiento producirá resultados pobres.
- Idiomas limitados a turco e inglés; el rendimiento en castellano u otros idiomas no está documentado y probablemente sea deficiente.
- No se publican detalles del dataset de ajuste, lo que impide evaluar sesgos específicos introducidos durante el entrenamiento.
- Riesgo de alucinación en la clasificación: puede asignar una ruta incorrecta ante prompts ambiguos o fuera de distribución.
- Longitud de contexto no documentada; prompts largos pueden truncarse o degradar la decisión.
- Dependencia del ecosistema Yengi: las etiquetas de salida y el formato de decisión están diseñados para Yengi IDE, por lo que reutilizarlo en otros sistemas requiere adaptación.
- Solo se documenta la cuantización Q4_K_M; la pérdida de precisión respecto al modelo base no está cuantificada.
- Aunque la licencia Apache 2.0 permite uso comercial, la licencia del modelo base (Qwen2.5-Coder, también Apache 2.0) debe respetarse igualmente.
- El número de descargas (177) y likes (1) es bajo, lo que indica poca validación comunitaria y ausencia de evaluaciones independientes.

## Enlaces

- Hugging Face: https://huggingface.co/mdaiworks/yengi-router-1.5b
- Repositorio Yengi IDE: https://github.com/mdaiWorks/Yengi
- Perfil del autor en GitHub: https://github.com/mdaiworks
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct

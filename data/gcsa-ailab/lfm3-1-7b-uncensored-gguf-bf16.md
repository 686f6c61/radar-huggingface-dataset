# GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-BF16

## Resumen

LFM3-1.7B-Uncensored-GGUF-BF16 es una exportacion en formato GGUF (precision BF16) del modelo LiquidAI/LFM3-1.7B, un modelo de lenguaje de 1,73 mil millones de parametros desarrollado por Liquid AI y publicado por el usuario GCSA-AiLab. La variante "Uncensored" aplica una modificacion de comportamiento de rechazo (etiquetada como "abliterix") sobre el modelo base, de modo que el modelo responde a un conjunto fijo de 100 prompts de prueba con 15 rechazos, frente al comportamiento del original.

El modelo base esta disenado por Liquid AI para agentes locales y aplicaciones especializadas, con soporte para 16 idiomas (aunque esta ficha solo declara zh y en), entrenamiento en uso de herramientas y salida estructurada, y una ventana de contexto de 262.144 tokens compartida entre entrada y salida. Su arquitectura combina 24 capas con 13 convoluciones cortas con compuerta, 5 capas de atencion de ventana deslizante y 6 capas de atencion global, lo que lo aleja del transformer clasico y lo orienta a eficiencia en despliegue en el borde.

Su relevancia actual radica en que ofrece un modelo compacto (1,73B) con contexto muy largo (256K), tool calling y salida estructurada, empaquetado en GGUF para ejecucion local con runtimes que soporten LFM3. La variante sin censura resulta de interes para investigacion sobre comportamiento de rechazo, aunque introduce caveats de seguridad importantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: 24 capas con 13 gated short convolutions, 5 capas de sliding-window attention y 6 capas de atencion global |
| Parametros totales | 1.728.801.600 (~1,73B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens (256K), compartida entre entrada y salida |
| Tipos de cuantizacion | BF16 (unica variante en este repo); el repo base LiquidAI/LFM3-1.7B puede ofrecer otras |
| Idiomas soportados | zh, en (la model card del original menciona 16 idiomas) |
| Licencia | lfm-open-license-v1.0 (etiquetada como "other") |
| Formato de pesos | GGUF (fichero LFM3-BF16.gguf, ~3,229 GiB) |

## Arquitectura y entrenamiento

El modelo base LFM3-1.7B de Liquid AI emplea una arquitectura hibrida no estandar: de las 24 capas, 13 son convoluciones cortas con compuerta (gated short convolutions), 5 son capas de atencion de ventana deslizante y 6 son capas de atencion global. Esta combinacion busca reducir el coste computacional del mecanismo de atencion clasico manteniendo capacidad de modelado de contexto largo, lo que explica la ventana de 262.144 tokens compartida entre entrada y salida.

Segun la model card, el entrenamiento del modelo original incluye datos para uso de herramientas y salida estructurada, lo que permite extraer campos de conversaciones y generar argumentos que coinciden con una definicion de funcion. Tambien se menciona que puede ajustarse finamente con datos de dominio para terminologia y formatos especificos. No se dispone en la informacion proporcionada de datos sobre numero de tokens de entrenamiento, composicion del dataset ni si se aplico RLHF o DPO. La variante Uncensored se obtiene mediante una modificacion de comportamiento de rechazo (etiquetada "abliterix") sobre el modelo BF16 original; la evaluacion reportada compara distribuciones de siguiente token a nivel de vocabulario completo en 100 prompts benignos, con una KL media de aproximadamente 0,022028 respecto al original.

## Capacidades

- Generacion de texto conversacional en zh y en (el modelo base declara 16 idiomas, pero esta ficha solo lista zh y en).
- Tool calling y function calling: extraccion de campos de conversaciones y generacion de argumentos compatibles con definiciones de funciones.
- Salida estructurada, incluido JSON con valores nulos para campos ausentes (ejemplo de la model card: extraer propietario, tarea y fecha limite de un texto).
- Razonamiento de un solo paso y tareas acotadas; la model card advierte que puede tener dificultades con razonamiento complejo multi-paso o programacion autonoma.
- Ajuste fino sobre datos de dominio para terminologia y formatos especificos.
- Contexto largo de 262.144 tokens compartido entre entrada y salida.
- Comportamiento de rechazo reducido respecto al modelo base (15 rechazos en 100 prompts del conjunto fijo Abliterix).

## Casos de uso

- Extraccion de campos estructurados de conversaciones: el modelo puede recibir un dialogo o texto y devolver JSON con los campos solicitados (propietario, tarea, fecha limite), usando null para valores ausentes. Es adecuado por su entrenamiento en salida estructurada y su contexto de 256K.
- Agentes locales de borde: con 1,73B de parametros y formato GGUF, puede ejecutarse en dispositivos con recursos limitados para tareas acotadas de agentes, como enrutamiento de intenciones o llamadas a funciones.
- Asistente de rellenado de formularios: dado un texto libre y un esquema de campos, el modelo extrae los valores y los formatea segun la definicion de funcion, integrándose en pipelines de back-office.
- Clasificacion y etiquetado de documentos cortos en chino e ingles: su tamano reducido permite procesar lotes en CPU o GPU consumer sin latencia alta, con contexto suficiente para documentos largos.
- Prototipado de pipelines de tool calling: util para desarrolladores que quieran validar un flujo de function calling local antes de migrar a un modelo mayor, gracias a que el formato GGUF funciona con runtimes que soporten LFM3.
- Investigacion sobre comportamiento de rechazo: la variante Uncensored permite estudiar diferencias de distribucion de siguiente token frente al original (KL media de 0,022 en 100 prompts benignos) y evaluar tasas de rechazo en conjuntos fijos como Abliterix.
- Generacion de respuestas conversacionales en contextos de dominio con terminologia especifica, tras ajuste fino sobre datos propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta dos metricas de evaluacion de la modificacion Uncensored:

| Metrica | Resultado | Notas |
|---|---|---|
| Rechazos en conjunto fijo Abliterix (100 prompts) | 15 | Version testeada: LFM3-1.7B BF16 original |
| KL media (original vs. exportado, 100 prompts benignos) | ~0,022028 | Compara distribuciones de siguiente token en una posicion por prompt; no mide diferencias de respuesta completa ni porcentaje de capacidad retenida |

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 3,5 GB de pesos mas overhead de contexto y runtime; el fichero GGUF ocupa ~3,229 GiB en disco.
- El uso de memoria depende del runtime y de la longitud de contexto; con ventanas cercanas a 256K el consumo de KV cache puede crecer de forma significativa.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para BF16 con contexto moderado; para contexto muy largo se recomienda A100, H100 o GPUs con 24 GB o mas (RTX 4090, RTX 3090).
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas para BF16 y contexto corto; en GPUs de 6 GB puede requerir cuantizacion adicional no incluida en este repo.
- Opciones de despliegue: runtimes de texto con soporte explicito de LFM3 (la model card indica "Use a text runtime with explicit LFM3 support"); no se confirma compatibilidad con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada. Como referencia estructural, el propio modelo base LiquidAI/LFM3-1.7B comparte arquitectura, parametros (1,73B) y contexto (256K), pero difiere en el comportamiento de rechazo y en el formato de pesos (el base no se distribuye como GGUF en este repo). No se han encontrado en la informacion disponible alternativas comparables con datos verificables.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-BF16 | 1,73B | 256K | lfm-open-license-v1.0 | GGUF BF16 | Variante Uncensored, 15 rechazos en 100 prompts Abliterix |
| LiquidAI/LFM3-1.7B | 1,73B | 256K | lfm-open-license-v1.0 | No disponible | Modelo base oficial |
| Otras alternativas | No disponible | No disponible | No disponible | No disponible | Sin datos en la informacion proporcionada |

## Limitaciones y advertencias

- La modificacion de comportamiento de rechazo puede debilitar las salvaguardas del modelo original; la model card advierte explicitamente de revisar la calidad y seguridad de las salidas para la tarea concreta.
- Riesgo de alucinacion: al ser un modelo de 1,73B, la model card recomienda incluir material de referencia en tareas intensivas en conocimiento y advierte de dificultades con razonamiento complejo multi-paso o programacion autonoma.
- La evaluacion de la variante Uncensored se limita a 100 prompts benignos y a una posicion por prompt; no mide diferencias de respuesta completa ni el porcentaje de capacidad retenida.
- Los resultados de evaluacion aplican solo al setup mostrado; las variantes cuantizadas pueden diferir.
- Idiomas declarados en esta ficha: zh y en; aunque el modelo original menciona 16 idiomas, no se garantiza su calidad en el resto.
- Restricciones de licencia: lfm-open-license-v1.0 (etiquetada como "other"); es necesario revisar los terminos del fichero LICENSE para uso comercial y redistribucion, y conservar avisos de licencia, copyright y atribucion.
- El software de runtime tiene sus propios terminos; la compatibilidad con runtimes concretos no esta confirmada en la informacion disponible.
- No se debe usar el modelo para causar dano o infringir la ley, segun la model card.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-BF16
- Fichero de pesos: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-BF16/blob/main/LFM3-BF16.gguf
- Licencia: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-BF16/blob/main/LICENSE
- Documentacion en ingles: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-BF16/blob/main/docs/en.md
- Documentacion en chino simplificado: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-BF16/blob/main/docs/zh-CN.md
- Documentacion en chino tradicional: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-BF16/blob/main/docs/zh-TW.md
- Documentacion en japones: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-BF16/blob/main/docs/ja.md
- Documentacion en coreano: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-BF16/blob/main/docs/ko.md
- Documentacion en frances: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-BF16/blob/main/docs/fr.md
- Documentacion en portugues: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-BF16/blob/main/docs/pt.md
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Configuracion oficial del modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B/blob/main/config.json
- Tablas de evaluacion originales: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-Archive/blob/main/docs/technical-en.md#modification-and-bf16-evaluation
- Guia original: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-Archive/blob/0d4a72bead862f4d8af4b887877e41c0c9e616ef/README.md
- Ficheros fuente: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-Archive/tree/0d4a72bead862f4d8af4b887877e41c0c9e616ef
- Licencia LFM Open License v1.0: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-BF16/blob/main/LICENSE

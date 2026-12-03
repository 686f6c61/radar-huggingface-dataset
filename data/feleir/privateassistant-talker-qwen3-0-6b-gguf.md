# Feleir/privateassistant-talker-qwen3-0.6b-gguf

## Resumen

PrivateAssistant talker es un ajuste fino por LoRA de Qwen3-0.6B, desarrollado por el proyecto PrivateAssistant (autor Feleir) y distribuido en formato GGUF. Su función no es la de un asistente general, sino la de un componente de "formulación" dentro de un asistente de voz para tablet de cocina que se ejecuta en un dispositivo Android: recibe un texto ya recuperado (por ejemplo, el inicio de un artículo de Wikipedia) o el resultado de una herramienta del asistente, y lo convierte en una o dos frases cortas pronunciables. El modelo no responde nunca a partir de su propio conocimiento; solo reformula el texto que se le entrega.

El modelo cuenta con 596.049.920 parámetros (aproximadamente 0,6 mil millones) y se distribuye en tres cuantizaciones GGUF: Q8_0 (639 MB), Q5_K_M (444 MB) y Q4_K_M (397 MB). La ventana de contexto utilizada por la aplicación es de solo 1.024 tokens, coherente con su tarea de reformulación de fragmentos cortos. Está entrenado exclusivamente en inglés y su licencia es Apache-2.0.

Su relevancia radica en el enfoque de "generación anclada" (grounded generation): cada respuesta se valida contra el texto de entrada mediante comprobaciones deterministas (LookupGuard y ReplyGuard) antes de ser pronunciada, y si falla se recurre a una frase fija. Es un ejemplo práctico de despliegue de un LLM pequeño en el borde (on-device) con salvaguardas externas al modelo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), ajuste fino LoRA fusionado |
| Parámetros totales | 596.049.920 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens (configuración de la app); longitud nativa de Qwen3-0.6B no indicada en la información disponible |
| Tipos de cuantización | Q8_0, Q5_K_M, Q4_K_M |
| Idiomas soportados | inglés (solo inglés; otros idiomas fuera de alcance) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); el adaptador LoRA se fusionó sobre el modelo base |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-0.6B (revisión c1899de), un transformer decoder-only, al que se aplicó un ajuste fino LoRA con rango 32, alpha 64 y dropout 0.05 sobre las siete proyecciones, lo que supone 20,2 millones de pesos entrenables. El entrenamiento usó learning rate 2e-4 con decaimiento coseno tras un calentamiento del 5 %, 2 épocas, batch 4 con acumulación de gradiente 4 (636 pasos, 2 h 50 min en un Apple M2 con float32 sobre MPS), semilla 0 y pérdida calculada únicamente sobre la respuesta y el token de fin de turno. El adaptador se fusionó en el modelo base y después se convirtió a GGUF con convert_hf_to_gguf.py de llama.cpp b12756, omitiendo el peso lm_head atado.

El conjunto de entrenamiento consta de 5.085 filas generadas íntegramente en la máquina del desarrollador, sin datos de uso real: 1.238 filas de respuestas a resultados de herramientas sobre hogares generados aleatoriamente, 240 filas de acuses de recibo y 3.607 filas de consultas (1.800 respuestas y 1.807 rechazos) basadas en los inicios de artículos del volcado wikimedia/wikipedia 20231101.en. Las respuestas candidatas fueron producidas por un modelo profesor local (Qwen3-4B Q4_K_M) y solo se conservaron si superaban las comprobaciones ReplyGuard o LookupGuard de la aplicación. La innovación principal no está en el modelo sino en el sistema: la generación se restringe a texto suministrado y la salida se valida externamente antes de su uso.

## Capacidades

- Reformulación de texto suministrado: convierte un fragmento de Wikipedia en una o dos frases habladas, o responde exactamente "The article doesn't say." si el texto no contiene la respuesta.
- Conversión de resultados de herramientas en lenguaje natural: transforma líneas como "done: Kitchen off." o "failed: The TV isn't reachable." en una o dos frases naturales.
- Respuestas breves a acuses de recibo ("thanks") mediante listas fijas de formulaciones.
- Modo de pensamiento desactivado: el prompt usa ChatML con un bloque think vacío (etiquetas think presentes pero vacías).
- Manejo de preguntas numéricas y de estados on/off dentro del texto de entrada.
- No soporta tool calling ni razonamiento multi-paso por sí mismo; las herramientas las orquesta la aplicación anfitriona.
- Sin capacidades de visión, audio ni multilingües; únicamente inglés.
- No entrenado ni evaluado como asistente general: no responde desde su propio conocimiento.

## Casos de uso

- Asistente de voz doméstico en dispositivo: el modelo formula respuestas habladas a partir de datos recuperados localmente, con la ventaja de que todo el procesamiento ocurre en la tablet sin enviar consultas a la nube.
- Respuestas a preguntas factuales con recuperación previa: dado un fragmento de Wikipedia y una pregunta, genera una respuesta de dos frases o declina explícitamente, lo que encaja en pipelines RAG de dominio cerrado.
- Confirmación hablada de acciones de domótica: convierte el resultado de una herramienta ("done: Kitchen off.") en una frase natural para el usuario, adecuado por su latencia baja y su tamaño reducido.
- Notificación de errores de herramientas: transforma fallos ("failed: The TV isn't reachable.") en mensajes comprensibles, con la ventaja de que el modelo solo reformula información ya verificada.
- Componente de un sistema con verificación externa: útil en arquitecturas donde un guard determinista compara números, nombres y estados antes de emitir la respuesta, como demuestra el proyecto con LookupGuard y ReplyGuard.
- Despliegue en hardware muy limitado: con 397-639 MB en GGUF, puede ejecutarse en dispositivos Android de gama media o en CPUs sin GPU, lo que lo hace apto para prototipos de asistentes embebidos.
- Evaluación de técnicas de generación anclada: sirve como referencia reproducible (scripts y semillas publicados) para investigar cómo restringir un LLM pequeño a texto suministrado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a docs/TALKER.md del repositorio para los resultados del proyecto, pero no incluye cifras de MMLU, HumanEval, GSM8K ni métricas comparables.

## Requisitos de hardware

- VRAM estimada: aproximadamente 0,4-0,7 GB para los pesos en Q4_K_M, Q5_K_M y Q8_0; el contexto de 1.024 tokens añade una caché KV muy reducida.
- GPU recomendadas: no requiere GPU; el proyecto lo ejecuta en una tablet Android. En escritorio funciona en CPU con llama.cpp.
- Cabe en cualquier GPU de consumo (RTX 3060, RTX 4090, etc.) y en hardware móvil; también en Raspberry Pi y similares con llama.cpp.
- Opciones de despliegue: llama.cpp (versión v1.1.0 según la model card), llama-cli, y cualquier runtime compatible con GGUF; no se mencionan vLLM ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada; la ventana de 1.024 tokens y el tamaño del modelo sugieren latencias de decenas de milisegundos por token en CPU moderna, pero no hay cifras publicadas.
- Parámetros de muestreo de la app: temperatura 0,3, top-k 40, top-p 0,95, contexto 1.024, máximo 96 tokens de salida.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| PrivateAssistant talker (este modelo) | 596 M | 1.024 (app) | inglés | Apache-2.0 | GGUF | Ajuste fino especializado en reformulación anclada |
| Qwen/Qwen3-0.6B (base) | 596 M | no disponible en la información | multilingüe | Apache-2.0 | safetensors, GGUF | Modelo general; no restringido a texto suministrado |
| Qwen/Qwen3-4B (profesor del proyecto) | 4 B | no disponible en la información | multilingüe | Apache-2.0 | GGUF | Usado como profesor para generar datos; mayor calidad pero más pesado |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Solo inglés: cualquier otro idioma está explícitamente fuera de alcance.
- No responde desde su propio conocimiento; si se le pregunta sin texto de apoyo, no es fiable.
- Riesgo de alucinación mitigado solo por comprobaciones externas (LookupGuard, ReplyGuard); sin ellas, la salida no debe considerarse verificada.
- No apto para escritura larga, chat general ni uso como asistente conversacional.
- Entrenado con datos sintéticos generados por un profesor local; puede heredar sesgos o errores del profesor y de los artículos de Wikipedia (CC BY-SA).
- Los datos de entrenamiento no incluyen datos personales ni grabaciones reales, pero el modelo no se ha evaluado para usos sensibles.
- La licencia Apache-2.0 permite uso comercial, pero el proyecto advierte que no debe usarse donde una respuesta no comprobada pueda causar daño.
- El metadato general.name del GGUF contiene un valor residual de la conversión ("Convert 1qkP"), conservado porque la app fija los bytes.
- Contexto muy limitado (1.024 tokens): no admite documentos largos ni conversaciones multi-turno extensas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Feleir/privateassistant-talker-qwen3-0.6b-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Repositorio del proyecto: https://github.com/feleir/privateassistant
- Profesor utilizado: https://huggingface.co/Qwen/Qwen3-4B-GGUF
- Dataset de Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
- Paper de referencia (arxiv:2505.09388): https://arxiv.org/abs/2505.09388

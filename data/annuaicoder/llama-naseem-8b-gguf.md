# annuaicoder/Llama-Naseem-8B-GGUF

## Resumen
Llama-Naseem-8B es un ajuste fino supervisado (SFT) experimental del modelo Meta Llama 3.1 8B Instruct, desarrollado por el autor annuaicoder ("Anas") y publicado como un único artefacto GGUF autocontenido de 5.036.999.808 bytes (4,69 GiB). El modelo explora si un LLM pequeño puede identificar el pasaje relevante dentro de un par de extractos, responder en inglés sencillo a preguntas sobre mieloma múltiple y referirse al pasaje de apoyo por su número.

La adaptación se realizó mediante LoRA sobre los cuatro bloques finales del transformer decoder-only original, con 425.984 parámetros entrenables, y el resultado se fusionó en el GGUF que se distribuye. La arquitectura subyacente es la de Llama 3.1 8B: 32 capas, tamaño oculto de 4.096, 32 cabezas de consulta, 8 cabezas clave/valor, dimensión de cabeza 128 y tokenizador BPE byte-level de 128.256 entradas.

Es relevante ahora como ejemplo de publicación de un ajuste fino médico de nicho en formato listo para Ollama y llama.cpp, con verificación de integridad mediante SHA256SUMS y utilidades de conversión a Safetensors incluidas en el repositorio. El autor lo presenta explícitamente como una release de investigación experimental, no como una herramienta clínica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama), 32 capas, hidden size 4.096, 32 cabezas Q, 8 cabezas KV, head dim 128 |
| Parametros totales | 8.030.261.248 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 131.072 posiciones en la configuración base; 8.192 tokens en el ajuste de Ollama; 2.048 tokens en la demo |
| Tipos de cuantizacion | GGUF cuantizado (el checkpoint de partida fue la distribución Q4_K_M de Ollama); conversión a FP16 mediante script incluido |
| Idiomas soportados | Inglés (en) |
| Licencia | llama3.1 |
| Formato de pesos | GGUF (artefacto principal, 4,69 GiB); Safetensors FP16 generables con `convert_to_safetensors.py` (10 shards) |

## Arquitectura y entrenamiento
El modelo parte de la distribución Q4_K_M de Ollama del checkpoint instruct de Llama 3.1 8B. Transformers des-cuantizó ese checkpoint para entrenar en bfloat16 sobre un host AMD Ryzen AI Max+ 395. La adaptación consistió en LoRA con 425.984 parámetros entrenables aplicados a los cuatro bloques finales del modelo.

El GGUF final incluye la actualización aprendida, de modo que puede usarse directamente sin adaptador separado ni una segunda descarga del modelo base. El repositorio acompaña el peso con un Modelfile para la plantilla de chat de Ollama, instrucciones de sistema, un fichero SHA256SUMS y un conversor probado que restaura los nombres de tensor de Transformers y el orden rotatorio, expande los tensores cuantizados y escribe diez shards FP16 de Safetensors. El propio autor advierte que expandir valores cuantizados no recupera la información ya eliminada por la cuantización previa. La aplicación original de desarrollo incluía búsqueda web, revisión de fuentes, enrutado de conversación y lectura de informes, pero esos servicios quedan fuera del fichero de pesos.

## Capacidades
- Generación de texto conversacional en inglés con plantilla de chat de Llama 3.
- Respuesta a preguntas educativas sobre mieloma múltiple en inglés sencillo.
- Selección de fuente: identificación del pasaje relevante dentro de un par de extractos y referencia al pasaje de apoyo por número.
- Soporte de preguntas de seguimiento y evaluación de las mismas.
- Formato de chat compatible con Ollama (`chat_format="llama-3"` en llama.cpp).
- Etiquetas think: no mencionadas en la model card.
- Tool calling, function calling, agentes, visión, audio y razonamiento multi-paso: no disponibles o no documentados en la información proporcionada.
- Multilingüismo: solo inglés declarado.

## Casos de uso
- Educación médica general sobre mieloma múltiple: el modelo responde en inglés sencillo a preguntas como la expansión de la abreviatura MGUS, con instrucciones de sistema que limitan la respuesta a educación general y evitan consejo médico individual.
- Experimentos de selección de fuente: dado un par de extractos, el modelo identifica el pasaje relevante y lo cita por número, útil para evaluar la fiabilidad de citas en pipelines de recuperación aumentada.
- Evaluación de preguntas de seguimiento: permite estudiar cómo un modelo de 8B mantiene el hilo de una conversación educativa y si repite respuestas previas.
- Despliegue local con Ollama: con `ollama create` y el Modelfile incluido se levanta un asistente educativo en estaciones de trabajo sin GPU dedicada, usando inferencia en CPU.
- Integración en Python con llama.cpp: la API `create_chat_completion` permite incrustar el modelo en scripts de evaluación con `temperature=0` y `max_tokens` acotados para respuestas deterministas.
- Conversión y estudio en Transformers: el script de conversión a Safetensors FP16 facilita analizar el ajuste LoRA fusionado con herramientas estándar de Hugging Face.
- Verificación de integridad en distribución: el fichero SHA256SUMS permite validar el peso y los ficheros de soporte antes de desplegar el modelo en un entorno controlado.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- Memoria en CPU: el proceso de llama.cpp alcanzó un pico de 8,05 GiB de memoria residente en pruebas con prompts cortos; el proceso de Transformers alcanzó 14,55 GiB.
- Estimación de partida: 10-12 GiB de RAM disponible para el GGUF o 24 GiB para la copia convertida, más margen para otros programas.
- Almacenamiento: el GGUF ocupa 4,69 GiB; la conversión FP16 requiere unos 15 GiB adicionales de disco.
- GPU: no se documentan GPU recomendadas ni requisitos de VRAM en la información proporcionada; el ejemplo de Python usa `n_gpu_layers=0`, es decir, inferencia en CPU.
- Despliegue: Ollama (`ollama create` con el Modelfile incluido) y llama.cpp / llama-cpp-python 0.3.38; también Transformers 5.1.0 con Safetensors tras la conversión.
- Latencia y throughput: no disponibles; el autor indica que el rendimiento y el uso de memoria varían según runtime, concurrencia y longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-Naseem-8B | 8.030.261.248 | 131.072 base; 8.192 en Ollama; 2.048 en demo | SFT médico (mieloma múltiple) sobre Llama 3.1 8B Instruct | llama3.1 | GGUF en Hugging Face; conversión a Safetensors incluida |
| Meta Llama 3.1 8B Instruct | 8B (familia) | 131.072 | Modelo base instructivo general | llama3.1 | Pesos oficiales en Hugging Face |
| Modelos médicos de 8B ajustados con LoRA | No disponible | No disponible | Ajustes de nicho sobre bases abiertas | Variable | Variable |

El modelo comparte arquitectura, tokenizador y licencia con Meta Llama 3.1 8B Instruct, del que se diferencia únicamente por el ajuste LoRA de 425.984 parámetros en los cuatro bloques finales y por la distribución en GGUF listo para Ollama. No se dispone de datos de benchmarks que permitan comparar su rendimiento con el modelo base ni con otras alternativas médicas.

## Limitaciones y advertencias
- El autor declara que la precisión médica, la fiabilidad de las citas y la idoneidad para cuidado individual no están establecidas.
- El modelo puede producir errores plausibles, inventar fuentes o repetir una respuesta anterior.
- Es una release de investigación experimental; para decisiones médicas individuales debe consultarse a un profesional cualificado.
- Solo soporta inglés; no hay capacidades multilingües documentadas.
- La licencia llama3.1 impone las restricciones de la licencia de Llama 3.1 para uso comercial y redistribución.
- El contexto efectivo en los ejemplos de despliegue se limita a 2.048 tokens (demo) o 8.192 tokens (Ollama), muy por debajo de las 131.072 posiciones de la configuración base.
- La conversión a FP16 no recupera la información perdida por la cuantización Q4_K_M del checkpoint de partida.
- La búsqueda web, la revisión de fuentes y el enrutado de conversación de la aplicación original no forman parte del fichero de pesos.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, sin evidencia de validación por la comunidad.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/annuaicoder/Llama-Naseem-8B-GGUF
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Índice de wheels de llama-cpp-python: https://llama-cpp-python.readthedocs.io/en/latest/
- Wheels CPU de llama-cpp-python: https://abetlen.github.io/llama-cpp-python/whl/cpu

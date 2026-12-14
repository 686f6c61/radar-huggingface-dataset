# ggufvault/Mistral-7B-v0.1-i1-GGUF

## Resumen

Mistral-7B-v0.1-i1-GGUF es una distribución de pesos cuantizados en formato GGUF del modelo base Mistral-7B-v0.1, publicado por el usuario ggufvault. No se trata de un modelo nuevo, sino de una conversión optimizada para inferencia local: el modelo original lo desarrolló Mistral AI y esta versión aplica cuantización no lineal de tipo IQ (importance matrix) mediante llama.cpp para reducir el peso de 14,5 GB en precisión FP16 a 4,25 GB en el perfil IQ4_NL.

El modelo subyacente es un transformer decoder-only de 7.241.732.096 parámetros (7,24B) con arquitectura MistralForCausalLM, ventana de contexto de 32.768 tokens y licencia Apache 2.0. Es un modelo de generación de texto preentrenado, sin ajuste por instrucciones ni alineamiento por RLHF, lo que condiciona su uso: rinde bien en continuación de texto y tareas de base, pero no está afinado para seguir instrucciones conversacionales de forma fiable.

La relevancia de esta ficha es práctica: permite ejecutar un modelo de 7B con contexto de 32K en hardware de consumo (a partir de unos 5,2 GB de VRAM/RAM) usando Ollama, llama.cpp, LM Studio o Jan. El repositorio incluye únicamente el perfil IQ4_NL; los perfiles K-quant estándar (Q8_0, Q6_K, Q5_K_M, Q4_K_M) se distribuyen en un repositorio separado del mismo autor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MistralForCausalLM (transformer decoder-only) |
| Parámetros totales | 7.241.732.096 (7,24B) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantización | IQ4_NL (iMatrix, ~4,50 bpw); perfiles K-quant en repositorio separado |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); repo de 4,3 GB |
| Tamaño del archivo IQ4_NL | 4,25 GB |
| RAM/VRAM mínima (IQ4_NL) | ~5,2 GB |
| Modelo base | mistralai/Mistral-7B-v0.1 |
| Cuantizado por | ggufvault |

## Arquitectura y entrenamiento

La arquitectura es la del Mistral-7B-v0.1 original: un transformer decoder-only con atención de ventana deslizante (sliding window attention) que permite alcanzar 32.768 tokens de contexto teórico. La model card de esta distribución no detalla el dataset de entrenamiento, el número de tokens ni si hubo fases de RLHF o DPO; esos datos corresponden al modelo base de Mistral AI y no se reproducen aquí. El modelo es de tipo pretrained, es decir, sin ajuste por instrucciones.

La innovación técnica de esta distribución es la cuantización. Se aplica un perfil IQ4_NL construido con importance matrix (imatrix) y clustering no lineal, con protección de tensores de salida y embeddings en Q8_0 (perfil `sota_protect`, corpus de referencia `bartowski_v6`). Según el autor, este perfil rinde por encima de Q4_K_S con un tamaño similar. Los I-quants ofrecen mejor calidad por bit a ≤4,5 bpw en GPUs con cuBLAS, rocBLAS o Metal, aunque son algo más lentos en inferencia pura por CPU.

## Capacidades

- Generación de texto autoregresiva y continuación de texto en inglés.
- Razonamiento y respuesta a preguntas de conocimiento general, con las limitaciones propias de un modelo pretrained sin alineamiento.
- Generación de código y matemáticas básicas, sin garantías de corrección en tareas complejas.
- Ventana de contexto de 32.768 tokens, útil para documentos largos y conversaciones multi-turno extensas.
- Compatibilidad con tool calling nativo a través de llama-server con el flag `--jinja` (depende del runtime, no del modelo base).
- Despliegue en Ollama, llama.cpp, LM Studio, Jan, KoboldCpp y Open WebUI.
- Capacidades multilingües: limitadas al inglés según la model card; el modelo base tiene cierto multilingüismo no documentado aquí.
- No incluye modo thinking, visión ni audio.

## Casos de uso

- Inferencia local en portátil o estación de trabajo: con 4,25 GB de pesos y ~5,2 GB de VRAM/RAM, el modelo cabe en GPUs de consumo como RTX 3060 12 GB, RTX 4060 Ti 16 GB o incluso en CPU con suficiente RAM, lo que permite prototipar sin coste de API.
- Generación de texto y continuación de documentos: al ser un modelo pretrained, es adecuado para completar texto, redactar borradores y tareas de escritura asistida donde no se requiere un formato de instrucciones estricto.
- Procesamiento de documentos largos: los 32K tokens de contexto permiten resumir o analizar contratos, artículos o informes de decenas de páginas en una sola pasada.
- Backend de pruebas para pipelines de IA: sirve como modelo de referencia barato para validar integraciones con llama-server, Open WebUI o clientes compatibles con OpenAI antes de pasar a modelos mayores.
- Experimentación con cuantización: útil para investigadores que comparan perfiles IQ frente a K-quant en calidad y velocidad sobre el mismo modelo base.
- Despliegue en entornos sin conexión o con requisitos de privacidad: al ejecutarse íntegramente en local, los datos no salen del equipo, lo que encaja en escenarios con datos sensibles.
- Educación y docencia: permite demostrar el funcionamiento de un LLM de 7B con contexto largo en hardware asequible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni comparativas numéricas frente a otros modelos o cuantizaciones; solo afirma cualitativamente que IQ4_NL supera a Q4_K_S con tamaño similar.

## Requisitos de hardware

- VRAM/RAM estimada para IQ4_NL: ~5,2 GB (4,25 GB de pesos más margen para KV-cache).
- GPU recomendadas: cualquier GPU con ≥6 GB de VRAM para offload completo; RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090, A100 y H100 funcionan con holgura.
- Cabe en GPU de consumo: sí, en modelos con 6 GB o más de VRAM; con menos VRAM se puede hacer offload híbrido a RAM del sistema.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), Ollama, LM Studio, Jan, KoboldCpp, Open WebUI.
- Configuración recomendada: `-ngl 99` para offload completo, `-c 32768` para contexto máximo, Flash Attention activada cuando el runtime lo soporte.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral-7B-v0.1-i1-GGUF (este) | 7,24B | 32.768 | GGUF IQ4_NL | Apache 2.0 | Hugging Face (ggufvault) |
| mistralai/Mistral-7B-v0.1 (original) | 7,24B | 32.768 | safetensors | Apache 2.0 | Hugging Face (Mistral AI) |
| ggufvault/Mistral-7B-v0.1-GGUF | 7,24B | 32.768 | GGUF K-quant | Apache 2.0 | Hugging Face (mismo autor) |

La comparación con otros modelos de la misma categoría (Llama 2 7B, Llama 3 8B, Gemma 7B) no está disponible en la información proporcionada; no se aportan datos de rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Modelo pretrained sin ajuste por instrucciones: no sigue instrucciones de forma fiable y puede producir continuaciones incoherentes en formato conversacional.
- Riesgo de alucinación inherente a un modelo de 7B sin alineamiento; no apto para producción en tareas de alta precisión sin validación.
- Idiomas: la model card declara únicamente inglés; el rendimiento en castellano no está garantizado.
- Sesgos: no documentados en la información disponible, pero esperables en un modelo entrenado con datos web sin filtrado explícito.
- Licencia Apache 2.0: permite uso comercial, pero el usuario debe verificar las condiciones del modelo base de Mistral AI y cumplir la atribución correspondiente.
- La cuantización IQ4_NL introduce pérdida de precisión respecto a FP16; en tareas sensibles conviene comparar con perfiles de mayor bit depth.
- El repositorio solo distribuye IQ4_NL; para otros perfiles hay que acudir al repositorio K-quant del mismo autor.
- Sin datos de benchmarks ni de throughput publicados: la evaluación de rendimiento queda a cargo del usuario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Mistral-7B-v0.1-i1-GGUF
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-v0.1
- Repositorio K-quant del mismo autor: https://huggingface.co/ggufvault/Mistral-7B-v0.1-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Matriz de características de cuantización de llama.cpp: https://github.com/ggml-org/llama.cpp/wiki/Feature-matrix
- Análisis de cuantización GGUF de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9

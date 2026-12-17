# kiel2/Kiel-2.2-Sol

## Resumen

Kiel-2.2-Sol es un modelo de lenguaje causal de tipo instructivo desarrollado por KielTech, presentado como un ajuste fino (SFT) de Kiel-2.1-Sol y distribuido como pesos fusionados independientes en formato safetensors. Con 3.212.749.824 parámetros (aproximadamente 3,2 mil millones), está orientado a razonamiento lógico complejo, generación de código avanzado (incluidos flujos asíncronos en Python) y ejecución de tareas multidominio con seguimiento estricto de instrucciones.

El modelo se posiciona como el motor de inteligencia textual del ecosistema Kiel AI Suite, integrado con KielForge y con los conjuntos Kiel-2-OCR/VQA. Su relevancia radica en que se ofrece como un modelo autónomo listo para desplegar en motores de servicio de alto rendimiento como vLLM o Text Generation Inference (TGI), sin dependencias de envoltorios PEFT, lo que simplifica su integración en backends de APIs comerciales.

La información pública disponible es limitada: la model card no detalla la longitud de contexto, los datos de entrenamiento, los benchmarks ni la licencia, y el repositorio acumula muy pocas descargas (17) y ningún "like" en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (familia llama, segun tags del Hub); detalles internos no disponibles |
| Parametros totales | 3.212.749.824 (aproximadamente 3,2 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la model card; los pesos se publican en FP16 |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | No disponible |
| Formato de pesos | Safetensors (FP16) |

## Arquitectura y entrenamiento

Kiel-2.2-Sol es un modelo de lenguaje causal basado en la arquitectura transformer de la familia llama, según las etiquetas del Hub. Se distribuye como pesos fusionados completamente independientes ("fully merged standalone weights"), lo que indica que el ajuste se ha integrado en el modelo base Kiel-2.1-Sol en lugar de entregarse como adaptadores separados. El modelo base declarado es kiel2/Kiel-2.1-Sol, y la etiqueta "sft" confirma que el entrenamiento posterior se realizó mediante supervisión fina (supervised fine-tuning).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni sobre innovaciones técnicas específicas (decodificación especulativa, atención lineal u otras). Tampoco se documenta la longitud de contexto soportada. La model card únicamente indica que los pesos están optimizados en FP16 para servicio en la nube de alto rendimiento y que el modelo está pensado para ejecutarse con `trust_remote_code=True` en la librería transformers.

## Capacidades

- Generación de texto conversacional multi-turno en inglés.
- Razonamiento lógico complejo y resolución de problemas multidominio.
- Generación de código, con énfasis declarado en patrones avanzados como flujos asíncronos en Python (asyncio, aiohttp).
- Razonamiento sobre arquitectura de software.
- Seguimiento estricto de instrucciones ("strict instruction-following").
- Compatibilidad con Text Generation Inference y endpoints compatibles, según las etiquetas del Hub.
- No se documenta soporte de tool calling, function calling, agentes, modo de razonamiento explícito (etiquetas think), visión ni audio.

## Casos de uso

- Asistentes conversacionales y barras laterales de chat: el modelo está diseñado como motor textual para interfaces de chat responsivas, con formato de prompt de sistema y usuario documentado en la model card.
- Generación de código asíncrono en Python: puede generar funciones con asyncio y aiohttp para obtener cargas JSON de forma concurrente, un caso de uso ilustrado explícitamente en el ejemplo oficial.
- Ayuda al desarrollo y revisión de arquitectura de software: el modelo declara capacidades de razonamiento sobre patrones de diseño y estructura de sistemas.
- Backend de APIs comerciales: al distribuirse como pesos fusionados en safetensors, puede desplegarse directamente en vLLM o TGI como motor generativo principal.
- Automatización de tareas multidominio con instrucciones estrictas: adecuado para pipelines donde se requiere adherencia precisa al formato y a las restricciones indicadas en el prompt.
- Integración en el ecosistema Kiel AI Suite: la model card lo describe como el núcleo textual que se combina con KielForge y los conjuntos Kiel-2-OCR/VQA para flujos que requieran texto junto a OCR o respuesta visual.
- Prototipado rápido con transformers: el código de ejemplo permite cargar el modelo con `AutoModelForCausalLM` y `AutoTokenizer` sin dependencias adicionales de PEFT.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 6,5 GB solo para pesos (3,2 B parámetros x 2 bytes), más overhead de activaciones y caché KV; en la práctica, entre 7 y 9 GB según longitud de contexto y lote.
- En cuantización de 8 bits: alrededor de 3,5 a 4 GB de pesos; en 4 bits: alrededor de 2 GB, aunque la model card no publica cuantizaciones oficiales.
- GPU recomendadas: A100, H100 o L40S para servicio de alto rendimiento con vLLM o TGI; también cabe en GPUs de consumo como RTX 4090 (24 GB), RTX 3090 (24 GB) y, con cuantización, en GPUs de 8 a 12 GB.
- Opciones de despliegue: vLLM y Text Generation Inference (TGI), mencionados explícitamente en la model card; transformers como vía directa; llama.cpp u Ollama no están documentados oficialmente, aunque serían viables convirtiendo los pesos a GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Kiel-2.2-Sol | 3,2 B | No disponible | No disponible | Hugging Face (kiel2/Kiel-2.2-Sol) |
| Kiel-2.1-Sol | No disponible | No disponible | No disponible | Hugging Face (modelo base) |
| Alternativas de ~3 B (p. ej. Llama 3.2 3B, Qwen2.5 3B) | 3 B aprox. | 128 K en Llama 3.2 3B; 32 K en Qwen2.5 3B | Llama Community License / Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo para Kiel-2.2-Sol, por lo que la comparativa se limita a parámetros, licencia y disponibilidad. Las cifras de contexto y licencia de los modelos alternativos citados provienen de conocimiento general y no de la información proporcionada en esta ficha.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al ser un modelo entrenado principalmente en inglés, es previsible un sesgo hacia contenido y convenciones anglófonas.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad ni benchmarks que permitan estimarlo; en un modelo de 3,2 B es esperable una tasa de alucinación superior a la de modelos de mayor tamaño.
- Limitaciones de contexto e idioma: la longitud de contexto no está documentada y el único idioma declarado es el inglés; no hay soporte multilingüe confirmado.
- Restricciones de licencia: la licencia no está disponible, lo que impide confirmar si se permite uso comercial; debe consultarse con el autor antes de desplegarlo en producción.
- Caveats para producción: el modelo requiere `trust_remote_code=True`, lo que implica ejecutar código remoto del repositorio; conviene auditar dicho código antes de usarlo. El repositorio tiene muy pocas descargas (17) y ningún "like", sin benchmarks ni documentación de entrenamiento, por lo que su madurez y reproducibilidad no están verificadas.
- La model card menciona integración con otros componentes del ecosistema Kiel (KielForge, Kiel-2-OCR/VQA) sin documentar interfaces ni compatibilidad técnica.

## Enlaces

- Hugging Face: https://huggingface.co/kiel2/Kiel-2.2-Sol
- Modelo base: https://huggingface.co/kiel2/Kiel-2.1-Sol

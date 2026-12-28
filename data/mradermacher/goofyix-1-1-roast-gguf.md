# mradermacher/Goofyix-1.1-Roast-GGUF

## Resumen

Goofyix-1.1-Roast-GGUF es la colección de cuantizaciones GGUF, generada por mradermacher, del modelo Convergent-ch/Goofyix-1.1-Roast, un fine-tune de tipo LoRA orientado a conversación con un tono humorístico y de "roast" (burla amistosa). El modelo base pertenece a la familia Qwen 3.5 según las etiquetas de la model card y se distribuye bajo licencia Apache 2.0, lo que permite uso comercial y modificación sin restricciones adicionales.

El interés de esta publicación reside en que ofrece el modelo empaquetado en formatos listos para ejecución local con llama.cpp, Ollama y otros motores compatibles con GGUF, con cuantizaciones que van desde 0,5 GB (Q2_K) hasta 1,6 GB (f16). Esto lo convierte en una opción práctica para desplegar un pequeño modelo conversacional en hardware de consumo, manteniendo el carácter específico del fine-tune (respuestas con humor y réplica mordaz en inglés).

La ficha cubre la publicación GGUF; los datos de arquitectura, entrenamiento y capacidades del modelo original no están detallados en la información disponible y se indican como no disponibles cuando corresponde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiquetado como qwen3.5; probable arquitectura transformer, sin confirmar en la informacion) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, IQ4_XS, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas a partir de pesos Hugging Face) |

## Arquitectura y entrenamiento

La model card de esta publicación no describe la arquitectura del modelo subyacente: solo indica que se trata de cuantizaciones estáticas del modelo Convergent-ch/Goofyix-1.1-Roast, convertidas desde el formato Hugging Face ("convert_type: hf") y con el tensor de salida cuantizado ("output_tensor_quantised: 1"). Las etiquetas atribuyen el modelo a la familia Qwen 3.5 y lo describen como un fine-tune mediante LoRA.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, si se aplicó RLHF o DPO, ni sobre innovaciones técnicas concretas. El propósito declarado del ajuste es dotar al modelo de un estilo conversacional humorístico orientado a "roast" y respuestas divertidas, en inglés.

## Capacidades

- Generación de texto conversacional en inglés con un estilo humorístico y de réplica mordaz ("roast"), según las etiquetas del modelo.
- Conversación multi-turno en el contexto que soporte el modelo base (longitud de contexto no disponible).
- Ejecución local mediante formatos GGUF compatibles con llama.cpp y Ollama.
- Compatibilidad con endpoints (etiqueta endpoints_compatible).
- Soporte de tool calling, agentes, visión, audio o razonamiento matemático: no disponible en la información proporcionada.
- Capacidades multilingües: solo inglés declarado.

## Casos de uso

- Chatbots con personalidad humorística para comunidades y foros: el modelo está ajustado específicamente para respuestas con tono de burla amistosa en inglés, por lo que encaja en bots de entretenimiento dentro de servidores de Discord o plataformas similares.
- Generación de contenido satírico para blogs y newsletters: puede producir réplicas ingeniosas sobre temas propuestos por el usuario, ejecutándose en local sin enviar datos a servicios externos.
- Prototipado de asistentes conversacionales en hardware de consumo: las cuantizaciones de 0,5 GB a 0,9 GB permiten probar el modelo en portátiles o mini-PCs con Ollama o llama.cpp antes de invertir en infraestructura mayor.
- Juguetes o demos para eventos y hackathones: el pequeño tamaño de los pesos permite incluirlo en demos locales sin depender de la nube, con la licencia Apache 2.0 facilitando la distribución de la demo.
- Aplicaciones de ocio en escritorio (mascotas virtuales, asistentes con carácter): el fine-tune de "roast" ofrece una interacción más entretenida que un asistente genérico para este tipo de productos.
- Investigación sobre fine-tuning LoRA aplicado a estilos conversacionales: este modelo sirve como referencia práctica de un LoRA de tono humorístico sobre una base Qwen 3.5, con pesos GGUF listos para comparar con el modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según el tamaño de los archivos GGUF: aproximadamente 0,5 GB en Q2_K y Q3_K_S, 0,6-0,7 GB en Q4 y Q5, 0,9 GB en Q8_0 y 1,6 GB en f16, a los que hay que sumar el contexto KV cache (depende de la longitud de contexto, no disponible).
- GPU recomendadas: el modelo cabe en cualquier GPU de consumo; incluso CPU con suficiente RAM puede ejecutar las cuantizaciones bajas.
- GPU de consumo compatibles: RTX 3060, RTX 4060, RTX 4090 y similares sobran para todas las cuantizaciones; también funciona en iGPUs y Apple Silicon con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama (etiqueta ollama), y motores compatibles con GGUF; la etiqueta endpoints_compatible sugiere uso con servidores de inferencia compatibles con la API de endpoints.
- Latencia y throughput estimados: no disponibles; al tratarse de un modelo pequeño cuantizado, se espera baja latencia en GPU de consumo, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Goofyix-1.1-Roast-GGUF | no disponible | no disponible | GGUF (12 cuantizaciones) | Apache 2.0 | Hugging Face, 1948 descargas |
| Convergent-ch/Goofyix-1.1-Roast | no disponible | no disponible | Hugging Face (transformers) | Apache 2.0 | Hugging Face (modelo base) |
| Modelos comparables de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para comparar con alternativas concretas de la misma categoría (pequeños modelos conversacionales con ajuste de estilo).

## Limitaciones y advertencias

- Solo soporta inglés; no se declaran capacidades multilingües.
- No hay información publicada sobre sesgos, alucinación o calidad de las respuestas fuera del estilo para el que fue ajustado.
- El ajuste orientado a "roast" puede producir respuestas ofensivas o inapropiadas según el contexto; conviene filtrar o limitar su uso en aplicaciones de cara al público.
- La longitud de contexto no está disponible, por lo que no se puede garantizar el comportamiento en conversaciones largas.
- Licencia Apache 2.0: permite uso comercial, modificación y redistribución con atribución y aviso de cambios; no impone restricciones de uso adicionales.
- Al ser un fine-tune LoRA sobre una base Qwen 3.5, hereda las limitaciones del modelo base, que no se detallan en la model card.
- El alcance de los parámetros del modelo no está verificado en la información de Hugging Face; no se deben inferir tamaños de pesos ni requisitos de VRAM a partir de él.

## Enlaces

- Publicación GGUF: https://huggingface.co/mradermacher/Goofyix-1.1-Roast-GGUF
- Modelo base: https://huggingface.co/Convergent-ch/Goofyix-1.1-Roast
- Página de resumen de cuantizaciones: https://hf.tst.eu/model#Goofyix-1.1-Roast-GGUF
- Peticiones de cuantización de mradermacher: https://huggingface.co/mradermacher/model_requests
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9

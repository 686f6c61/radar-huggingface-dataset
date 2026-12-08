# LuminoLex/LuminoLex-1.7B

## Resumen

LuminoLex-1.7B es un modelo de lenguaje causal experimental de tipo Mixture-of-Experts (MoE) disperso, desarrollado por LuminoLex AI Lab y publicado bajo licencia Apache 2.0. Está entrenado desde cero sobre aproximadamente 35.000 millones de tokens en inglés y se presenta como una alternativa compacta orientada a inferencia de baja latencia en GPUs de consumo. El checkpoint se empaqueta en un contenedor de 1.699.863.296 parámetros físicos, aunque el número de parámetros efectivamente entrenados es de 849.307.850 y los activos por token ascienden a 373.920.384.

La arquitectura combina atención con grouped-query attention (24 cabezas de consulta y 8 de clave-valor), 18 capas entrenadas dentro de un contenedor de 20 capas con tamaño oculto de 1.536, y un esquema de enrutamiento top-6 sobre 32 bancos de expertos activos más un experto compartido siempre activo. Los pesos se distribuyen en BF16 y el modelo requiere `trust_remote_code=True` por incluir código propio.

Su relevancia actual es limitada pero concreta: ofrece un punto de partida ligero para experimentación con arquitecturas MoE dispersas y para escenarios de generación de texto en inglés donde el coste computacional y la huella de memoria son críticos. La ventana de contexto es de solo 1.024 tokens, lo que restringe su uso a interacciones cortas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal MoE disperso (18 capas entrenadas en contenedor de 20, hidden size 1.536) |
| Parametros totales | 1.699.863.296 (contenedor); 849.307.850 efectivamente entrenados |
| Parametros activos | 373.920.384 por token (nominal de contenedor: 409.869.056) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en BF16; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (BF16), con código propio (`trust_remote_code=True`) |

## Arquitectura y entrenamiento

El modelo es un transformer causal con capas MoE dispersas. Cada capa activa enruta cada token hacia los 6 expertos más relevantes de un total de 32 bancos activos, sumando además un experto compartido que permanece siempre activo. El contenedor físico aloja 64 slots de expertos por capa, pero los slots 32 a 63 están enmascarados mediante un sesgo de puerta de enrutamiento de -9984, de modo que nunca se seleccionan en inferencia. Las capas 18 y 19 del contenedor son capas de relleno de identidad sin pesos entrenados. La atención usa grouped-query attention con 24 cabezas de consulta y 8 de clave-valor, y los embeddings están atados (tied embeddings).

El entrenamiento se realizó desde cero sobre aproximadamente 35.000 millones de tokens en inglés. La model card no detalla la composición del dataset, ni si hubo fases de RLHF, DPO o ajuste por instrucciones, ni innovaciones adicionales como decodificación especulativa o atención lineal. El prompt de chat sigue el formato simple `User: {prompt}\nAssistant:`, aplicado mediante `apply_chat_template`.

## Capacidades

- Generación de texto causal en inglés con decodificación autoregresiva estándar.
- Conversación de un solo turno o multi-turno muy corto, limitada por la ventana de 1.024 tokens.
- Razonamiento básico y respuesta a preguntas simples (el ejemplo de la model card es "What is the capital of Japan?").
- Eficiencia computacional: solo ~374M parámetros activos por token, lo que reduce el coste de cómputo frente a un modelo denso del mismo tamaño de contenedor.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingüe más allá del inglés.
- No se documenta modo de razonamiento explícito, visión ni audio.

## Casos de uso

- Experimentación con arquitecturas MoE: el modelo sirve como banco de pruebas para investigar enrutamiento disperso, enmascaramiento de expertos y eficiencia de parámetros activos en un contenedor pequeño.
- Generación de texto de baja latencia en GPU de consumo: su huella reducida y sus ~374M parámetros activos permiten desplegarlo en tarjetas modestas para tareas de completado corto.
- Clasificación o etiquetado ligero de textos cortos en inglés: con prompts de pocas decenas de tokens cabe holgadamente en la ventana de 1.024 tokens.
- Prototipado de chatbots de dominio acotado: para preguntas frecuentes o respuestas de una o dos frases donde no se requiere contexto largo.
- Evaluación comparativa de checkpoints: útil como línea base MoE frente a modelos densos de tamaño similar en estudios de ablación.
- Generación de descripciones o resúmenes de una sola frase: adecuado para pipelines donde la salida es breve y el coste por token importa.
- Docencia y demostraciones: su licencia Apache 2.0 y su tamaño permiten incluirlo en materiales educativos sobre transformers y MoE sin restricciones de uso comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada en BF16: en torno a 3,4 GB solo para pesos (el tamaño del repo es de 3,4 GB), más overhead de activaciones y caché KV; presupuesto práctico de 4 a 6 GB en GPU.
- VRAM estimada en cuantización de 8 bits: aproximadamente 1,7 a 2 GB de pesos, no documentada oficialmente.
- VRAM estimada en cuantización de 4 bits: aproximadamente 0,9 a 1,2 GB de pesos, no documentada oficialmente.
- GPU recomendadas: cualquier GPU de consumo con 6 GB o más (RTX 3060, RTX 4060, RTX 4070, RTX 4090); en datacenter, A100 o H100 sobredimensionadas para este tamaño.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060 de 12 GB y superiores; en tarjetas de 4 a 6 GB puede requerir cuantización.
- Opciones de despliegue: transformers con `trust_remote_code=True` (soporte nativo documentado); vLLM, llama.cpp, Ollama y TGI no están confirmados por el autor y requerirían conversión o soporte del código propio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Parámetros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LuminoLex-1.7B | 1,70B (849M entrenados) | 374M | 1.024 | Apache 2.0 | Hugging Face |
| Modelos densos de ~1,5B (categoría general) | ~1,5B | ~1,5B | Variable, habitualmente 2K-8K | Variable | Hugging Face |
| Modelos MoE pequeños de ~2B | ~2B | Variable | Variable | Variable | Hugging Face |

No se dispone de datos de benchmarks que permitan una comparación cuantitativa con alternativas concretas. La comparativa se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- Modelo experimental: la propia model card advierte de salidas inexactas, repetitivas o inconsistentes en razonamiento multi-paso, aritmética, formato estricto y generación de código.
- Ventana de contexto muy corta (1.024 tokens), insuficiente para documentos largos, conversaciones extensas o agentes con historial.
- Solo inglés: no hay soporte documentado de otros idiomas.
- Riesgo elevado de alucinación por el tamaño reducido y los 35.000 millones de tokens de entrenamiento, un volumen bajo para estándares actuales.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del autor; conviene auditar el repositorio antes de usarlo en producción.
- No se documentan fases de alineación (RLHF/DPO), por lo que cabe esperar respuestas poco ajustadas a instrucciones y posibles sesgos no mitigados.
- Uso previsto según el autor: investigación y evaluación; no está validado para producción.
- Licencia Apache 2.0: permite uso comercial, pero sin garantías del autor.
- El contenedor de 1,7B incluye capas y expertos enmascarados; herramientas que inspeccionen el checkpoint sin tener en cuenta el enrutamiento pueden reportar cifras de parámetros engañosas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LuminoLex/LuminoLex-1.7B
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.

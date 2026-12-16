# FabrizzioSV/qwen3-4b-comprafacil-es-lora

## Resumen

Qwen3-4B CompraFácil (español) es un adaptador LoRA entrenado mediante QLoRA sobre el modelo base Qwen/Qwen3-4B-Instruct-2507, desarrollado por FabrizzioSV en el marco de un proyecto académico de la Universidad Privada Antenor Orrego (UPAO, curso Modelos Generativos de IA, Grupo 06). El adaptador está especializado en atención al cliente en español para la tienda ficticia CompraFácil Trujillo, dando lugar al asistente denominado Fácil.

El modelo resuelve un caso de uso acotado: generar respuestas en español a partir de un prompt de sistema que incluye secciones de "Datos del sistema" y "Políticas" proporcionadas por un orquestador externo. No está pensado para funcionar sin ese contexto ni para tomar decisiones reales sobre pedidos o pagos. Se trata de un adaptador PEFT de 0,1 GB de tamaño de repositorio, con licencia Apache 2.0 y entrenado sobre 3236 filas de entrenamiento y 183 de validación.

Su relevancia es fundamentalmente metodológica y educativa: muestra un flujo completo de ajuste eficiente (QLoRA con Unsloth en una GPU T4 de Google Colab, 121,5 minutos, VRAM pico de 10,39 GB) sobre un modelo de 4B de parámetros, con pérdida final de 0,336 en entrenamiento y 0,2497 en validación. No cuenta con benchmarks publicados ni con un pipeline declarado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen/Qwen3-4B-Instruct-2507; LoRA r=16, alpha=32, dropout=0.0 en q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj y down_proj |
| Parametros totales | No disponible de forma explícita; el modelo base Qwen3-4B-Instruct-2507 tiene 4B de parámetros y el adaptador LoRA añade un conjunto reducido no cuantificado en la ficha |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada; la secuencia máxima usada en entrenamiento fue de 1536 tokens |
| Tipos de cuantizacion | Base cargada en 4 bits NF4 durante el entrenamiento (QLoRA); no se especifican cuantizaciones publicadas del adaptador |
| Idiomas soportados | Español según la model card (campo `language: [es]`); los tags de Hugging Face indican `en`, lo que supone una discrepancia no resuelta |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); el repo pesa 0,1 GB |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 y alpha 32, con dropout 0.0, aplicado sobre las proyecciones de atención y MLP (q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj) del modelo base Qwen3-4B-Instruct-2507. El entrenamiento se realizó con QLoRA, cargando el modelo base en 4 bits NF4 mediante Unsloth. La configuración de optimización emplea learning rate 0.0002 con scheduler cosine y warmup de 0.05, batch efectivo de 16, 2 épocas, longitud de secuencia máxima de 1536 tokens y semilla 42. La pérdida se calcula únicamente sobre las respuestas del asistente.

Los datos de ajuste provienen del dataset FabrizzioSV/bitext-comprafacil-es, con 3236 filas de entrenamiento y 183 de validación. El entrenamiento se ejecutó en una GPU T4 de Google Colab durante 121,5 minutos, con un pico de VRAM de 10,39 GB, y alcanzó una pérdida final de 0,336 en entrenamiento y 0,2497 en validación. El seguimiento del experimento está registrado en Weights & Biases (enlace en la sección de enlaces). No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal, ni datos sobre el proceso de composición del dataset más allá de su origen en Bitext y su carácter traducido y sintético.

## Capacidades

- Generación de texto en español orientada a atención al cliente, condicionada a un prompt de sistema con secciones de "Datos del sistema" y "Políticas".
- Respuestas multi-turno dentro de un flujo de conversación gestionado por un orquestador externo.
- Especialización en el dominio de la tienda ficticia CompraFácil Trujillo (consultas sobre pedidos, políticas y atención al cliente).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingüe más allá del español declarado en la model card.
- No se documenta modo de razonamiento (thinking), visión ni audio.

## Casos de uso

- Atención al cliente automatizada en español: el adaptador genera respuestas a partir de un prompt de sistema con datos del pedido y políticas de la tienda, adecuado para prototipos de asistente conversacional en un dominio acotado.
- Prototipado académico de asistentes con QLoRA: sirve como referencia reproducible de un flujo completo de ajuste eficiente sobre un modelo de 4B con una GPU T4 de 10,39 GB de VRAM pico.
- Evaluación de técnicas de ajuste parametrizado eficiente (PEFT): el adaptador permite comparar configuraciones LoRA (rango 16, alpha 32) sobre Qwen3-4B con métricas de pérdida de entrenamiento y validación documentadas.
- Generación de respuestas guiadas por políticas: el modelo puede integrarse en un orquestador que inyecte políticas de atención al cliente en el prompt de sistema para mantener respuestas consistentes con las reglas del negocio.
- Base para experimentos de ajuste en español con datos sintéticos: el dataset bitext-comprafacil-es y la configuración de entrenamiento permiten reproducir o extender el ajuste a otros dominios de atención al cliente.
- Demostración docente de despliegue de adaptadores PEFT: el repositorio de 0,1 GB en formato safetensors facilita cargar el adaptador junto al modelo base en entornos de laboratorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos de rendimiento proporcionados son las pérdidas del entrenamiento: pérdida final de entrenamiento 0,336 y de validación 0,2497, obtenidas tras 2 épocas sobre 3236 filas de entrenamiento y 183 de validación.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Durante el entrenamiento QLoRA con el modelo base en 4 bits NF4 y secuencia máxima de 1536, el pico de VRAM fue de 10,39 GB en una GPU T4.
- GPU recomendadas: Google Colab T4 fue la GPU usada para el entrenamiento (121,5 minutos). No se documentan recomendaciones para inferencia en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: el entrenamiento cupo en una T4 de 16 GB con el modelo base en 4 bits; no se especifican requisitos de inferencia para GPUs de consumo como RTX 4090.
- Opciones de despliegue: el adaptador usa la librería PEFT y formato safetensors; no se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI. El modelo base Qwen3-4B-Instruct-2507 puede cargarse en esos entornos, pero el adaptador no está publicado en formato GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas en la información proporcionada. La siguiente tabla recoge únicamente los datos disponibles del modelo frente a su base y a la ausencia de alternativas documentadas:

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FabrizzioSV/qwen3-4b-comprafacil-es-lora | Adaptador LoRA sobre Qwen3-4B-Instruct-2507 | No disponible | Sin benchmarks; pérdida de validación 0,2497 | Apache 2.0 | Hugging Face (28 descargas, 0 likes) |
| Qwen/Qwen3-4B-Instruct-2507 | 4B | No disponible en la información proporcionada | No disponible en la información proporcionada | No disponible en la información proporcionada | Hugging Face (modelo base) |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Los datos de entrenamiento son traducciones automáticas y diálogos sintéticos, lo que puede introducir artefactos lingüísticos y sesgos de traducción.
- El dominio es una tienda ficticia (CompraFácil Trujillo); el modelo no debe usarse para decisiones reales sobre pedidos o pagos.
- El uso previsto exige un prompt de sistema con "Datos del sistema" y "Políticas" proporcionados por un orquestador; no debe usarse sin ese contexto.
- La evaluación es limitada, según la propia model card, y no hay benchmarks publicados que permitan estimar la calidad fuera del dominio de entrenamiento.
- Existe una discrepancia entre la model card (idioma español) y los tags de Hugging Face (idioma `en`), que conviene verificar antes de desplegar.
- Riesgo de alucinación no cuantificado; al estar ajustado sobre datos sintéticos, puede generar respuestas plausibles pero incorrectas sobre políticas o pedidos.
- No se documentan sesgos conocidos específicos ni restricciones adicionales de licencia más allá de Apache 2.0, que permite uso comercial con atribución.
- El adaptador requiere cargar el modelo base Qwen3-4B-Instruct-2507; no es un modelo autónomo y no se distribuye en formato GGUF para llama.cpp u Ollama.

## Enlaces

- Hugging Face: https://huggingface.co/FabrizzioSV/qwen3-4b-comprafacil-es-lora
- Dataset de entrenamiento: FabrizzioSV/bitext-comprafacil-es (referenciado en la model card; no se proporciona URL directa)
- Modelo base: Qwen/Qwen3-4B-Instruct-2507 (referenciado en la model card; no se proporciona URL directa)
- Seguimiento del entrenamiento (Weights & Biases): https://forge.coreweave.com/wandb/rollogordo-antenor-orrego-private-university/comprafacil-qlora/runs/2hdan9eq

# mradermacher/fajri-ai-4b-GGUF

## Resumen

fajri-ai-4b es un modelo de lenguaje de 4.022.468.096 parámetros (aproximadamente 4 mil millones) desarrollado por el usuario fajriag y publicado bajo licencia Apache 2.0. Se trata de un ajuste fino mediante QLoRA (con la librería Unsloth) sobre una base de la familia Qwen3, orientado a tareas de asistente de portafolio (portfolio-assistant), según las etiquetas declaradas por el autor. El modelo está pensado para conversación y soporta los idiomas indonesio (id) e inglés (en).

La versión aquí descrita es una cuantización estática en formato GGUF realizada por mradermacher, que facilita su despliegue en entornos con recursos limitados mediante llama.cpp y herramientas compatibles. El repositorio incluye un abanico de cuantizaciones que van desde Q2_K (1,8 GB) hasta f16 (8,2 GB), lo que permite ajustar el equilibrio entre calidad y consumo de memoria.

Su relevancia radica en ser un modelo pequeño y de licencia permisiva, adecuado para prototipado rápido y despliegue en hardware de consumo. La información pública disponible es escasa: no se detallan datos de entrenamiento, benchmarks ni la longitud de contexto, por lo que muchas especificaciones se marcan como no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3, según etiquetas del autor) |
| Parámetros totales | 4.022.468.096 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | indonesio (id), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones); modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base fajriag/fajri-ai-4b se construye, según las etiquetas de la model card, sobre una arquitectura de la familia Qwen3, ajustada mediante QLoRA con Unsloth. Esto implica un ajuste de bajo rango sobre un modelo preentrenado, orientado a la tarea de asistente de portafolio. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron etapas de RLHF o DPO.

La versión de mradermacher es una cuantización estática (quantize_version 2, output_tensor_quantised 1, convert_type hf) que no incluye, por el momento, cuantizaciones ponderadas con imatrix. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en indonesio e inglés.
- Orientación a tareas de asistencia de portafolio (portfolio-assistant), según la etiqueta declarada.
- Soporte de tool calling / function calling: no disponible en la información.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información.
- Capacidades multilingües limitadas a los idiomas declarados (id, en).
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información.

## Casos de uso

- Asistente de portafolio personal: el modelo está etiquetado como portfolio-assistant, por lo que puede emplearse para responder consultas sobre proyectos, experiencia o servicios de un profesional en indonesio o inglés, integrado en una web personal.
- Chatbot de atención al cliente en indonesio: al soportar dicho idioma, puede gestionar conversaciones multi-turno para empresas que operen en Indonesia, con despliegue local vía GGUF.
- Prototipado rápido en hardware de consumo: gracias a las cuantizaciones Q4_K_S y Q4_K_M (2,5-2,6 GB), permite levantar un asistente conversacional en portátiles sin GPU dedicada de gama alta.
- Generación de respuestas en inglés para documentación: puede redactar borradores y respuestas en inglés en entornos de soporte técnico de bajo volumen.
- Despliegue en el borde (edge): las cuantizaciones Q2_K y Q3_K_S (1,8-2,0 GB) posibilitan ejecución en dispositivos con memoria muy limitada para tareas de clasificación o respuesta breve.
- Filtrado y enrutamiento conversacional: por su tamaño reducido, puede usarse como primer clasificador en pipelines que deriven consultas a modelos mayores, reduciendo coste.
- Base para ajuste adicional: al estar bajo Apache 2.0 y disponible en safetensors en el modelo base, sirve como punto de partida para fine-tuning específico de dominio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización): Q2_K ~1,8 GB; Q4_K_M ~2,6 GB; Q8_0 ~4,4 GB; f16 ~8,2 GB (más overhead de contexto).
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para cuantizaciones Q4/Q5 (RTX 3060, RTX 4060, RTX 4090); A100/H100 no necesarias para este tamaño.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas modernas con 6 GB o más para cuantizaciones Q4_K_M o superiores.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el modelo base puede servirse con vLLM o TGI en formato safetensors.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| fajri-ai-4b (este) | ~4,0 B | no disponible | Apache 2.0 | GGUF en HF |
| Qwen3-4B (base de referencia) | ~4 B | no disponible en esta ficha | Apache 2.0 | safetensors/GGUF |
| Modelos Qwen2.5-3B/7B | 3-7 B | variable | Apache 2.0 | safetensors/GGUF |

No se dispone de datos de rendimiento comparativo para este modelo, por lo que la comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Información pública muy escasa: no se documentan datos de entrenamiento, contexto ni evaluación, lo que dificulta estimar su calidad real.
- Riesgo de alucinación inherente a modelos pequeños de 4 B, especialmente en dominios especializados.
- Cobertura lingüística limitada a indonesio e inglés; no se garantiza un buen rendimiento en castellano.
- El ajuste QLoRA sobre una tarea concreta (portfolio-assistant) puede degradar capacidades generales respecto al modelo base.
- Aunque la licencia es Apache 2.0 (permisiva para uso comercial), conviene verificar las condiciones del modelo base Qwen3 subyacente.
- Las cuantizaciones de menor tamaño (Q2_K, Q3_K_S) pueden degradar notablemente la calidad; se recomienda Q4_K_M o superior para producción.
- No se han publicado cuantizaciones ponderadas con imatrix, lo que puede afectar a la calidad en tamaños pequeños.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/fajri-ai-4b-GGUF
- Modelo base: https://huggingface.co/fajriag/fajri-ai-4b
- Página de descargas del cuantizador: https://hf.tst.eu/model#fajri-ai-4b-GGUF
- FAQ y solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9

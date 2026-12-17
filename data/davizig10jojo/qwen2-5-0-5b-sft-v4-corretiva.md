# Davizig10jojo/qwen2.5-0.5b-sft-v4-corretiva

## Resumen

`qwen2.5-0.5b-sft-v4-corretiva` es un ajuste fino (SFT) del modelo Qwen2.5-0.5B en portugués, desarrollado por el usuario Davizig10jojo. Se trata de una "época corretiva" sobre el modelo previo `Davizig10jojo/qwen2.5-0.5b-sft-v4`, que a su vez partía de un preentrenamiento continuado (CPT) en portugués del Qwen2.5-0.5B base. El objetivo declarado es corregir los problemas de saludo e identidad introducidos en la iteración anterior (contaminación con "tempero NIM" que producía respuestas como "Prazer, guardei aqui na conversa!" ante un simple "olá").

El modelo está pensado para ejecutarse en dispositivos móviles modestos, como un Moto G34 5G con 4 GB de RAM, lo que explica su tamaño reducido (0,5 mil millones de parámetros) y la distribución en formato GGUF Q4_K_M (~398 MB). La ficha técnica del autor reporta verificaciones locales en fp32 y con llama-cli sobre el GGUF, con resultados cualitativos positivos en saludos, identidad y conversación multi-turno, aunque con debilidades en conocimiento cultural y consejos prácticos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2) |
| Parámetros totales | 0,5 mil millones (modelo base Qwen2.5-0.5B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GGUF Q4_K_M (fp32 en pesos HF) |
| Idiomas soportados | Portugués (pt) |
| Licencia | Other (uso personal/gratuito; fuentes de entrenamiento incluyen CC-BY-NC-4.0) |
| Formato de pesos | Safetensors (fp32 en raíz del repo) y GGUF Q4_K_M |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen2 (transformer decoder-only) del Qwen2.5-0.5B, sobre el que se aplicó un preentrenamiento continuado en portugués y posteriormente varias rondas de SFT. La época corretiva documentada usa el conjunto `Davizig10jojo/SFT-Epoca-Corretiva-V4` con 16.895 ejemplos y 5,32 millones de tokens, entrenado durante 1 época con learning rate 5e-6.

El formato de entrenamiento es ChatML multi-turno con la función de pérdida aplicada únicamente sobre la respuesta del asistente. Se asigna un peso 10x en la pérdida al token terminador `<|endoftext|>` (ID 151643), lo que explica que en las verificaciones locales 18 de 19 generaciones en fp32 y 9 de 9 en GGUF Q4_K_M terminasen correctamente mediante ese token. Las fuentes de entrenamiento incluyen Gigaverbo v3 (Apache-2.0), Canarim (CC-BY-NC-4.0, no comercial), wiki_chat_pt, Dolci/Aya, destilación propia filtrada y destilación vía NVIDIA NIM con el profesor `qwen/qwen4-35b-a3b`.

## Capacidades

- Generación de texto en portugués con formato conversacional ChatML.
- Conversación multi-turno con memoria de contexto (el autor reporta que recuerda nombre y ciudad).
- Saludos variados y naturales ("Oi! Estou aqui sim. Como posso ajudar?").
- Identidad consistente: niega ser ChatGPT y evita fórmulas repetidas.
- Capacidades básicas de aritmética y uso de mayúsculas (verificadas en sondas locales).
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento.
- No se documenta capacidad multilingüe más allá del portugués.

## Casos de uso

- Asistente conversacional en móvil de gama baja: el modelo cabe en ~398 MB en GGUF Q4_K_M y está pensado para ejecutarse en dispositivos como un Moto G34 5G con 4 GB de RAM mediante PocketPal, ofreciendo respuestas en portugués con saludos e identidad controlados.
- Chatbot de atención básica en portugués: para consultas sencillas de una sola vuelta o multi-turno corto, con la ventaja de que el terminador `<|endoftext|>` funciona de forma fiable (9/9 en GGUF) y evita respuestas que se escapan del límite.
- Prototipado de pipelines de chat en portugués: útil para validar plantillas ChatML, system prompts en portugués y configuraciones de muestreo (temperatura ~0,6, top_p 0,95, top_k 30, repeat penalty ~1,15) antes de escalar a modelos mayores.
- Educación y práctica de portugués: como modelo pequeño y local, puede servir para ejercicios de conversación controlada donde el usuario aporta el contexto y el modelo responde de forma breve.
- Investigación sobre SFT y corrección de deriva: el modelo documenta explícitamente un caso de regresión (contaminación por "tempero NIM") y su corrección mediante una época adicional con pérdida ponderada en el terminador, lo que lo convierte en un ejemplo reproducible de ajuste fino correctivo.
- Despliegue offline en entornos sin conectividad: al ser un GGUF de ~398 MB ejecutable con llama-cli, permite inferencia local sin red en dispositivos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor únicamente reporta verificaciones cualitativas locales (sondas de saludo, identidad, multi-turno, aritmética y mayúsculas) con muestras pequeñas, sin métricas estandarizadas como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: ~398 MB en GGUF Q4_K_M; el modelo en fp32 ocupa aproximadamente 2 GB (0,5B parámetros × 4 bytes), aunque no se especifica el tamaño exacto del archivo fp32.
- GPU recomendadas: no se documentan GPU dedicadas; el caso de uso declarado es CPU móvil (Moto G34 5G, 4 GB de RAM).
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) con amplio margen, aunque no es el escenario objetivo.
- Opciones de despliegue: llama.cpp (llama-cli) con el GGUF Q4_K_M; PocketPal en Android; el formato GGUF es compatible con el ecosistema llama.cpp/Ollama, aunque no se documenta explícitamente el soporte en Ollama o vLLM.
- Latencia y throughput estimados: no disponibles. El autor recomienda limitar `N Predict` a ~150–200 tokens porque en modo greedy las respuestas largas aún pueden escapar hasta el límite.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen2.5-0.5b-sft-v4-corretiva | 0,5B | No disponible | Portugués | Other (uso personal/gratuito) | Hugging Face |
| Qwen2.5-0.5B (base) | 0,5B | No disponible | Multilingüe | Apache-2.0 (según el modelo base) | Hugging Face |
| Davizig10jojo/qwen2.5-0.5b-sft-v4 | 0,5B | No disponible | Portugués | Other | Hugging Face |

No se dispone de datos de rendimiento comparativos entre estos modelos en la información proporcionada. La diferencia principal frente al Qwen2.5-0.5B base es el ajuste en portugués y la corrección de saludo e identidad; frente al v4, la época corretiva elimina la contaminación de saludos y la fórmula repetida de identidad.

## Limitaciones y advertencias

- Cultura y conocimiento cotidiano débiles: el autor reporta "feijoada en loop" en modo greedy sin penalización de repetición y consejos sobre móviles de baja calidad.
- Poemas repetitivos en fp32 y deslices puntuales de portugués o de detalle factual.
- Riesgo de alucinación: al ser un modelo de 0,5B, la fiabilidad factual es limitada; no se han realizado evaluaciones sistemáticas.
- Restricciones de licencia: la licencia es "other" y una de las fuentes de entrenamiento (Canarim) es CC-BY-NC-4.0, por lo que el uso comercial no está permitido; el autor indica "uso personal/gratuito".
- Contexto: no se especifica la longitud de contexto soportada, lo que dificulta planificar conversaciones largas.
- Idioma: solo portugués; no hay soporte documentado de otros idiomas.
- En modo greedy, las respuestas largas pueden no terminar con el terminador hasta alcanzar el límite de tokens, por lo que se recomienda limitar `N Predict` a ~150–200 y usar temperatura ~0,6 con repeat penalty ~1,15.
- Las verificaciones son sondas cualitativas con muestra pequeña, no un benchmark; no hay garantías de robustez en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Davizig10jojo/qwen2.5-0.5b-sft-v4-corretiva
- Modelo base (v4): https://huggingface.co/Davizig10jojo/qwen2.5-0.5b-sft-v4
- Dataset de entrenamiento: `Davizig10jojo/SFT-Epoca-Corretiva-V4` (referenciado en la model card; no se proporciona URL directa)
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.

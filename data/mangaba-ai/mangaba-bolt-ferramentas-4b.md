# mangaba-ai/Mangaba-Bolt-Ferramentas-4B

## Resumen

Mangaba-Bolt-Ferramentas-4B es un adaptador LoRA publicado por Mangaba AI sobre el modelo base nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16. Su propósito es especializar al modelo en llamada de herramientas (tool calling / function calling): seleccionar la función correcta, rellenar los argumentos y abstenerse de invocar herramientas cuando la petición no lo requiere. El adaptador se distribuye en formato PEFT con pesos safetensors y ocupa 0,2 GB en el repositorio.

La relevancia del proyecto radica en su enfoque: un ajuste SFT con LoRA (r=16, alpha=32, learning rate 1e-4, una época) entrenado en 2 GPU L40S en Brasil sobre datos abiertos de function calling (Hermes v1, xLAM 60k y xLAM irrelevance), sin datos de clientes. El autor reporta mejoras en la métrica de abstención (del 94 % al 100 %) y en la selección de la herramienta correcta (del 99 % al 100 %), manteniendo la precisión de la llamada exacta en el 87 %.

El modelo está orientado a agentes conversacionales en portugués de Brasil y en inglés, y se enmarca en la línea de Mangaba AI dedicada a agentes y llamada de herramientas, con modelos pensados para despliegue on-premises en datacenters brasileños. Su licencia es OpenMDW 1.1, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer (base: NVIDIA Nemotron-3.5-Bolt-E4B) |
| Parametros totales | No especificados para el adaptador; el modelo base es de 4B (E4B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (adaptador PEFT en safetensors; cuantizaciones del modelo base no documentadas en la ficha) |
| Idiomas soportados | Portugues de Brasil (pt) e ingles (en) |
| Licencia | OpenMDW 1.1 (license: other; license_link: openmdw.ai/license/1-1/) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Libreria | PEFT |
| Dataset de entrenamiento | mangaba-ai/mangaba-ferramentas-sft |
| Etiquetas | tool-calling, function-calling, agentes, pt-br |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 16 y alpha 32 entrenado con SFT durante una época y un learning rate de 1e-4, sobre el modelo base nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16. El entrenamiento se llevó a cabo en 2× L40S y el adaptador se publica en formato PEFT con pesos safetensors de 0,2 GB, lo que implica cargar el adaptador junto con el modelo base en BF16 (o su cuantización) para la inferencia.

Los datos de entrenamiento proceden de tres fuentes abiertas: Hermes function-calling v1 (licencia Apache-2.0), xLAM function-calling 60k y xLAM irrelevance (licencia CC-BY-4.0). La inclusión de xLAM irrelevance indica un esfuerzo explícito por enseñar al modelo a no disparar llamadas de herramienta ante peticiones que no las requieren, lo que se refleja en la métrica de abstención del 100 % reportada por el autor. No se documentan innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.) ni la composición exacta en tokens del dataset.

## Capacidades

- Generación de texto en portugués de Brasil e inglés.
- Llamada de herramientas y function calling: selección de la función adecuada y generación de argumentos con esquema.
- Abstención controlada: no invocar herramientas cuando la petición no requiere ninguna (métrica reportada del 100 % sobre 50 casos fuera de entrenamiento).
- Soporte para flujos de agentes y razonamiento multi-paso, heredado del modelo base y reforzado por el ajuste en tool calling.
- Conversación multi-turno dentro de la ventana de contexto del modelo base (longitud no documentada en la ficha).
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito (pensamiento extendido) en la información disponible.

## Casos de uso

- Agentes de atención al cliente: integrar el adaptador en un asistente que decide entre responder en lenguaje natural o invocar herramientas (consulta de pedidos, estado de cuenta) y que evita llamadas innecesarias cuando la consulta es solo informativa.
- Automatización de API mediante function calling: usar el modelo como planificador que selecciona el endpoint o función correcta y rellena los parámetros, reduciendo la necesidad de reglas manuales.
- Pipelines de agentes multi-paso: encadenar varias llamadas a herramientas en flujos de reserva, soporte o gestión documental, aprovechando la especialización en esquema de argumentos.
- Asistentes empresariales on-premises en Brasil: desplegar el adaptador sobre el modelo base en infraestructura local, aprovechando el enfoque de soberanía de datos del autor y el soporte nativo de portugués de Brasil.
- Chatbots con control de disparo de herramientas: escenarios en los que una herramienta no debe ejecutarse por defecto (transacciones, notificaciones) y se requiere alta fiabilidad de abstención.
- Evaluación comparativa de ajustes LoRA para tool calling: usar el adaptador como referencia para medir el impacto de SFT con datos abiertos (xLAM/Hermes) frente al modelo base en métricas de selección y abstención.

## Benchmarks y rendimiento

El autor presenta resultados de una evaluación interna sobre 100 casos de llamada de herramienta y 50 casos sin herramienta adecuada, fuera del conjunto de entrenamiento:

| Métrica | Original | Ajustado |
|---|---|---|
| Herramienta correcta | 99 % | 100 % |
| Llamada exacta | 87 % | 87 % |
| No invocó cuando no debía | 94 % | 100 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, BFCL, etc.) en la información disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,2 GB; la VRAM efectiva la determina el modelo base NVIDIA Nemotron-3.5-Bolt-E4B (4B parámetros) en la precisión elegida. El entrenamiento del adaptador se realizó en 2× L40S.
- Inferencia en BF16 del modelo base: aproximadamente 8-10 GB de VRAM (estimación para 4B parámetros a 16 bits, sin incluir KV cache), por lo que cabe en GPU de consumo como RTX 4090 (24 GB) o RTX 3090.
- Con cuantización en 8 o 4 bits del modelo base, el despliegue cabría en GPUs de 8-12 GB de VRAM, aunque no se documentan cuantizaciones oficiales del adaptador.
- Opciones de despliegue: PEFT con PyTorch/transformers; el modelo base puede servirse con vLLM o TGI, aunque la compatibilidad con adaptadores LoRA debe validarse en cada runtime. No se documentan recetas específicas para llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mangaba-Bolt-Ferramentas-4B | 4B (base) + adaptador LoRA | No disponible | Tool calling en pt-BR/en | OpenMDW 1.1 | Hugging Face (adaptador PEFT) |
| NVIDIA Nemotron-3.5-Bolt-E4B (base) | 4B | No disponible | Modelo generalista | OpenMDW 1.1 | Hugging Face |
| xLAM (Salpakan) | 60k datos de entrenamiento; familias de 1B a 7B | No disponible en esta ficha | Function calling | CC-BY-4.0 (datos) | Hugging Face |

La comparativa con otros adaptadores de tool calling de tamaño equivalente no está disponible en la información proporcionada. Las métricas internas del autor (100 % herramienta correcta, 87 % llamada exacta, 100 % abstención) no son directamente comparables con benchmarks públicos como BFCL.

## Limitaciones y advertencias

- Los resultados reportados provienen de una evaluación interna de 150 casos, sin comparación con benchmarks públicos; no deben extrapolarse a otros dominios sin validación.
- Cobertura lingüística limitada a portugués de Brasil e inglés; el rendimiento en otros idiomas no está garantizado.
- La llamada exacta (argumentos completos y correctos) se mantiene en el 87 %, por lo que un 13 % de las invocaciones puede contener errores de esquema o argumentos.
- Riesgo de alucinación inherente a los modelos de 4B, no medido en la ficha.
- Licencia OpenMDW 1.1: antes de uso comercial es necesario revisar los términos de la licencia y cumplir también con los del modelo base; el autor declara propiedad intelectual del ajuste con atribución a Mangaba AI y transferencia de titularidad a la empresa.
- El adaptador requiere cargar el modelo base NVIDIA Nemotron-3.5-Bolt-E4B-BF16; no es un modelo autónomo y su rendimiento depende del estado del modelo base y del formato de prompt con el que se entrenó.
- No se documentan sesgos específicos detectados ni evaluación de seguridad sobre el adaptador.

## Enlaces

- [Ficha en Hugging Face: mangaba-ai/Mangaba-Bolt-Ferramentas-4B](https://huggingface.co/mangaba-ai/Mangaba-Bolt-Ferramentas-4B)
- [Modelo base: nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16](https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16)
- [Colección de agentes y llamada de herramientas de Mangaba AI](https://huggingface.co/collections/mangaba-ai/mangaba-ai-agentes-e-chamada-de-ferramentas-6b0c19ce2cbcb3cea9a42efc)
- [Organización mangaba-ai en Hugging Face](https://huggingface.co/mangaba-ai)
- [Dataset: mangaba-ai/mangaba-ferramentas-sft](https://huggingface.co/datasets/mangaba-ai/mangaba-ferramentas-sft)
- [Licencia OpenMDW 1.1](https://openmdw.ai/license/1-1/)
- [Sitio de Mangaba AI](https://www.mangaba.ia.br)

# Moussa-Mohammed/qwen2.5-1.5b-customer-support-qlora

## Resumen

Moussa-Mohammed/qwen2.5-1.5b-customer-support-qlora es un ajuste fino (fine-tuning) del modelo Qwen2.5-1.5B-Instruct de Alibaba, orientado a tareas de atencion al cliente. El autor, Moussa-Mohammed, partio del checkpoint ya cuantizado a 4 bits de Unsloth (unsloth/Qwen2.5-1.5B-Instruct-unsloth-bnb-4bit) y aplico QLoRA para especializar el modelo en conversaciones de soporte. El resultado se publica como pesos en FP16 (16 bits) listos para usar con transformers.

El modelo hereda la arquitectura transformer decoder-only de Qwen2.5, con 1.543.714.304 parametros totales (aproximadamente 1,5 mil millones) y una ventana de contexto de 32.768 tokens, caracteristica de la familia Qwen2.5-Instruct. Es un modelo pequeno, pensado para despliegues con recursos limitados y baja latencia, no para razonamiento complejo de gran escala.

Su relevancia es practica: demuestra el flujo tipico de especializacion de un modelo base abierto mediante QLoRA con Unsloth, reduciendo el coste de entrenamiento y permitiendo ejecutar el resultado en hardware de consumo. No obstante, la model card es minima y no aporta detalles sobre el dataset de ajuste, el numero de pasos ni metricas de evaluacion, por lo que su calidad real en produccion no esta documentada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (heredada de Qwen2.5-Instruct; no confirmada en la model card) |
| Tipos de cuantizacion | FP16 en el repo; el base se entreno desde bnb-4bit; admite GGUF/AWQ via herramientas externas |
| Idiomas soportados | en (ingles, segun la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Qwen2.5, con atencion causal estandar, RoPE para codificacion posicional y las mejoras de Qwen2.5 en tokenizacion y atencion. El checkpoint publicado contiene 1.543.714.304 parametros en FP16, lo que ocupa aproximadamente 3,1 GB en disco. No se dispone de informacion sobre el numero de capas, dimension oculta o cabezas de atencion en la model card, aunque corresponden a la configuracion estandar de Qwen2.5-1.5B.

El entrenamiento consistio en un ajuste fino con QLoRA sobre el checkpoint de Unsloth cuantizado a 4 bits, usando la libreria Unsloth y TRL de Hugging Face. La model card indica que el entrenamiento fue "2x mas rapido" gracias a Unsloth, pero no especifica el dataset, el numero de ejemplos, los hiperparametros (rango LoRA, alpha, learning rate), ni si hubo etapas de RLHF o DPO adicionales. Tampoco se documenta la composicion del corpus de atencion al cliente. El resultado se exporto a FP16, no a los adaptadores LoRA originales.

## Capacidades

- Generacion de texto conversacional en ingles, orientada a dialogos de atencion al cliente.
- Respuesta a preguntas frecuentes y gestion de conversaciones multi-turno dentro de la ventana de contexto de Qwen2.5.
- Hereda las capacidades del base Qwen2.5-1.5B-Instruct: instrucciones, resumen y redaccion basica.
- Soporte de tool calling / function calling: no documentado en la model card; el base Qwen2.5-Instruct lo soporta, pero no se confirma que el ajuste lo preserve.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades multilingues: la model card declara solo ingles; el base soporta mas idiomas, pero el ajuste podria haber degradado el resto.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso

- Atencion al cliente automatizada de primer nivel: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 32.768 tokens, suficiente para hilos largos de soporte, aunque su tamano limita la profundidad de razonamiento.
- Respuestas a preguntas frecuentes: adecuado para desplegar un chatbot ligero que resuelva consultas repetitivas sobre productos, envios o devoluciones en ingles.
- Clasificacion y enrutado de tickets: puede reformular o categorizar la consulta del usuario antes de derivarla a un agente humano, con baja latencia por su tamano reducido.
- Generacion de borradores de respuesta para agentes humanos: el modelo propone una respuesta que el operador revisa, reduciendo el tiempo de redaccion.
- Prototipado rapido de asistentes conversacionales: al ser un modelo de 1,5B en FP16 (unos 3 GB), se puede desplegar en una unica GPU de consumo para validar flujos antes de escalar a modelos mayores.
- Fine-tuning adicional o destilacion: sirve como punto de partida para especializaciones mas concretas (por sector, idioma o tono) con QLoRA sobre hardware modesto.
- Extraccion de entidades en conversaciones de soporte: identificar pedidos, fechas o productos mencionados en el dialogo, siempre con validacion posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 3,1 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, unos 4-6 GB para contextos cortos.
- VRAM estimada en cuantizacion 4 bits (si se genera GGUF/AWQ): alrededor de 1-1,5 GB de pesos, con 2-3 GB totales para contextos moderados.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para FP16 (RTX 3060, RTX 4060, RTX 4090); A100/H100 no son necesarias y estarian sobredimensionadas.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 y similares; tambien en GPUs integradas o CPU con cuantizacion agresiva.
- Opciones de despliegue: transformers (formato nativo), vLLM y TGI para serving, llama.cpp/Ollama si se convierte a GGUF, y Unsloth para reentrenamiento.
- Latencia y throughput estimados: no disponibles; por el tamano, se espera baja latencia (decenas de tokens por segundo en GPU de consumo), pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Moussa-Mohammed/qwen2.5-1.5b-customer-support-qlora | 1,5B | 32.768 (heredado) | Apache 2.0 | Hugging Face | Ajuste QLoRA para soporte; sin benchmarks |
| Qwen2.5-1.5B-Instruct | 1,5B | 32.768 | Apache 2.0 | Hugging Face | Base generalista, con benchmarks publicados |
| Llama 3.2 1B Instruct | 1,2B | 128.000 | Llama 3.2 Community License | Hugging Face | Mayor contexto, licencia con restricciones |
| SmolLM2-1.7B-Instruct | 1,7B | 8.192 | Apache 2.0 | Hugging Face | Alternativa pequena con benchmarks publicados |

## Limitaciones y advertencias

- La model card no documenta el dataset de entrenamiento ni el proceso de evaluacion; no hay evidencia publica de que el ajuste mejore al base en tareas de soporte.
- Riesgo de alucinacion: como todo modelo de 1,5B, puede inventar politicas, plazos o datos de productos; requiere validacion y, preferiblemente, recuperacion aumentada (RAG).
- Idiomas: solo se declara ingles; el uso en castellano no esta garantizado y probablemente degrade la calidad respecto al base.
- Sesgos: no se han documentado evaluaciones de sesgo; el corpus de ajuste podria introducir sesgos propios del dominio de soporte.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias ni soporte; conviene revisar la licencia del base Qwen2.5 (tambien Apache 2.0).
- Contexto: la ventana de 32.768 tokens es la del base, pero no se confirma que el ajuste la preserve; en modelos pequenos, el rendimiento cae en contextos muy largos.
- Despliegue: el repo contiene pesos FP16 completos, no adaptadores LoRA; para servir en produccion conviene cuantizar a GGUF o AWQ y validar la perdida de calidad.
- Popularidad nula (0 descargas, 0 likes en el momento de la consulta): no hay senales de uso comunitario ni de validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Moussa-Mohammed/qwen2.5-1.5b-customer-support-qlora
- Modelo base (Unsloth): https://huggingface.co/unsloth/Qwen2.5-1.5B-Instruct-unsloth-bnb-4bit
- Repositorio Unsloth: https://github.com/unslothai/unsloth
- Repositorio TRL: https://github.com/huggingface/trl
- Familia Qwen2.5 (blog de Alibaba): https://qwenlm.github.io/blog/qwen2.5/

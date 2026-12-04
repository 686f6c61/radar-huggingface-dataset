# lugman/Qwen2.5-1.5B-KK-SGR-Fable-Agent-GPT-OSS-3K-SFT-Run1

## Resumen

Qwen2.5-1.5B-KK-SGR-Fable-Agent-GPT-OSS-3K-SFT-Run1 es un ajuste fino (SFT) del modelo Qwen2.5-1.5B-Instruct, desarrollado por el usuario lugman y publicado en Hugging Face bajo licencia Apache 2.0. El modelo parte de la base de Unsloth del Qwen2.5-1.5B-Instruct y ha sido entrenado con la libreria Unsloth junto con TRL de Hugging Face, lo que permite un entrenamiento aproximadamente el doble de rapido que con el flujo estandar.

El nombre del repositorio sugiere un entrenamiento orientado a tareas de agente y a un dataset de aproximadamente 3000 ejemplos (posiblemente relacionado con el modelo GPT-OSS), aunque la model card no documenta la composicion del dataset ni el procedimiento de entrenamiento. Se trata de un modelo de generacion de texto de 1.543.714.304 parametros (1,5B), con arquitectura transformer Qwen2 y ventana de contexto heredada del modelo base.

Es relevante como ejemplo de ajuste fino ligero sobre una base pequena y eficiente, util para experimentacion con agentes y despliegue en hardware modesto. Sin embargo, la documentacion publicada es minima y no se han divulgado resultados de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 1.543.714.304 (1,5B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (heredada del modelo base Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | no disponible en la model card (pesos en safetensors; cuantizaciones GGUF no publicadas) |
| Idiomas soportados | en (segun la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado (SFT) del Qwen2.5-1.5B-Instruct, un transformer decoder-only de la familia Qwen2. La arquitectura subyacente es la del modelo base; el ajuste no introduce cambios estructurales, sino que adapta los pesos mediante entrenamiento supervisado. El entrenamiento se realizo con Unsloth y la libreria TRL de Hugging Face, lo que segun la model card permitio un entrenamiento 2x mas rapido.

No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas adicionales. El nombre del repositorio sugiere un dataset de aproximadamente 3000 ejemplos orientado a comportamiento de agente (SGR, Fable, Agent, GPT-OSS), pero estos detalles no estan confirmados en la model card.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del modelo base Qwen2.5-1.5B-Instruct.
- Razonamiento basico y respuesta a instrucciones, segun el ajuste SFT sobre la base Instruct.
- Posible orientacion a tareas de agente y uso de herramientas, a juzgar por el nombre del repositorio, aunque no esta documentado ni verificado.
- Capacidades multilingues limitadas: la model card declara unicamente ingles.
- No se documentan capacidades de vision, audio, modo thinking ni tool calling explicito.

## Casos de uso

- Prototipado rapido de asistentes conversacionales en ingles: el modelo, con 1,5B parametros, cabe en GPU de consumo y permite iterar sobre prompts y flujos conversacionales sin infraestructura dedicada.
- Experimentacion con agentes ligeros: el nombre del repositorio apunta a un ajuste orientado a agentes; puede usarse como base para probar pipelines de razonamiento multi-paso en entornos de laboratorio.
- Generacion de texto en entornos con recursos limitados: su tamano permite desplegarlo en una sola GPU consumer o incluso en CPU con cuantizacion, adecuado para demos y pruebas internas.
- Fine-tuning adicional: al ser un checkpoint pequeno y con licencia Apache 2.0, sirve como punto de partida para nuevos ajustes sobre dominios especificos.
- Evaluacion comparativa de tecnicas de SFT: util para investigadores que quieran reproducir o comparar flujos de entrenamiento con Unsloth y TRL.
- Educacion y formacion: ejemplo practico de ajuste fino de un modelo Instruct pequeno para cursos y talleres de IA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 3,1 GB solo para pesos, mas overhead de activaciones y KV cache (en torno a 4-6 GB en la practica).
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 1,6 GB para pesos; en 4 bits, en torno a 0,8-1 GB.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para FP16 (RTX 3060, RTX 4060, RTX 4090); A100/H100 no son necesarias pero validas para despliegue por lotes.
- Cabe en GPU de consumo: si, en modelos como RTX 3060, RTX 4060, RTX 4070 y superiores; tambien en CPU con llama.cpp u Ollama si se generan cuantizaciones.
- Opciones de despliegue: transformers, text-generation-inference (TGI), vLLM, llama.cpp u Ollama (previas conversion a GGUF).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen2.5-1.5B-KK-SGR-Fable-Agent-GPT-OSS-3K-SFT-Run1 | 1,5B | no disponible | Apache 2.0 | Hugging Face |
| Qwen2.5-1.5B-Instruct (base) | 1,5B | no disponible en la informacion | Apache 2.0 | Hugging Face |
| SmolLM2-1.7B-Instruct | 1,7B | no disponible en la informacion | Apache 2.0 | Hugging Face |
| Llama 3.2 1B Instruct | 1,2B | no disponible en la informacion | Llama 3.2 Community License | Hugging Face |

Los datos de rendimiento comparativo no estan disponibles; la comparativa se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- Documentacion minima: la model card no detalla dataset, hiperparametros ni evaluacion, lo que dificulta reproducir o validar el ajuste.
- Riesgo de alucinacion: como todo modelo de 1,5B, tiende a inventar datos en tareas de conocimiento factual.
- Idioma: solo se declara soporte de ingles; el rendimiento en castellano no esta verificado.
- Sesgos: no se documentan analisis de sesgo; el modelo hereda los sesgos del corpus de entrenamiento del modelo base.
- Uso comercial: la licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del checkpoint ajustado.
- Contexto: no se especifica la ventana de contexto efectiva tras el ajuste; conviene asumir la del modelo base y verificar empiricamente.
- Produccion: al no haber benchmarks ni pruebas de robustez, no se recomienda su uso en produccion sin evaluacion previa.

## Enlaces

- [Hugging Face: lugman/Qwen2.5-1.5B-KK-SGR-Fable-Agent-GPT-OSS-3K-SFT-Run1](https://huggingface.co/lugman/Qwen2.5-1.5B-KK-SGR-Fable-Agent-GPT-OSS-3K-SFT-Run1)
- [Modelo base: unsloth/Qwen2.5-1.5B-Instruct](https://huggingface.co/unsloth/Qwen2.5-1.5B-Instruct)
- [Repositorio de Unsloth](https://github.com/unslothai/unsloth)

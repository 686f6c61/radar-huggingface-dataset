# 420yolomcswaggerpants/nimbus-sft-3b-lora

## Resumen

Nimbus SFT 3B LoRA es un adaptador LoRA (Low-Rank Adaptation) publicado por el usuario 420yolomcswaggerpants sobre el modelo base Qwen/Qwen2.5-3B. No se trata de un modelo completo, sino de un conjunto de matrices entrenables de bajo rango que deben cargarse sobre los pesos originales de Qwen2.5-3B mediante la libreria PEFT. El objetivo declarado es el ajuste fino para atencion al cliente de Nimbus Coffee, una tostadora de cafe de especialidad ficticia con sede en Portland.

El adaptador se entreno sobre 4.000 pares sinteticos de instruccion/respuesta generados con DeepSeek, con 3 epocas, cuantizacion 4-bit NF4 y un rango LoRA de 8 sobre los modulos q_proj y v_proj. El entrenamiento se realizo en una GPU T4 de Google Colab, lo que da una idea del caracter experimental y de bajo presupuesto del proyecto.

Su relevancia es limitada: se trata de un artefacto de demostracion con 7 descargas y 0 likes, sin benchmarks publicados ni datos de evaluacion. Resulta util unicamente como ejemplo de pipeline de fine-tuning LoRA sobre Qwen2.5-3B para un dominio vertical muy concreto, no como modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador PEFT) sobre transformer decoder-only Qwen2.5-3B |
| Parametros totales | No disponible (adaptador LoRA con r=8; el modelo base Qwen2.5-3B tiene 3.090 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card (el modelo base Qwen2.5-3B soporta hasta 32.768 tokens) |
| Tipos de cuantizacion | Entrenado en 4-bit NF4; el adaptador se distribuye en safetensors sin cuantizar |
| Idiomas soportados | No disponibles |
| Licencia | qwen-research (etiquetada como "other" en los tags) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-3B, un transformer decoder-only con atencion de tipo GQA, RoPE y ventana de contexto nativa de hasta 32.768 tokens. La configuracion LoRA emplea r=8, alpha=32, dropout de 0,1 y actualiza unicamente las proyecciones q_proj y v_proj, lo que limita el numero de parametros entrenables a una fraccion muy pequena del total. El entrenamiento se realizo con cuantizacion 4-bit NF4 del modelo base (QLoRA), batch size 1, acumulacion de gradientes 8, learning rate 2e-4, weight decay 0,01, scheduler lineal y 3 epocas sobre 4.000 pares sinteticos.

El dataset es completamente sintetico y generado por DeepSeek, orientado a preguntas y respuestas de atencion al cliente de una cafeteria ficticia. No se documenta composicion del dataset, proceso de filtrado, RLHF ni DPO. Tampoco se detalla ninguna innovacion tecnica mas alla del uso estandar de QLoRA. El hardware de entrenamiento (T4 de Colab) y el tamano del dataset sugieren un experimento de bajo coste sin validacion formal.

## Capacidades

- Generacion de texto orientada a respuestas de atencion al cliente sobre productos de cafe, pedidos y politicas de una tienda ficticia.
- Hereda las capacidades generales de Qwen2.5-3B: generacion de texto, razonamiento basico, codigo y matematicas sencillas, aunque el ajuste fino puede degradar parcialmente el rendimiento fuera del dominio.
- Soporte de tool calling y function calling heredado del modelo base (no verificado tras el ajuste).
- Capacidades multilingues heredadas de Qwen2.5-3B, aunque el adaptador se entreno presumiblemente en ingles.
- No dispone de modo thinking, vision ni audio.
- No se documenta soporte especifico de agentes ni razonamiento multi-paso.

## Casos de uso

- Prototipo de chatbot de atencion al cliente: permite validar rapidamente un flujo de preguntas y respuestas sobre catalogo, envios y devoluciones de una tienda ficticia antes de invertir en un modelo mayor.
- Ejemplo didactico de fine-tuning QLoRA: sirve como referencia reproducible para aprender a entrenar un adaptador LoRA sobre Qwen2.5-3B en hardware consumer (T4).
- Pruebas de formato de prompt: el formato "### Instruction" / "### Response" permite experimentar con plantillas de instruccion y evaluar su impacto en respuestas de dominio.
- Generacion de respuestas de soporte en entornos de bajo recursos: al requerir solo el modelo base 3B cuantizado, puede desplegarse en GPU de 8-16 GB para demos internas.
- Base para un ajuste posterior: el adaptador puede servir como punto de partida (continuar el entrenamiento) con datos reales de la empresa objetivo.
- Evaluacion de riesgos de datasets sinteticos: util para estudiar como un corpus generado por otro modelo condiciona el estilo y los sesgos de las respuestas finales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Qwen2.5-3B en FP16 requiere aproximadamente 6-7 GB; en 4-bit NF4, alrededor de 2,5-3 GB, mas el overhead del adaptador (despreciable).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para FP16 (RTX 3060 Ti, RTX 4060 Ti, RTX 4090, A100, H100). Para 4-bit basta con 6 GB.
- Cabe en GPU consumer: si, en RTX 3060, RTX 4060, RTX 4090 y similares.
- Opciones de despliegue: transformers + peft (metodo documentado), vLLM con soporte de adaptadores LoRA, TGI con adaptadores, llama.cpp/Ollama tras fusionar el adaptador con el modelo base y convertir a GGUF.
- Latencia y throughput estimados: no disponibles. En una T4, un modelo 3B en 4-bit suele generar del orden de 20-40 tokens por segundo, pero no hay mediciones publicadas para este adaptador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nimbus SFT 3B LoRA (este) | Adaptador sobre 3B | No disponible (base: 32k) | LoRA PEFT | qwen-research | Hugging Face, 7 descargas |
| Qwen2.5-3B (base) | 3.090 M | 32.768 tokens | Modelo completo | Apache 2.0 / qwen-research segun variante | Hugging Face, ampliamente usado |
| Qwen2.5-3B-Instruct | 3.090 M | 32.768 tokens | Modelo completo ajustado | Apache 2.0 / qwen-research | Hugging Face, muy descargado |
| Llama 3.2 3B Instruct | 3.210 M | 131.072 tokens | Modelo completo | Llama 3.2 Community License | Hugging Face, muy descargado |

La comparacion directa con modelos completos no es del todo justa: este artefacto es un adaptador de dominio muy especifico y sin evaluacion publica, mientras que las alternativas son modelos generalistas con benchmarks y soporte comunitario amplio.

## Limitaciones y advertencias

- Es un adaptador, no un modelo completo: sin cargar Qwen2.5-3B no funciona; el tokenizer se toma del adaptador, lo que puede generar inconsistencias si no coincide con el del modelo base.
- Dataset sintetico de solo 4.000 pares generado por DeepSeek: riesgo alto de respuestas genericas, repetitivas o alucinadas sobre productos y politicas inexistentes.
- Entrenamiento limitado a q_proj y v_proj con r=8: capacidad de adaptacion reducida y posible olvido catastrofico de capacidades generales del modelo base.
- Sin benchmarks, sin evaluacion humana documentada y con 7 descargas: no hay evidencia de calidad ni de robustez en produccion.
- Idiomas no declarados: probablemente entrene solo en ingles; el rendimiento en castellano no esta verificado.
- Licencia qwen-research: restringe el uso comercial segun los terminos de Qwen; es imprescindible revisar el enlace de licencia antes de cualquier despliegue productivo.
- El nombre del autor y del modelo sugieren un proyecto de broma o experimento personal; no hay mantenimiento ni soporte.
- Riesgo de sesgos heredados del modelo base y del generador sintetico (DeepSeek), sin proceso de alineacion adicional.
- No apto para decisiones automatizadas reales de atencion al cliente sin supervision humana y validacion exhaustiva.

## Enlaces

- Hugging Face: https://huggingface.co/420yolomcswaggerpants/nimbus-sft-3b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-3B/blob/main/LICENSE
- Repositorio PEFT: https://github.com/huggingface/peft
- Documentacion de transformers: https://huggingface.co/docs/transformers

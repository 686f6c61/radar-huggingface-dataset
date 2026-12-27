# MrGaris/Tion-SLM-10M

## Resumen
Tion-SLM-10M es un modelo de lenguaje de tipo small language model (SLM) de arquitectura Llama, desarrollado desde cero por el usuario MrGaris y publicado en Hugging Face. Con aproximadamente 9,48 millones de parametros, es un modelo extremadamente compacto orientado a generacion de texto en ingles, con una longitud de contexto de 8192 tokens y un tokenizador BPE disenado con vocabulario minimo (unos 8192 tokens de tipo BPE).

El modelo sigue la arquitectura clasica de Llama moderno: RoPE (rotary positional embeddings), RMSNorm, activacion SwiGLU, atencion con GQA (grouped query attention) en relacion 8/4 y embeddings atados (tied embeddings). Se entreno desde cero sobre una mezcla de FineWeb-Edu, TinyStories y datos de aritmetica paso a paso. Es relevante ahora precisamente por su caracter de proyecto experimental y educativo: muestra el entrenamiento completo de un SLM desde cero con muy pocos recursos, aunque su estado actual (paso 30000 de 50000, con perdidas de entrenamiento y validacion de 3,123 y 3,057 respectivamente) indica que el entrenamiento aun no ha concluido.

Su utilidad practica es limitada comparada con modelos de mayor escala, pero resulta interesante como referencia para estudiar el comportamiento de modelos de ~10M de parametros, su tokenizacion, y como base para fine-tuning o investigacion sobre scaling laws a muy baja escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama (RoPE + RMSNorm + SwiGLU + GQA 8/4, tied embeddings) |
| Parametros totales | ~9.475.328 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8192 tokens |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se especifica GGUF ni cuantizaciones) |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento
Tion-SLM-10M sigue una arquitectura transformer de tipo Llama con normalizacion RMSNorm, activacion SwiGLU, embeddings atados entre entrada y salida y atencion con GQA en relacion 8 cabezas de query por 4 de key/value. El tokenizador es un BPE de vocabulario reducido (8192 tokens) construido a partir de digitos individuales. La ventana de contexto declarada es de 8192 tokens.

El entrenamiento se realizo desde cero (from-scratch) sobre una mezcla de FineWeb-Edu, TinyStories y datos de aritmetica paso a paso. La model card indica que el entrenamiento esta en curso: paso 30000 de 50000, con perdida de entrenamiento de aproximadamente 3,123 y perdida de validacion de 3,057. No se menciona el uso de RLHF, DPO ni otras tecnicas de alineacion, ni el numero total de tokens de entrenamiento consumidos.

## Capacidades
- Generacion de texto en ingles, a partir de prompts simples.
- Capacidad basica de continuacion de texto y completado de frases.
- Razonamiento aritmetico elemental (el entrenamiento incluye datos de aritmetica paso a paso), limitado por el tamano del modelo.
- No se declara soporte de tool calling ni function calling.
- No se declara soporte de agentes ni de razonamiento multi-paso complejo.
- Soporte multilingue limitado: el modelo esta etiquetado solo para ingles.
- Sin capacidades de vision, audio ni modo thinking.

## Casos de uso
- Investigacion sobre scaling laws en modelos muy pequenos: sirve como punto de partida para estudiar como varian las perdidas y capacidades en el rango de ~10M de parametros sin necesidad de entrenar infraestructuras complejas.
- Experimento educativo de entrenamiento from-scratch: util para demostrar en cursos y talleres el pipeline completo de tokenizacion, entrenamiento y evaluacion con un checkpoint reducido (repo de ~0,1 GB).
- Fine-tuning especifico de dominio extremadamente estrecho: al ser tan ligero, puede reentrenarse rapidamente sobre corpus pequenos, aunque con capacidades de generacion muy limitadas.
- Generacion de completados simples en entornos con restricciones de memoria: cabria en CPU y GPU de gama baja gracias a su tamano minimo.
- Pruebas de pipeline de inferencia (transformers, TGI compatible): util para validar integraciones con text-generation-inference y endpoints compatible sin gastar recursos.
- Benchmark de tokenizadores BPE de 8192 tokens: permite comparar la calidad de distintos disenos de tokenizadores sobre un mismo cuerpo de entrenamiento.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la perdida de entrenamiento (~3,123) y de validacion (~3,057) en el paso 30000 de 50000.

## Requisitos de hardware
- VRAM estimada para inferencia: por debajo de 1 GB en precisiones altas (fp16/BF16) dado que el modelo ronda los 9,48M de parametros; en fp32 serian ~38 MB de pesos.
- GPU recomendadas: cualquier GPU consumer, incluso integrada; tambien es viable en CPU.
- Cabe sin problema en GPUs consumer como RTX 3060, RTX 4090, GTX 1060 o incluso Raspberry Pi.
- Opciones de despliegue: transformers (libreria declarada en la model card) y text-generation-inference compatible; no se documentan GGUF ni soporte nativo de llama.cpp o Ollama, aunque por arquitectura Llama seria tecnologicamente posible la conversion.
- Latencia y throughput estimados: no disponible (no hay mediciones publicadas).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Idiomas | Disponibilidad |
|---|---|---|---|---|---|
| Tion-SLM-10M | ~9,48M | 8192 | No disponible | en | Hugging Face |
| TinyStories-1M | ~1M | no disponible | no disponible | en | Hugging Face |
| TinyStories-33M | ~33M | no disponible | no disponible | en | Hugging Face |

Tion-SLM-10M se situa entre los TinyStories de menor y mayor tamano. Frente a TinyStories-1M ofrece mayor capacidad potencial por tener mas parametros y contexto de 8192 tokens; frente a TinyStories-33M arriesga menor fluidez por menor escala. No hay datos de benchmarks que permitan comparar rendimiento cuantitativamente.

## Limitaciones y advertencias
- Modelo extremadamente pequeno (~10M de parametros): espere generacion muy limitada, falta de coherencia en frases largas y降低 de calidad frente a modelos de miles de millones de parametros.
- El entrenamiento no esta finalizado (paso 30000 de 50000): el checkpoint actual es intermedio y puede mejorar con posteriores pasos, pero los resultados actuales son provisionales.
- Riesgo elevado de alucinaciones y de respuestas factualmente incorrectas por falta de conocimiento enciclopedico.
- Solo soporta ingles; el rendimiento en castellano no esta garantizado.
- La licencia no esta especificada: no se puede asumir uso comercial sin contactar al autor.
- No se documentan filtros de contenido ni alineacion (sin RLHF/DPO), por lo que puede generar contenido inapropiado si se le induce.
- El contexto declarado de 8192 tokens no necesariamente se aprovecha de forma efectiva por el tamano del modelo; el comportamiento en ventanas largas no esta evaluado.
- La tokenizacion con vocabulario de 8192 tokens puede penalizar la eficiencia en textos con vocabulario amplio.

## Enlaces
- Hugging Face: https://huggingface.co/MrGaris/Tion-SLM-10M
- Resultado de busqueda web no relevante (Twitch login): https://www.twitch.com/login

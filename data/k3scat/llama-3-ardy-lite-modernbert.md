# k3scat/Llama-3-ARDY-Lite-ModernBERT

## Resumen

Llama-3-ARDY-Lite-ModernBERT es un codificador de texto pequeno (166,85 millones de parametros) publicado por el usuario k3scat en Hugging Face el 25 de diciembre de 2026. Su funcion es sustituir al codificador basado en Llama 3 8B que utiliza ARDY, el sistema text-to-motion de NVIDIA, convirtiendo un prompt de movimiento en un unico vector de 4096 dimensiones. No genera texto: es un componente de extraccion de caracteristicas dentro de un pipeline mayor.

El modelo parte de `answerdotai/ModernBERT-base` y se ha afinado completamente para reproducir los vectores del codificador original de ARDY tal como este los interpreta. El resultado reduce el peso del codificador de 14,1 GiB a 0,35 GiB y el consumo conjunto con ARDY de 15,63 GiB a 1,85 GiB, con una latencia de 5 ms por prompt en una RTX 5090 frente a 27 ms del original.

Su relevancia radica en que permite ejecutar ARDY en GPUs de consumo manteniendo practicamente el mismo rendimiento en los benchmarks del autor (R@3 de 69,3 frente a 69,2 en el benchmark de NVIDIA), a costa de una menor fidelidad de los vectores en prompts fuera de distribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT-base), con capa de salida propia |
| Parametros totales | 166.853.376 (0,17B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens (entrada) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; el autor no documenta cuantizaciones) |
| Idiomas soportados | Ingles |
| Licencia | Llama 3 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se construye sobre ModernBERT-base, un encoder de tipo transformer, y anade una pequena capa de salida que combina el promedio de todos los estados de token con el estado del primer token para producir un vector unico de 4096 dimensiones con norma aproximada de 129. La entrada es el prompt plano, sin instrucciones ni prefijos, con un maximo de 256 tokens; el tokenizador anade sus propios tokens de inicio y fin. El texto vacio devuelve ceros y el vector no debe normalizarse.

El entrenamiento consistio en un fine-tuning completo de 40.000 pasos sobre 527.000 prompts de movimiento, seguido de 10.000 pasos adicionales con prompts extra para movimientos con nombre propio y comandos cortos. El objetivo era alinear los vectores con los del codificador original de Llama 3 8B segun la percepcion de ARDY, sin modificar los pesos de ARDY. Los datos de texto provienen de `nvidia/SEED-Timeline-Annotations` (CC BY 4.0, filtrado, reformulado y combinado), HumanML3D y prompts escritos con modelos de lenguaje. Para un conjunto reducido de nombres, la version v0.2 busca un movimiento adecuado en lugar de copiar el vector original.

## Capacidades

- Extraccion de caracteristicas de texto: convierte un prompt de movimiento en un vector de 4096 dimensiones.
- Codificacion de prompts en ingles de hasta 256 tokens.
- Integracion como text encoder en ARDY (modelo de text-to-motion) mediante el paquete `ardy-lite`.
- Coincidencia de vectores con el codificador original: coseno centrado de 0,960 en el benchmark y 0,928 en prompts externos.
- Reconocimiento de movimientos con nombre: 74% de acierto sobre 428 movimientos raros entrenados en v0.2 (original: 79%).
- No genera texto ni soporta tool calling, agentes, vision, audio ni razonamiento multi-paso.

## Casos de uso

- Despliegue de ARDY en GPU de consumo: al reducir el codificador de 14,1 GiB a 0,35 GiB, el conjunto ARDY mas codificador baja de 15,63 GiB a 1,85 GiB, lo que permite ejecutar generacion text-to-motion en tarjetas como RTX 4090 o RTX 5090.
- Prototipado de animaciones en tiempo real: con 5 ms por prompt en RTX 5090 frente a 27 ms del original, es adecuado para iterar rapidamente sobre prompts de movimiento en herramientas de autoria.
- Generacion de animaciones para videojuegos: convierte descripciones en ingles como "cartwheel" o "roundhouse kick" en vectores que ARDY traduce a movimientos esqueleticos.
- Sustitucion directa en instalaciones existentes: basta cargar el encoder con `ArdyLiteEncoder.from_pretrained` y pasarlo a `load_model("soma", text_encoder=encoder)`; requiere borrar la cache `.cache/text_embeddings` para evitar reutilizar vectores antiguos.
- Evaluacion comparativa de codificadores: permite investigar el impacto del encoder en el rendimiento de text-to-motion con un modelo de 0,17B frente a uno de 8B.
- Sistemas embebidos o con presupuesto de memoria ajustado: el repositorio ocupa 0,8 GB y el peso del codificador es de 0,35 GiB, viable en entornos donde un encoder de 8B no cabe.

## Benchmarks y rendimiento

| Metrica | Original (Llama 3 8B) | Este modelo | Perdida de puntos (limite superior 95%) |
|---|---|---|---|
| Parametros del encoder | 8B, 14,1 GiB | 0,17B, 0,35 GiB | – |
| Encoder + ARDY en `nvidia-smi` | 15,63 GiB | 1,85 GiB | – |
| Tiempo por prompt, RTX 5090 | 27 ms | 5 ms | – |
| Benchmark de NVIDIA, R@3 | 69,2 | 69,3 | -0,07 (0,53) |
| Prompts de fuentes externas, R@3 | 37,5 | 36,5 | 1,04 (2,22) |
| Cambio de prompt a mitad de movimiento, R@3 | 25,5 | 26,1 | -0,56 (0,73) |
| Con restricciones de pose o trayectoria, R@3 | 84,7 | 84,5 | 0,18 (0,60) |

| Coincidencia con los vectores originales | Coseno centrado | Distancia relativa |
|---|---|---|
| Benchmark (2.623 prompts) | 0,960 | 0,180 |
| Prompts externos (1.000) | 0,928 | 0,245 |

R@3 mide la frecuencia con que el prompt propio de un movimiento queda entre los tres primeros. Los prompts externos son 1.000 frases escritas por personas ajenas al texto de entrenamiento. Se probaron los seis checkpoints de ARDY.

## Requisitos de hardware

- VRAM del codificador: 0,35 GiB; con ARDY completo, 1,85 GiB en `nvidia-smi`.
- GPU recomendadas: RTX 5090 para el rendimiento medido (5 ms por prompt); cualquier GPU con al menos 2 GiB de VRAM libre para el conjunto ARDY mas codificador.
- Cabe en GPU de consumo: si, la medicion del autor se realizo en una RTX 5090.
- Opciones de despliegue: el modelo se usa como componente de ARDY mediante el paquete `ardy-lite`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 5 ms por prompt en RTX 5090 frente a 27 ms del codificador original.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia |
|---|---|---|---|---|
| Llama-3-ARDY-Lite-ModernBERT | 0,17B | 256 tokens | Text encoder para ARDY | Llama 3 |
| Llama-3-ARDY-Lite-Qwen3-0.6B | no disponible en la informacion | no disponible | Text encoder para ARDY | Llama 3 |
| Codificador original de ARDY (Llama 3 8B) | 8B | no disponible | Text encoder para ARDY | Llama 3 |

El autor indica que la version Qwen3-0.6B reproduce los vectores del original con mayor fidelidad, especialmente con redaccion nueva, aunque en sus pruebas de movimiento ambas versiones obtienen resultados similares.

## Limitaciones y advertencias

- Nombres de movimientos no vistos durante el entrenamiento: 66% de acierto en 35 movimientos frente al 86% del original; describir el movimiento funciona mejor.
- Los vectores coinciden con el original menos que en la version Qwen3, sobre todo con formulaciones nuevas.
- Solo ingles; no hay evaluacion humana controlada.
- ARDY tiende a ignorar el orden de las acciones dentro de un prompt; conviene enviar una accion por prompt.
- Licencia Llama 3: restringe usar sus salidas para mejorar otros modelos de lenguaje y no esta claro si afecta a un encoder pequeno como este; conviene revisarlo antes de uso comercial.
- Riesgo de alucinacion no aplica en la misma medida que en modelos generativos, pero el modelo puede producir vectores poco adecuados para prompts fuera de distribucion.
- No afiliado a NVIDIA ni a Meta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/k3scat/Llama-3-ARDY-Lite-ModernBERT
- Version Qwen3: https://huggingface.co/k3scat/Llama-3-ARDY-Lite-Qwen3-0.6B
- Repositorio ARDY (NVIDIA): https://github.com/nv-tlabs/ardy
- Paquete ardy-lite: https://github.com/k3scat/ardy-lite
- Resultados completos del autor: https://github.com/k3scat/ardy-lite/blob/main/docs/RESULTS.md
- Modelo base ModernBERT: https://huggingface.co/answerdotai/ModernBERT-base
- Dataset SEED Timeline Annotations: https://huggingface.co/datasets/nvidia/SEED-Timeline-Annotations
- HumanML3D: https://github.com/EricGuo5513/HumanML3D

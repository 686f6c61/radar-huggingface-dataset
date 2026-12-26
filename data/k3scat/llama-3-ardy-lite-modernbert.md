# k3scat/Llama-3-ARDY-Lite-ModernBERT

## Resumen

Llama-3-ARDY-Lite-ModernBERT es un codificador de texto (text encoder) pequeno disenado para sustituir al codificador Llama 3 8B dentro del pipeline de generacion de movimiento humano a partir de texto (text-to-motion) de NVIDIA ARDY. Lo desarrolla k3scat y se publica el 25 de diciembre de 2026 en Hugging Face. Su funcion es convertir un prompt de movimiento en un unico vector de 4096 dimensiones que ARDY consume para generar una animacion humana; no es un modelo generativo de texto.

El modelo parte de `answerdotai/ModernBERT-base` y se ajusta completandolo (full fine-tuning) para imitar las salidas del codificador original de ARDY. El resultado reduce el codificador de 8B parametros (14,1 GiB) a 166,8 millones de parametros (0,35 GiB), lo que rebaja el pico de memoria de ARDY de unos 15,6 GiB a 1,85 GiB y el tiempo por prompt en una RTX 5090 de 31-45 ms a 4-13 ms, con una perdida de calidad practicamente nula en los benchmarks reportados.

Es relevante ahora porque demuestra una via concreta de destilacion de tareas: sustituir un backbone grande por uno compacto de encoders modernos (ModernBERT) manteniendo las representaciones que el modelo consumidor necesita, lo que permite ejecutar text-to-motion en GPU de consumo y reduce la latencia de forma sustancial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer, base_model answerdotai/ModernBERT-base) con capa de salida adicional |
| Parametros totales | 166.853.376 (aproximadamente 0,17B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens de entrada |
| Tipos de cuantizacion | no disponible (pesos en safetensors; Peso de 0,35 GiB en precision de entrenamiento) |
| Idiomas soportados | ingles (en) |
| Licencia | llama3 (Llama 3 License) |
| Formato de pesos | safetensors (0,4 GB de repositorio) |

## Arquitectura y entrenamiento

El modelo es un encoder tipo ModernBERT-base (familia de encoder transformer bidireccional) al que se anade una pequena capa de salida que combina el estado medio de todos los tokens con el estado del primer token, generando un vector de 4096 dimensiones con una longitud de aproximadamente 129. La entrada es el prompt en texto plano, sin espacios exteriores, hasta 256 tokens, sin instruccion ni prefijo; el tokenizador anade los tokens de inicio y fin. La salida no debe normalizarse y, ante texto vacio, devuelve ceros.

El entrenamiento consistio en ajuste completo durante 40.000 pasos sobre 527.000 prompts de movimiento, con el objetivo de reproducir los vectores del codificador original de ARDY tal como ARDY los percibe; los pesos de ARDY no se modificaron. Los datos de texto proceden de NVIDIA SEED Timeline Annotations (CC BY 4.0, filtrado, reformulado y combinado), HumanML3D y prompts escritos con Qwen3-VL-4B. Se reporta una concordancia con los vectores originales de coseno centrado 0,961 y distancia relativa 0,177 en el conjunto de benchmark (2.623 prompts), y 0,939 y 0,243 en redacciones no vistas (1.570 prompts). Los vectores son identicos con transformers 5.1.0 y 5.8.1. No se indica el uso de RLHF o DPO.

## Capacidades

- Extraccion de caracteristicas (feature-extraction): convierte un prompt de movimiento en un vector de 4096 dimensiones.
- Condicionamiento de text-to-motion en el pipeline de NVIDIA ARDY.
- No genera texto: es exclusivamente un codificador.
- Entrada en ingles con hasta 256 tokens.
- No se documenta soporte de tool calling, agentes ni razonamiento multi-paso.
- No hay capacidades de vision ni de audio.
- Salida determinista: texto vacio produce el vector cero.

## Casos de uso

- Generacion de movimiento en GPU de consumo: integrado con ARDY mediante `ardy_lite.ArdyLiteEncoder.from_pretrained("k3scat/Llama-3-ARDY-Lite-ModernBERT")`, permite usar text-to-motion con un pico de memoria de 1,85 GiB en lugar de unos 15,6 GiB.
- Demos interactivas de baja latencia: con 4-13 ms por prompt en una RTX 5090 frente a 31-45 ms del codificador original, es adecuado para demos en tiempo real en las que se cambia el prompt a mitad de movimiento.
- Prototipado e investigacion en text-to-motion: reduce la barrera de hardware para experimentar con ARDY en laboratorios sin GPUs de centro de datos.
- Servicios multiusuario de animacion: el bajo coste por peticion permite atender varias solicitudes concurrentes en una sola GPU consumer o en una GPU de servidor compartida.
- Aplicaciones con restricciones de pose o trayectoria: el modelo reporta R@3 de 84,7 junto a ARDY con restricciones de pose o camino, con perdida de 0,24 (limite superior del 95%: 0,72), por lo que sirve para generacion guiada de gestos y animaciones.
- Integracion en pipelines de animacion por lotes: al pesar 0,4 GB de repositorio y requerir 0,35 GiB el encoder, se puede desplegar en entornos con memoria limitada y procesar prompts por tandas.

## Benchmarks y rendimiento

| Metrica | Original (Llama 3 8B) | Este modelo | Puntos perdidos (limite superior 95%) |
|---|---|---|---|
| Parametros del encoder | 8B, 14,1 GiB | 0,17B, 0,35 GiB | no disponible |
| Encoder + ARDY en nvidia-smi | aproximadamente 15,6 GiB (estimacion) | 1,85 GiB | no disponible |
| Tiempo por prompt (RTX 5090) | 31-45 ms | 4-13 ms | no disponible |
| Benchmark de NVIDIA, R@3 | 69,2 | 69,4 | -0,18 (0,39) |
| Redacciones no vistas, R@3 | 52,9 | 51,5 | 1,41 (2,28) |
| Cambio de prompt a mitad de movimiento, R@3 | 25,5 | no disponible | -0,22 (0,87) |
| Con restricciones de pose o camino, R@3 | 84,7 | no disponible | 0,24 (0,72) |
| Coseno centrado frente a los vectores originales (benchmark, 2.623) | no disponible | 0,961 | no disponible |
| Distancia relativa frente a los vectores originales (benchmark) | no disponible | 0,177 | no disponible |
| Coseno centrado frente a los vectores originales (redacciones no vistas, 1.570) | no disponible | 0,939 | no disponible |
| Distancia relativa frente a los vectores originales (redacciones no vistas) | no disponible | 0,243 | no disponible |

R@3 mide la frecuencia con la que el prompt propio de un movimiento queda entre los tres primeros. Los valores negativos de puntos perdidos corresponden a ruido de medida, no a una mejora. Se probaron los seis checkpoints de ARDY.

## Requisitos de hardware

- VRAM del encoder: 0,35 GiB segun la model card; el repositorio ocupa 0,4 GB en disco.
- VRAM total con ARDY: 1,85 GiB (frente a aproximadamente 15,6 GiB con el encoder original).
- GPU recomendadas para el encoder: cualquier GPU con al menos 1 GiB de VRAM libre; para ARDY completo, GPU consumer como la RTX 5090 (latencia medida de 4-13 ms por prompt).
- Cabe en GPU consumer: si, incluida la serie RTX 30/40/50 y tarjetas con 2 GiB o mas de VRAM para el conjunto encoder + ARDY.
- Opciones de despliegue: la model card documenta la integracion mediante ARDY (`ardy.model.load_model("soma", text_encoder=encoder)`) y el paquete `ardy-lite` (`pip install git+https://github.com/k3scat/ardy-lite`), con transformers 5.1.0 y 5.8.1. No se documenta despliegue en vLLM, llama.cpp, Ollama ni TGI.
- Latencia medida: 4-13 ms por prompt en una RTX 5090. El throughput no se reporta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | R@3 (benchmark NVIDIA) | Licencia | Uso |
|---|---|---|---|---|---|
| k3scat/Llama-3-ARDY-Lite-ModernBERT | 0,17B | 256 tokens | 69,4 | llama3 | Text encoder para ARDY |
| k3scat/Llama-3-ARDY-Lite-Qwen3-0.6B | 0,6B (segun nombre) | no disponible | no disponible | llama3 (segun nombre) | Text encoder para ARDY; segun el autor, sigue mejor redacciones inusuales |
| Codificador original de NVIDIA ARDY (Llama 3 8B) | 8B | no disponible | 69,2 | no disponible | Text encoder de ARDY |
| answerdotai/ModernBERT-base (modelo base) | cerca de 0,17B | 256 tokens | no aplica | Apache 2.0 | Encoder general, sin ajuste para ARDY |

## Limitaciones y advertencias

- Movimientos ausentes en el texto de entrenamiento pueden fallar, como "gangnam style".
- Es menos capaz que la version Qwen3 en prompts inusuales o muy detallados.
- Solo funciona en ingles.
- No ha sido evaluado por personas en una prueba controlada.
- ARDY ignora a menudo el orden de las acciones dentro de un prompt; se recomienda enviar las acciones una tras otra.
- La salida debe usarse sin normalizar; el texto vacio devuelve ceros.
- Si se actualiza el encoder en una instalacion previa de ARDY, hay que borrar la carpeta `.cache/text_embeddings`, ya que conserva los vectores del encoder antiguo.
- La licencia es llama3 (Llama 3 License), heredada por entrenarse para imitar las salidas de un encoder basado en Llama 3: hay que revisar sus restricciones para uso comercial y de redistribucion.
- El modelo base es answerdotai/ModernBERT-base (Apache 2.0); los textos de entrenamiento incluyen SEED Timeline Annotations (CC BY 4.0) y HumanML3D.
- El proyecto no esta afiliado a NVIDIA ni a Meta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/k3scat/Llama-3-ARDY-Lite-ModernBERT
- Version Qwen3: https://huggingface.co/k3scat/Llama-3-ARDY-Lite-Qwen3-0.6B
- Repositorio ARDY (NVIDIA): https://github.com/nv-tlabs/ardy
- Paquete ardy-lite: https://github.com/k3scat/ardy-lite
- Resultados completos y metodo: https://github.com/k3scat/ardy-lite/blob/main/docs/RESULTS.md
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
- Dataset SEED Timeline Annotations: https://huggingface.co/datasets/nvidia/SEED-Timeline-Annotations
- Dataset HumanML3D: https://github.com/EricGuo5513/HumanML3D

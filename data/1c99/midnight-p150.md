# 1c99/midnight-p150

## Resumen
`1c99/midnight-p150` es un paquete de despliegue del modelo `kaiko-ai/midnight` (Midnight-12k) adaptado para ejecutarse en aceleradores Tenstorrent p150. Midnight-12k es un ViT-g/14 de 1.14B parámetros con arquitectura DINOv2, MLP SwiGLU y sin tokens de registro, entrenado sobre imagen histológica por kaiko.ai. El modelo recibe una tesela RGB de 224x224 a 0.5 micras por píxel y devuelve un embedding de 3072 valores (token CLS concatenado con la media de los 256 tokens de parche tras la LayerNorm final).

El repositorio no redistribuye pesos modificados: empaqueta los pesos originales de `kaiko-ai/midnight` (commit `adc6b15679c981cce6f9b018bbad09d16eeeda9f`, licencia MIT) con manifiestos de `tt-model-manager` 0.1.0 y perfiles de servicio (`fast` y `accurate`) para el hardware p150. Su relevancia radica en que permite ejecutar extracción de características de patología en hardware no-GPU con latencias de decenas de milisegundos por tesela y throughput superior a 85 teselas por segundo en batch 64.

El paquete expone un servidor HTTP propio en el puerto 20000, no una API compatible con OpenAI, e incluye un cliente Python (`tt_midnight.api.Midnight`) con funciones `embed_tiles` y `embed_slide` para procesar lotes de teselas y diapositivas completas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT-g/14 tipo DINOv2 con MLP SwiGLU, sin tokens de registro |
| Parametros totales | 1.14B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada una tesela de 224x224 px) |
| Tipos de cuantizacion | bfloat8_b (perfil `fast`, salvo fc2 en bf16) y bf16 (perfil `accurate`) |
| Idiomas soportados | no disponible (modelo de imagen, no texto) |
| Licencia | MIT |
| Formato de pesos | safetensors (descargados en tiempo de servicio desde `kaiko-ai/midnight`, 4.5 GB) |

## Arquitectura y entrenamiento
El modelo base es un Vision Transformer ViT-g/14 con la arquitectura de DINOv2, MLP con activación SwiGLU y sin tokens de registro. Procesa una tesela RGB de 224x224 píxeles a 0.5 micras por píxel, normalizada con media y desviación típica de 0.5, y produce 256 tokens de parche más el token CLS. La salida es la concatenación del CLS (1536 valores) y la media de los tokens de parche tras la LayerNorm final (otros 1536), según recomienda la model card original.

El entrenamiento se realizó sobre imagen histológica y los detalles completos de datos y evaluación remiten a la model card de `kaiko-ai/midnight` y a Karasikov et al. 2025 (arXiv:2504.05186). Este repositorio no introduce reentrenamiento ni ajuste: los pesos son los originales sin modificar. La aportación técnica reside en la adaptación a Tenstorrent p150 mediante compilación de kernels y dos perfiles de precisión: `fast`, con pesos bfloat8_b en las matmuls por bloques (excepto fc2 en bf16), matmuls en HiFi3, atención y LayerNorm en HiFi4, acumulación fp32, activaciones bf16 y flujo residual fp32; y `accurate` (por defecto), con pesos bf16 y todas las operaciones en HiFi4 con acumulación fp32.

## Capacidades
- Extracción de características de imagen: genera un embedding de 3072 dimensiones por tesela histológica de 224x224 a 0.5 mpp.
- Embeddings de lote y de diapositiva completa mediante la API Python `embed_tiles` y `embed_slide` (esta última trocea la diapositiva en el host).
- Servidor HTTP propio con `POST /predict`, `GET /health` y `GET /info`; no ofrece API compatible con chat de OpenAI.
- Perfiles de servicio seleccionables (`fast` y `accurate`) para equilibrar velocidad y fidelidad numérica.
- No dispone de generación de texto, razonamiento, código, tool calling ni capacidades de agentes.
- Capacidades multilingües no disponibles (modelo puramente visual).
- Muestras CC0 incluidas en el paquete (`cmu1_t0.png`) para pruebas rápidas del endpoint.

## Casos de uso
- Búsqueda y recuperación de teselas histológicas: los embeddings de 3072 dimensiones permiten indexar teselas extraídas de diapositivas completas y resolver consultas por similitud vectorial. La latencia de 20-25 ms por tesela en p150 facilita indexar miles de teselas en minutos.
- Agrupamiento no supervisado de tejidos: las representaciones obtenidas con `embed_slide` se pueden pasar a k-means o UMAP para descubrir subtipos morfológicos sin etiquetas.
- Entrenamiento de clasificadores lineales (probes) sobre características congeladas: el embedding CLS+media de parches actúa como entrada fija para modelos ligeros de clasificación de tejido.
- Agregadores a nivel de diapositiva: la función `embed_slide` genera embeddings por tesela y permite construir agregadores (atención, pooling) para clasificación de diapositiva completa en investigación.
- Evaluación comparativa de hardware: los perfiles `fast` y `accurate` permiten medir el impacto de la cuantización bfloat8_b frente a bf16 en pipelines de patología computacional.
- Prototipado de pipelines en hardware Tenstorrent: el paquete con `tt serve 1c99/midnight-p150` permite levantar el servicio en un p150 y validar el endpoint `/predict` contra la implementación fp32 en CPU mediante la comprobación de precisión v2.
- Extracción de características para preentrenamiento de modelos aguas abajo: los embeddings del modelo se pueden congelar y reutilizar como entrada de modelos de visión en tareas de patología.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la información disponible. La documentación del paquete incluye una comprobación de precisión v2 (agreement con el mismo modelo en fp32 en CPU) sobre WAVEFIVE p150a, con resultado PASS para los perfiles `accurate` y `fast` (9 PASS, 3 NOT-GATED en cada uno), pero no es una evaluación clínica ni de tareas estándar.

Rendimiento medido en un p150a (AMD Ryzen 7 9700X, 64 GB DDR5, PCIe Gen5 x16, Ubuntu 24.04.5, tt-metal v0.81.0-rc1 `18b718f8`), batch 1 salvo indicación:

| Escenario | `fast` | `accurate` |
|---|---|---|
| Encoder, device trace replay, batch 1 (p50, N=50) | 20.9 ms | 23.3 ms |
| Encoder, device trace replay, batch 64 (p50, N=50) | 629.1 ms | 751.6 ms |
| Throughput, batch 64 | 101.7 teselas/s | 85.1 teselas/s |
| `Midnight.embed_tiles` eager, batch 1 (p50) | 21.6 ms | 23.7 ms |
| `POST /predict` wall cliente (p50) | 25.5 ms | 27.9 ms |

## Requisitos de hardware
- Hardware objetivo: Tenstorrent p150 (malla P150), no GPU convencional. No se reportan requisitos de VRAM para GPU.
- Almacenamiento: 4.5 GB libres para descargar los pesos de `kaiko-ai/midnight` (`model.safetensors`), que se obtienen en tiempo de servicio y no se incluyen en la imagen Docker.
- Software: Docker, Tenstorrent CLI (`uv tool install tenstorrent`) o `tt-model` 0.1.0; `tt-metal` v0.81.0-rc1 en las mediciones.
- La primera ejecución compila kernels para el dispositivo, lo que tarda varios minutos; el servidor está listo tras el mensaje `Application startup complete`.
- Despliegue: `tt serve 1c99/midnight-p150` o `tt-model serve 1c99/midnight-p150`; no se documentan opciones tipo vLLM, llama.cpp, Ollama o TGI para este paquete.
- Latencia y throughput medidos en p150a: 20.9-25.5 ms por tesela en batch 1 y 85-102 teselas/s en batch 64, según perfil.
- Una sola máquina p150a fue medida; el simulador ttsim no se ejecutó.

## Comparativa con modelos similares

| Modelo | Parámetros | Arquitectura | Licencia | Hardware objetivo | Disponibilidad |
|---|---|---|---|---|---|
| `1c99/midnight-p150` | 1.14B | ViT-g/14 DINOv2, SwiGLU, sin register tokens | MIT | Tenstorrent p150 | Hugging Face (paquete de despliegue) |
| `kaiko-ai/midnight` | 1.14B | ViT-g/14 DINOv2 (modelo base) | MIT | GPU/CPU estándar | Hugging Face (pesos originales) |
| Otros modelos de patología comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

El modelo base `kaiko-ai/midnight` comparte arquitectura, pesos y licencia; la diferencia es el formato de servicio. No se dispone de información sobre modelos alternativos específicos de este dominio en el material proporcionado, por lo que no se ofrecen cifras comparativas adicionales.

## Limitaciones y advertencias
- Uso exclusivo en investigación. No es un dispositivo médico, no sirve para diagnóstico ni para decisiones clínicas.
- Los embeddings son características para probes y agregadores de investigación, no un diagnóstico.
- La entrada debe ser una tesela RGB de 224x224 a 0.5 micras por píxel; otros tamaños lanzan `ValueError`.
- `POST /predict` acepta una tesela por petición; los lotes se procesan mediante la API Python (`embed_tiles`, `embed_slide`).
- No se ejecutó evaluación de tareas en el dispositivo; la precisión aguas abajo es la de la model card original.
- Los resultados de rendimiento y precisión proceden de un único host p150a; el simulador ttsim no se ejecutó.
- No se ofrece API compatible con OpenAI; el contrato del endpoint es propio del modelo.
- La licencia MIT de los pesos aplica según el paquete original de `kaiko-ai/midnight`; el repositorio descarga los pesos en tiempo de servicio en lugar de redistribuirlos.
- Sesgos y riesgos de alucinación del modelo visual no se documentan explícitamente; al ser un extractor de características, el riesgo principal es el uso indebido de los embeddings en contextos clínicos.

## Enlaces
- Hugging Face: https://huggingface.co/1c99/midnight-p150
- Modelo base: https://huggingface.co/kaiko-ai/midnight
- Artículo: https://arxiv.org/abs/2504.05186
- Repositorio: https://github.com/1c99/midnight-p150
- Herramienta de empaquetado: https://github.com/tenstorrent/tt-model-manager
- Documentación de prerrequisitos de Tenstorrent CLI: https://github.com/tenstorrent/tt-cli/blob/main/docs/prerequisites.md
- Precisión: https://github.com/1c99/midnight-p150/blob/main/docs/ACCURACY.md
- Rendimiento: https://github.com/1c99/midnight-p150/blob/main/docs/PERFORMANCE.md
- Evidencia de mediciones: https://github.com/1c99/midnight-p150/tree/main/packaging/evidence/p150/wavefive-r7-9700x

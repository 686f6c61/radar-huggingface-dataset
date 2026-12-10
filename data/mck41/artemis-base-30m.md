# McK41/artemis-base-30m

## Resumen

Artemis-base-30m es un modelo de lenguaje de tipo tiny-LM entrenado desde inicialización aleatoria por un único desarrollador (McKai Neumann / Neumann AI) en una sola GPU RTX 3060. Se trata de un modelo base, sin ajuste conversacional, con 30,9 millones de parámetros, 7 capas transformer, dimensión de modelo 512, 8 cabezas de atención, activación SwiGLU, RoPE y embeddings atados. Su ventana de contexto es de 512 tokens y utiliza un vocabulario propio de 16.384 tokens basado en BPE a nivel de byte.

El modelo resuelve, en la práctica, un problema de aprendizaje y experimentación: sirve como referencia reproducible de un pipeline completo de entrenamiento (tokenizador propio, dataset compuesto por FineWeb-Edu, Cosmopedia y Simple English Wikipedia, aproximadamente 3.000 millones de tokens y 91.000 pasos de entrenamiento) ejecutado con recursos de consumo. No está pensado para uso productivo: el propio autor lo describe explícitamente como un juguete que comete errores frecuentes en hechos simples y aritmética.

Su relevancia actual es educativa y de investigación aplicada a modelos pequeños: permite estudiar el comportamiento de un LM de 30M parámetros con licencia Apache 2.0, pesos en safetensors y definición de modelo en PyTorch puro sin kernels personalizados, lo que facilita la inspección y la reproducción del entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (7 capas, d_model 512, 8 cabezas, SwiGLU, RoPE, embeddings atados) |
| Parametros totales | 30.875.136 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria pytorch) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 7 capas con dimensión de modelo 512 y 8 cabezas de atención, usando SwiGLU como activación de la MLP, RoPE para la codificación posicional y embeddings atados entre entrada y salida. El tokenizador es un BPE a nivel de byte propio con un vocabulario de 16.384 tokens. La definición completa del modelo está en `model.py`, en PyTorch puro y sin kernels personalizados, lo que simplifica su lectura y modificación.

El preentrenamiento se realizó desde inicialización aleatoria durante aproximadamente 3.000 millones de tokens, con una mezcla de FineWeb-Edu, Cosmopedia y Simple English Wikipedia, a lo largo de 91.000 pasos, alcanzando una pérdida de validación final de 2,96. No se documenta en la información disponible el uso de RLHF, DPO ni ajuste por instrucciones; se trata de un modelo estrictamente base. Tampoco se detallan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto autoregresiva en inglés a partir de un prefijo (modo `--raw` mediante `chat.py`).
- Continuación de texto y modelado de lenguaje genérico, útil para experimentos de perplejidad y análisis de distribuciones.
- Razonamiento básico limitado: el propio autor advierte que falla en hechos simples y aritmética.
- Sin soporte documentado de tool calling ni function calling.
- Sin soporte documentado de agentes ni razonamiento multi-paso.
- Multilingüe: no; únicamente inglés.
- Sin modo de razonamiento (thinking), visión ni audio.
- No es un modelo conversacional: no hay ajuste de chat ni plantilla de instrucciones.

## Casos de uso

- Docencia y formación en entrenamiento de LLM: sirve para recorrer de principio a fin un pipeline completo (tokenizador BPE propio, dataset, bucle de entrenamiento, evaluación) con un coste de cómputo de una sola GPU de consumo.
- Reproducción de experimentos académicos: al publicarse la definición del modelo en PyTorch puro y los pesos en safetensors, permite replicar curvas de pérdida y comparar configuraciones arquitectónicas a pequeña escala.
- Pruebas de infraestructura y tooling: útil para validar scripts de carga, inferencia y empaquetado (por ejemplo, integración con librerías de PyTorch) antes de escalar a modelos mayores, dado su tamaño de 0,1 GB.
- Investigación sobre tokenizadores: el vocabulario BPE a nivel de byte de 16.384 tokens y su efecto en la pérdida y en la generación puede estudiarse de forma aislada con este modelo.
- Generación de texto de relleno en entornos de prueba: para poblar pipelines de demostración o tests de integración donde la calidad del texto no es el criterio.
- Análisis de sesgos y limitaciones en modelos pequeños: permite estudiar cómo se manifiestan las alucinaciones y los errores factuales en un LM de 30M parámetros entrenado con datos educativos filtrados.
- Experimentos de destilación o inicialización: puede emplearse como punto de partida o como estudiante en ejercicios de destilación desde modelos mayores.

## Benchmarks y rendimiento

Resultados publicados por el autor, con su propio evaluador, en modo zero-shot y sobre los conjuntos de test completos:

| Tarea | Puntuación | Azar |
|---|---|---|
| HellaSwag (acc_norm) | 27,5% | 25% |
| ARC-Easy (acc) | 44,7% | 25% |
| PIQA (acc) | 59,5% | 50% |

No se han publicado resultados de benchmarks adicionales (MMLU, GSM8K, HumanEval u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa (30,9M parámetros en fp32 ocupan aproximadamente 124 MB; en fp16, unos 62 MB), más el espacio del contexto y del vocabulario.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; el autor lo entrenó en una RTX 3060.
- Cabe holgadamente en GPU de consumo: RTX 3060, RTX 4060, GTX 1660, e incluso en CPU para inferencia interactiva.
- Opciones de despliegue: PyTorch nativo con `model.py` y safetensors; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y al no publicarse pesos GGUF no hay ruta directa a llama.cpp sin conversión previa.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo se espera una latencia muy baja en GPU de consumo, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Artemis-base-30m | 30,9M | 512 | Apache 2.0 | Hugging Face (repo de 0,1 GB) |
| Modelos tiny-LM tipo GPT-2 small | 124M | 1.024 | MIT (variantes) | Amplia |
| Modelos tiny-LM tipo Pythia-70M | 70M | 2.048 | Apache 2.0 | Amplia |

No se dispone de datos de benchmarks comparativos directos entre Artemis-base-30m y estas alternativas en la información proporcionada; la comparación se limita a parámetros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- El autor lo califica explícitamente de juguete: comete errores frecuentes y falla en hechos simples y aritmética; no debe usarse para nada crítico.
- Riesgo elevado de alucinación y de generación incoherente, esperable en un modelo de 30M parámetros con pérdida de validación de 2,96.
- Contexto muy corto (512 tokens), lo que limita tareas que requieran documentos largos o conversaciones multi-turno.
- Solo inglés; no hay soporte multilingüe.
- No es un modelo conversacional: no responde a instrucciones ni sigue plantillas de chat sin un ajuste adicional.
- Sesgos conocidos: no documentados en la información disponible, pero los datasets de origen (FineWeb-Edu, Cosmopedia, Wikipedia) pueden introducir sesgos de dominio y de representación.
- Licencia Apache 2.0: permite uso comercial y modificación, pero el modelo carece de calidad suficiente para producción; el uso comercial sería técnicamente posible pero no recomendable.
- No se publican pesos cuantizados ni formatos GGUF, lo que limita su despliegue en herramientas de inferencia optimizadas sin trabajo de conversión.

## Enlaces

- Hugging Face: https://huggingface.co/McK41/artemis-base-30m
- No se han encontrado en la búsqueda web papers, blogs, repositorios o demos adicionales asociados al modelo.

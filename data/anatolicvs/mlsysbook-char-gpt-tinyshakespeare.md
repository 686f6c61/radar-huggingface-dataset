# anatolicvs/mlsysbook-char-gpt-tinyshakespeare

## Resumen

`anatolicvs/mlsysbook-char-gpt-tinyshakespeare` es un modelo de lenguaje a nivel de caracter (character-level) basado en un transformer de 6 capas con dimension de modelo d=384, 6 cabezas de atencion, ventana de contexto de 256 tokens y 10,8 millones de parametros en FP32. Lo publica el autor `anatolicvs` como material didactico del curso MLSysBook, con cuatro semillas de entrenamiento independientes (`char_gpt_seed0` a `char_gpt_seed3`) y los resultados de siete esquemas de cuantizacion de sus capas lineales.

El modelo se entrena sobre el corpus Tiny Shakespeare (obras de Shakespeare en dominio publico, procedente de char-rnn de Karpathy) y su proposito principal es servir de banco de pruebas para medir la perdida de calidad tras cuantizar los pesos lineales. No es un modelo de proposito general: no tiene tokenizador BPE, no soporta instrucciones, tool calling ni conversacion, y su salida es texto generado caracter a caracter en el estilo de las obras de Shakespeare.

Su relevancia es metodologica: ofrece cuatro ejecuciones reproducibles (con perdidas de validacion FP32 de 1,541 a 1,555 nats por caracter, con early stopping entre los pasos 800 y 900 sobre un maximo de 2.000) y los ficheros JSON con las metricas de cuantizacion, lo que permite comparar variantes de cuantizacion con varianza entre semillas controlada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder character-level, 6 capas, d=384, 6 cabezas de atencion |
| Parametros totales | 10,8 millones (FP32) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens (caracteres) |
| Tipos de cuantizacion | 7 variantes evaluadas sobre pesos lineales (detalle en `results/quantization_seed*.json`) |
| Idiomas soportados | Ingles (corpus Tiny Shakespeare); no disponible como modelo multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch state dict (`model.pt`, `weights_only=True`) + `config.json` |

## Arquitectura y entrenamiento

Transformer decoder de 6 capas con dimension de modelo 384, 6 cabezas de atencion y contexto de 256 caracteres. El modelo opera a nivel de caracter, sin tokenizador subword: el vocabulario es el conjunto de caracteres presente en Tiny Shakespeare. Cada semilla se entrena con el comando `python -m integrations.mlsysbook.measure_gpu quant` durante un maximo de 2.000 pasos en una unica GPU A100, con early stopping sobre la perdida de validacion (se conserva el paso con menor perdida, entre los pasos 800 y 900). La perdida de validacion en FP32 queda entre 1,541 y 1,555 nats por caracter segun la semilla.

La innovacion tecnica del repositorio no esta en la arquitectura, sino en el protocolo experimental: cuatro semillas entrenadas de forma identica permiten cuantificar la variabilidad entre ejecuciones al evaluar siete esquemas de cuantizacion de los pesos lineales. Los resultados por semilla se guardan en `results/quantization_seed0.json` a `results/quantization_seed3.json` (aproximadamente 45,7 KB cada uno). El repositorio incluye tambien `backup.json` con los hashes SHA-256 de los 12 ficheros (173,0 MB en total).

## Capacidades

- Generacion de texto a nivel de caracter en el estilo de las obras de Shakespeare (dominio Tiny Shakespeare).
- Modelado de lenguaje autoregresivo con ventana de contexto de 256 caracteres.
- Evaluacion comparativa de cuantizacion: el modelo esta disenado para medir la degradacion de la perdida de validacion tras cuantizar pesos lineales en siete variantes.
- Reproducibilidad experimental: cuatro semillas con configuracion y protocolo de entrenamiento identicos.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- No dispone de capacidades multilingues ni de seguimiento de instrucciones.

## Casos de uso

- Docencia e investigacion en cuantizacion de modelos: usar las cuatro semillas para medir el impacto de cada esquema de cuantizacion sobre la perdida de validacion con varianza entre semillas controlada, comparando directamente con los JSON de `results/`.
- Experimentos de eficiencia en sistemas ML: reproducir el flujo `measure_gpu.py quant` en una A100 para estudiar el compromiso entre tamano de pesos, latencia y calidad en un modelo de 10,8 M de parametros.
- Validacion de pipelines de cuantizacion propios: emplear el modelo como caso de prueba pequeno y rapido antes de aplicar una tecnica de cuantizacion a modelos de mayor escala.
- Benchmarking de frameworks de inferencia: comparar el rendimiento de PyTorch nativo frente a otras rutas de ejecucion sobre un state dict de 43,2 MB por semilla.
- Generacion de texto de ejemplo en demos educativas: producir continuaciones de texto en estilo Shakespeare a partir de un prefijo de hasta 256 caracteres, sin dependencias de tokenizador.
- Pruebas de reproducibilidad y trazabilidad: verificar la integridad de los artefactos mediante los SHA-256 de `backup.json` y comparar perdidas entre semillas.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Perdida de validacion FP32 (seed0-seed3) | 1,541 a 1,555 nats por caracter |
| Pasos conservados (early stopping) | 800 a 900 de un maximo de 2.000 |
| Hardware de entrenamiento | 1x A100 |
| Resultados de cuantizacion | 7 variantes por semilla en `results/quantization_seed*.json` (valores no incluidos en la informacion disponible) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; el modelo no esta orientado a esas tareas.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 43,2 MB por semilla en FP32 (solo pesos), mas el estado de activaciones para contexto de 256 caracteres, que es despreciable frente a los pesos.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo cabe holgadamente en GPUs integradas y en CPU. Para entrenamiento, el autor uso una A100, pero el modelo es lo bastante pequeno para entrenarse en GPUs consumer.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) y en CPU sin problemas de memoria.
- Opciones de despliegue: PyTorch nativo (carga con `torch.load(..., weights_only=True)` y `load_state_dict`); no se proporcionan pesos en GGUF, safetensors ni formatos para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Nivel | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| anatolicvs/mlsysbook-char-gpt-tinyshakespeare | 10,8 M | 256 caracteres | Caracter | Apache-2.0 | Hugging Face (PyTorch) |
| karpathy/char-rnn (referencia del corpus) | no disponible | no disponible | Caracter | no disponible | GitHub |
| nanoGPT (Karpathy) | variable (configurable) | variable | Subword/caracter | MIT (repositorio) | GitHub |

No se dispone de datos comparativos de rendimiento entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo genera texto en el dominio Tiny Shakespeare; no generaliza a otros estilos, temas ni idiomas.
- No tiene tokenizador subword ni soporte de instrucciones: no es adecuado para tareas de chat, QA, codigo o razonamiento.
- La ventana de contexto es de 256 caracteres, muy limitada para cualquier aplicacion practica de generacion de texto.
- Riesgo de alucinacion no aplicable en el sentido habitual, pero el modelo produce texto plausible en estilo Shakespeare sin garantia de coherencia semantica.
- La licencia Apache-2.0 permite uso comercial, pero el modelo no tiene utilidad comercial fuera de experimentos de cuantizacion o docencia.
- Los resultados de cuantizacion estan en ficheros JSON por semilla; no se incluyen en la informacion disponible los valores numericos concretos de cada variante.
- El repositorio se creo y actualizo en diciembre de 2026 y tiene 0 descargas y 0 likes; no hay evidencia de uso en produccion ni de mantenimiento continuado.
- No se proporcionan pesos en formatos estandar de inferencia (GGUF, safetensors), lo que obliga a reconstruir la clase `CharGPT` desde el codigo del repositorio `integrations/mlsysbook`.

## Enlaces

- Hugging Face: https://huggingface.co/anatolicvs/mlsysbook-char-gpt-tinyshakespeare
- Codigo de entrenamiento y evaluacion: https://github.com/anatolicvs/intelligentmachinevision/tree/main/integrations/mlsysbook
- Corpus Tiny Shakespeare (char-rnn de Karpathy): https://github.com/karpathy/char-rnn

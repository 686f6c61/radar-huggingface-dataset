# anatolicvs/mlsysbook-char-gpt-tinyshakespeare

## Resumen

`anatolicvs/mlsysbook-char-gpt-tinyshakespeare` es un repositorio de cuatro modelos GPT a nivel de caracter (uno por semilla) publicados por el usuario anatolicvs como material docente de MLSysBook. Cada modelo es un transformer de 6 capas con dimensión de modelo 384, 6 cabezas de atención y ventana de contexto de 256 tokens, con 10,8 millones de parámetros en FP32 (43,2 MB por checkpoint). El objetivo declarado es medir el efecto de la cuantización de los pesos lineales en siete variantes distintas y comparar la pérdida resultante entre semillas.

El valor práctico del repositorio es metodológico: al ser un modelo diminuto entrenado a nivel de carácter sobre TINY SHAKESPEARE (dominio público), permite reproducir en minutos experimentos de cuantización post-entrenamiento con resultados medibles. Incluye los ficheros `config.json`, `model.pt` y los resultados de cuantización por semilla (`results/quantization_seed*.json`), lo que hace del conjunto un banco de pruebas más que un modelo de producción.

El entrenamiento se realizó en una A100 durante hasta 2000 pasos por semilla con parada temprana según pérdida de validación, alcanzando 1,541-1,555 nats por carácter en el mejor paso (pasos 800-900). La licencia es Apache 2.0 y el código de entrenamiento está en el repositorio `anatolicvs/intelligentmachinevision`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only a nivel de caracter |
| Parametros totales | 10,8 millones (por semilla; 4 checkpoints) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | 7 variantes evaluadas en el repo de código (`results/quantization_seed*.json`); no se especifican los esquemas concretos en la model card |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch state dict (`model.pt`) en FP32; también publicado en Kaggle |

Otros datos de la model card: 6 capas, `d=384`, 6 cabezas, entrenado sobre TINY SHAKESPEARE, 4 semillas, ventana 256, tamaño del repositorio 0,2 GB (12 ficheros, 173,0 MB), creado el 2026-12-19 y actualizado el 2026-12-23.

## Arquitectura y entrenamiento

El modelo es un transformer autoregresivo decoder-only a nivel de caracter, con 6 capas, dimensión de embedding 384, 6 cabezas de atención y contexto máximo de 256 tokens, muy cerca de la configuración "nanoGPT small" clásica. El vocabulario es de caracteres, no de subpalabras, por lo que la tokenización es trivial y el modelo genera texto carácter a carácter. El conjunto de datos es TINY SHAKESPEARE, extraído de las obras de dominio público de Shakespeare.

El procedimiento de entrenamiento, documentado en `integrations/mlsysbook/measure_gpu.py quant`, ejecuta hasta 2000 pasos por semilla en una A100, aplica parada temprana según la pérdida de validación y conserva el checkpoint con menor pérdida (pasos 800-900). La pérdida de validación en FP32 quedó entre 1,541 y 1,555 nats por carácter. No se menciona RLHF ni DPO, y dado el carácter didáctico del proyecto no cabe esperar optimización de alineamiento. La innovación técnica no está en la arquitectura, sino en el protocolo experimental: cuantización de los pesos lineales en siete formulaciones distintas y medida de la pérdida de cada variante sobre cuatro semillas para separar señal de ruido.

## Capacidades

- Generación de texto carácter a carácter en estilo shakesperiano; la ventana de 256 caracteres es muy corta a nivel de modelo lingüístico.
- Ninguna capacidad demostrada de razonamiento formal, matemáticas, código ni traducción (no se han reportado evaluaciones en esas tareas).
- Sin soporte documentado de tool calling ni function calling.
- Sin soporte documentado de agentes ni razonamiento multi-paso.
- Monolingüe funcionalmente: la model card no lista idiomas y el estado de los datos es únicamente inglés arcaico de Shakespeare.
- Sin capacidades multimodales (ni visión ni audio).
- El repositorio sí incluye los resultados de siete esquemas de cuantización y cuatro semillas, lo que permite reproducir análisis comparativos de precisión frente a pérdida.

## Casos de uso

- Docencia de cuantización: usar los cuatro checkpoints y `results/quantization_seed*.json` para que los estudiantes reproduzcan las siete variantes de cuantización de los pesos lineales y comprueben cuánto incrementa la pérdida cada una; 10,8 M de parámetros hace que el barrido completo quepa en una sola sesión de laboratorio.
- Banco de pruebas de pipelines de despliegue: validar vLLM, llama.cpp, TorchScript o formatos GGUF con un modelo diminuto antes de mover una carga real. La ventana de 256 y el tamaño de 43 MB en FP32 hacen que la conversión y la fragmentación de pesos se puedan depurar en segundos.
- Medición de ruido entre semillas: enseñar por qué una mejora de unos pocos puntos de pérdida en un único entrenamiento puede ser ruido; los datos de las cuatro semillas sirven de argumento empírico en artículos y tesis.
- Pruebas unitarias de infraestructura de inferencia: comprobar la corrección de kernels de atención, carga de state dicts y cuantización en frameworks nuevos con un modelo determinista y barato; si el resultado coincide con FP32 dentro de tolerancia, la infraestructura es coherente.
- Generación de texto de dominio público como ejemplo mínimo en tutoriales: demostrar el bucle de muestreo autoregresivo con vocabulario de caracteres sin dependencias pesadas.
- Experimentos de análisis de activaciones y de sensibilidad por capa: la arquitectura de 6 capas y d=384 permite examinar todas las matrices lineales de pesos en tiempo real en CPU, algo inviable en modelos de miles de millones de parámetros.
- Referencia para artículos sobre cuantización: usar los números por semilla publicados (1,541 a 1,555 nats/carácter en FP32) como línea base frente a las siete variantes cuantizadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única métrica reportada es la pérdida de validación FP32 por carácter (1,541-1,555 nats por carácter) y su contrapartida tras cuantización, que no se ha incluido en la model card.

## Requisitos de hardware

- Inferencia en FP32: 10,8 M de parámetros × 4 bytes ≈ 43 MB, más activaciones pequeñas; cabe en CPU, en Raspberry Pi y en cualquier GPU con al menos 100 MB libres.
- Inferencia cuantizada: por debajo de 12 MB (niveles de 8 y 4 bits por peso, según la variante que se use), lo que implica VRAM despreciable.
- GPU recomendadas: cualquier A100, H100, RTX 4090, T4 o incluso GPU integrada; el entrenamiento se realizó en una A100, pero el modelo se puede reentrenar en minutos en una portátil.
- Opciones de despliegue: directamente con PyTorch (los pesos son un `state dict` de `torch.save`); no se ha publicado una versión GGUF, aunque la arquitectura es compatible con conversiones manuales a llama.cpp. Tampoco hay pesos en safetensors ni variantes ONNX publicadas.
- Latencia y throughput: no disponibles, al no haberse publicado mediciones. A 10,8 M de parámetros y ventana 256 caracteres, la inferencia en CPU debería completar milisegundos por token; no se reportan números experimentales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Nivel de tokenizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `anatolicvs/mlsysbook-char-gpt-tinyshakespeare` | 10,8 M | 256 | Caracter | Apache 2.0 | Hugging Face y Kaggle |
| `karpathy/nanoGPT` (config small) | ~10-12 M en configs equivalentes | 256-1024 | Caracter o BPE | MIT | Repositorio GitHub |
| `karpathy/char-rnn` (referencia histórica) | ~10-20 M | 50-100 | Caracter | BSD | Repositorio GitHub |
| `andrewkchan/charGPT` (modelo de referencia en GPT-2 a nivel de carácter) | ~4-40 M | 256-512 | Caracter | MIT | Repositorio GitHub |

Los datos de comparación proceden de los repositorios citados, no de la model card; el usuario debe verificar cada fila antes de usarla en publicaciones. El modelo de este repositorio se distingue del de `karpathy/nanoGPT` en que documenta cuatro semillas y siete esquemas de cuantización, y del de `char-rnn` en que utiliza un transformer en lugar de una LSTM.

## Limitaciones y advertencias

- Modelo docente, no de producción: el objetivo declarado es medir el efecto de la cuantización, no servir como generador de texto útil.
- Ventana de contexto de 256 caracteres, lo que impide mantener coherencia más allá de una frase y descarta casos de conversación o documentos.
- Sin alineamiento de seguridad ni datos de instrucciones: no cabe esperar seguimiento de órdenes ni respeto de convenciones.
- Entrenado exclusivamente en TINY SHAKESPEARE; la distribución de texto es anglosajona, arcaica y de dominio público; las salidas estarán sesgadas hacia ese estilo y esperar generalización fuera de ese dominio es engañoso.
- Riesgo de alucinación alto en cualquier uso fuera del dominio, aunque a nivel de carácter; no se han publicado evaluaciones que lo cuantifiquen.
- Licencia Apache 2.0 permisiva, pero se debe revisar la procedencia de las obras de Shakespeare (dominio público) y citar los repositorios de origen si se redistribuye.
- No se ha publicado una versión GGUF ni safetensors; convertirlos a otros formatos es trabajo del usuario.
- La cuantización reportada se evalúa solo con la métrica de pérdida de validación; no hay comparativas de otras métricas por variante.

## Enlaces

- Hugging Face: https://huggingface.co/anatolicvs/mlsysbook-char-gpt-tinyshakespeare
- Kaggle (mismo conjunto de ficheros): https://www.kaggle.com/models/aytacozkan/mlsysbook-char-gpt-tinyshakespeare
- Código y lección: https://github.com/anatolicvs/intelligentmachinevision/tree/main/integrations/mlsysbook
- Tiny Shakespeare (origen del corpus): https://github.com/karpathy/char-rnn
- The Unreasonable Effectiveness of Recurrent Neural Networks (contexto histórico, referencia del autor del corpus): https://karpathy.github.io/2015/05/21/rnn-effectiveness/

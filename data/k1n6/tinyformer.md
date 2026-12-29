# K1n6/tinyformer

## Resumen
TinyFormer es un modelo de traduccion automatica ingles-aleman implementado desde cero en PyTorch por el usuario K1n6, siguiendo la arquitectura original del Transformer descrita en "Attention Is All You Need" (Vaswani et al., 2017). Se trata de un encoder-decoder clasico de 6 capas en cada bloque, con dimension de embedding de 256, 8 cabezas de atencion y dimension feed-forward de 1024, entrenado sobre el dataset Multi30k (aproximadamente 29.000 pares de frases en ingles y aleman).

El modelo resuelve el problema de traduccion de frases cortas y descriptivas del dominio de Multi30k (principalmente subtitulos de imagenes) y es relevante como referencia educativa para quienes quieren estudiar la implementacion completa de un Transformer sin dependencias de librerias de alto nivel como Hugging Face Transformers. Su tamano reducido (repo de 0,1 GB) y su licencia MIT lo hacen facil de inspeccionar, modificar y reentrenar.

No obstante, su alcance es deliberadamente limitado: no es un modelo de proposito general, no soporta tool calling ni razonamiento multi-paso, y el propio autor lo declara apto para fines educativos y de demostracion mas que para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Vaswani et al., 2017) |
| Parametros totales | no disponible (repo de 0,1 GB; el checkpoint es `best_transformer.pt`) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible de forma explicita; limitada por las frases de Multi30k |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch en `state_dict`, sin versiones GGUF/ONNX publicadas) |
| Idiomas soportados | ingles (en), aleman (de) |
| Licencia | MIT |
| Formato de pesos | PyTorch `state_dict` (`best_transformer.pt`) |

Hiperparametros adicionales declarados en la model card: `N=6` capas en encoder y decoder, `d_model=256`, `d_ff=1024`, `n_heads=8` con `d_k=d_v=32`, tokenizador spaCy (`en_core_web_sm` / `de_core_news_sm`, minusculas, `min_freq=2`).

## Arquitectura y entrenamiento
TinyFormer es un Transformer encoder-decoder estandar con atencion multi-cabeza y redes feed-forward posicionales. La implementacion es propia (no usa `transformers` ni `torch.nn.Transformer`), lo que permite trazar cada componente: embeddings, codificacion posicional, bloques de atencion y subcapas feed-forward. El tokenizador se apoya en spaCy con vocabularios construidos a partir del corpus con frecuencia minima 2 y texto en minusculas.

El entrenamiento se realizo sobre el dataset `bentrevett/multi30k` (unos 29.000 pares de frases ingles-aleman) con objetivo de entropia cruzada usando teacher forcing e `ignore_index=PAD_IDX`. Se uso el optimizador Adam con `lr=1e-4`, `betas=(0.9, 0.98)`, `eps=1e-9`, batch size 64 y parada temprana sobre la perdida de validacion (paciencia 10, maximo 100 epocas). No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades
- Traduccion de frases cortas del ingles al aleman dentro del dominio de Multi30k (descripciones de imagenes y frases cotidianas).
- Generacion autoregresiva secuencia a secuencia mediante el decoder del Transformer.
- Vocabulario y tokenizacion especificos para en y de con spaCy.
- No soporta tool calling ni function calling.
- No soporta modo agente ni razonamiento multi-paso.
- No dispone de capacidades de vision, audio ni modo de razonamiento explicito (etiquetas think ausentes).
- Capacidad multilingue limitada exclusivamente a en y de.

## Casos de uso
- Estudio y docencia de la arquitectura Transformer: el codigo y el checkpoint permiten inspeccionar la implementacion completa de atencion, embeddings posicionales y el bucle de entrenamiento sin abstracciones de alto nivel.
- Prototipado rapido de traduccion en y de para frases cortas en entornos de investigacion donde se quiere una linea base minima y reproducible.
- Experimentos de ablacion sobre hiperparametros (numero de capas, dimension de embedding, numero de cabezas) partiendo de una implementacion didactica y ligera.
- Generacion de subtitulos traducidos en pipelines de datos de imagenes con descripciones breves, ya que el dominio de entrenamiento coincide con Multi30k.
- Benchmark interno de infraestructura: por su tamano reducido sirve para medir latencia y throughput de despliegues PyTorch en CPU/GPU sin cargar modelos grandes.
- Base para tecnicas de compresion o cuantizacion experimental sobre un modelo pequeno antes de aplicar los metodos a modelos mayores.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma numerica; el repo ocupa 0,1 GB y la arquitectura (`d_model=256`, `d_ff=1024`, `N=6`) es compatible con GPUs de gama baja y con CPU.
- GPU recomendadas: no se indican en la informacion disponible; por tamano del modelo, cualquier GPU consumer moderna (incluso integradas) es suficiente.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU con unos pocos cientos de MB de VRAM libres, dado el reducido tamano del checkpoint.
- Opciones de despliegue: el autor documenta carga directa en PyTorch con `huggingface_hub.hf_hub_download` y `torch.load`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares
No disponible.

## Limitaciones y advertencias
- Entrenado exclusivamente sobre Multi30k (unas 29.000 frases cortas de descripciones de imagenes); el rendimiento fuera de dominio es previsiblemente bajo.
- Funciona mejor con frases cortas y descriptivas de la vida cotidiana; palabras sueltas, frases largas o vocabulario fuera de dominio pueden producir traducciones inexactas o repetitivas.
- Riesgo de alucinacion y repeticion en entradas fuera del dominio de entrenamiento.
- Cobertura linguistica limitada a ingles y aleman.
- Licencia MIT, por lo que el uso comercial esta permitido tecnicamente, aunque el autor lo destina a fines educativos y de demostracion y advierte de que no es apto para produccion.
- Requiere dependencias especificas (spaCy con modelos `en_core_web_sm` y `de_core_news_sm`, codigo del repositorio GitHub) para tokenizar y cargar el checkpoint correctamente.
- Al ser un checkpoint `state_dict` sin versiones cuantizadas ni formatos estandar de despliegue (GGUF, ONNX, safetensors), la integracion en stacks de inferencia estandar requiere trabajo adicional.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/K1n6/tinyformer
- Repositorio GitHub: https://github.com/k13nNg/tinyformer
- Dataset Multi30k: https://huggingface.co/datasets/bentrevett/multi30k
- Paper fundacional: https://arxiv.org/abs/1706.03762

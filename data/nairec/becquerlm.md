# nairec/becquerlm

## Resumen

BecquerLM es un modelo de lenguaje autorregresivo en castellano de tamano muy reducido, desarrollado por el usuario nairec y publicado en Hugging Face. Emplea una arquitectura propia denominada SLMX (Pre-LayerNorm, RoPE, SwiGLU y weight tying), con 11.567.392 parametros y un contexto de solo 256 tokens. Fue entrenado desde cero en C/CUDA sobre aproximadamente 89 MB de literatura espanola clasica (siglo XIX y Siglo de Oro) y posteriormente afinado sobre la obra completa de Gustavo Adolfo Becquer (Rimas, Leyendas, Cartas desde mi celda y articulos).

No es un modelo de proposito general ni compite en tareas de razonamiento o codigo: su interes radica en ser un experimento reproducible de entrenamiento desde cero con arquitectura propia y en un corpus literario concreto, empaquetado en SafeTensors con un vocabulario Byte-BPE de 2048 tokens y una implementacion ligera en PyTorch. Es relevante como referencia didactica de pipelines de entrenamiento minimos, como base para fine-tuning estilistico y como ejemplo de modelo de bolsillo que cabe en CPU.

El repositorio se publico el 26 de diciembre de 2026 y no registra descargas ni likes en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SLMX (transformer autorregresivo; Pre-LayerNorm + RoPE + SwiGLU + weight tying) |
| Parametros totales | 11.567.392 (~11,57 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | no disponible; pesos publicados en FP32 |
| Idiomas soportados | espanol (es) |
| Licencia | no disponible |
| Formato de pesos | safetensors (FP32); incluye `config.json`, `tokenizer.json` y `modeling_slmx.py` |

Datos adicionales de configuracion: `hidden_size` de 336, 8 capas, 6 cabezas de atencion, `intermediate_size` de 896 en la FFN SwiGLU y vocabulario Byte-BPE de 2048 tokens. El tamano del repositorio figura como 0.0 GB.

## Arquitectura y entrenamiento

SLMX es un transformer decoder-only de estilo moderno: normalizacion Pre-LayerNorm, embeddings posicionales rotatorios (RoPE), activacion SwiGLU en la feed-forward y weight tying entre la matriz de embedding y la cabeza de salida. Con 336 de dimension oculta y 8 capas, el modelo tiene un regimen de calculo muy bajo, adecuado para CPU y para experimentacion en GPU de gama baja.

El entrenamiento se realizo desde cero en C/CUDA, sin frameworks de alto nivel de por medio, sobre un corpus aproximado de 89 MB de literatura espanola clasica de los siglos XIX y Siglo de Oro. Tras el preentrenamiento hubo un afinado sobre la obra completa de Gustavo Adolfo Becquer. No se indica en la informacion disponible el numero de tokens procesados, la composicion exacta del dataset, si se aplicaron tecnicas de alineacion como RLHF o DPO, ni detalles del optimizador o la duracion del entrenamiento. Tampoco se documenta el uso de decodificacion especulativa, atencion lineal u otras innovaciones de inferencia.

## Capacidades

- Generacion de texto autorregresiva en espanol, orientada al registro y estilo de la literatura espanola clasica y, en particular, de la obra de Becquer.
- Continuacion de textos y sugerencia de frases en 256 tokens de contexto.
- Generacion condicionada por prompt con control de muestreo (`temperature`, `top_k` en la interfaz de ejemplo).
- Tokenizacion Byte-BPE con vocabulario de 2048 tokens, que reduce el tamano del embedding y el coste en CPU.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- No se documenta modo de razonamiento explicito ni etiquetas think.
- No se documentan capacidades de vision, audio, codigo ni matematicas mas alla de lo que pudiera emerger de forma residual del corpus literario.

## Casos de uso

- Generacion de texto con estilo decimononico: el modelo puede producir continuaciones o textos imitando la prosa y el verso de Becquer, util como generador de pastiche literario o para ejercicios creativos de escritura.
- Asistencia a la escritura creativa: completar fragmentos breves (hasta 256 tokens) en talleres de escritura o como inspiracion para textos poeticos.
- Prototipado didactico de modelos de lenguaje: por su tamano reducido y su implementacion en `modeling_slmx.py`, es util para ensenar tokenizacion Byte-BPE, atencion con RoPE, SwiGLU y weight tying en aulas o tutoriales.
- Base para fine-tuning estilistico: 11,57 M de parametros permiten ajustar el modelo en un portatil para un autor o genero literario concreto en cuestion de minutos u horas segun el dataset.
- Generacion en entornos sin GPU: su regimen de calculo es compatible con CPU y con dispositivos de memoria muy limitada, lo que permite experimentos locales sin hardware dedicado.
- Investigacion sobre overfitting y memorizacion en modelos pequenos: entrenado con corpus muy estrecho, sirve para estudiar hasta que punto un modelo de 11,57 M reproduce literalmente fragmentos de la obra de Becquer.
- Generacion de datos sinteticos para deteccion de texto generado o para entrenar clasificadores de estilo literario en espanol.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy inferior a 1 GB en FP32, dado que los pesos ocupan del orden de 46 MB (11.567.392 parametros x 4 bytes); con overhead de activaciones cabe comodamente en cualquier GPU y en CPU.
- GPU recomendadas: no se especifica ninguna; el modelo es utilizable en cualquier GPU consumer o incluso en CPU.
- Cabe en GPU consumer: si, en toda la gama actual (RTX 3050, RTX 4090, etc.) y en GPUs integradas, dado el reducido tamano de pesos y el contexto maximo de 256 tokens.
- Opciones de despliegue: la model card proporciona una implementacion ligera en PyTorch (`modeling_slmx.py` con `SLMXModel.from_pretrained`) y SafeTensors; no se documenta integracion con vLLM, llama.cpp, Ollama ni TGI, y no se publican pesos GGUF.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones. La arquitectura, con 8 capas de 336 dimensiones y ventana de 256 tokens, apunta a inferencia en milisegundos por token en CPU y aun menor en GPU, pero se trata de una estimacion no verificada.

## Comparativa con modelos similares

No se dispone de informacion suficiente para realizar una comparativa rigurosa con modelos de la misma categoria. Por tamano (11,57 M de parametros) y ambito (espanol, contexto 256) no hay modelos comparables documentados en la informacion proporcionada.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BecquerLM | 11,57 M | 256 | Sin benchmarks publicados | no disponible | Hugging Face (nairec/becquerlm) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Ventana de contexto extremadamente corta (256 tokens): invalida para conversaciones largas, resumen de documentos extensos o tareas que requieran memoria de largo alcance.
- Capacidad general muy limitada: 11,57 M de parametros y un corpus de ~89 MB restringen el modelo a generacion estilistica y continuacion de texto; no es fiable para razonamiento, codigo, matematicas ni conocimiento factual.
- Riesgo alto de alucinacion y de reproduccion literal de fragmentos del corpus de entrenamiento (Becquer), lo que plantea dudas sobre memoria y derechos de autor sobre los textos fuente.
- Sesgos derivados de un corpus literario espanol del siglo XIX y del Siglo de Oro: vocabulario arcaico, estereotipos de epoca y sesgo de genero y de clase previsibles.
- Sin evaluacion publica: no hay benchmarks, ni mediciones de perplejidad, ni comparaciones, ni pruebas de seguridad.
- Licencia no disponible: no se puede asumir permiso de uso comercial ni de redistribucion; cualquier uso en produccion exige contactar con el autor.
- Vocabulario Byte-BPE de solo 2048 tokens: mayor numero de tokens por palabra que tokenizadores estandar, lo que reduce aun mas la cobertura efectiva de la ventana de 256 tokens.
- Soporte de ecosistema limitado: requiere cargar `modeling_slmx.py` desde el propio repositorio; no esta integrado en transformers ni en servidores de inferencia habituales.
- Repositorio muy reciente y sin adopcion: 0 descargas y 0 likes en el momento de la consulta, sin historial de mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/nairec/becquerlm
- Paper, blog, repositorio de codigo o demo: no disponibles en la informacion proporcionada.

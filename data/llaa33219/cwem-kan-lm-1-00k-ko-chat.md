# llaa33219/CWEM-KAN-LM-1.00k-ko-chat

## Resumen

CWEM-KAN-LM-1.00k-ko-chat es un modelo de lenguaje a nivel de byte desarrollado por el autor independiente llaa33219, publicado en Hugging Face bajo licencia Apache 2.0. Se trata de la variante afinada para conversacion en coreano de la familia CWEM-KAN-LM, una serie de 30 modelos que exploran el uso de redes Kolmogorov-Arnold (KAN) con base de wavelets de Chebyshev como alternativa a las capas densas convencionales en transformers de muy pequeno tamano.

El modelo tiene exactamente 1.000 parametros medidos, un vocabulario de 256 bytes crudos (sin tokenizador BPE ni fichero de vocabulario) y una longitud de contexto de 64 bytes. No emplea atencion: el backbone es un KAN V7 de evaluacion matricial con funciones base Chebyshev-wavelet compactas, combinado con dos mezcladores FIR depthwise causales, LayerNorm y una cabeza de salida atada. El entrenamiento parte de FineWeb y se afina sobre FreedomIntelligence/alpaca-gpt4-korean.

Su relevancia es fundamentalmente experimental: sirve como banco de pruebas minimo para estudiar arquitecturas KAN a nivel de byte, medir perplexity en un regimen de parametros extremadamente bajo y comparar recetas de entrenamiento (base, chat y chat desde cero) dentro de una misma familia. No es un modelo util para produccion ni para tareas reales de generacion de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CWEM-KAN V7 (Kolmogorov-Arnold Network con base Chebyshev-wavelet) + 2 mezcladores FIR depthwise causales, LayerNorm, cabeza atada; sin atencion |
| Parametros totales | 1.000 (medidos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 64 bytes |
| Tipos de cuantizacion | No disponible (pesos en fp32, sin variantes GGUF publicadas) |
| Idiomas soportados | Coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

Configuracion concreta: d_model=2, hidden_dim=2, degree=3, levels=1 (N=2), tamano de capa (2, 2, 2), contexto 64.

## Arquitectura y entrenamiento

El modelo opera a nivel de byte puro: el vocabulario son los 256 valores de byte, el texto se procesa como UTF-8 y el byte 0 actua como EOS. No existe tokenizador. El backbone CWEM-KAN V7 evalua en cada arista una base Chebyshev-wavelet compacta: el dominio de entrada mapeado a [-1,1] se divide en N = 2^levels soportes compactos y, dentro del soporte n, la funcion base se construye con la recurrencia de Chebyshev T_m como E_m(x) = s1 * T_m(z_n(x)), siendo cero fuera de el. Un warp de rejilla aprendido por caracteristica (nudos libres con softmax) desplaza los bordes de soporte y la continuidad c0 empalma los soportes. Todo el calculo se ejecuta en fp32 con TF32 desactivado.

El arnes LM que rodea al backbone sigue el esquema TinyStories con vocab_size=256: embeddings de token y posicion, dos mezcladores FIR depthwise causales (convoluciones aprendidas que solo miran a la izquierda, en lugar de atencion), LayerNorm, el backbone V7 dentro de conexiones residuales y cabeza de salida atada. El formato de chat es una plantilla simple `User: ... / Assistant: ...` sin tokens especiales tipo ChatML. El entrenamiento parte de FineWeb como base y se afina sobre FreedomIntelligence/alpaca-gpt4-korean. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion detallada del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto a nivel de byte en coreano, limitada a secuencias de 64 bytes.
- Formato de conversacion simple con plantilla `User:` / `Assistant:`.
- Modelado de lenguaje puro: no dispone de tool calling ni function calling.
- Sin soporte de agentes ni razonamiento multi-paso.
- Sin capacidades de vision, audio ni modo thinking.
- Multilingue: no; solo coreano segun la model card.
- Razonamiento, codigo y matematicas: no evaluados y no esperables con 1.000 parametros.

## Casos de uso

- Investigacion sobre arquitecturas KAN: el modelo sirve como unidad minima reproducible para estudiar como se comportan las bases Chebyshev-wavelet en un LM de 1.000 parametros, comparando con las otras tallas de la serie (9.98k, 100k, 1.11M, 10.8M) bajo la misma receta.
- Estudio de modelado a nivel de byte sin tokenizador: permite analizar el efecto de eliminar el tokenizador BPE y trabajar directamente sobre UTF-8, util para lineas de investigacion sobre byte-level language models.
- Benchmark de perplexity de referencia: su ppl de validacion de 18.129 sobre alpaca-gpt4-korean sirve como linea base para comparar recetas de entrenamiento (base frente a chat frente a chat desde cero) dentro de la familia.
- Pruebas de infraestructura de entrenamiento: al ser un modelo de 1.000 parametros con contexto de 64 bytes, es adecuado para validar pipelines de entrenamiento, checkpoints y scripts de evaluacion antes de escalar a las tallas mayores de la serie.
- Docencia y divulgacion: util para explicar de forma tangible que es un KAN, como funciona una base wavelet compacta y por que la ausencia de atencion cambia el comportamiento del modelo.
- Reproduccion de experimentos: la serie publica 30 modelos con semilla 0 y perplexity de validacion, lo que facilita replicar y contrastar resultados en entornos con recursos minimos.
- No es adecuado para atencion al cliente, generacion de codigo en produccion, agentes ni ninguna tarea real de usuario final.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados de forma independiente):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| text-generation | FreedomIntelligence/alpaca-gpt4-korean | byte-level validation perplexity | 18.129 |

Comparacion dentro de la familia de 1.000 parametros (misma talla, seed 0):

| Modelo | Parametros | Mejor ppl de validacion |
|---|---:|---:|
| CWEM-KAN-LM-1.00k-ko-from-scratch-chat-training | 1.000 | 16.857 |
| CWEM-KAN-LM-1.00k-ko-chat (este modelo) | 1.000 | 18.129 |
| CWEM-KAN-LM-1.00k-en-chat | 1.000 | 19.776 |
| CWEM-KAN-LM-1.00k-en-base | 1.000 | 21.261 |
| CWEM-KAN-LM-1.00k-ko-base | 1.000 | 22.348 |
| CWEM-KAN-LM-1.00k-en-from-scratch-chat-training | 1.000 | 17.533 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB en fp32, dado que el modelo tiene 1.000 parametros; cualquier GPU, CPU o incluso entorno embebido puede alojarlo.
- GPU recomendadas: cualquiera; no requiere GPU dedicada. Funciona en CPU sin problema.
- Cabe en cualquier GPU consumer (RTX 4090, RTX 3060, integradas) y en dispositivos de baja potencia.
- Opciones de despliegue: la model card solo declara safetensors como formato; no se publican pesos GGUF ni integraciones con vLLM, llama.cpp, Ollama o TGI. El despliegue requeriria cargar los safetensors con la implementacion CWEM-KAN del autor (repositorio en GitHub).
- Latencia y throughput: no disponibles en la informacion proporcionada; con 1.000 parametros y contexto de 64 bytes, la latencia seria minima, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| CWEM-KAN-LM-1.00k-ko-chat (este) | 1.000 | 64 bytes | KAN Chebyshev-wavelet, byte-level, sin atencion | Apache 2.0 | Hugging Face |
| CWEM-KAN-LM-1.00k-ko-from-scratch-chat-training | 1.000 | 64 bytes | Misma arquitectura, entrenamiento chat desde cero | Apache 2.0 | Hugging Face |
| CWEM-KAN-LM-9.98k-ko-chat | 9.984 | 128 bytes | Misma arquitectura, talla superior | Apache 2.0 | Hugging Face |
| CWEM-KAN-LM-100k-ko-chat | 100.048 | 256 bytes | Misma arquitectura, talla superior | Apache 2.0 | Hugging Face |

No se dispone de comparacion con modelos de proposito general de tamano similar porque no existen alternativas publicas comparables en el regimen de 1.000 parametros con esta arquitectura; la comparacion natural es dentro de la propia serie CWEM-KAN-LM.

## Limitaciones y advertencias

- Con 1.000 parametros y contexto de 64 bytes, la capacidad de generar texto coherente es practicamente nula; no debe usarse para tareas de usuario final.
- Riesgo de alucinacion y de salidas sin sentido muy elevado por la limitacion de capacidad, no por sesgos de datos.
- Solo soporta coreano; no hay evidencia de comportamiento en otros idiomas.
- La ventana de contexto de 64 bytes es extremadamente corta y limita cualquier conversacion a fragmentos minimos.
- El modelo y sus resultados (ppl 18.129) no estan verificados de forma independiente; son datos declarados por el autor.
- No se documentan sesgos conocidos, composicion del dataset de entrenamiento ni procesos de alineacion (RLHF/DPO).
- Licencia Apache 2.0 permite uso comercial, pero la practica utilidad del modelo es exclusivamente experimental.
- No se publican pesos en formatos de inferencia estandar (GGUF, etc.), lo que complica el despliegue fuera del codigo del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/llaa33219/CWEM-KAN-LM-1.00k-ko-chat
- Repositorio del proyecto CWEM-KAN: https://github.com/llaa33219/cwem-kan
- Dataset de afinado: https://huggingface.co/datasets/FreedomIntelligence/alpaca-gpt4-korean
- Variante chat desde cero (mejor ppl en la talla 1.00k): https://huggingface.co/llaa33219/CWEM-KAN-LM-1.00k-ko-from-scratch-chat-training
- Variante base en coreano: https://huggingface.co/llaa33219/CWEM-KAN-LM-1.00k-ko-base
- Variante chat en ingles: https://huggingface.co/llaa33219/CWEM-KAN-LM-1.00k-en-chat

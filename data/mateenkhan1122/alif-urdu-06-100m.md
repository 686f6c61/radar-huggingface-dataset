# Mateenkhan1122/alif-urdu-06-100m

## Resumen

MSSE-100M-Arabic-6 es un modelo de generacion de texto en arabe de la familia MSSE (Multi-scale Sparse Expert), desarrollado desde cero por Abdul Mateen (cuenta de Hugging Face Mateenkhan1122). Se trata de un modelo base preentrenado de tipo causal con arquitectura de mezcla de expertos dispersa (MoE), con 98.550.272 parametros totales y unos 61 millones activos por token.

El modelo combina attention local con ventana deslizante de 4096 tokens en la mayoria de capas y attention global en las capas 3, 7 y 11, junto con 6 expertos enrutados por capa (top-2 por token) mas un experto compartido siempre activo. Fue entrenado con 625 millones de tokens sobre el dataset MSSE-Dataset-Arabic, con una longitud de secuencia de 2048 tokens y una perdida reportada aproximada de 2 a 3.

Su relevancia es principalmente de investigacion y educativa: es un modelo pequeno, abierto (CC-BY-4.0) y entrenado desde cero que sirve como punto de partida para experimentacion con arquitecturas MoE, fine-tuning y estudio de eficiencia computacional en lenguas arabe y, por extension de la familia, urdu.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con MoE disperso (Multi-scale Sparse Expert), GQA y attention local/global |
| Parametros totales | 98.550.272 |
| Parametros activos | ~61 millones por token |
| Longitud de contexto | 2048 tokens entrenados; maximo configurado 8192 (no entrenado mas alla de 2048) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos publicados en FP16) |
| Idiomas soportados | Arabe (ar) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (FP16) |

## Arquitectura y entrenamiento

El modelo tiene 12 capas con tamano oculto 512, attention con 8 cabezas de query y 2 de key-value (grouped-query attention). La attention es multi-escala: las capas locales usan ventana deslizante de 4096 tokens y las capas 3, 7 y 11 usan attention global. Cada capa incluye un experto compartido siempre activo y 6 expertos enrutados, de los que se seleccionan los top-2 por token; el bloque experto es SwiGLU con tamano intermedio 512. El router usa una perdida auxiliar de balanceo de carga con coeficiente 0,01. Otras caracteristicas: RMSNorm pre-norm, embeddings posicionales rotatorios (theta 500.000), embeddings de entrada y salida vinculados (tied) y capas lineales sin sesgo.

El desglose de parametros es: expertos 66.060.288, embedding vinculado 24.576.000, attention 7.864.320, routers 36.864 y normalizacion 12.800. El vocabulario es de 48.000 tokens, gestionado por el MSSE-Tokenizer propio. El entrenamiento se realizo con AdamW (betas 0,9 y 0,95), learning rate pico de 6e-4 con warmup de 200 pasos y decaimiento coseno al 10 %, weight decay 0,1, clipping de gradiente 1,0, precision mixta (bfloat16 o float16) y semilla de inicializacion 1234. Se planificaron unas 4.769 iteraciones con 131.072 tokens por paso (objetivo de 625 millones de tokens). Los datos provienen de MSSE-Dataset-Arabic: se une el texto de cada registro (campos como instruccion y respuesta) con saltos de linea, se tokeniza con `</s>` como fin de documento y se empaqueta en secuencias de longitud fija. No hay etapa de instruction tuning ni alineamiento de seguridad.

## Capacidades

- Generacion de texto autoregresiva en arabe.
- Modelo base preentrenado: no esta instruido para seguir instrucciones.
- Razonamiento y conocimiento limitados por el tamano y los datos (625 millones de tokens).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- Capacidad multilingue no disponible: solo se declara arabe.
- No se documenta vision, audio ni modo de razonamiento explicito (etiquetas think no mencionadas).

## Casos de uso

- Investigacion experimental sobre MoE pequenos: permite comparar variantes de enrutado, numero de expertos o perdidas auxiliares con un modelo entrenado desde cero y totalmente reproducible.
- Educacion y docencia: util como ejemplo practico de implementacion de un transformer MoE en PyTorch, con codigo de inferencia propio (`model.py`) y checkpoint abierto.
- Punto de partida para fine-tuning en arabe: al ser un modelo base con licencia CC-BY-4.0, se puede adaptar con datos propios para tareas como clasificacion o generacion de texto especifico.
- Generacion de texto sintetico en arabe para aumentacion de datos o pruebas de pipelines, asumiendo revision humana por la calidad variable.
- Prototipado de pipelines de inferencia en CPU o GPU consumer: el tamano reducido (0,2 GB en FP16) facilita pruebas de tokenizacion, decodificacion y cuantizacion.
- Estudio de eficiencia de attention multi-escala: su combinacion de ventana deslizante y capas globales sirve para medir costes y calidad frente a attention completa.
- Evaluacion de tokenizadores arabe: el MSSE-Tokenizer de 48.000 tokens puede analizarse frente a tokenizadores multilingues en corpus arabes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta una perdida aproximada de 2 a 3 durante el entrenamiento; la propia model card indica que la perdida por si sola no muestra la utilidad o exactitud de la salida.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 0,4-0,6 GB (98,5 millones de parametros a 2 bytes por parametro, mas overhead de activaciones y key-value cache).
- Cabe holgadamente en cualquier GPU consumer, incluidas GTX 1660, RTX 3060, RTX 4090 y GPUs integradas modernas, asi como en CPU.
- GPUs recomendadas: no se requiere GPU de datacenter (A100, H100) para inferencia; cualquier GPU con mas de 2 GB de VRAM es suficiente.
- Opciones de despliegue: no se documenta integracion con vLLM, llama.cpp, Ollama o TGI porque el modelo usa codigo propio (`model.py`) y no es compatible con `AutoModelForCausalLM`. La inferencia debe hacerse cargando el `state_dict` con safetensors y PyTorch.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| MSSE-100M-Arabic-6 | 98,5 M totales (~61 M activos) | 2048 entrenados (8192 configurado) | CC-BY-4.0 | MoE propio, solo arabe, sin benchmarks publicados |
| MSSE-100M-Urdu-1 a Urdu-8 | 98,5 M totales (misma familia) | 2048 entrenados | CC-BY-4.0 | Misma arquitectura, entrenados para urdu |
| Otras alternativas de la misma categoria | No disponible | No disponible | No disponible | No se proporcionan modelos comparables en la informacion |

## Limitaciones y advertencias

- Modelo base pequeno entrenado con 625 millones de tokens: puede producir texto falso, repetitivo o incoherente.
- No sigue instrucciones al no tener instruction tuning ni alineamiento de seguridad.
- Puede reflejar sesgos, errores o contenido ofensivo presente en los datos de entrenamiento.
- Entrenado para una sola categoria (arabe): se esperan resultados debiles fuera del arabe.
- La longitud de contexto efectiva es de 2048 tokens; el maximo configurado de 8192 no fue entrenado, por lo que el rendimiento mas alla de 2048 no esta garantizado.
- Licencia CC-BY-4.0: permite uso comercial con atribucion; las peticiones de uso responsable de la model card no anaden condiciones legales.
- No apto para decisiones medicas, legales, financieras o de seguridad ni para usos donde un error pueda causar dano.
- No es compatible con `AutoModelForCausalLM`; requiere cargar el codigo propio y el `state_dict` manualmente.
- Calidad sin cuantificar: no hay benchmarks publicados que permitan estimar precision en tareas reales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mateenkhan1122/alif-urdu-06-100m
- Tokenizador MSSE-Tokenizer: https://huggingface.co/mateenkhan1122/MSSE-Tokenizer
- Dataset MSSE-Dataset-Arabic: https://huggingface.co/datasets/mateenkhan1122/MSSE-Dataset-Arabic
- MSSE-100M-Urdu-1: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-1
- MSSE-100M-Urdu-2: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-2
- MSSE-100M-Urdu-3: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-3
- MSSE-100M-Urdu-4: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-4
- MSSE-100M-Urdu-5: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-5
- MSSE-100M-Urdu-6: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-6
- MSSE-100M-Urdu-7: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-7
- MSSE-100M-Urdu-8: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-8

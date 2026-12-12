# aliahmed463/smollm3-lora-sft

## Resumen

smollm3-lora-sft es un adaptador LoRA de ajuste supervisado (SFT) sobre el modelo base HuggingFaceTB/SmolLM3-3B-Base, publicado por el usuario aliahmed463 en el contexto del programa smol-course de Hugging Face. No se trata de un modelo entrenado desde cero, sino de un adaptador de bajo rango (r=8, alpha=16) aplicado sobre las capas lineales de un transformer de 3.000 millones de parametros, entrenado con la libreria TRL durante 200 pasos sobre el dataset HuggingFaceTB/smoltalk2_everyday_convs_think.

El interes de esta ficha es fundamentalmente metodologico y de trazabilidad: documenta un experimento de fine-tuning reproducible en hardware de consumo (una GPU T4 gratuita de Colab en fp16), con hiperparametros explicitos y una evaluacion preliminar honesta. El autor reporta una caida de rendimiento en GSM8K respecto al modelo base (27,5 % frente a 47,5 % en las primeras 40 preguntas del split de test con decodificacion greedy), lo que sugiere que el ajuste no mejora el razonamiento matematico y puede degradarlo.

El repositorio ocupa 0,4 GB y contiene unicamente los pesos del adaptador en formato safetensors, no el modelo completo. Existe una version fusionada publicada aparte (smollm3-lora-sft-merged). La model card no declara licencia efectiva, idiomas soportados ni pipeline, y el modelo acumula cero descargas y cero likes en el momento de la consulta, por lo que debe considerarse un artefacto experimental sin validacion externa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM3-3B-Base); adaptador LoRA sobre capas lineales |
| Parametros totales | No disponible para el adaptador; el modelo base SmolLM3-3B-Base tiene 3.000 millones (aproximado, segun denominacion) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada; el entrenamiento uso max_length 1024 |
| Tipos de cuantizacion | No disponible; el adaptador se distribuye en safetensors (fp16/bf16 segun el artefacto) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible (la model card incluye un campo `licence: license` sin contenido) |
| Formato de pesos | safetensors (adaptador LoRA PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre SmolLM3-3B-Base, un transformer decoder-only de aproximadamente 3.000 millones de parametros desarrollado por Hugging Face. La configuracion LoRA declarada es r=8, alpha=16, aplicada a todas las capas lineales del modelo base. El entrenamiento se realizo con TRL 1.17.1, Transformers 5.22.1, PyTorch 2.8.0, Datasets 5.1.0 y Tokenizers 0.23.3, durante 200 pasos con learning rate 2e-4, longitud maxima de secuencia 1024 y precision fp16 en una GPU T4 de Colab.

El dataset de entrenamiento es HuggingFaceTB/smoltalk2_everyday_convs_think, orientado a conversaciones cotidianas con trazas de razonamiento (etiquetas think). No se documentan el numero de tokens vistos, la composicion exacta del dataset, ni si hubo fases posteriores de RLHF o DPO. Tampoco se especifica si el adaptador se entreno sobre el modelo base o sobre una version ya instruida. La ausencia de estas cifras impide estimar la cobertura efectiva del ajuste: 200 pasos con batch no declarado es un volumen muy reducido, coherente con un ejercicio didactico mas que con un modelo listo para produccion.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del modelo base y reforzada por el dataset de conversaciones cotidianas.
- Razonamiento con trazas explicitas (etiquetas think), dado que el dataset de SFT incluye ese formato.
- Capacidad matematica basica, aunque la evaluacion preliminar indica degradacion respecto al modelo base.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada para este adaptador.
- Soporte de agentes y razonamiento multi-paso: no disponible; el entrenamiento no incluye datos de agentes declarados.
- Capacidades multilingues: no disponibles; el dataset smoltalk2 es mayoritariamente ingles y la model card no declara idiomas.
- Capacidades especiales (vision, audio, modo thinking nativo): no disponibles.

## Casos de uso

- Experimentacion educativa en el curso smol-course: el adaptador sirve como ejemplo reproducible de un pipeline SFT con TRL sobre una GPU T4, util para aprender el flujo completo de carga, entrenamiento, merge y publicacion.
- Prototipado rapido de asistentes conversacionales en ingles: al estar entrenado sobre conversaciones cotidianas, puede usarse para validar plantillas de chat y formatos de respuesta antes de invertir en un fine-tuning mayor.
- Pruebas de formato de razonamiento: permite comprobar como responde un modelo pequeno cuando se le entrena con trazas de tipo think, util para disenar esquemas de evaluacion de cadenas de pensamiento.
- Base para ablaciones de hiperparametros: al estar publicados r, alpha, learning rate y numero de pasos, sirve como punto de partida controlado para comparar configuraciones alternativas de LoRA.
- Demostraciones docentes de evaluacion de modelos: el contraste GSM8K entre base y adaptador (47,5 % frente a 27,5 %) es un caso practico para ensenar a detectar sobreajuste o degradacion por SFT.
- Generacion de texto creativo breve en entornos de bajo recursos: al ser un adaptador de 0,4 GB, puede cargarse junto al modelo base en GPUs modestas para tareas de escritura asistida no criticas.

## Benchmarks y rendimiento

Evaluacion preliminar declarada por el autor: GSM8K, primeras 40 preguntas del split de test, decodificacion greedy, comparacion del ultimo numero de la respuesta con la referencia. El propio autor advierte que es una comprobacion rapida y no la puntuacion oficial de lighteval.

| Modelo | Precision GSM8K (40 preguntas) |
|---|---|
| SmolLM3-3B-Base (sin LoRA) | 47,5 % |
| smollm3-lora-sft (este adaptador) | 27,5 % |

No se han publicado resultados de MMLU, HumanEval ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador solo ocupa 0,4 GB; junto al modelo base de 3.000 millones de parametros en fp16 se requiere aproximadamente 6-7 GB, y en cuantizacion de 4 bits en torno a 2-3 GB (estimacion, no confirmada por el autor).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para fp16; una T4, RTX 3060 de 12 GB o RTX 4060 Ti de 16 GB son suficientes. Para el entrenamiento documentado basta una T4 de 16 GB en fp16.
- Cabe en GPU de consumo: si, en modelos como RTX 3060, RTX 4060 Ti, RTX 4070 y superiores.
- Opciones de despliegue: transformers con PEFT para cargar el adaptador; la version fusionada (smollm3-lora-sft-merged) puede servirse con vLLM o TGI; llama.cpp y Ollama requeririan conversion a GGUF, no documentada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K (40 preguntas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| smollm3-lora-sft | Adaptador sobre 3B | No disponible | 27,5 % | No disponible | Hugging Face, 0 descargas |
| SmolLM3-3B-Base | 3B | No disponible en esta ficha | 47,5 % | No disponible en esta ficha | Hugging Face |
| smollm3-lora-sft-merged | 3B (fusionado) | No disponible | No disponible | No disponible | Hugging Face (repo del mismo autor) |

No se dispone de datos suficientes para comparar con alternativas de la misma categoria mas alla del propio modelo base y su version fusionada.

## Limitaciones y advertencias

- Degradacion medida en razonamiento matematico: GSM8K cae 20 puntos porcentuales respecto al modelo base en la evaluacion preliminar del autor.
- Ausencia total de licencia declarada de forma efectiva, lo que impide determinar si el uso comercial es legalmente viable; debe consultarse la licencia del modelo base SmolLM3-3B-Base por separado.
- Cero descargas y cero likes: no hay evidencia de uso externo ni validacion por terceros.
- Entrenamiento muy corto (200 pasos) sobre un unico dataset, sin documentar batch size, tokens vistos ni composicion, lo que limita la reproducibilidad exacta.
- Riesgo de alucinacion y de sobreajuste al estilo de las conversaciones cotidianas del dataset, con posible perdida de capacidades generales del modelo base.
- Idiomas no declarados; el dataset smoltalk2 es predominantemente ingles, por lo que el rendimiento en castellano es incierto.
- No hay informacion sobre sesgos, filtros de seguridad, tool calling ni soporte de agentes; no debe desplegarse en produccion sin evaluacion propia.
- El campo `licence: license` de la model card es un marcador sin contenido, no una licencia valida.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/aliahmed463/smollm3-lora-sft
- Version fusionada: https://huggingface.co/aliahmed463/smollm3-lora-sft-merged
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B-Base
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceTB/smoltalk2_everyday_convs_think
- Libreria TRL: https://github.com/huggingface/trl
- Programa smol-course: no disponible como enlace en la informacion proporcionada

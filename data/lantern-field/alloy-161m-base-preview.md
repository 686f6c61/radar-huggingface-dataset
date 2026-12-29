# Lantern-Field/Alloy-161M-Base-Preview

## Resumen

Alloy-161M-Base-Preview es un modelo de lenguaje causal de 160,65 millones de parametros desarrollado por Lantern-Field, publicado el 26 de diciembre de 2026. Se trata de un checkpoint de preentrenamiento intermedio ("base") anterior al ajuste supervisado, disenado para estudiar cuanta capacidad de modelado del lenguaje puede aprender un modelo pequeno con un presupuesto de entrenamiento reducido.

La arquitectura combina memoria recurrente, convoluciones cortas y atencion completa, una hibridacion poco comun en modelos transformer puros de este tamano. Segun la model card, el modelo soporta hasta 8.192 tokens de contexto total (prompt mas respuesta) y se entreno sobre 11.850 millones de objetivos activos de entrenamiento, con un coste directo declarado inferior a 100 dolares estadounidenses en 2 GPU RTX PRO 6000 alquiladas mas una estacion local con RTX 4090 y RTX 3090.

Su relevancia es de investigacion: se liberan pesos, tokenizador y codigo de inferencia bajo licencia Apache 2.0 para evaluar computo recurrente, recuperacion contextual y post-entrenamiento en regimen de recursos muy limitados. No es un modelo de chat ni de produccion directa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: memoria recurrente, convoluciones cortas y atencion completa (causal-LM) |
| Parametros totales | 160.652.000 (160,65 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens en total (prompt y respuesta) |
| Tipos de cuantizacion | No disponible (probado en FP32; no se documentan pesos cuantizados preconvertidos) |
| Idiomas soportados | Ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (con custom_code en PyTorch) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura hibrida que combina tres mecanismos de computo: memoria recurrente con estado que se cachea durante la generacion, convoluciones cortas con historial de ventana y atencion completa con claves y valores almacenadas en cache. Esto se refleja en el codigo personalizado (`configuration_alloy.py`, `modeling_alloy.py`) que debe cargarse con `trust_remote_code=True` y revisarse antes de usarse. La model card indica que el modelo se probo en FP32 en CPU y en una NVIDIA GeForce RTX 4090 con PyTorch 2.12.1 y Transformers 4.57.6.

El entrenamiento se realizo sobre 11.850 millones de objetivos activos de entrenamiento y el checkpoint corresponde al "Pretrain v5.1" enfriado, antes de ajuste supervisado. No se detalla la composicion del dataset, ni si hubo RLHF, DPO u otro post-entrenamiento en esta fase. El codigo de entrenamiento, con presets configurables de 67M y 161M, esta disponible en el repositorio de GitHub del proyecto y permite exportar a Transformers. Para ajuste fino, la implementacion interna proyecta hasta 1.024 objetivos a la vez y recomputa cada bloque en el backward (parametro `ce_chunk_rows`) para ahorrar memoria.

## Capacidades

- Generacion de texto autoregresiva y completado de texto en ingles: la model card indica explicitamente que "continues plain text" y que no dispone de plantilla de chat.
- Razonamiento acotado y comprension lectora en tareas de opcion multiple (evaluado en ARC-Easy, ARC-Challenge, BoolQ, SciQ, PIQA, HellaSwag, WinoGrande, LAMBADA y MMLU-cloze).
- Modelado del lenguaje con capacidad de contexto de hasta 8.192 tokens totales.
- No dispone de soporte de tool calling ni function calling.
- No dispone de soporte de agentes ni de razonamiento multi-paso documentado.
- Capacidad multilingue limitada al ingles.
- No dispone de capacidades de vision, audio ni modo de razonamiento ("thinking").
- Acepta ajuste fino y entrenamiento adicional (el codigo Transformers admite `labels` sin desplazar, con padding en `-100`, y opcion `loss_only`).
- Inferencia en CPU y GPU CUDA (el ejemplo selecciona CUDA si esta disponible y cae a CPU en caso contrario).

## Casos de uso

- Evaluacion e investigacion de arquitecturas recurrentes: sirve para estudiar como se comporta la mezcla de memoria recurrente, convoluciones cortas y atencion a largo plazo en un modelo de 160 M, sin depender de un coste computacional elevado.
- Completado de texto en entornos educativos: el modelo puede ejecutarse en una GPU de consumo o incluso en CPU en FP32, lo que facilita experimentos docentes sobre generacion autoregresiva y efecto de la longitud de contexto.
- Punto de partida para ajuste fino especifico de dominio: con tan solo 160,7 M parametros y licencia Apache 2.0, es viable reentrenar sobre corpus pequenos y controlados (por ejemplo, texto tecnico en ingles) en una unica GPU.
- Ablacion de cuantizacion y exportacion: al liberar pesos en safetensors y codigo de inferencia, permite medir perdida de calidad al convertir a FP16, BF16 o formatos de 8 bits (aunque no se publican cifras de esas conversiones).
- Estudio de "sticking" y costes de cache: la memoria recurrente y la cache de atencion se exponen en la implementacion, lo que permite analizar latencia y huella de memoria con prompts largos (la model card advierte que prompts largos pueden ser lentos en esta implementacion "portable").
- Protocolos de evaluacion reproducible: el checkpoint y su codigo permiten replicar baterias zero-shot (ARC, HellaSwag, PIQA, MMLU-cloze) con 40.160 preguntas en una sola GPU de consumo.
- Investigacion de post-entrenamiento: siendo un checkpoint base antes de SFT, es un caso de estudio para comparar antes y despues de una fase de ajuste supervisado frente a la version ya publicada (`Alloy-161M-Preview`).

## Benchmarks y rendimiento

Resultados zero-shot publicados por el autor para este checkpoint (40.160 preguntas en 9 tareas, media con pesos iguales: 49,67 %):

| Tarea | Metrica | Items | Base (aciertos %) |
|---|---|---|---|
| ARC-Easy | Precision normalizada | 2.376 | 50,17 |
| ARC-Challenge | Precision normalizada | 1.172 | 29,18 |
| WinoGrande | Precision | 1.267 | 50,75 |
| LAMBADA OpenAI | Ultima palabra exacta | 5.153 | 38,13 |
| PIQA | Precision normalizada | 1.838 | 66,00 |
| HellaSwag | Precision normalizada | 10.042 | 39,29 |
| SciQ | Precision con soporte facilitado | 1.000 | 84,40 |
| BoolQ | Precision si/no | 3.270 | 61,83 |
| MMLU-cloze | Precision agrupada (57 asignaturas) | 14.042 | 27,30 |
| Media de las 9 tareas | Pesos iguales | 40.160 | 49,67 |

## Requisitos de hardware

- VRAM estimada: con 160,7 M parametros y pesos en FP32, el peso del modelo ocupa aproximadamente 0,64 GB. Con BF16/FP16 serian unos 0,32 GB. La model card no publica cifras de pico de VRAM con cache de contexto; con 8.192 tokens la cache (KV y estado recurrente) es el factor dominante y no se cuantifica.
- GPU recomendadas: la model card reporta pruebas en una NVIDIA GeForce RTX 4090 y en CPU; para entrenamiento el autor uso 2x RTX PRO 6000 alquiladas mas una RTX 4090 y una RTX 3090 locales.
- Cabe holgadamente en cualquier GPU de consumo con mas de 1 GB de VRAM libre (RTX 3090, RTX 4090, RTX PRO 6000, e incluso GPUs de gama entrada) en FP32. Tambien se ha probado en CPU.
- Opciones de despliegue: la via documentada es Transformers 4.57.6 con `trust_remote_code=True` y PyTorch >= 2.6 (CUDA o CPU). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y el uso de codigo personalizado complica su integracion en esos motores.
- Latencia y throughput: no se publican datos numericos; la model card advierte que los prompts largos pueden ser lentos en esta implementacion portable.

## Comparativa con modelos similares

Comparativa del autor con checkpoints base y prompts zero-shot (porcentajes procedentes de configuraciones de evaluacion distintas segun sus notas):

| Modelo | Parametros | Exposicion reportada | HellaSwag | PIQA | ARC-Easy | ARC-Challenge |
|---|---|---|---|---|---|---|
| Alloy-161M-Base-Preview | 160,7 M | 11,85 B objetivos | 39,29 | 66,00 | 50,17 | 29,18 |
| SupraLabs Supra2-100M-Base | 100,7 M | 30 B | 35,98 | 65,40 | 47,81 | 24,83 |
| Meta MobileLLM-125M | 124,6 M | 1 T | 38,9 | 65,3 | 43,9 | 27,1 |
| Meta OPT-125M | 125 M | 300 B (calendario) | 31,1 | 62,0 | 41,3 | 25,2 |
| Hugging Face SmolLM2-135M | 134,5 M | 2 T | 43,22 | 68,? | No disponible | No disponible |

La fila de SmolLM2-135M aparece truncada en la informacion disponible (PIQA y ARC no estan completos), por lo que no puede compararse en su totalidad. En las tareas disponibles, Alloy-161M-Base-Preview supera a Supra2-100M-Base, MobileLLM-125M y OPT-125M en HellaSwag, PIQA, ARC-Easy y ARC-Challenge con una exposicion mucho menor en tokens (11,85 B frente a 30 B, 300 B o 1 T).

## Limitaciones y advertencias

- Checkpoint intermedio de investigacion ("base"): no es un modelo de chat ni tiene plantilla de conversacion; no debe usarse directamente como asistente.
- El propio autor advierte de que el modelo puede inventar hechos, perder de vista detalles anteriores e responder de forma inconsistente ante preguntas reformuladas; hay que verificar las salidas antes de depender de ellas.
- Riesgo de alucinacion no mitigado: al no haber pasado por ajuste supervisado (ni RLHF/DPO documentados), la fidelidad factual es baja. MMLU-cloze en 27,30 % y ARC-Challenge en 29,18 % indican razonamiento limitado.
- Contexto maximo de 8.192 tokens totales; no soporta ventanas mayores.
- Solo ingles; no hay soporte documentado para castellano ni otros idiomas.
- Sin soporte de tool calling, function calling ni arquitecturas de agentes.
- Requiere `trust_remote_code=True`: la implementacion incluye codigo personalizado que el autor recomienda revisar (`configuration_alloy.py`, `modeling_alloy.py`) y fijar a un commit concreto (`revision=`) antes de cargar un repositorio remoto.
- Entrenamiento de presupuesto muy limitado (11,85 B objetivos activos), lo que explica debilidades en razonamiento complejo y comprension lectora.
- Licencia Apache 2.0: permite uso comercial y redistribucion, pero con las obligaciones habituales de atribucion y aviso de cambios; al no ser un checkpoint afinado, la idoneidad en produccion depende del trabajo posterior que se haga sobre el.
- No se documentan pesos cuantizados ni soporte en llama.cpp, Ollama, vLLM o TGI, lo que limita la senda de despliegue a Transformers con codigo personalizado.
- La implementacion "portable" puede ser lenta con prompts largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lantern-Field/Alloy-161M-Base-Preview
- Version de chat (SFT): https://huggingface.co/Lantern-Field/Alloy-161M-Preview
- Repositorio de entrenamiento Alloy: https://github.com/Lanerra/alloy
- SupraLabs Supra2-100M-Base: https://huggingface.co/SupraLabs/Supra2-100M-Base
- Meta MobileLLM-125M: https://huggingface.co/facebook/MobileLLM-125M
- Paper OPT (Meta, OPT-125M): https://arxiv.org/pdf/2205.01068
- Hugging Face SmolLM2-135M: https://huggingface.co/HuggingFaceTB/SmolLM2-135M

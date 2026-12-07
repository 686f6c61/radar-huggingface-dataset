# Lazyshu/PyraLM-10M

## Resumen

PyraLM-10M es un modelo de lenguaje causal (decoder-only) en ingles de 9.987.600 parametros, desarrollado por Lazyshu y publicado bajo licencia MIT. Se trata de un modelo pequeno (categoria SLM, por debajo de los 10M de parametros) entrenado desde cero, sin tecnicas de fusion de modelos, model soups, SWA ni EMA, lo que el autor presenta como un checkpoint de entrenamiento de trayectoria unica y genuino. Su interes reside en la investigacion de arquitecturas eficientes a escala minima: emplea una estructura piramidal con 18 capas y un FFN SwiGLU de tamano decreciente, ademas de un tokenizador BPE propio de solo 5.120 entradas.

El modelo se posiciona en el ecosistema de leaderboards de modelos pequenos: segun la model card, ocupa el puesto numero 1 en la categoria de menos de 10M del BETU SLM Leaderboard (Overall Index 22,64) y el puesto numero 3 en la misma categoria del Open SLM Leaderboard, con un Intelligence Index de 9,59 bajo la formula ArithMark-4. Estos resultados son declarados por el autor y verificados por dichos leaderboards, no por evaluaciones independientes externas.

Con una ventana de contexto de solo 512 tokens y entrenamiento exclusivamente en ingles, PyraLM-10M no esta pensado para produccion general, sino como banco de pruebas para tecnicas de arquitectura (GQA, QK-Norm, convoluciones causales de mezcla local, FFN piramidal) en el regimen de parametros mas bajo posible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con FFN piramidal decreciente (18 capas), `PyraLMForCausalLM` (custom code) |
| Parametros totales | 9.987.600 (embeddings de entrada/salida atados) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible (no se documentan GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers, requiere `custom_code`) |

Detalles adicionales de arquitectura segun la model card: `d_model = 256`; atencion GQA con 8 cabezas de consulta y 2 de clave/valor (`head_dim = 32`); RoPE con `theta = 10000`; QK-Norm por cabeza; puerta de salida por cabeza; ventana local de 16 en la capa 0; FFN SwiGLU piramidal con dimensiones `[624×5, 408×5, 312×4, 232×4]`; normalizacion Peri-LN (RMSNorm); convoluciones causales depthwise Canon-A/C con `kernel = 4` y mascara de documento; tokenizador BPE propio de 5.120 entradas (`bos_token = null`, `pad = 0`, `eos = 1`); SHA-256 de pesos `457f89e1606e066b70e9e0f4724a4a588c17a041acc3839da0334f2eed923fa2`.

## Arquitectura y entrenamiento

PyraLM-10M es un transformer causal decoder-only con una innovacion estructural central: un FFN piramidal en el que la dimension intermedia decrece con la profundidad (5 capas de 624, 5 de 408, 4 de 312 y 4 de 232). Esta reduccion progresiva concentra capacidad en las capas iniciales y reduce el coste computacional en las finales. La atencion usa GQA (8 cabezas Q, 2 KV) con QK-Norm por cabeza y una puerta de salida por cabeza, ademas de una ventana de atencion local de 16 tokens en la primera capa, lo que sugiere un diseno hibrido entre atencion global y local.

El modelo incorpora mezcla local mediante convoluciones causales depthwise (Canon-A/C, kernel 4) con mascara de documento, una tecnica que aporta informacion de contexto inmediato sin coste cuadratico. La normalizacion es Peri-LN con RMSNorm. El tokenizador es un BPE propio de solo 5.120 entradas, extremadamente compacto, coherente con el objetivo de minimizar el coste de embeddings en un modelo de 10M de parametros.

No se detalla en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF, DPO o ajuste por instrucciones. El autor enfatiza que se trata de un checkpoint de entrenamiento de trayectoria unica, sin fusion ni promediado de pesos, lo que refuerza la trazabilidad del resultado.

## Capacidades

- Generacion de texto causal en ingles: continuacion de texto y modelado de lenguaje autorregresivo.
- Razonamiento basico de sentido comun y comprension lectora a escala muy reducida (resultados de HellaSwag, ARC-Easy, ARC-Challenge y PIQA declarados en la model card).
- Aritmetica simple: evaluado en ArithMark-3.0 (57,90%) y ArithMark-4 (30,06%), con el mejor resultado de su categoria en el segundo segun el autor.
- Sin soporte documentado de tool calling ni function calling.
- Sin soporte documentado de agentes ni razonamiento multi-paso.
- Monolingue: unicamente ingles; no se declaran capacidades multilingues.
- Sin modo thinking, vision ni audio.

## Casos de uso

- Investigacion en arquitecturas eficientes: el modelo sirve como banco de pruebas reproducible para estudiar el efecto del FFN piramidal, GQA y convoluciones locales en el regimen de menos de 10M de parametros, comparando variantes como PyraLM-10M-v2 o PyraLM-50M dentro de la misma familia.
- Experimentos academicos de scaling laws en el extremo inferior: permite entrenar y evaluar rapidamente tecnicas de tokenizacion (BPE de 5.120 entradas) o normalizacion (Peri-LN) con coste computacional minimo.
- Generacion de texto corto en ingles para demos y prototipos: con contexto de 512 tokens encaja en tareas de completado de frases, plantillas o texto acotado donde no se requiere coherencia de largo alcance.
- Educacion y divulgacion: su tamano (menos de 10M de parametros, repo de 0,0 GB) permite ejecutarlo en CPU y explicar el funcionamiento interno de un transformer en cursos o talleres.
- Evaluacion comparativa en leaderboards de SLM: util como referencia de la categoria de menos de 10M en el Open SLM Leaderboard y el BETU SLM Leaderboard para contextualizar nuevos modelos pequenos.
- Pruebas de integracion con `transformers` y `custom_code`: sirve para validar pipelines de carga de arquitecturas personalizadas y verificacion de pesos por SHA-256 en entornos de investigacion.

## Benchmarks y rendimiento

Resultados declarados por el autor y verificados por el Open SLM Leaderboard (2026-12-05), evaluacion 0-shot con `acc_norm`:

| Benchmark | Resultado | Notas |
|---|---|---|
| HellaSwag (validation) | 28,44% | acc_norm 0-shot |
| ARC-Easy (test) | 40,36% | acc_norm 0-shot |
| ARC-Challenge (test) | 24,15% | acc_norm 0-shot |
| PIQA (validation) | 58,32% | acc_norm 0-shot |
| ArithMark-3.0 (test) | 57,90% | acc_norm 0-shot |
| ArithMark-4 (held-out) | 30,06% | acc_norm 0-shot; primero en la categoria de menos de 10M segun el autor |

Indices agregados declarados: Intelligence Index oficial de 9,59 (formula ArithMark-4) en el Open SLM Leaderboard, puesto numero 3 en la categoria de menos de 10M; BETU SLM Leaderboard con Overall Index 22,64 y Quality 20,28, puesto numero 1 en la categoria de menos de 10M. El campo `verified` de los resultados del model-index figura como `false`, aunque la fuente citada es la verificacion oficial del leaderboard.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en fp32 (menos de 40 MB en fp16), dado el tamano de 9.987.600 parametros; el repo ocupa 0,0 GB.
- GPU recomendadas: cualquier GPU consumer moderna o incluso integrada; no requiere A100 ni H100. Cabe holgadamente en GTX 1650, RTX 3060, RTX 4090 o Apple Silicon.
- Cabe en CPU: si, con latencia de milisegundos por token en hardware convencional.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (requiere el codigo personalizado `PyraLMForCausalLM`). No se documentan soportes oficiales de vLLM, llama.cpp, Ollama ni TGI; la ausencia de pesos GGUF limita el despliegue en runtimes ligeros sin conversion previa.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| PyraLM-10M | 9.987.600 | 512 | MIT | Hugging Face, ModelScope | Arquitectura piramidal propia, solo ingles |
| PyraLM-10M-v2 | menos de 10M (12 capas) | no disponible | MIT (segun familia) | Hugging Face, ModelScope | Version mas reciente de la familia, misma categoria |
| PyraLM-50M | 50M (20 capas) | no disponible | MIT (segun familia) | Hugging Face, ModelScope | Mayor capacidad dentro de la familia PyraLM |

No se dispone de datos de benchmarks de modelos externos comparables en la informacion proporcionada; la comparativa se limita a la propia familia PyraLM. Para alternativas de otros autores en la categoria de menos de 10M, consultese el Open SLM Leaderboard y el BETU SLM Leaderboard citados en los enlaces.

## Limitaciones y advertencias

- Escala minima: con menos de 10M de parametros, la coherencia, el conocimiento factual y el razonamiento son muy limitados; los resultados de HellaSwag (28,44%) y ARC-Challenge (24,15%) estan proximos al azar en tareas de opcion multiple.
- Contexto muy corto: 512 tokens impiden tareas de contexto largo, resumen de documentos extensos o conversaciones multi-turno prolongadas.
- Solo ingles: no hay soporte declarado de castellano ni de otros idiomas; el tokenizador de 5.120 entradas agrava las limitaciones fuera del ingles.
- Riesgo elevado de alucinacion: al ser un modelo entrenado desde cero a escala minima, no debe usarse para generar informacion factual sin verificacion.
- Sesgos: no se documenta analisis de sesgos; al entrenarse probablemente sobre corpus web en ingles, es esperable heredar sesgos de dichos datos.
- Licencia MIT: permite uso comercial y modificacion, pero el modelo requiere `trust_remote_code=True` por su arquitectura personalizada, lo que implica ejecutar codigo del autor; conviene auditar el codigo antes de desplegarlo.
- Sin cuantizaciones oficiales ni soporte documentado en runtimes de inferencia populares (llama.cpp, vLLM, Ollama), lo que complica su uso en produccion.
- Los benchmarks son declarados por el autor y verificados por leaderboards comunitarios; no se han realizado evaluaciones independientes externas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lazyshu/PyraLM-10M
- Modelo en ModelScope: https://modelscope.cn/models/Lazyshu/PyraLM-10M
- Coleccion de la familia PyraLM: https://huggingface.co/collections/Lazyshu/pyralm-6b1511eb1966063404be1688
- PyraLM-10M-v2: https://huggingface.co/Lazyshu/PyraLM-10M-v2
- PyraLM-50M: https://huggingface.co/Lazyshu/PyraLM-50M
- Open SLM Leaderboard: https://huggingface.co/spaces/AxiomicLabs/Open_SLM_Leaderboard
- Envio al Open SLM Leaderboard (submission #359): https://huggingface.co/spaces/AxiomicLabs/Open_SLM_Leaderboard/discussions/359
- BETU SLM Leaderboard: https://huggingface.co/spaces/BananaMind/BETU-SLM-Leaderboard
- Envio al BETU SLM Leaderboard (discussion #35): https://huggingface.co/spaces/BananaMind/BETU-SLM-Leaderboard/discussions/35

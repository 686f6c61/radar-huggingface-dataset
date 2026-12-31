# MrGaris/MiniGPT-3M

## Resumen
MiniGPT-3M es un modelo de lenguaje de tipo decoder-only con 2.993.312 parametros, desarrollado por MrGaris y publicado en Hugging Face bajo licencia Apache-2.0. Se trata de un transformer compacto entrenado desde cero en ingles para generacion de texto, aritmetica basica y codigo Python, con una longitud de contexto de 512 tokens. Su proposito principal es servir como modelo de referencia o experimentacion para tareas de modelado de lenguaje a muy pequeña escala, con requisitos de computo minimos.

El modelo emplea una arquitectura transformer con 8 capas, dimension oculta de 160, 5 cabezas de atencion y 1 cabeza KV (atencion multi-query), con FFN SwiGLU de dimension 480, normalizacion RMSNorm con QK-Norm y embeddings posicionales rotatorios RoPE. Incluye un tokenizador BPE personalizado de 4.096 tokens que tokeniza digitos individuales (0-9), lo que facilita tareas aritmeticas.

Su relevancia actual radica en que sirve como banco de pruebas ligero para evaluar tecnicas de entrenamiento, cuantizacion y despliegue en entornos con recursos extremadamente limitados, ademas de ofrecer un checkpoint unico (paso 75.000, aproximadamente 2,46B tokens procesados) sin fusion de pesos, lo que facilita la reproducibilidad.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (denso) |
| Parametros totales | 2.993.312 (2.993M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
MiniGPT-3M es un transformer decoder-only de 8 capas con dimension oculta 160, 5 cabezas de atencion y 1 cabeza KV (atencion multi-query, MQA), y feed-forward SwiGLU de dimension 480. Utiliza RMSNorm, QK-Norm y embeddings posicionales rotatorios RoPE con theta=10000.0. Los embeddings de entrada y salida estan atados (tied embeddings), lo que reduce el recuento de parametros total a 2.993.312, estrictamente por debajo de 3,00M.

El tokenizador es un BPE personalizado de 4.096 tokens con tokenizacion de digitos individuales (0-9) diseñada especificamente para tareas aritmeticas. El checkpoint publicado es un unico checkpoint sin fusionar (sin model merging ni weight averaging) en el paso 75.000, lo que corresponde a aproximadamente 2,46B tokens procesados. Los datos de entrenamiento incluyen HuggingFaceFW/fineweb-edu (sample-10BT), HuggingFaceTB/smollm-corpus (cosmopedia-v2), open-web-math/open-web-math, flytech/python-codes-25k, allenai/sciq (train), allenai/openbookqa (train) y datos sinteticos de aritmetica del tipo "Calculate: a op b = c". No se han usado particiones de validacion o test de ARC, PIQA, HellaSwag ni ArithMark durante el entrenamiento. No se menciona el uso de RLHF ni DPO en la informacion disponible.

## Capacidades
- Generacion de texto en ingles con vocabulario restringido (4.096 tokens).
- Aritmetica basica: operaciones con tokens de digitos individuales, con precision reportada del 99% en sumas de 1 digito, 90% en sumas de 2 digitos y 16% en sumas de 3 digitos en modo greedy directo.
- Generacion de codigo Python a partir de datos de flytech/python-codes-25k.
- Razonamiento basico en dominios cientificos y de sentido comun (entrenado con sciq y openbookqa).
- No dispone de soporte documentado de tool calling ni function calling.
- No dispone de soporte documentado de agentes ni razonamiento multi-paso.
- Multilingue: solo ingles, segun la model card.
- No dispone de modo thinking, vision ni audio.

## Casos de uso
- Experimentacion academica con modelos de lenguaje a escala muy reducida: el modelo permite entrenar, evaluar y desplegar un LLM completo en hardware de consumo, lo que facilita investigar dinámicas de entrenamiento (escalado, tokenizacion, RLHF a pequeña escala) sin grandes requisitos de GPU.
- Generacion reproducible de texto: al ser un checkpoint unico en el paso 75.000 sin fusion de pesos, se puede usar como baseline reproducible en experimentos comparativos de decodificacion (greedy, sampling) con pares de entrada-salida controlados.
- Calculo aritmetico de precision baja: la tokenizacion por digitos y el entrenamiento especifico en "Calculate: a op b = c" le permiten resolver sumas de 1 y 2 digitos de forma directa, util para prototipos de asistentes de calculo ligero en entornos educativos.
- Pruebas de integracion de transformers con `custom_code`: el modelo requiere `trust_remote_code=True`, por lo que sirve para validar pipelines de carga, serializacion y despliegue con codigo personalizado en bibliotecas como transformers o inference endpoints.
- Generacion de fragmentos de codigo Python para entornos restringidos: por su tamaño y su entrenamiento en python-codes-25k, puede usarse en tareas de autocompletado muy acotadas o como punto de partida para fine-tuning en dominios de codigo especificos.
- Evaluacion comparativa de cuantizacion y formatos de pesos: con 2.993.312 parametros, el modelo cabe en practicamente cualquier GPU consumer o incluso en CPU, lo que lo hace ideal para medir el impacto de cuantizar a 8/4 bits y comparar latencia con el checkpoint en safetensors.

## Benchmarks y rendimiento
Resultados autoinformados por el autor en el paso 75.000:

| Metrica | Valor |
|---|---|
| ARC-Easy (val, acc / acc_norm) | 34.21% / 27.37% |
| ARC-Challenge (val, acc / acc_norm) | 19.40% / 22.41% |
| PIQA (val, acc / acc_norm) | 55.33% / 53.48% |
| HellaSwag (val[:1000], acc / acc_norm) | 29.00% / 31.00% |
| Suma directa greedy de 1 digito | 99% (99/100) |
| Suma directa greedy de 2 digitos | 90% (90/100) |
| Suma directa greedy de 3 digitos | 16% (16/100) |

Estos resultados deben interpretarse como comprobaciones locales del propio autor. La model card indica que no se han usado particiones de validacion o test de ARC, PIQA, HellaSwag ni ArithMark durante el entrenamiento.

## Requisitos de hardware
- VRAM estimada: los pesos completos en fp32 ocupan aproximadamente 12 MB (2.993.312 parametros x 4 bytes), por lo que la inferencia cabe facilmente en cualquier GPU consumer o incluso en CPU.
- GPU recomendadas: no se requiere GPU dedicada; funciona en cualquier GPU consumer (por ejemplo, GTX 1660, RTX 3060, RTX 4090) y en CPU.
- Entornos de despliegue: transformers con `trust_remote_code=True`; la model card no documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI. El formato de pesos es safetensors, sin versiones GGUF publicadas.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada, si bien por su tamaño los valores esperados serian del orden de milisegundos por token en GPU consumer.

## Comparativa con modelos similares
No se dispone de datos comparativos detallados en la informacion proporcionada. Como alternativas de escala similar en la categoria de modelos de lenguaje de menos de 10M parametros, se pueden mencionar modelos como `roneneldan/TinyStories-1M` (1,3M parametros, contexto 2048, licencia MIT, ingles) o `roneneldan/TinyStories-8M` (8,1M parametros, contexto 2048, licencia MIT, ingles), aunque los datos de estos modelos no provienen de la busqueda proporcionada y no se han podido verificar en esta ficha.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MiniGPT-3M | 2,99M | 512 | Apache-2.0 | Hugging Face |
| TinyStories-1M | ~1,3M | 2048 | MIT | Hugging Face (no verificado en esta ficha) |
| TinyStories-8M | ~8,1M | 2048 | MIT | Hugging Face (no verificado en esta ficha) |

## Limitaciones y advertencias
- Sesgos: al entrenarse con subconjuntos de fineweb-edu, cosmopedia-v2, open-web-math y datasets de codigo, puede heredar sesgos presentes en dichas fuentes; no se proporciona una evaluacion especifica de sesgos.
- Riesgo de alucinacion: elevado por su tamaño reducido y su vocabulario de 4.096 tokens; la generacion probablemente sera repetitiva o sin sentido fuera de los dominios de entrenamiento.
- Contexto limitado: 512 tokens, insuficiente para conversaciones multi-turno largas o documentos extensos.
- Idioma: solo ingles; el modelo no esta entrenado para castellano ni para otros idiomas.
- Aritmetica: fuera de sumas de 1-2 digitos la precision cae drasticamente (16% en sumas de 3 digitos).
- Codigo: la generacion de codigo se limita a Python segun los datos de entrenamiento; no hay evaluacion documentada de ejecucion ni de correccion sintactica.
- Dependencia de codigo personalizado: requiere `trust_remote_code=True` en transformers, lo que implica ejecutar codigo remoto durante la carga; los usuarios han de auditar el codigo antes de usarlo en produccion.
- Licencia Apache-2.0: permisiva para uso comercial, pero al ser un modelo de entrenamiento desde cero sin datos de terceros verificados, el usuario debe revisar las licencias de los datasets de entrenamiento si planea uso comercial.
- Sin fusion de pesos ni checkpoints intermedios: solo existe el checkpoint del paso 75.000, lo que limita experimentos de continua evolucion o reversion.
- Sin datos de cuantizacion publicados: si se requiere un formato GGUF u otro, el usuario debera convertirlo por su cuenta.

## Enlaces
- Hugging Face: https://huggingface.co/MrGaris/MiniGPT-3M

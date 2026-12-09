# DALabCommunity/Haidass-2.0-146M-Translate

## Resumen

Haidass 2.0 146M Translate (v0.0.1) es un modelo de traduccion bidireccional ingles-chino simplificado desarrollado por DALabCommunity. Se trata de un modelo de lenguaje causal de 146.420.938 parametros almacenados en tensores, disenado especificamente para traduccion automatica a nivel de frase y parrafo corto, no como un modelo de chat general. Su reducido tamano lo hace apto para despliegues con recursos limitados, incluida la inferencia en CPU.

El modelo se presenta como la version inicial (v0.0.1) de la familia Haidass 2.0, afinada sobre corpus paralelos publicos de frases ingles-chino. La implementacion adapta la arquitectura Boris-2 de OpenCerebral bajo licencia Apache 2.0. Su contexto nativo es de 2.048 tokens compartidos entre el prompt y la traduccion, lo que limita su uso a entradas cortas o a la segmentacion previa de documentos largos.

Su relevancia radica en ofrecer una alternativa ligera y de licencia permisiva (Apache 2.0) para tareas de traduccion EN-ZH y ZH-EN, con resultados publicados en benchmarks como FLORES+, WMT24++ y WMT23, y con un enfoque explicito en la reproducibilidad de la evaluacion mediante decodificacion greedy y metricas estandar (COMET, BLEU, spBLEU, chrF++).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (adaptacion de Boris-2 de OpenCerebral) |
| Parametros totales | 146.420.938 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens (prompt + traduccion) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh (chino simplificado) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (custom_code via auto_map) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer causal adaptada de Boris-2 (OpenCerebral), con un total de 146.420.938 elementos tensoriales almacenados. La model card indica que la implementacion requiere `custom_code` mediante `auto_map`, por lo que es necesario `trust_remote_code=True` para cargarlo con Transformers. El contexto nativo es de 2.048 tokens compartidos entre prompt y respuesta.

El afinamiento se realizo sobre corpus paralelos publicos ingles-chino a nivel de frase, deduplicados y filtrados para evitar solapamiento con los conjuntos de evaluacion. No se especifica en la informacion disponible el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card menciona que el conjunto FLORES+ dev se uso para seleccion de modelo y que el resto de benchmarks se mantuvieron fuera hasta bloquear el checkpoint final.

## Capacidades

- Traduccion bidireccional ingles a chino simplificado y chino simplificado a ingles.
- Traduccion a nivel de frase y parrafo corto (recomendado por debajo de 150-200 tokens de entrada).
- Generacion de texto causal con plantilla de chat (`apply_chat_template`).
- Soporte de decodificacion greedy determinista (`do_sample=False`, `num_beams=1`).
- No soporta tool calling ni function calling segun la informacion disponible.
- No esta disenado como agente ni para razonamiento multi-paso.
- Capacidades multilingues limitadas a en y zh.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Traduccion de frases sueltas en aplicaciones de mensajeria: el modelo traduce oraciones individuales EN-ZH o ZH-EN con contexto de 2.048 tokens, adecuado para chats y correos cortos.
- Localizacion de cadenas de interfaz de usuario: al operar a nivel de frase, encaja en pipelines que procesan cadenas cortas de aplicaciones moviles o webs.
- Subtitulado automatico de frases: para transcripciones segmentadas por frase, el modelo puede traducir cada segmento de forma independiente, aunque se recomienda segmentar previamente entradas largas.
- Preprocesamiento en pipelines de datos: util para generar pares paralelos EN-ZH en tareas de aumento de datos o filtrado de corpus, dado su bajo coste computacional.
- Traduccion en dispositivos con recursos limitados: sus 146M de parametros permiten inferencia en CPU o GPU consumer, lo que facilita despliegues edge o embebidos.
- Traduccion de documentacion tecnica corta: para parrafos breves o notas, el modelo puede integrarse en herramientas de documentacion con licencia Apache 2.0 sin restricciones comerciales.
- Prototipado rapido de sistemas de traduccion: su tamano reducido y licencia permisiva lo hacen adecuado para validar arquitecturas de traduccion antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Resultados publicados en la model card con decodificacion greedy y COMET (`Unbabel/wmt22-comet-da` x 100), BLEU, spBLEU (flores200), chrF++ y chrF (SacreBLEU 2.6.0):

| Benchmark | Direccion | Filas | COMET x100 | BLEU | spBLEU | chrF++ | chrF | Vacio | Truncado |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| FLORES+ dev | en-zh | 997 | 86,71 | 34,20 | 27,85 | 23,98 | 31,78 | 0,00% | 0,00% |
| FLORES+ dev | zh-en | 997 | 85,00 | 22,61 | 25,80 | 51,63 | 54,22 | 0,00% | 0,00% |
| FLORES+ devtest | en-zh | 1012 | 87,00 | 33,69 | 27,59 | 24,10 | 31,72 | 0,00% | 0,00% |
| FLORES+ devtest | zh-en | 1012 | 85,12 | 21,21 | 24,66 | 50,55 | 53,27 | 0,00% | 0,00% |
| WMT24++ | en-zh | 960 | 80,55 | 22,97 | 18,90 | 22,03 | 25,47 | 0,00% | 1,56% |
| WMT25 pure text | en-zh | 179 | 69,61 | 10,60 | 7,85 | 8,48 | 11,31 | 0,00% | 7,26% |
| WMT25 screenshot | en-zh | 91 | 69,59 | 8,16 | 5,33 | 8,24 | 9,99 | 0,00% | 10,99% |
| WMT25 speech | en-zh | 62 | 60,34 | 5,54 | 3,63 | 8,71 | 11,62 | 0,00% | 62,90% |
| WMT25 total | en-zh | 332 | 67,87 | 8,11 | 5,91 | 8,64 | 11,05 | 0,00% | 18,67% |
| WMT23 other docs | zh-en | 1741 | 78,58 | 15,85 | 18,42 | 43,32 | 46,01 | 0,00% | 0,34% |
| WMT23 scanned doc | zh-en | 235 | 74,55 | 11,99 | 16,34 | 36,71 | 39,62 | 0,00% | 0,43% |
| WMT23 total | zh-en | 1976 | 78,10 | 15,55 | 18,23 | 42,79 | 45,49 | 0,00% | 0,35% |
| LTBv1 | en-zh | 25 | 70,57 | 19,53 | 15,29 | 11,59 | 15,31 | 0,00% | 0,00% |
| LTBv1 | zh-en | 169 | 61,75 | 11,00 | 11,31 | 32,09 | 34,04 | 0,00% | 0,00% |

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 0,3 GB para los pesos (146M parametros x 2 bytes), mas memoria para el contexto y overhead de runtime.
- En cuantizacion de 8 bits, la huella de pesos se reduce a unos 0,15 GB; en 4 bits, a unos 0,08 GB (estimacion teorica, no confirmada en la model card).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobradamente suficiente; tambien tarjetas de gama baja o integradas.
- Cabe en GPU consumer y en CPU: el modelo esta pensado para inferencia en CPU/GPU estandar, segun el ejemplo de uso de la model card.
- Opciones de despliegue: Transformers con `trust_remote_code=True` (requiere `torch==2.14.1` y `transformers==5.15.0` o compatibles); no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de comparacion directa con otros modelos en la informacion proporcionada. La model card no incluye comparativas con alternativas de la misma categoria (por ejemplo, modelos de traduccion EN-ZH de tamano similar). Se indica "no disponible".

## Limitaciones y advertencias

- Parrafos largos multi-frase y transcripciones de voz largas: al estar afinado a nivel de frase, la decodificacion greedy sobre entradas de mas de 150-200 tokens puede entrar en bucles de repeticion; se recomienda segmentar por frase o parrafo corto.
- Jerga reciente de internet y nombres propios de nicho: la jerga contemporanea, terminologia de videojuegos y entidades recientes fuera de los corpus publicos historicos pueden traducirse de forma literal.
- Alcance de tarea: dedicado exclusivamente a traduccion EN-ZH y ZH-EN; no esta pensado como modelo de chat general.
- Contexto limitado a 2.048 tokens compartidos entre prompt y traduccion, lo que restringe entradas largas.
- Riesgo de alucinacion: no se documenta explicitamente, pero al ser un modelo generativo causal existe riesgo de generar contenido no presente en la fuente, especialmente en entradas largas o ambiguas.
- Sesgos conocidos: no documentados en la informacion disponible; al entrenarse con corpus publicos, puede heredar sesgos de dichas fuentes.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda verificar las condiciones de los corpus de entrenamiento subyacentes.
- Requiere `trust_remote_code=True` por el uso de `custom_code`, lo que implica ejecutar codigo del repositorio; conviene auditar dicho codigo antes de usarlo en produccion.
- El modelo esta marcado como v0.0.1 y la model card indica que se planean versiones futuras con datos a nivel de parrafo.

## Enlaces

- Hugging Face: https://huggingface.co/DALabCommunity/Haidass-2.0-146M-Translate
- Google Translate (referencia de servicio de traduccion, no relacionado con el modelo): https://translate.google.com/

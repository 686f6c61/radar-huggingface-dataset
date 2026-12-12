# masoodd/qwen2.5-1.5b-roman-urdu-translit

## Resumen

Qwen2.5-1.5B Roman Urdu → Urdu script es un adaptador LoRA/QLoRA sobre el modelo base Qwen/Qwen2.5-1.5B-Instruct, desarrollado por el autor independiente masoodd. Su unica tarea es la transliteracion de roman urdu (urdu escrito con alfabeto latino, por ejemplo "kya aap kal aa sakte hain?") a escritura urdu en alfabeto persa-arabe. No es un modelo de proposito general: es un especialista de una sola funcion obtenido mediante ajuste fino supervisado del modelo instructivo de Qwen.

El modelo resulta relevante porque demuestra que un adaptador pequeno (1.5B parametros) puede superar a modelos generales mucho mayores en una tarea linguistica concreta. Segun la model card, alcanza un 4.7 % de tasa de error a nivel de caracter sobre 300 frases reservadas del corpus Dakshina, frente al 9.8 % de gpt-oss 20B o el 27.6 % de Qwen2.5 7B Instruct sin ajuste. Ademas, puede ejecutarse en CPU, lo que lo hace accesible para despliegues de bajo coste.

El repositorio ocupa unos 0.1 GB y contiene unicamente los pesos del adaptador, no el modelo base. Para usarlo es necesario descargar Qwen2.5-1.5B-Instruct por separado y cargar el adaptador con la libreria PEFT. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA/QLoRA sobre transformer decoder-only (Qwen2.5-1.5B-Instruct) |
| Parametros totales | 1.5B en el modelo base; el adaptador ocupa unos 0.1 GB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5-1.5B-Instruct soporta 32 768 tokens) |
| Tipos de cuantizacion | no disponible (el adaptador se entrena con QLoRA sobre el base; el base admite cuantizaciones GGUF/AWQ de la familia Qwen2.5) |
| Idiomas soportados | urdu (roman urdu como entrada, escritura urdu como salida) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre un transformer decoder-only de la familia Qwen2.5, en su variante Instruct de 1.5B parametros. El adaptador se entrena con QLoRA, es decir, cuantizacion del modelo base durante el ajuste y entrenamiento de matrices de bajo rango. No se modifica la arquitectura del base ni se anaden cabeceras especificas; la tarea de transliteracion se resuelve como generacion de texto condicionada por una instruccion en el prompt de chat.

Segun la model card, el entrenamiento se realizo sobre el split de entrenamiento de urdu del corpus Dakshina, complementado con pseudo-frases generadas por alineamiento a nivel de palabra. El ajuste completo tardo aproximadamente una hora en una unica GPU. No se detalla el numero exacto de tokens de entrenamiento, la composicion precisa del dataset ni si se aplicaron etapas de RLHF o DPO; la informacion disponible indica unicamente ajuste supervisado con QLoRA. El autor publica un articulo en Zenodo con los detalles metodologicos, referenciado en la seccion de enlaces.

## Capacidades

- Transliteracion de roman urdu a escritura urdu en alfabeto persa-arabe.
- Generacion de texto condicionada por instruccion mediante plantilla de chat (chat template) del modelo base.
- Funcionamiento en CPU: el tamano del adaptador y del base permite inferencia sin GPU.
- Decodificacion determinista recomendada (do_sample=False) segun el ejemplo de la model card.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido (etiquetas think).
- El soporte multilingue se limita a la pareja roman urdu / urdu; el resto de capacidades del modelo base no se han evaluado tras el ajuste.

## Casos de uso

- Normalizacion de texto de redes sociales: convertir comentarios y publicaciones escritas en roman urdu a escritura urdu canonica antes de indexarlos o analizarlos, con un error de caracter bajo (4.7 %) que reduce la necesidad de revision manual.
- Preprocesamiento para pipelines de NLP en urdu: los modelos y recursos de procesamiento de lenguaje natural en urdu suelen esperar escritura persa-arabe; este adaptador actua como paso previo para alimentar esos sistemas desde entradas en alfabeto latino.
- Moderacion de contenido en comunidades de Pakistan y diaspora: transformar mensajes en roman urdu a escritura estandar para aplicar clasificadores de toxicidad o filtros entrenados sobre urdu nativo.
- Digitalizacion de transcripciones: convertir transcripciones informales en roman urdu (por ejemplo, de entrevistas o audio transcrito) a texto urdu publicable, ejecutandose en CPU en entornos sin GPU.
- Asistencia a la traduccion: generar la version en escritura urdu de un texto roman urdu como paso intermedio antes de traducir a otros idiomas con modelos multilingues que rinden mejor sobre escritura nativa.
- Prototipado y evaluacion de bajo coste: servir como referencia ligera en pruebas de calidad de transliteracion o como baseline en experimentos academicos, dado su bajo requisito de hardware y su licencia permisiva.
- Integracion en aplicaciones de mensajeria: normalizar mensajes de usuario escritos en roman urdu a escritura urdu antes de pasarlos a un modelo mayor de comprension, reduciendo ambiguedad ortografica.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 300 frases reservadas del corpus Dakshina (tasa de error a nivel de caracter y de palabra):

| Sistema | Errores de caracter | Errores de palabra |
|---|---|---|
| Qwen3-8B + QLoRA (version grande del mismo autor) | 3.6 % | 10.2 % |
| Este modelo (Qwen2.5-1.5B + QLoRA) | 4.7 % | 12.8 % |
| m2m100 418M, Butt et al. (2025) | 7.3 % | 19.2 % |
| gpt-oss 20B | 9.8 % | 21.3 % |
| Qwen2.5 7B Instruct (sin ajuste fino) | 27.6 % | 51.9 % |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, lo que es coherente con la naturaleza especializada del adaptador.

## Requisitos de hardware

- VRAM estimada para inferencia: en precision completa (fp16) el modelo base de 1.5B requiere aproximadamente 3 GB; con cuantizacion de 8 bits baja a unos 1.5-2 GB y con 4 bits a menos de 1 GB, mas el overhead del adaptador.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM es suficiente (RTX 3050, RTX 4060, RTX 4090); tambien funciona en GPU de datacenter (A100, H100) aunque estan sobredimensionadas para este tamano.
- Cabe en GPU consumer: si, en practicamente toda la gama actual; el autor indica ademas que funciona en CPU.
- Opciones de despliegue: transformers + PEFT (metodo documentado), y en principio vLLM o TGI si se fusiona el adaptador con el base y se exporta el modelo completo; llama.cpp u Ollama requeririan la misma fusion previa y conversion a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada; el autor solo indica que el entrenamiento tardo aproximadamente una hora en una GPU y que la inferencia es viable en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Error de caracter | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Qwen2.5-1.5B + QLoRA) | 1.5B | Transliteracion roman urdu → urdu | 4.7 % | Apache 2.0 | Hugging Face (adaptador PEFT) |
| Qwen3-8B + QLoRA (mismo autor) | 8B | Transliteracion roman urdu → urdu | 3.6 % | no disponible en la informacion | Hugging Face |
| m2m100 418M (Butt et al., 2025) | 418M | Traduccion/transliteracion multilingue | 7.3 % | no disponible en la informacion | Hugging Face |
| gpt-oss 20B | 20B | Proposito general | 9.8 % | no disponible en la informacion | no disponible en la informacion |
| Qwen2.5 7B Instruct (sin ajuste) | 7B | Proposito general | 27.6 % | Apache 2.0 | Hugging Face |

La comparativa se limita a la tarea de transliteracion, unico eje evaluado en la informacion disponible. En ese eje, el modelo ofrece el mejor equilibrio entre tamano y calidad de la tabla: solo lo supera la variante de 8B del mismo autor, con una diferencia de 1.1 puntos porcentuales de error de caracter a cambio de mas de cinco veces el numero de parametros.

## Limitaciones y advertencias

- Especializacion estrecha: el adaptador esta entrenado exclusivamente para transliteracion roman urdu → urdu; no debe usarse como modelo de proposito general ni se han evaluado sus capacidades originales tras el ajuste.
- Dependencia del corpus Dakshina: la evaluacion se realiza sobre 300 frases de ese corpus; el rendimiento en dominios, registros o variantes ortograficas de roman urdu no representados puede degradarse.
- Ambiguedad intrinseca del roman urdu: la ausencia de convenciones ortograficas fijas implica que algunas palabras admiten varias transliteraciones validas; el error medido puede incluir variacion aceptable.
- Riesgo de alucinacion: como modelo generativo, puede producir texto urdu plausible pero incorrecto, especialmente en entradas largas o con vocabulario fuera del dominio de entrenamiento; se recomienda decodificacion determinista y validacion en produccion.
- Idiomas: solo se declara soporte de urdu; no hay garantias para otras lenguas ni para mezcla de codigos.
- Licencia: Apache 2.0 permite uso comercial, pero el adaptador depende del modelo base Qwen2.5-1.5B-Instruct, cuyos terminos deben respetarse igualmente.
- Datos no disponibles: no se documentan sesgos conocidos, longitud de contexto efectiva tras el ajuste ni comportamiento con prompts fuera de la plantilla de chat prevista.
- Madurez: el repositorio tiene 31 descargas y ningun like en el momento de la consulta, lo que sugiere poca validacion independiente por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/masoodd/qwen2.5-1.5b-roman-urdu-translit
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Version grande del mismo autor: https://huggingface.co/masoodd/qwen3-8b-roman-urdu-translit
- Leaderboard (Space): https://huggingface.co/spaces/masoodd/roman-urdu-leaderboard
- Articulo (Zenodo): https://doi.org/10.5281/zenodo.24719559
- Codigo: https://github.com/masooddahmedd/roman-urdu-leaderboard

# DICPlay/RusMind-Zernyshko-1

## Resumen

RusMind Zernyshko 1 es un modelo de lenguaje de generacion de texto desarrollado por DICPlay, entrenado completamente desde cero y orientado exclusivamente al idioma ruso. Con 35,46 millones de parametros totales y un peso de aproximadamente 70 MB, se posiciona como el miembro mas pequeno de la familia RusMind, una linea de modelos que el autor presenta como "IA nacional" rusa. El modelo emplea una arquitectura transformer propia (requiere `trust_remote_code=True` para cargarse) con 8 capas y una dimension de 512, y una longitud de contexto de 1024 tokens.

El modelo resuelve el problema de disponibilidad de generacion de texto en ruso en entornos con recursos extremadamente limitados: el autor afirma haberlo ejecutado en dispositivos como un Nokia N95, un frigorifico inteligente y una tetera, lo que da una idea de su huella computacional minima. Usa el formato de dialogo ChatML y esta pensado para conversacion basica en ruso.

Es relevante ahora por su caracter de modelo "from scratch" de codigo y pesos abiertos, publicado en Hugging Face con 294 descargas, y por su licencia propia restrictiva para uso comercial. No obstante, su tamano lo limita a tareas muy simples y a un contexto corto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer propia (arquitectura RusMind AI, requiere `trust_remote_code=True`); 8 capas, dimension 512 |
| Parametros totales | 35.463.680 (35,4 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; existe version GGUF para llama.cpp, Ollama y LM Studio |
| Idiomas soportados | Ruso (ru) |
| Licencia | RusMind License (DICPlay); uso no comercial libre, comercial solo con contrato escrito |
| Formato de pesos | safetensors (repo principal); GGUF en repo separado |

## Arquitectura y entrenamiento

El modelo es un transformer entrenado desde cero ("from-scratch"), con 8 capas y dimension de 512, lo que da lugar a los 35,46 millones de parametros. La model card indica que se trata de una arquitectura propia de RusMind AI, por lo que la carga requiere `trust_remote_code=True` y la libreria `transformers`. El formato de dialogo es ChatML, con plantilla de chat accesible via `apply_chat_template`.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplicaron tecnicas de RLHF, DPO u otras fases de alineacion. La model card no documenta innovaciones tecnicas adicionales (atencion lineal, decodificacion especulativa, etc.). El modelo se presenta como la version mas compacta de la linea RusMind, con una version posterior (Zernyshko 1.6) que ofrece mas calidad al mismo tamano.

## Capacidades

- Generacion de texto conversacional en ruso, con formato de dialogo ChatML.
- Respuestas a preguntas simples y conversacion multi-turno dentro de un contexto de 1024 tokens.
- Ejecucion completamente offline en hardware de muy bajos recursos.
- Distribucion en GGUF para su uso en llama.cpp, Ollama y LM Studio.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad de codigo, matematicas, vision ni audio.
- Capacidad multilingue limitada al ruso (unico idioma declarado).

## Casos de uso

- Conversacion basica en ruso en dispositivos embebidos: el modelo cabe en ~70 MB y puede ejecutarse en microcontroladores o sistemas con muy poca memoria, ofreciendo respuestas conversacionales simples sin conexion.
- Asistente offline en aplicaciones de escritorio: integrable via llama.cpp u Ollama para dar respuestas de chat en ruso en equipos sin GPU.
- Prototipado e investigacion de arquitecturas propias: al ser un modelo from-scratch con `trust_remote_code`, sirve para estudiar el diseno de la arquitectura RusMind AI y experimentar con entrenamiento desde cero.
- Filtrado o clasificacion de texto muy simple en ruso: con contexto de 1024 tokens puede emplearse en tareas de etiquetado o respuesta corta donde no se requiera alta precision.
- Educacion y demostraciones: util para mostrar el funcionamiento de un LLM en entornos docentes con hardware minimo y sin dependencia de la nube.
- Pruebas de integracion de pipelines de inferencia: su tamano permite validar rapidamente flujos con transformers, GGUF y servidores de inferencia antes de escalar a modelos mayores de la familia RusMind.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa; en cuantizacion GGUF Q4 puede ocupar decenas de MB.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU. Cualquier GPU consumer (por ejemplo, GTX 1050, RTX 3060) es mas que suficiente.
- Cabe en cualquier GPU consumer y en hardware embebido; el autor cita ejecucion en un Nokia N95, un frigorifico inteligente y una tetera.
- Opciones de despliegue: transformers (con `trust_remote_code=True`), llama.cpp, Ollama, LM Studio mediante el repo GGUF `DICPlay/RusMind-Zernyshko-1-GGUF`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RusMind Zernyshko 1 | 35,4 M | 1024 | Ruso | RusMind License (no comercial libre) | Hugging Face, GGUF |
| RusMind Zernyshko 1.6 | no disponible | no disponible | Ruso | RusMind License | Hugging Face (misma familia, mas calidad) |
| Modelos multilingues pequenos de proposito general | no disponible | no disponible | Multiples | variable | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Tamano muy reducido (35,4 M de parametros): capacidad de razonamiento, conocimiento factual y coherencia limitadas; propenso a respuestas genericas o incorrectas.
- Contexto de solo 1024 tokens, insuficiente para documentos largos o conversaciones extensas.
- Entrenado exclusivamente en ruso; no se garantiza un comportamiento correcto en otros idiomas.
- Riesgo elevado de alucinacion por la escasez de parametros y la falta de documentacion sobre datos de entrenamiento y alineacion.
- Sesgos desconocidos: la model card no documenta evaluaciones de sesgo ni composicion del dataset.
- Licencia restrictiva: el uso comercial, la reventa, la distribucion de versiones modificadas y la integracion en productos requieren contrato escrito con DICPlay; el uso personal, no comercial, de investigacion y evaluacion es gratuito.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo personalizado del autor; conviene revisarlo antes de usarlo en produccion.
- Modelo proporcionado "tal cual", sin garantias.
- La model card incluye afirmaciones promocionales (ejecucion en electrodomesticos) que no deben tomarse como especificaciones tecnicas verificadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DICPlay/RusMind-Zernyshko-1
- Version GGUF: https://huggingface.co/DICPlay/RusMind-Zernyshko-1-GGUF
- Version 1.6 de la misma familia: https://huggingface.co/DICPlay/RusMind-Zernyshko-1.6
- Linea RusMind (Zernyshko 2.0.1): https://huggingface.co/DICPlay/RusMind-Zernyshko-2.0.1
- Linea RusMind (Malysh 4.7): https://huggingface.co/DICPlay/RusMind-Malysh-4.7
- Linea RusMind (Momentum): https://huggingface.co/DICPlay/RusMind-Momentum
- Linea RusMind (Vspyshka): https://huggingface.co/DICPlay/RusMind-Vspyshka
- Linea RusMind (Sokol 4.7): https://huggingface.co/DICPlay/RusMind-Sokol-4.7
- Linea RusMind (Znanie): https://huggingface.co/DICPlay/RusMind-Znanie
- Contacto del autor (Telegram): https://t.me/DanKirillin
- Contacto del autor (MAX): https://max.ru/u/f9LHodD0cOIENg5eShucR-RyhC02ijx-XXjPGcPbjBRy6_KKvmdKIu9tdQU

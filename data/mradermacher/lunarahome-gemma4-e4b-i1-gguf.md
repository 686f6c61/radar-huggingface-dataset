# mradermacher/LunaraHome-Gemma4-E4B-i1-GGUF

## Resumen

LunaraHome-Gemma4-E4B-i1-GGUF es una coleccion de cuantizaciones GGUF generadas por mradermacher a partir del modelo Maxinger15/LunaraHome-Gemma4-E4B, un ajuste fino de Gemma 4 orientado a la automatizacion del hogar (Home Assistant y Music Assistant) mediante tool calling. El modelo base incorpora un LoRA ya fusionado en los pesos, de modo que las cuantizaciones conservan la especializacion conversacional y de invocacion de herramientas sin necesidad de cargar adaptadores adicionales.

El modelo cuenta con 7.463.013.674 parametros totales (segun safetensors) y se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales. Esta disponible en dos idiomas, aleman e ingles, y esta etiquetado como modelo de vision, aunque los ficheros mmproj necesarios para el procesamiento de imagenes se alojan en el repositorio estatico complementario, no en este.

La relevancia de esta publicacion radica en que ofrece el modelo en un espectro muy amplio de cuantizaciones (desde IQ1_S de 3,4 GB hasta Q6_K de 6,3 GB), todas generadas con imatrix, lo que facilita su despliegue en hardware de consumo y en entornos de domotica local donde la privacidad y la latencia importan. El repositorio completo ocupa 111 GB debido a la multiplicidad de variantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4); detalles internos no disponibles |
| Parametros totales | 7.463.013.674 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-IQ3_XXS, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XS, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-IQ4_NL, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K, mas fichero imatrix |
| Idiomas soportados | aleman (de), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix); pesos originales en safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia Gemma 4, una arquitectura transformer con 7.463 millones de parametros. Sobre ese checkpoint se aplico un ajuste fino con LoRA orientado a tareas de domotica y reproduccion musical, que posteriormente se fusiono en los pesos (etiqueta lora-merged). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO en el proceso de alineamiento.

Las cuantizaciones de este repositorio son de tipo i1 y se han generado con un fichero imatrix proporcionado por el autor, lo que mejora la calidad respecto a cuantizaciones estaticas equivalentes en tamano. El autor incluye ademas un enlace a un grafico comparativo de perplejidad entre tipos de cuantizacion (ikawrakow) y a las notas de Artefact2 sobre seleccion de cuantizaciones. No se documentan innovaciones arquitectonicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en aleman e ingles.
- Tool calling / function calling, orientado explicitamente a la integracion con Home Assistant y Music Assistant.
- Razonamiento multi-paso para encadenar acciones de control de dispositivos y reproduccion musical.
- Capacidad de vision declarada por el autor, con ficheros mmproj disponibles en el repositorio estatico complementario.
- Formato compatible con endpoints (etiqueta endpoints_compatible), pensado para despliegue como servicio.
- No se documentan capacidades especificas de codigo, matematicas avanzadas ni modo de razonamiento extendido.

## Casos de uso

- Control de domotica por voz o texto: el modelo interpreta ordenes en lenguaje natural y las traduce en llamadas a servicios de Home Assistant, aprovechando su entrenamiento especifico en tool calling para encender luces, ajustar termostatos o consultar sensores.
- Automatizacion musical: integrado con Music Assistant, permite peticiones como reproducir una lista, cambiar de habitacion o ajustar volumen mediante function calling, sin necesidad de reglas predefinidas.
- Asistente local en el hogar: al desplegarse con llama.cpp u Ollama en una GPU de consumo, mantiene los datos de uso domestico en local, lo que reduce la exposicion de informacion personal a servicios en la nube.
- Escenas y rutinas conversacionales: el modelo puede encadenar varias acciones (multi-step reasoning) a partir de una sola instruccion, como "prepara la casa para la noche", traduciendola en una secuencia de llamadas a la API de Home Assistant.
- Integracion en pipelines de automatizacion: gracias a la etiqueta endpoints_compatible, puede servirse detras de una API compatible con OpenAI y conectarse a orquestadores de agentes existentes.
- Despliegue en hardware modesto: las variantes IQ2 e IQ3 (3,4-4,8 GB) permiten ejecutar el modelo en equipos con 8 GB de RAM o VRAM, adecuado para mini-PC o Raspberry Pi de gama alta con cuantizaciones agresivas.
- Prototipado bilingue aleman-ingles: util para desarrolladores que construyen asistentes para usuarios germanoparlantes, un nicho con menos opciones especializadas en domotica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,4-4,8 GB en cuantizaciones IQ1 a IQ3; 5,3-5,8 GB en Q4 y Q5; 6,3 GB en Q6_K. El contexto adicional consume VRAM extra segun la longitud de la ventana.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 para cuantizaciones altas con contexto largo; A100 o H100 no son necesarias dado el tamano del modelo.
- Cabe en GPU de consumo: si, en la mayoria de tarjetas con 8 GB o mas usando cuantizaciones Q4 o inferiores; las variantes IQ2/IQ3 caben en 6 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF; el autor remite a las instrucciones de TheBloke para el uso de ficheros GGUF multiparte.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| LunaraHome-Gemma4-E4B (este) | 7,46 B | no disponible | de, en | Apache 2.0 | Especializado en Home Assistant y Music Assistant con tool calling |
| Gemma 4 base (familia) | no disponible | no disponible | multilingue | licencia Gemma | Modelo generalista del que deriva; sin especializacion en domotica |
| Alternativas GGUF de 7-8 B (p. ej. Llama 3.1 8B, Qwen2.5 7B) | ~7-8 B | 128 K en varios casos | multilingue | licencias propias | No disponibles en la informacion proporcionada; comparacion orientativa |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al derivar de Gemma 4 hereda los sesgos del modelo base, no evaluados en esta ficha.
- Riesgo de alucinacion: presente como en cualquier modelo generativo; en tool calling, una llamada mal formada puede provocar acciones erroneas en el hogar, por lo que se recomienda validacion y permisos restrictivos en Home Assistant.
- Limitaciones de idioma: solo aleman e ingles; el rendimiento en castellano no esta garantizado.
- Limitaciones de contexto: la longitud de contexto no se especifica en la informacion disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Gemma 4 y de los datos de entrenamiento del ajuste fino.
- Caveat de produccion: las cuantizaciones IQ1 e IQ2 degradan notablemente la calidad; para uso real se recomienda Q4_K_M o superior. Los ficheros mmproj para vision no estan en este repositorio, sino en el estatico, lo que complica el despliegue multimodal.
- El repositorio ocupa 111 GB; la descarga selectiva de una sola variante es imprescindible para no saturar el almacenamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/LunaraHome-Gemma4-E4B-i1-GGUF
- Modelo base: https://huggingface.co/Maxinger15/LunaraHome-Gemma4-E4B
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/LunaraHome-Gemma4-E4B-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#LunaraHome-Gemma4-E4B-i1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de perplejidad por cuantizacion (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Preguntas frecuentes y solicitudes de modelos: https://huggingface.co/mradermacher/model_requests

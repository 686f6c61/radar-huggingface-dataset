# MarkZhang0520/RiverGPT-Coder-1.5B-GGUF

## Resumen

RiverGPT-Coder-1.5B-GGUF es la distribucion en formato GGUF del modelo RiverGPT-Coder-1.5B, un modelo de 1.543.714.304 parametros (~1,5B) especializado en autocompletado de codigo C++ mediante la tecnica fill-in-the-middle (FIM). Lo publica el usuario MarkZhang0520 en Hugging Face y esta pensado como motor de autocompletado para RideCPP, una extension o herramienta de desarrollo C++ alojada en GitHub bajo el proyecto RiverGPT-Coder.

El modelo se distribuye exclusivamente en pesos GGUF con dos cuantizaciones: Q4_K_M (986.048.544 bytes, recomendada por el autor) y f16 (3.093.669.408 bytes). Su proposito es recibir un prefijo y un sufijo de codigo C++ y generar el fragmento intermedio, usando las etiquetas especiales `fim_prefix`, `fim_suffix` y `fim_middle`.

Es relevante porque ofrece una alternativa muy ligera y ejecutable en local (menos de 1 GB en Q4_K_M) para autocompletado C++ en el editor, con integracion directa en Ollama mediante un `Modelfile` incluido en el repositorio. La model card no aporta informacion sobre arquitectura, datos de entrenamiento, licencia ni idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 1.543.714.304 (~1,5B) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M y f16 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo en la documentacion disponible. Los metadatos del Hub indican 1.543.714.304 parametros totales y el tag `conversational`, pero no se especifica si emplea un transformer denso, atencion lineal u otra variante, ni el numero de capas, dimensiones o cabezas de atencion.

Tampoco hay datos sobre el corpus de entrenamiento (numero de tokens, composicion del dataset, proporciones de C++ frente a otros lenguajes), ni sobre si se aplico RLHF, DPO u otra etapa de alineamiento. La unica innovacion tecnica documentada es el uso de FIM (fill-in-the-middle) con las etiquetas especiales `fim_prefix`, `fim_suffix` y `fim_middle`, un formato habitual en modelos de autocompletado de codigo que permite condicionar la generacion tanto en el contexto previo como en el posterior.

## Capacidades

- Autocompletado de codigo C++ en modo fill-in-the-middle: recibe prefijo y sufijo y genera el fragmento intermedio.
- Generacion de texto conversacional segun el tag `conversational` del Hub (sin detalles adicionales en la model card).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Ejecucion local mediante Ollama con el `Modelfile` incluido.
- No consta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Autocompletado C++ en el editor: el modelo se integra en RideCPP para sugerir el cuerpo de funciones o bloques de codigo a partir del prefijo y el sufijo, usando el formato FIM documentado.
- Extensiones de IDE para C++: cualquier plugin que necesite completado inline puede invocar el modelo con las etiquetas `fim_prefix`, `fim_suffix` y `fim_middle` y sustituir el texto generado en la posicion del cursor.
- Asistente de relleno de plantillas y stubs C++: dado un encabezado de funcion y un bloque de cierre, el modelo completa la implementacion intermedia en proyectos con esqueletos repetitivos.
- Despliegue en estaciones de desarrollo sin GPU: con Q4_K_M (menos de 1 GB) puede ejecutarse en CPU mediante Ollama o llama.cpp, lo que permite autocompletado local sin enviar codigo a servicios externos.
- Prototipado rapido de servidores de inferencia: al estar en GGUF y ser compatible con endpoints, puede levantarse con llama.cpp o servidores compatibles con la API de OpenAI para pruebas internas.
- Educacion y formacion en C++: el modelo puede usarse como apoyo para completar ejercicios guiados donde se da el contexto inicial y final de una funcion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB con Q4_K_M (fichero de 986 MB) y algo mas de 3 GB con f16 (fichero de 3,09 GB), mas el overhead de contexto y del runtime.
- GPU recomendadas: cualquier GPU consumer con 2-4 GB de VRAM es suficiente para Q4_K_M; para f16 se recomienda al menos 4-6 GB. No se han publicado pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna con 4 GB o mas para Q4_K_M; tambien es viable en CPU.
- Opciones de despliegue: Ollama (con el `Modelfile` incluido), llama.cpp y cualquier runtime compatible con GGUF; el tag `endpoints_compatible` sugiere soporte en endpoints gestionados.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones completas (contexto, licencia, arquitectura) de este modelo, por lo que no es posible establecer una comparativa rigurosa con alternativas como CodeLlama-1.3B, Qwen2.5-Coder-1.5B o StarCoder2-3B. La comparativa queda como no disponible.

## Limitaciones y advertencias

- La licencia no esta indicada en la informacion disponible, por lo que no se puede confirmar si el uso comercial esta permitido; conviene verificarla antes de integrarlo en produccion.
- No hay informacion sobre sesgos, idiomas soportados ni calidad multilingue.
- Riesgo de alucinacion en generacion de codigo: al ser un modelo de 1,5B sin benchmarks publicados, la correccion sintactica y semantica del codigo generado no esta garantizada.
- El modelo espera prompts FIM con las etiquetas `fim_prefix`, `fim_suffix` y `fim_middle`; usarlo fuera de ese formato puede degradar la calidad de las completaciones.
- No consta soporte de tool calling ni de agentes, por lo que no es adecuado para flujos agenticos.
- La longitud de contexto no esta documentada, lo que dificulta planificar su uso en ficheros grandes.
- El modelo esta especializado en C++; su comportamiento en otros lenguajes no esta documentado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MarkZhang0520/RiverGPT-Coder-1.5B-GGUF
- Modelo base: https://huggingface.co/MarkZhang0520/RiverGPT-Coder-1.5B
- Proyecto RideCPP / RiverGPT-Coder en GitHub: https://github.com/JiangWanZhengChouYv/RiverGPT-Coder

# ciselor59/Ciselor-Adapter-for-LM-Studio

## Resumen

Ciselor Adapter for LM Studio es una herramienta de integración, no un modelo de lenguaje en sentido estricto. Desarrollada por el usuario independiente ciselor59, su función es permitir que las aplicaciones LM Studio y Ollama puedan cargar y ejecutar los modelos de la familia Olala (desarrollados por OVHcloud), que de otro modo no son compatibles con estas herramientas de inferencia local. El repositorio actúa como puente entre el motor de cómputo propietario de Ciselor y las interfaces de usuario de LM Studio y Ollama.

El proyecto se apoya en el modelo Olala v1.0 mini 7A1B, un modelo de OVHcloud con arquitectura presumiblemente MoE (la nomenclatura "7A1B" sugiere 7.000 millones de parámetros totales y 1.000 millones activos, aunque no se confirma en la información disponible). Ciselor Adapter distribuye los pesos en formato GGUF en varias cuantizaciones, desde 3,7 GB hasta 13,6 GB en bf16, y ofrece un lanzador que descarga, verifica y ejecuta el modelo seleccionado en el equipo del usuario.

La relevancia del proyecto es limitada pero concreta: cubre un nicho de compatibilidad para usuarios que quieren ejecutar modelos Olala en LM Studio u Ollama sin disponer de soporte nativo. El repositorio tiene 34 descargas, 0 likes y un tamaño de 0,0 GB (los pesos se alojan en repositorios separados). La licencia es propietaria (Ciselor Commercial Licence v1.1) y el software solo está disponible para Windows y Linux, sin versión para macOS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (adaptador de integración; el modelo subyacente Olala v1.0 mini 7A1B es de OVHcloud) |
| Parametros totales | No disponible (la nomenclatura "7A1B" sugiere 7.000 millones totales, sin confirmar) |
| Parametros activos | No disponible (posible MoE según nomenclatura, sin confirmar) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF: Q5_K_M (6,0 GB), Q6_K (6,3 GB), Q8_0 (6,9 GB), bf16 (13,6 GB), y una variante de 3,7 GB sin cuantización especificada |
| Idiomas soportados | No disponible |
| Licencia | Ciselor Commercial Licence v1.1 (propietaria); el modelo Olala subyacente es de OVHcloud |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo Olala v1.0 mini 7A1B. La nomenclatura "7A1B" es consistente con un diseño de mezcla de expertos (MoE) con aproximadamente 7.000 millones de parámetros totales y 1.000 millones activos por token, pero este dato no se confirma en la model card. Tampoco se especifican el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO.

Respecto a Ciselor Adapter, se trata de una capa de software propietario que actúa como intermediario entre LM Studio u Ollama y el motor de cómputo de Ciselor. El adaptador puede ejecutar el modelo en GPU mediante Vulkan o en CPU (el archivo bf16 se probó en procesador). Incluye descarga automática y verificación de integridad de los pesos, y expone el modelo en Ollama bajo el identificador `ciselor/olala`. La model card indica que el modelo "piensa antes de responder", lo que sugiere la presencia de etiquetas think en la salida, separadas de la respuesta final en la interfaz.

## Capacidades

- Generación de texto conversacional multi-turno a través de LM Studio y Ollama.
- Modo de razonamiento previo a la respuesta (etiquetas think), con la traza de pensamiento separada de la respuesta final en la interfaz.
- Soporte de conversaciones con varias preguntas y regeneración de respuestas.
- Ejecución local en GPU mediante Vulkan o en CPU.
- Descarga y verificación automática de los pesos del modelo.
- Integración con aplicaciones de terceros que consumen la API de Ollama mediante el identificador `ciselor/olala`.
- No soporta tool calling, function calling, agentes, visión, audio ni archivos adjuntos (la model card indica explícitamente "Text only: no tools, no attached files").

## Casos de uso

- Evaluación local de modelos Olala: un desarrollador que quiera probar el modelo Olala v1.0 mini 7A1B en su equipo sin depender de infraestructura en la nube puede usar Ciselor Adapter para cargarlo en LM Studio y conversar con él de forma inmediata.
- Uso de Olala desde aplicaciones compatibles con Ollama: cualquier herramienta que hable con la API de Ollama puede consumir `ciselor/olala` tras ejecutar el script de conexión, lo que permite integrar el modelo en flujos existentes sin modificar el código de la aplicación.
- Prototipado de asistentes conversacionales en local: gracias al modo de razonamiento con etiquetas think, es adecuado para experimentar con respuestas razonadas en un entorno de escritorio, con la traza de pensamiento visible por separado.
- Pruebas de privacidad en inferencia local: dado que los chats no salen del equipo, sirve para escenarios donde no se permite enviar datos a servicios externos, como borradores de documentos internos o consultas sobre información sensible.
- Experimentación con cuantizaciones GGUF: el adaptador permite comparar el mismo modelo en Q5_K_M, Q6_K, Q8_0 y bf16, útil para medir el equilibrio entre calidad y consumo de memoria en un equipo concreto.
- Formación y demos técnicas: para talleres o demostraciones sobre ejecución local de LLM en Windows o Linux, el flujo de tres pasos (descargar, lanzar, chatear) simplifica la puesta en marcha frente a configuraciones manuales de llama.cpp o vLLM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que la velocidad en LM Studio y Ollama "has not been measured yet" (no se ha medido todavía).

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Como referencia por tamaño de archivo: la variante de 3,7 GB requiere al menos unos 4-5 GB de memoria libre; Q5_K_M (6,0 GB) unos 6-7 GB; Q8_0 (6,9 GB) unos 7-8 GB; bf16 (13,6 GB) unos 14-15 GB o ejecución en CPU.
- GPU recomendadas: no especificadas. El adaptador usa Vulkan para cómputo en GPU, lo que amplía la compatibilidad a tarjetas AMD e Intel además de NVIDIA, aunque no se detallan modelos concretos.
- Cabe en GPU de consumo: probablemente sí para las cuantizaciones de 3,7 GB a Q8_0 en tarjetas con 8 GB o más de VRAM; el archivo bf16 se probó en CPU según la model card.
- Opciones de despliegue: LM Studio (versión estándar, no Bionic) y Ollama, ambas a través del adaptador Ciselor. No se menciona soporte para vLLM, llama.cpp directo ni TGI.
- Latencia y throughput: no medidos según la model card.
- Sistema operativo: Windows 10/11 de 64 bits o Linux de 64 bits reciente (Intel o AMD). No hay versión para macOS.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría, y el objeto del repositorio es un adaptador de compatibilidad más que un modelo con benchmarks propios. El modelo subyacente (Olala v1.0 mini 7A1B de OVHcloud) podría compararse con otros modelos de ~7B en formato GGUF, pero no se dispone de datos de rendimiento para establecer una comparación rigurosa.

## Limitaciones y advertencias

- Solo texto: no soporta herramientas, function calling ni archivos adjuntos.
- Solo Windows y Linux; no hay versión para macOS.
- Requiere tener instalada la aplicación LM Studio incluso para usar Ollama.
- Las extensiones de LM Studio son una función beta, lo que introduce riesgo de inestabilidad.
- El adaptador es software propietario bajo Ciselor Commercial Licence v1.1; es necesario revisar los términos (en francés, versión autoritativa) antes de cualquier uso comercial.
- El modelo Olala puede afirmar hechos incorrectos; la propia model card recomienda verificar las respuestas.
- El modo de razonamiento consume parte del límite de "Maximum answer length" (3000 por defecto), lo que puede truncar respuestas largas si no se ajusta.
- En Linux, el lanzador y el motor se probaron con un modelo real, pero no conjuntamente con LM Studio u Ollama, por lo que la integración completa en Linux no está validada.
- Windows puede mostrar el aviso "Windows protected your PC" al ejecutar el lanzador por primera vez.
- El adaptador realiza comprobaciones de versión y un conteo de uso (lectura de `config.json`) al arrancar; se pueden desactivar creando un archivo `OFFLINE.txt`, relevante en entornos con requisitos estrictos de privacidad o air-gapped.
- No se han publicado mediciones de latencia ni throughput, lo que dificulta planificar despliegues con requisitos de rendimiento.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/ciselor59/Ciselor-Adapter-for-LM-Studio
- Licencia (francés, autoritativa): https://huggingface.co/ciselor59/Ciselor-Adapter-for-LM-Studio/blob/main/LICENCE.txt
- Modelo Olala 3.7G v4 (Ciselor): https://huggingface.co/ciselor59/Olala-v1.0-mini-7A1B-3.7GB-LM-Studio-Ollama.GGUF
- Modelo Olala Q5_K_M v4 (Ciselor): https://huggingface.co/ciselor59/Olala-v1.0-mini-7A1B-Q5_K_M-v4-LM-Studio-Ollama.GGUF
- Modelos oficiales Olala (OVHcloud): https://huggingface.co/OVHaiLLM/Olala-v1.0-mini-7A1B-GGUF

# ConwayResearch/woof-textfiller-0.8B-4bit-v2.1

## Resumen

woof-textfiller-0.8B-4bit-v2.1 es un modelo de lenguaje de 752 millones de parámetros desarrollado por ConwayResearch (bajo la marca Loyal AI) y especializado en una tarea muy concreta: generar el texto que debe introducirse en un campo de formulario de un navegador a partir del objetivo del usuario y del contexto de la página. No es un modelo de propósito general, sino un componente de automatización web que devuelve el valor del campo como un objeto JSON de texto.

El modelo se distribuye en dos formatos: una carpeta `mlx/` para Apple Silicon y una carpeta `gguf/` para runtimes GGUF compatibles, lo que facilita su ejecución local en portátiles y equipos de sobremesa sin GPU de datacenter. Su tamaño reducido (0,8B) y su cuantización a 4 bits lo sitúan en la categoría de modelos ligeros orientados a inferencia en el borde, pensados para integrarse en agentes de navegador que rellenan formularios de forma autónoma.

Su relevancia actual radica en la creciente demanda de agentes de navegador capaces de operar interfaces web de forma fiable y con baja latencia. Al estar especializado en el relleno de campos y no en razonamiento general, el modelo puede ejecutarse localmente con requisitos de hardware modestos, lo que reduce costes y evita enviar contexto sensible de la página a servicios externos. La licencia CC BY-NC 4.0 restringe el uso comercial sin acuerdo adicional.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parámetros totales | 752.393.024 (aproximadamente 0,8B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 4 bits (según el nombre del modelo); formatos MLX y GGUF |
| Idiomas soportados | no disponible |
| Licencia | CC BY-NC 4.0 |
| Formato de pesos | safetensors (MLX) y GGUF |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo (tipo de transformer, número de capas, dimensiones de atención, mecanismo de atención, etc.). El nombre del modelo indica una cuantización a 4 bits y los metadatos del Hub confirman un total de 752.393.024 parámetros en los pesos completos, lo que corresponde a un modelo de aproximadamente 0,8B.

Tampoco se han publicado datos sobre el proceso de entrenamiento: número de tokens, composición del dataset, uso de RLHF o DPO, ni innovaciones técnicas como decodificación especulativa o atención lineal. La model card únicamente describe la tarea objetivo (generar el texto de un campo de navegador a partir del objetivo del usuario y el contexto de la página) y el formato de salida (un objeto JSON de texto). No se dispone de información sobre el dataset de entrenamiento ni sobre si el modelo deriva de un modelo base conocido.

## Capacidades

- Generación de texto orientada al relleno de campos de formulario en navegador.
- Interpretación del objetivo del usuario y del contexto de la página para producir el valor del campo.
- Salida estructurada en formato JSON de texto, lo que facilita su integración en pipelines de automatización.
- Integración con runtimes locales de MLX (Apple Silicon) y GGUF.
- Soporte de conversación según los tags del Hub (`conversational`), aunque no se detallan capacidades multi-turno.
- No se documentan capacidades de razonamiento general, código, matemáticas, visión, audio, tool calling ni agentes multi-paso más allá de la tarea específica de relleno de campos.

## Casos de uso

- Relleno automático de formularios web: el modelo recibe el objetivo del usuario, el campo seleccionado y el contexto de la página, y devuelve el valor a introducir en JSON; es adecuado porque su tarea está acotada y su salida estructurada simplifica la integración con el agente de navegador.
- Agentes de navegador en local: al ejecutarse en MLX o GGUF, puede desplegarse en un portátil Apple Silicon o en un equipo con CPU, evitando enviar el contexto de la página (que puede contener datos personales) a servicios externos.
- Automatización de pruebas de interfaz: puede generar valores de entrada realistas para campos de formulario en suites de test end-to-end, reduciendo el trabajo manual de definir datos de prueba.
- Asistentes de accesibilidad: un agente que ayuda a usuarios con dificultades motoras a completar formularios puede usar el modelo para proponer el contenido de cada campo a partir del objetivo declarado por el usuario.
- Extracción y normalización de datos en formularios: dado un contexto de página y un objetivo, el modelo puede producir el valor en el formato esperado por el campo, útil en procesos de migración o carga masiva de datos.
- Prototipado de agentes de automatización web: por su tamaño reducido y su licencia no comercial, es adecuado para investigación y prototipos en entornos académicos o de evaluación interna antes de escalar a un modelo mayor.
- Relleno de formularios en entornos con recursos limitados: su cuantización a 4 bits y su tamaño de 0,8B permiten ejecutarlo en hardware modesto, lo que lo hace viable en dispositivos de borde o en contenedores con poca memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 752 millones de parámetros en cuantización de 4 bits, el peso del modelo ronda los 0,4-0,5 GB, por lo que la inferencia cabe holgadamente en menos de 1-2 GB de memoria.
- GPU recomendadas: no se especifican; el formato MLX está pensado para Apple Silicon (series M1, M2, M3, M4) y el formato GGUF para CPU o GPU con runtimes compatibles.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con al menos 2 GB de VRAM, aunque no se han publicado requisitos oficiales.
- Opciones de despliegue: MLX (Apple Silicon) y runtimes GGUF compatibles (por ejemplo, llama.cpp u Ollama, aunque no se confirman explícitamente en la model card).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El modelo es una especialización de nicho (relleno de campos de navegador) y no se han publicado comparativas con alternativas de la misma categoría.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| woof-textfiller-0.8B-4bit-v2.1 | 752.393.024 | no disponible | no disponible | CC BY-NC 4.0 | Hugging Face (MLX y GGUF) |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia CC BY-NC 4.0: el uso comercial requiere una licencia separada (contacto indicado en la model card: license@conway.tech). Los componentes upstream mantienen sus licencias originales (LICENSE-APACHE).
- Tarea muy acotada: el modelo está especializado en generar el valor de un campo de navegador; no debe esperarse razonamiento general, código ni matemáticas.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad ni de tasa de alucinación; en una tarea de relleno de campos, un valor incorrecto puede tener consecuencias directas en formularios reales.
- Idiomas soportados no disponibles: se desconoce si el modelo funciona correctamente en castellano u otros idiomas distintos del inglés.
- Longitud de contexto no disponible: no se puede garantizar el manejo de páginas con contextos extensos.
- Sesgos conocidos: no se han documentado.
- Caveat para producción: la licencia no comercial y la ausencia de benchmarks y de documentación de arquitectura y entrenamiento hacen recomendable evaluar el modelo en el caso de uso concreto antes de integrarlo en un flujo productivo.

## Enlaces

- Hugging Face: https://huggingface.co/ConwayResearch/woof-textfiller-0.8B-4bit-v2.1
- Loyal AI: https://loyal.ai/
- Contacto de licencias comerciales: license@conway.tech

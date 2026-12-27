# MaxMillion404/MaxGPT-web

## Resumen

MaxGPT-web es un repositorio de pesos cuantizados a 6 bits de dos modelos de lenguaje desarrollados desde cero por MaxMillion404 (Maxwell Brohm): MaxGPT-Ultra (1,09B parámetros) y MaxGPT-3 (235M parámetros). Su propósito específico es servir los archivos que carga el chat de maxwellbrohm.com para ejecutar inferencia en el navegador mediante WebGPU, aprovechando la GPU del propio visitante sin enviar datos a ningún servidor.

Usa un esquema de cuantización por bloques de 32 pesos con una escala de 16 bits por bloque. Según la model card, en cinco pruebas de 1.000 preguntas cada una, el Ultra cuantizado a 6 bits obtiene 58,96 frente a 58,94 del modelo completo, lo que indica una degradación prácticamente nula en esas pruebas.

Es relevante por su enfoque de privacidad por diseño (inferencia 100% local en el cliente) y por incluir dos clasificadores ligeros de seguridad (`judge-ultra` y `judge-maxgpt-3`) que leen los estados internos de los modelos. Importante: estos archivos usan el formato propietario del motor del sitio y no son cargables con `transformers`, llama.cpp ni MLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (desarrollado from-scratch; detalles internos no disponibles) |
| Parametros totales | 1,09B (MaxGPT-Ultra); 235M (MaxGPT-3) |
| Parametros activos | no disponible (no consta como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits por bloque de 32 pesos con una escala de 16 bits por bloque |
| Idiomas soportados | Ingles (tag `en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | Formato propietario del motor web de maxwellbrohm.com (no compatible con `transformers`, llama.cpp ni MLX) |
| Tamano del repo | 1,1 GB |
| Ultratamano en disco | ultra-q6: 892 MB; maxgpt-3-q6: 192 MB; judge-ultra: 6 MB; judge-maxgpt-3: 11 MB |
| Modo de ejecucion | WebGPU en el navegador del cliente |
| Verificacion de integridad | `manifest.json` con checksums por archivo, validados por el sitio |

## Arquitectura y entrenamiento

Both models son transformers entrenados desde cero (etiqueta `from-scratch`) por Maxwell Brohm. De la model card no se deduce información sobre composición del dataset, número de tokens, técnicas de alineación (RLHF/DPO) ni detalles de capas o atención.

Lo destacable en esta publicación es el proceso de cuantización: pesos redondeados en bloques de 32 con una única escala de 16 bits por bloque, lo que permite reducir el tamaño (892 MB para el Ultra, 192 MB para MaxGPT-3) manteniendo prácticamente intacta la puntuación en las cinco pruebas de evaluación citadas (58,96 cuantizado vs. 58,94 completo). Además, los modelos de seguridad `judge-ultra` y `judge-maxgpt-3` leen los estados internos de los modelos principales para decidir si muestran una tarjeta de ayuda ante mensajes de personas en riesgo.

## Capacidades

- Generación de texto conversacional en inglés.
- Ejecución local en navegador mediante WebGPU (privacidad: nada de lo que escribe el usuario sale del dispositivo).
- Dos variantes por tamaño: Ultra (1,09B) para máquinas más capaces y MaxGPT-3 (235M) para móviles y equipos limitados.
- Clasificación de seguridad basada en estados internos mediante los módulos `judge`: detección de mensajes de personas en crisis para mostrar una tarjeta de ayuda.
- Tool calling, function calling, agentes y razonamiento multi-paso: no disponibles.
- Capacidades multilingües: limitadas al inglés.
- Vision o audio: no disponible.
- Modo "thinking" o etiquetas think: no disponible.

## Casos de uso

- Chat web embebido con privacidad total: integrar el modelo en una página web para que las conversaciones se procesen íntegramente en la GPU del visitante mediante WebGPU, sin enviar prompts a un servidor; adecuado para contenidos sensibles donde la confidencialidad es un requisito.
- Asistente ligero en móviles: MaxGPT-3 cuantizado pesa 192 MB, lo que permite ofrecer un asistente conversacional en dispositivos con recursos limitados sin depender de la nube.
- Demostraciones técnicas de LLM sin backend: útil en tutoriales y páginas de portfolio donde se quiere mostrar un modelo funcional sin costes de infraestructura.
- Aplicaciones con requisito GDPR de minimización de datos: al no transmitirse datos a terceros, simplifica el cumplimiento normativo en aplicaciones de chat para usuarios europeos.
- Filtrado de seguridad en clientes web: el módulo `judge` puede servir de capa de detección de mensajes de crisis antes de dar respuesta, mostrando una tarjeta de ayuda cuando corresponde.
- Experimentación educativa: el código fuente está en GitHub y el entrenamiento es from-scratch, lo que lo hace útil como caso de estudio para aprender el pipeline completo de un LLM (entrenamiento, cuantización, despliegue web).
- Prototipado rápido sin instalar infraestructura: para desarrolladores que quieran validar una idea conversacional sin montar un servidor de inferencia.

## Benchmarks y rendimiento

| Prueba | MaxGPT-Ultra (6 bits) | MaxGPT-Ultra (full) |
|---|---|---|
| Cinco pruebas de lenguaje, 1.000 preguntas cada una (media) | 58,96 | 58,94 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Tamaño en disco: 892 MB (Ultra q6), 192 MB (MaxGPT-3 q6), 6 MB y 11 MB los módulos judge.
- VRAM estimada para inferencia: no disponible de forma explícita en la model card; por tamaño de pesos, el modelo Ultra requiere del orden de 1 GB y MaxGPT-3 del orden de 200-300 MB, pero no hay cifras publicadas.
- GPU recomendadas: no especificadas. Al ejecutarse con WebGPU, depende del navegador y de la GPU del cliente; funciona tanto en GPUs dedicadas modernas como en GPUs integradas o chips móviles compatibles con WebGPU.
- Cabe en consumer GPU: sí, en principio cualquier GPU con soporte WebGPU; para móviles se recomienda la variante MaxGPT-3.
- Opciones de despliegue: motor web propio del sitio maxwellbrohm.com basado en WebGPU. No es compatible con vLLM, llama.cpp, Ollama ni TGI; para ejecución local en escritorio hay que usar las versiones completas (MaxGPT-Ultra y MaxGPT-3).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Ejecución | Notas |
|---|---|---|---|---|---|
| MaxGPT-web (Ultra q6) | 1,09B | no disponible | Apache-2.0 | WebGPU en navegador | Cuantizado 6 bits; formato propietario |
| MaxGPT-web (MaxGPT-3 q6) | 235M | no disponible | Apache-2.0 | WebGPU en navegador | Variante para móviles |
| Modelos comparables (p. ej. TinyLlama, Qwen2.5-0.5B o SmolLM) | 0,5-1,1B | 2K-32K (según modelo) | Según modelo | transformers, llama.cpp, Ollama, WebLLM | No hay datos de comparación en la información disponible |

No se han publicado comparativas directas con otros modelos en la información disponible; solo se conoce la referencia interna entre el modelo completo y su versión cuantizada.

## Limitaciones y advertencias

- Los propios autores reconocen que "ambos modelos son pequeños": cometen errores factuales y tienden a repetirse en conversaciones largas.
- El filtro de seguridad tiene falsos negativos: en la última prueba no vista con 220 mensajes escritos como personas en crisis, 6 mensajes recibieron respuesta de cada modelo en lugar de la tarjeta de ayuda. Las reglas añadidas después solo se han comprobado con los mismos mensajes. No es un producto de seguridad.
- Sesgos conocidos: no disponibles explícitamente, aunque al estar entrenados en inglés y ser pequeños, el sesgo potencial es considerable.
- Riesgo de alucinación: elevado por el tamaño reducido de los modelos.
- Limitaciones de idioma: solo inglés; no se garantiza comportamiento correcto en castellano.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el formato de pesos es propietario y está vinculado al motor del sitio web.
- Advertencia clave para producción: estos archivos no se pueden cargar con `transformers`, llama.cpp ni MLX; cualquier uso fuera del sitio web requiere las versiones completas.
- Al ejecutarse en la GPU del visitante, el rendimiento depende de la compatibilidad y recursos del navegador del usuario; no hay garantías de latencia homogénea.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/MaxMillion404/MaxGPT-web
- Modelo base (MaxGPT-Ultra): https://huggingface.co/MaxMillion404/MaxGPT-Ultra
- Modelo base (MaxGPT-3): https://huggingface.co/MaxMillion404/MaxGPT-3
- Sitio de demostración: https://maxwellbrohm.com
- Código en GitHub: https://github.com/MaxwellBrohm/MaxGPT

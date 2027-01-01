# IndusValleySystems/blurrr-medium

## Resumen

blurrr-medium es un modelo experimental de investigación para la redacción local de datos personales (PII) en texto, desarrollado por IndusValleySystems. Se distribuye como un paquete de 1,11 MB de pesos aprendidos acompañado de un runner de inferencia en JavaScript (Node.js 20+ o navegador), lo que lo orienta a la detección y enmascarado de secretos y datos sensibles directamente en el cliente sin depender de servicios externos.

El modelo está etiquetado para tareas de detección de PII y redacción, con soporte declarado de inglés y alemán, y licencia Apache 2.0. Su relevancia actual radica en la creciente demanda de procesamiento de datos sensibles en local (privacidad por diseño, cumplimiento de RGPD) con un coste de integración mínimo: un único módulo JavaScript que devuelve rangos en UTF-16 sobre el texto de entrada.

No se dispone de información pública sobre arquitectura interna, número de parámetros, contexto, tokenizador ni datos de entrenamiento en la documentación proporcionada; la model card remite a `MODEL-CARDS.md` y `NOTICE.md` y al repositorio de producto (actualmente privado).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible (pesos totales del paquete: 1,11 MB) |
| Parametros activos | no aplica (no se informa de MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en), alemán (de) |
| Licencia | Apache 2.0 |
| Formato de pesos | paquete JavaScript con pesos aprendidos (no se indican safetensors ni GGUF) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura del modelo (transformer, SSM, híbrida u otra), el número de parámetros, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO. Únicamente se indica que contiene 1,11 MB de pesos aprendidos y que se distribuye junto a un runner de inferencia en JavaScript.

La interfaz expuesta es una función `load()` que devuelve un detector invocable sobre cadenas de texto y que produce rangos en UTF-16, lo que sugiere una tarea de etiquetado por spans (detección de fragmentos a redactar) en lugar de generación libre. No hay información sobre datos de entrenamiento, metodología o innovaciones técnicas.

## Capacidades

- Detección de información personal identificable (PII) en texto, según los tags del repositorio.
- Redacción o enmascarado de fragmentos detectados, devolviendo rangos en UTF-16 sobre el texto de entrada.
- Ejecución local en JavaScript: soporte de Node.js 20+ y uso en navegador sirviendo los ficheros localmente.
- Soporte declarado de inglés y alemán.
- Uso orientado a evaluación con datos ficticios; no se documentan capacidades de generación, razonamiento, tool calling, agentes, visión ni audio.
- No se documenta ninguna capacidad adicional (modo razonamiento, visión, audio, etc.).

## Casos de uso

- Redacción de secretos en formularios web en el cliente: el detector puede ejecutarse en el navegador antes de enviar cualquier texto a un servidor, evitando que contraseñas, correos o identificadores salgan del dispositivo.
- Filtrado previo en aplicaciones de mensajería o atención al cliente: se pueden enmascarar datos personales de los mensajes del usuario en local antes de registrarlos o enviarlos a un backend o a un modelo de lenguaje.
- Anonimización de registros y trazas de aplicación: integrado en un pipeline en Node.js, permite localizar y redactar credenciales o PII en logs antes de almacenarlos o exportarlos a un sistema de observabilidad.
- Cumplimiento normativo por diseño (RGPD): al procesarse localmente y sin llamadas a servicios externos, el modelo encaja en flujos donde se requiere minimizar la transferencia de datos personales a terceros.
- Prototipado de investigación en redacción de texto: el paquete mínimo (1,11 MB) y el runner en JavaScript permiten reproducir experimentos de detección de PII con datos ficticios en entornos sin GPU.
- Enmascarado de ejemplos en herramientas de anotación o documentación técnica: redactar automáticamente correos, contraseñas o identificadores en ejemplos de código y manuales antes de publicarlos.
- Extensiones de navegador o editores web locales: la capacidad de servir los ficheros localmente facilita integrar la redacción en clientes web sin backend.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Al tratarse de un paquete de 1,11 MB con runner en JavaScript, la inferencia es viable en CPU sin GPU.
- VRAM estimada para inferencia: 0 (no requiere GPU).
- GPU recomendadas: no aplica; no se documenta aceleración por GPU.
- Cabe en cualquier equipo con Node.js 20+ o en un navegador moderno; no requiere GPU de consumo.
- Opciones de despliegue: ejecución con Node.js 20+ o servidor local de ficheros para uso en navegador; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información pública sobre modelos comparables en la documentación proporcionada, ni de datos de rendimiento de blurrr-medium para establecer una comparación cuantitativa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| blurrr-medium | no disponible (peso 1,11 MB) | no disponible | no disponible | Apache 2.0 | Hugging Face, repo GitHub privado |
| Alternativas PII/redacción | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un modelo experimental de investigación y puede pasar por alto secretos o enmascarar texto público, tal como advierte su propia model card.
- No se documentan sesgos conocidos, pero no hay información sobre el dataset de entrenamiento que permita evaluarlos.
- Riesgo de alucinación: al ser una tarea de detección por spans no se informa sobre generación libre; no obstante, los falsos positivos (enmascarar texto público) y falsos negativos (omitir secretos) están explícitamente reconocidos por el autor.
- Limitaciones de idioma: solo se declarada soporte de inglés y alemán; el rendimiento en otros idiomas, incluido el español, no está documentado.
- Limitaciones de contexto: no disponible.
- Licencia Apache 2.0: permite uso comercial con atribución y conservación de avisos; consúltese `NOTICE.md` para la atribución requerida.
- El repositorio de producto en GitHub está actualmente privado, lo que limita la auditabilidad y la trazabilidad del paquete.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta: no hay evidencia pública de uso ni validación independiente.
- Se recomienda usar datos ficticios para la evaluación y no confiar en el detector como única barrera de privacidad en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IndusValleySystems/blurrr-medium
- Repositorio de producto en GitHub (actualmente privado): https://github.com/alankritsharma/blurrr
- Documentación referenciada en la model card: `MODEL-CARDS.md` y `NOTICE.md` (en el propio repositorio de Hugging Face)

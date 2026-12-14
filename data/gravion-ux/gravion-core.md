# gravion-ux/gravion-core

## Resumen

Gravion Core es un modelo de lenguaje de muy pequeno tamano (10.586.543 parametros) publicado por el usuario gravion-ux (Priyanshu Kumar Thakur) como parte de la plataforma "Gravion AI", que el autor describe como un ecosistema modular de 19 modelos propios. El modelo se presenta como el componente local integrado en cada despliegue de Gravion y esta disenado para ejecutarse en CPU, sin conexion de red y sin necesidad de clave de API.

Tecnicamente no es un transformer generativo al uso: la model card lo describe como una combinacion de embeddings de n-gramas dispersos y un clasificador lineal softmax directo sobre 779 clases de respuesta, entrenado exclusivamente con un corpus propio de 5.657 ejemplos. Cuando no encuentra una coincidencia entrenada con suficiente confianza, recurre a un respondedor offline deterministico. Es, por tanto, mas proximo a un sistema de recuperacion/clasificacion de respuestas predefinidas que a un modelo de lenguaje general.

Su relevancia es limitada para el publico general de desarrolladores e investigadores: no hay benchmarks publicados, no se declaran idiomas soportados y el volumen de descargas y likes es cero en el momento de la consulta. Puede resultar de interes unicamente como ejemplo de arquitectura ligera de clasificacion para asistentes de soporte embebidos y offline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Embeddings de n-gramas dispersos + clasificador lineal softmax directo (no transformer) |
| Parametros totales | 10.586.543 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 |
| Tipos de cuantizacion | Pesos almacenados en formato cuantizado (tipo concreto no disponible) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento

La model card describe una arquitectura no generativa basada en dos componentes: una capa de embeddings de n-gramas dispersos y un clasificador lineal softmax directo. El recuento de 10.586.543 parametros corresponde a los pesos cuantizados almacenados. El modelo mapea la entrada a una de 779 clases de respuesta predefinidas; si la confianza de la clase ganadora no supera un umbral (no especificado), se activa un respondedor offline deterministico como respaldo.

El entrenamiento se realizo unicamente con el corpus interno de Gravion, compuesto por 5.657 ejemplos. No se documenta el numero de tokens, la composicion del dataset, el uso de RLHF/DPO ni ninguna innovacion tecnica adicional. No hay informacion sobre tokenizador, metodos de decodificacion ni tecnicas de atencion, dado que el modelo no emplea mecanismos de atencion.

## Capacidades

- Clasificacion de entrada en 779 clases de respuesta para tareas de chat y soporte.
- Generacion de respuestas limitada a las respuestas asociadas a las clases entrenadas (no hay generacion libre de texto).
- Respaldo deterministico offline cuando no hay coincidencia fiable.
- Ejecucion local en CPU, sin red y sin clave de API.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingue.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Asistente de soporte de primera linea embebido: el modelo puede clasificar consultas frecuentes de usuarios en una de sus 779 clases y devolver la respuesta predefinida correspondiente, sin latencia de red y sin coste de API.
- Despliegue en dispositivos sin conectividad: al ejecutarse en CPU y de forma totalmente offline, encaja en entornos aislados (kioscos, terminales punto de venta, equipos industriales) donde no se permite trafico externo.
- Enrutamiento de tickets: puede usarse como clasificador previo que etiqueta la consulta entrante y la deriva al departamento o al flujo adecuado antes de invocar un modelo mayor.
- Filtro de respuestas canonicas: para preguntas cuya respuesta esta estrictamente regulada, el respaldo deterministico garantiza una salida controlada y reproducible.
- Prototipado rapido de asistentes conversacionales: sirve como esqueleto para validar flujos de soporte antes de integrar un LLM generativo de mayor tamano.
- Componente de respaldo en sistemas hibridos: si el servicio principal no esta disponible, Gravion Core puede mantener respuestas basicas con un consumo de recursos minimo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; con 10,6 millones de parametros, en precision de 8 bits ocupa aproximadamente 11 MB de pesos, mas las estructuras de embeddings de n-gramas.
- GPU recomendadas: no requiere GPU; esta disenado para CPU.
- Cabe en cualquier GPU de consumo e incluso en entornos sin GPU.
- Opciones de despliegue: ejecucion local en CPU segun la model card; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria y tamano con datos verificables.

## Limitaciones y advertencias

- No es un modelo generativo: sus respuestas estan restringidas a las 779 clases entrenadas y al respondedor de respaldo; no puede producir texto libre.
- El corpus de entrenamiento es muy reducido (5.657 ejemplos), lo que limita severamente la cobertura y generalizacion.
- No se declaran idiomas soportados; el rendimiento fuera del idioma o idiomas del corpus interno es incierto.
- Riesgo de clasificacion incorrecta cuando la entrada se aleja de los patrones de entrenamiento; el umbral de confianza no se documenta.
- No hay benchmarks ni evaluaciones independientes publicadas.
- Aunque la licencia MIT permite uso comercial, el autor remite el acceso completo a la API de Gravion AI; conviene revisar los terminos del servicio asociado.
- Proyecto con cero descargas y cero likes en el momento de la consulta; no hay evidencia de mantenimiento o comunidad.
- La model card no detalla el formato de pesos ni el procedimiento de carga, lo que dificulta la reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gravion-ux/gravion-core
- Listado principal de Gravion AI: https://huggingface.co/gravion-ux/gravion-ai

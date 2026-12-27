# ggufvault/gemma-4-12B-it-abliterated-uncensored-i1-GGUF

## Resumen

Repositorio de cuantizacion GGUF del modelo `OpenYourMind/gemma-4-12B-it-abliterated-uncensored`, publicado por el usuario ggufvault. El modelo tiene 11.907.350.576 parametros y se distribuye en un repositorio de 21,3 GB con pesos en formato GGUF de tipo `i1` generados mediante imatrix, pensados para inferencia conversacional de texto.

El objetivo de este repositorio es ofrecer una version cuantizada y lista para ejecutar de un derivado abliterated (realineado) del modelo base Gemma 4 de 12B en su variante instruct. Los tag `endpoints_compatible` y `conversational` indican compatibilidad con endpoints de inferencia conversacional. Se publica bajo licencia apache-2.0, con 1.824 descargas registradas en el momento de consultar la ficha.

La relevancia practica de este repo radica en que permite desplegar un modelo de 12B en GPU de consumo mediante cuantizacion, evitando depender de los pesos completos del modelo base. La informacion disponible sobre arquitectura interna, datos de entrenamiento y benchmarks es muy escasa, por lo que esta ficha se limita a los datos verificables de los metadatos del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (transformer derivado de Gemma 4, segun nombre del repo) |
| Parametros totales | 11.907.350.576 |
| Parametros activos | no aplica (no hay indicios de arquitectura MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF `i1` con imatrix (niveles de bits concretos no disponibles) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors no disponibles en este repo) |

## Arquitectura y entrenamiento

No se dispone de informacion tecnica detallada en la model card ni en los metadatos del Hub sobre el tipo exacto de atencion, numero de capas ni esquema de cabeceo. Por el ID del modelo y el campo de parametros de pesos completos (11.907.350.576), se trata de un modelo denso de aproximadamente 12B parametros derivado del linaje Gemma 4 en version instruct.

El nombre indica dos intervenciones sobre el modelo base: `abliterated` (realineado, normalmente mediante una tecnica de supresion de direcciones de rechazo aplicada a los pesos) y `uncensored`. No hay informacion en la model card sobre el proceso de cuantizacion, el dataset de calibracion imatrix, la composicion de los datos de entrenamiento originales, ni si el modelo base se entreno con RLHF o DPO. Tampoco se especifican innovaciones tecnicas como decodificacion especulativa, atencion lineal u otras.

## Capacidades

- Generacion de texto conversacional en un solo turno o multi-turno (tag `conversational`).
- Modelo de tipo instruct: se asume seguimiento de instrucciones, aunque no hay evaluaciones publicadas en el repo que lo confirmen.
- Compatibilidad con endpoints de inferencia (tag `endpoints_compatible`).
- Ejecucion local mediante librerias compatibles con GGUF (llama.cpp, Ollama y similares), aunque no se documenta explicitamente en la model card.
- Capacidades de razonamiento, codigo, matematicas, vision, tool calling, function calling, agentes o modo thinking: no disponibles en la informacion proporcionada.
- Idiomas: no disponibles.

## Casos de uso

- Despliegue local en GPU de consumo: gracias a la cuantizacion GGUF con imatrix, el modelo puede ejecutarse en tarjetas de 12 a 24 GB de VRAM usando llama.cpp u Ollama, sin requerir los pesos completos en BF16.
- Prototipado de chatbots conversacionales: el tag `conversational` y el origen instruct permiten integrar el modelo en interfaces de chat multi-turno para pruebas internas.
- Integracion con endpoints compatibles: la etiqueta `endpoints_compatible` sugiere que puede servirse detras de endpoints de inferencia que acepten modelos desplegables con GGUF, lo que simplifica pruebas de concepto en nube.
- Evaluacion de politicas de contenido: al ser una variante `abliterated-uncensored`, el modelo sirve para comparar como cambian las respuestas frente al Gemma 4 instruct original en tareas sensibles, aunque con las advertencias legales y eticas del caso.
- Inferencia en entornos sin GPU de gran capacidad: la cuantizacion a partir de 21,3 GB permite correr el modelo en CPU con llama.cpp, util en entornos de investigacion con recursos limitados.
- Experimentacion academica sobre metodologias de abliteration: el repositorio permite reproducir sesiones de investigacion sobre realineado de modelos sin partir de los pesos sin cuantizar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 21,3 GB en su conjunto (incluyendo probablemente todos los ficheros y cuantizaciones). Para una cuantizacion i1 de 12B, se espera un uso de VRAM en el rango de 6 a 12 GB segun el nivel de bits exacto, pero no se documenta en el repo.
- GPU recomendadas: no se especifican en la model card. Por tamano, son razonables tarjetas de 12 a 24 GB (RTX 3060 12 GB, RTX 4070 Ti, RTX 4090, A10, L4). Para despliegue profesional en mayores lotes: A100 40/80 GB o H100.
- Encaje en GPU de consumo: si, siempre que la cuantizacion elegida quepa en la VRAM disponible; con 24 GB (RTX 3090/4090) se puede usar sin problemas una cuantizacion de 12B.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF. No hay documentacion en la model card sobre vLLM, TGI u otros.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| ggufvault/gemma-4-12B-it-abliterated-uncensored-i1-GGUF | 11,9B | no disponible | apache-2.0 | Cuantizacion GGUF i1 imatrix, abliterated/uncensored |
| OpenYourMind/gemma-4-12B-it-abliterated-uncensored | aproximadamente 12B | no disponible | no disponible | Modelo base del que deriva este repo |
| Gemma 4 12B instruct original (no accesible en la info) | aproximadamente 12B | no disponible | no disponible | Version instruct sin realineado ni cuantizacion en el Hub |

No se dispone de datos objetivos de rendimiento para comparar modelos; la comparativa se limita a tamano y licencia.

## Limitaciones y advertencias

- La variante `abliterated-uncensored` elimina o reduce los mecanismos de rechazo del modelo base: es probable que genere contenido no filtrado en temas sensibles y puede infringir politicas de uso aceptable. El uso en produccion orientada al publico requiere moderacion adicional.
- Riesgo de alucinacion: no hay evaluaciones publicadas; cualquier uso en tareas de facto (codigo, matematicas, datos) debe validarse.
- La licencia declarada en el repo es apache-2.0, pero debe verificarse que el modelo base Gemma 4 y el modelo intermedio `OpenYourMind/gemma-4-12B-it-abliterated-uncensored` no impongan condiciones adicionales; los terminos de Gemma suelen incluir restricciones de uso.
- No se informa de idiomas soportados: se recomienda asumir ingles como idioma principal y validar el comportamiento en castellano.
- No se documenta longitud de contexto; si se necesita una ventana larga, conviene consultar la model card del modelo base.
- El repositorio tiene 0 likes, lo que indica poca validacion comunitaria; usar con precaucion en produccion.
- Los pesos estan en formato GGUF: no se pueden cargar directamente con `transformers` en GPU sin un motor compatible, pese a que el campo `library` sea `transformers`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/gemma-4-12B-it-abliterated-uncensored-i1-GGUF
- Modelo base referenciado: https://huggingface.co/OpenYourMind/gemma-4-12B-it-abliterated-uncensored

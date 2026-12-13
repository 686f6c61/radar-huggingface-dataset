# mecha-ml/Qareen-v0.1

## Resumen

Qareen v0.1 es un modelo de lenguaje bilingue (arabe y ingles) disenado por MechaML Team para inferencia local en dispositivos con recursos limitados, como wearables, dispositivos inteligentes y CPUs convencionales. Se distribuye a traves de la libreria propia `mechaml`, un motor nativo en C++20 que no requiere GPU ni PyTorch, y utiliza un formato de cuantizacion propietario de 4 bits logaritmica con extension `.qrn`.

El modelo se posiciona como una alternativa de borde (edge AI) frente a los LLM convencionales que dependen de aceleracion por GPU. Su propuesta de valor se centra en el rendimiento en CPU (aproximadamente 17-20 tokens por segundo en un portatil) y en el soporte nativo del arabe, incluido el dialecto egipcio, junto con el ingles.

La version es una v0.1 temprana, con un repositorio de 0,7 GB y licencia MIT. La model card no especifica parametros, arquitectura ni longitud de contexto, por lo que la mayoria de las especificaciones tecnicas quedan como no disponibles en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits logaritmica (formato propietario `.qrn`) |
| Idiomas soportados | arabe (incluido dialecto egipcio) e ingles |
| Licencia | MIT |
| Formato de pesos | `.qrn` (cuantizacion propietaria de 4 bits); no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo (transformer, MoE, SSM u otra), ni el numero de parametros, ni la composicion del dataset de entrenamiento, ni si se aplicaron tecnicas de alineacion como RLHF o DPO. Lo unico verificable es que la inferencia se ejecuta mediante el motor `mechaml`, escrito en C++20, que implementa mapeo de memoria sin copia (zero-copy memory mapping) y aceleracion por hardware en CPU.

La innovacion tecnica destacable es el esquema de cuantizacion de 4 bits logaritmica en formato `.qrn`, que permite reducir el tamano del modelo (repositorio de 0,7 GB) y ejecutarlo sin dependencias de PyTorch ni CUDA. No se dispone de informacion sobre el numero de tokens de entrenamiento ni sobre la procedencia de los datos.

## Capacidades

- Generacion de texto conversacional en arabe, arabe egipcio e ingles.
- Comprension y generacion bilingue en el mismo modelo, sin necesidad de modelos separados por idioma.
- Inferencia en CPU sin GPU, sin PyTorch y sin dependencias de CUDA.
- Interfaz de chat mediante API de Python (`mechaml.from_pretrained` y `model.chat`).
- Interfaz web integrada basada en Gradio (`mechaml ui --repo ...`).
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.
- No se documenta una etiqueta think ni un modo de pensamiento explicito.

## Casos de uso

- Asistentes conversacionales en dispositivos de borde: el modelo puede ejecutarse en wearables o dispositivos inteligentes con CPU de bajo consumo, sin GPU ni conexion a la nube, lo que encaja con su diseno para recursos limitados.
- Atencion al cliente en arabe e ingles: util para entornos donde se necesita atender a usuarios araboparlantes (incluido dialecto egipcio) con despliegue local y coste de infraestructura reducido.
- Traduccion y asistencia bilingue en movilidad: aplicaciones de traduccion o asistencia en conversaciones entre arabe e ingles que deban funcionar offline en un portatil o dispositivo empotrado.
- Prototipado rapido de productos de IA en CPU: gracias a la instalacion via `pip install mechaml` y a la UI Gradio integrada, permite validar ideas sin aprovisionar GPU.
- Procesamiento de texto en entornos con restricciones de privacidad: al ejecutarse localmente, los datos no salen del dispositivo, lo que resulta adecuado para contextos donde la nube no es aceptable.
- Educacion y demostraciones: el bajo requisito de hardware y la licencia MIT facilitan su uso en talleres, cursos y entornos academicos con equipos convencionales.
- Automatizacion de tareas de texto en dispositivos empotrados: generacion de respuestas o resumenes en sistemas con CPU y memoria limitadas, aprovechando el formato `.qrn` de 4 bits.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica cifra de rendimiento aportada por el autor es la velocidad de inferencia: aproximadamente 17-20 tokens por segundo en la CPU de un portatil.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo esta disenado para ejecutarse en CPU sin GPU.
- GPU recomendadas: no se requiere GPU; no se documenta soporte de aceleracion por GPU.
- Compatibilidad con GPU de consumo: no disponible (el foco es CPU).
- Tamano en disco del repositorio: 0,7 GB, coherente con cuantizacion de 4 bits.
- Opciones de despliegue: motor `mechaml` (C++20) via `pip install mechaml`; UI Gradio con `pip install "mechaml[ui]"`; comando `mechaml ui --repo mecha-ml/Qareen-v0.1`.
- No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Throughput estimado: aproximadamente 17-20 tokens por segundo en CPU de portatil segun el autor. No se proporciona latencia ni consumo de memoria RAM.

## Comparativa con modelos similares

No se dispone de datos suficientes (parametros, contexto, benchmarks) para establecer una comparativa rigurosa con alternativas de la misma categoria. Se indica como no disponible.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qareen v0.1 | no disponible | no disponible | MIT | `.qrn` (4 bits) | Bilingue arabe/ingles, inferencia en CPU |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | No disponible en la informacion proporcionada |

## Limitaciones y advertencias

- Version temprana (v0.1): el propio autor advierte de que pueden producirse alucinaciones ocasionales, que se corregiran en futuras versiones.
- Ausencia de datos tecnicos: no se publican parametros, arquitectura, contexto ni composicion del entrenamiento, lo que dificulta evaluar su idoneidad para produccion.
- Sesgos conocidos: no documentados; al no detallarse el dataset de entrenamiento, no es posible evaluar sesgos de genero, religion o dialecto.
- Riesgo de alucinacion: reconocido explicitamente por el autor.
- Limitaciones de contexto e idioma: solo se documentan arabe (incluido egipcio) e ingles; el resto de idiomas no esta soportado o no esta verificado. La longitud de contexto es desconocida.
- Dependencia de un ecosistema propietario: el formato `.qrn` y el motor `mechaml` no son estandar; no hay pesos en safetensors ni GGUF, lo que limita la portabilidad y la integracion con herramientas habituales.
- Licencia MIT: permite uso comercial, pero conviene revisar la pagina de reconocimientos y contribuciones del autor (http://mechaml.com/acknowledgments) por si incluye condiciones adicionales.
- Sin benchmarks publicos: no es posible comparar su calidad de forma objetiva con otros modelos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mecha-ml/Qareen-v0.1
- Reconocimientos, licencia y contribuciones: http://mechaml.com/acknowledgments

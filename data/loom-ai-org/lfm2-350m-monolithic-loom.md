# loom-ai-org/lfm2-350m-monolithic-loom

## Resumen

LFM2-350M (monolithic export) es una reempaquetado del modelo LFM2-350M de Liquid AI, publicado por el usuario `loom-ai-org` bajo el identificador `loom-ai-org/lfm2-350m-monolithic-loom`. No se trata de un modelo nuevo ni de un ajuste fino: la model card indica explicitamente que los pesos son los originales de `LiquidAI/LFM2-350M`, sin modificar, y que lo unico que cambia es el formato de empaquetado. El modelo base es un transformer hibrido conv/attention de 354.484.001 parametros (unos 350 M), disenado por Liquid AI para generacion de texto en ocho idiomas.

La relevancia de esta publicacion no esta en el modelo en si, sino en el formato: se distribuye como un unico GGUF "autodescriptivo" que embebe las topologias del grafo, el tokenizer y el script de driver, producido con `loom-exporter` y ejecutable mediante el runtime `loom-py` (paquete `loom-py-rt` en PyPI) sobre el motor `loom.cpp`. Es, por tanto, una alternativa de despliegue al ecosistema habitual (llama.cpp, vLLM, TGI) que busca simplificar la ejecucion de modelos con arquitecturas no estandar.

El interes practico es limitado pero concreto: quien quiera ejecutar LFM2-350M con el runtime de loom sin convertir pesos por su cuenta puede hacerlo con una sola descarga. La licencia heredada es la LFM Open License v1.0, que conviene revisar antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido convolucion/atencion (LFM2 de Liquid AI) |
| Parametros totales | 354.484.001 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (el repo contiene un unico GGUF monolitico; no se detalla el esquema de cuantizacion) |
| Idiomas soportados | en, ar, zh, fr, de, ja, ko, es |
| Licencia | LFM Open License v1.0 (heredada del modelo base) |
| Formato de pesos | GGUF monolitico autodescriptivo (generado con loom-exporter) |

Datos adicionales: tamano del repositorio 7,1 GB; fichero principal `lfm2-350m-monolithic.gguf`; libreria declarada `loom-py-rt`; 89 descargas y 0 likes en el momento de la consulta; creado el 2026-08-11 y actualizado el 2026-12-01.

## Arquitectura y entrenamiento

El modelo subyacente, LFM2-350M de Liquid AI, emplea una arquitectura hibrida que combina capas convolucionales con capas de atencion, una eleccion de diseno orientada a reducir el coste computacional y de memoria frente a un transformer de atencion completa pura, manteniendo capacidad de modelado de secuencias. El export de loom no altera esa arquitectura: el GGUF monolitico contiene el grafo completo fusionado, de modo que el runtime no necesita reconstruir la topologia a partir de codigo Python.

Sobre el entrenamiento no hay informacion en los materiales proporcionados: no se especifica el numero de tokens, la composicion del dataset, ni si hubo fases de RLHF, DPO o ajuste por instrucciones. La model card del export se limita a declarar que los pesos son identicos a los del modelo base y remite a la ficha original de `LiquidAI/LFM2-350M` para cualquier detalle de entrenamiento. La innovacion tecnica destacable de esta publicacion es de empaquetado, no de modelado: un unico fichero que se describe a si mismo, incluye el tokenizer y el driver, y expone sus argumentos aceptados mediante `model.driver_source`.

## Capacidades

- Generacion de texto conversacional multi-turno mediante `model.text2text.chat(...)`, con gestion interna de ventana, muestreo y ensamblado de la respuesta.
- Generacion en streaming token a token mediante `chat_stream`, adecuada para interfaces interactivas.
- Control explicito de la regla de decodificacion: se puede fijar `temperature=0.0` para decodificacion determinista en lugar de heredar los valores por defecto.
- Soporte multilingue en ocho idiomas: ingles, arabe, chino, frances, aleman, japones, coreano y espanol.
- Acceso de bajo nivel a traves de `model.infer(...)`, que pasa los argumentos directamente al driver embebido en el GGUF, permitiendo ajustar parametros no expuestos por la API de alto nivel.
- Capacidad de introspeccion del driver: `model.driver_source` imprime el codigo del driver con un comentario de cabecera que documenta cada argumento aceptado para este modelo concreto.
- No se documenta en la informacion disponible soporte de tool calling, function calling, razonamiento multi-paso, vision, audio ni modo thinking.

## Casos de uso

- Evaluacion rapida de LFM2-350M sin conversion de pesos: un investigador que quiera probar el modelo base con el runtime de loom puede hacer `pip install "loom-py-rt[hub]>=1.0.0"` y cargar el modelo en una sola linea, sin pasar por scripts de conversion a GGUF propios.
- Prototipado de asistentes conversacionales ligeros: con 350 M de parametros y licencia permisiva con condiciones, el modelo sirve para validar flujos de chat multi-turno antes de escalar a un modelo mayor, usando `chat` con historial de tuplas.
- Generacion de texto en streaming para interfaces de usuario: `chat_stream` devuelve fragmentos a medida que se decodifican, lo que permite construir demos de escritura incremental con latencia percibida baja.
- Experimentacion con decodificacion determinista: fijar `temperature=0.0` facilita pruebas de regresion reproducibles en pipelines de evaluacion, donde la varianza del muestreo complica la comparacion entre ejecuciones.
- Despliegue en entornos con recursos muy limitados: el tamano del modelo (350 M) lo situa en el rango de ejecucion en CPU y en GPU de gama baja, util para pruebas en portatiles o contenedores pequenos, siempre que se acepte el runtime de loom como dependencia.
- Investigacion sobre formatos de empaquetado de modelos: el GGUF monolitico autodescriptivo es un objeto de estudio en si mismo para quien trabaje en portabilidad de grafos y runtimes alternativos; `driver_source` permite inspeccionar exactamente que argumentos acepta la implementacion.
- Traduccion y generacion multilingue de caracter experimental: al cubrir ocho idiomas, sirve para pruebas de calidad preliminares en pares como espanol-ingles o arabe-ingles, aunque sin benchmarks publicados que respalden el rendimiento por idioma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia dimensional, un modelo de 354 M de parametros ocupa aproximadamente 0,7 GB en precision de 16 bits y alrededor de 0,35 GB en cuantizacion de 8 bits; el repositorio declara 7,1 GB de tamano total, cifra que corresponde al conjunto del repo y no necesariamente al peso del fichero GGUF en ejecucion.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano, cualquier GPU consumer con 4 GB o mas de VRAM deberia poder alojarlo en cuantizaciones bajas.
- Cabe en GPU consumer: previsiblemente si, en tarjetas de gama media y baja, aunque no hay confirmacion oficial ni lista de modelos probados.
- Opciones de despliegue: el runtime previsto es `loom-py` (paquete `loom-py-rt`) sobre el motor `loom.cpp`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y dado que el GGUF es un formato propio de loom con grafos embebidos, no debe asumirse que sea cargable por llama.cpp.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Runtime | Disponibilidad |
|---|---|---|---|---|---|
| lfm2-350m-monolithic-loom | 354.484.001 | no disponible | LFM Open License v1.0 | loom-py / loom.cpp | Hugging Face, 89 descargas |
| LiquidAI/LFM2-350M (original) | 350 M (aprox.) | no disponible | LFM Open License v1.0 | transformers y ecosistema estandar | Hugging Face, modelo base |
| Otros modelos de ~350 M de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion relevante es contra el propio modelo base: mismos pesos, misma licencia y mismos idiomas, con la diferencia de que el original se distribuye en safetensors para el ecosistema transformers y este export en un GGUF propietario de loom. La eleccion entre ambos depende exclusivamente del runtime que se quiera usar, no de la calidad del modelo. No se dispone de informacion sobre alternativas de terceros con la que construir una comparativa de rendimiento fiable.

## Limitaciones y advertencias

- Con 350 M de parametros, la capacidad de razonamiento, codigo y matematicas es estructuralmente limitada; no debe esperarse un rendimiento comparable a modelos de miles de millones de parametros.
- No hay benchmarks publicados para este export ni, en la informacion disponible, para el modelo base, por lo que cualquier afirmacion de calidad seria una extrapolacion.
- Riesgo de alucinacion inherente a un modelo de este tamano, especialmente en preguntas factuales y en idiomas distintos del ingles.
- La licencia es la LFM Open License v1.0, marcada como `other`: no es una licencia open source estandar y establece condiciones especificas para uso comercial. Es imprescindible leer el texto completo enlazado desde el modelo base antes de desplegarlo en produccion.
- El formato GGUF es propio de loom.cpp y embebe grafos y driver; no es portable a otros motores sin herramientas de conversion, lo que genera dependencia del ecosistema loom-ai-org.
- El runtime `loom-py` es una dependencia externa con version minima declarada (`>=1.0.0`); la estabilidad de la API a largo plazo no esta garantizada en la informacion disponible.
- El repositorio tiene 89 descargas y 0 likes, lo que indica una validacion comunitaria practicamente nula: no hay evidencia de terceros sobre su correcto funcionamiento en distintas plataformas.
- La longitud de contexto no se documenta en la ficha del export; debe consultarse la model card del modelo base antes de disenar flujos que dependan de ventanas largas.
- La fecha de creacion (2026-08-11) y la de actualizacion (2026-12-01) sugieren un artefacto reciente y potencialmente cambiante.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/loom-ai-org/lfm2-350m-monolithic-loom
- Modelo base: https://huggingface.co/LiquidAI/LFM2-350M
- Licencia LFM Open License v1.0: https://huggingface.co/LiquidAI/LFM2-350M/blob/main/LICENSE
- Repositorio loom.cpp: https://github.com/loom-ai-org/loom.cpp
- Repositorio loom-exporter: https://github.com/loom-ai-org/loom-exporter
- Repositorio y API de loom-py: https://github.com/loom-ai-org/loom-py

Nota: las busquedas web realizadas devolvieron unicamente resultados sobre Loom (la herramienta de grabacion de video de Atlassian) y la marca de ropa Loom, sin relacion con el proyecto loom-ai-org. No se han podido localizar papers, blogs ni demos adicionales sobre este modelo.

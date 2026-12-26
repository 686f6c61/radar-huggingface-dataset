# lagmator22/sarvam-30b-int4-ov

## Resumen

Sarvam-30B INT4 OpenVINO es una conversion no oficial del modelo Sarvam-30B de Sarvam AI al formato OpenVINO IR, con pesos cuantizados en 4 bits. El resultado reduce el tamano de 128,6 GB a 17,8 GB, lo que permite ejecutar un modelo MoE de 30.000 millones de parametros en equipos Intel con GPU integrada y memoria unificada. El autor del repositorio es lagmator22, y el modelo base es sarvamai/sarvam-30b.

La relevancia de esta ficha radica en que es la primera version OpenVINO de un modelo Sarvam publicada en Hugging Face segun el autor (comprobado el 26 de diciembre de 2026). El objetivo declarado es servir de motor de generacion para Sasayaku, un agente de voz para lenguas indias, y permitir inferencia local en CPU y GPU de Intel sin necesidad de GPU dedicada.

Se trata de una conversion en fase temprana: el autor documenta que funciona en un Intel Core Ultra 7 258V con 32 GB de memoria, pero tambien advierte de un problema conocido de repeticiones en conversaciones largas cuya causa aun no se ha determinado. La licencia del modelo base es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (sarvam_moe), con la implementacion de Sarvam AI; detalles internos no disponibles |
| Parametros totales | 30.000 millones (segun el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 asimetrico (INT4_ASYM) con group size 128 para los pesos; embeddings y capa de salida en INT8 |
| Idiomas soportados | en, hi, bn, ta, te, mr, gu, kn, ml, pa, or |
| Licencia | Apache 2.0 |
| Formato de pesos | OpenVINO IR (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo mixture-of-experts (MoE) denominado internamente sarvam_moe y desarrollado por Sarvam AI. Esta version concreta no reentrena el modelo: aplica cuantizacion post-entrenamiento con NNCF en modo INT4_ASYM, con tamano de grupo 128, y mantiene los embeddings y la capa de salida en INT8. No se empleo conjunto de calibracion durante la cuantizacion.

La exportacion se realizo a partir de la revision c4565384b0c451d85d6edc1ec799d960210f97b7 del modelo original. Dado que optimum-intel 2.4.1 no soporta aun la exportacion de sarvam_moe, el autor implemento un exportador personalizado que, sobre un modelo aleatorio diminuto, coincide con el codigo de Sarvam con una precision de aproximadamente 1e-6. La plantilla de chat se modifico en tres puntos para que OpenVINO GenAI 2026.5.1 pudiera procesarla: la funcion tojson se simplifico, una comprobacion endswith se sustituyo por un test in, y la opcion enable_thinking=False inserta etiquetas think vacias al inicio de la respuesta, porque la etiqueta |nothink| por si sola no detenia el razonamiento en las pruebas realizadas. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens utilizados ni si el modelo base paso por fases de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en once idiomas: ingles, hindi, bengali, tamil, telugu, marathi, guyaratí, kannada, malayo, punyabí y oriya.
- Razonamiento con modo "thinking" configurable: puede gestionarse mediante enable_thinking, aunque la version OpenVINO inserta etiquetas think vacias cuando se desactiva.
- Soporte de chat multi-turno mediante plantilla Jinja2 (con las modificaciones mencionadas).
- Tool calling y function calling, con la limitacion de que el motor de plantillas de OpenVINO GenAI escribe las llamadas previas a herramientas en JSON en lugar de en el formato nativo de Sarvam; el autor recomienda renderizar prompts multi-turno con Jinja2.
- Uso previsto en pipelines de agentes de voz: el autor verifico la seleccion correcta de herramientas en 5 de 5 peticiones de estilo hablado en hindi e ingles.
- No se documentan capacidades de vision, audio ni generacion de codigo especifica vista en el modelo.

## Casos de uso

- Agente de voz para lenguas indias: es el caso de uso principal para el que se creo esta conversion (proyecto Sasayaku); anadiendo un ASR y un TTS, el modelo gestiona la comprension y la llamada a herramientas en hindi e ingles en una maquina Intel de 32 GB.
- Asistente local sin GPU dedicada: con 17,8 GB de pesos en INT4, el modelo puede desplegarse en un Intel Core Ultra 7 258V con memoria unificada de 32 GB, algo inviable con los 128,6 GB del modelo original en 16 bits.
- Atencion al cliente multilingue en la nube de Intel: el soporte de once lenguas indias permite atender consultas sin enviar datos a terceros, ejecutando la inferencia en equipos con CPU y GPU integrada.
- Integracion con tool calling en flujos empresariales: el modelo puede invocar funciones para consultar precios, inventario o calendarios, siempre que las llamadas previas se rendericen con Jinja2 y no con el motor de plantillas de OpenVINO.
- Prototipado de aplicaciones de agentes en entornos de desarrollo Intel: el requisito de openvino-genai 2026.5.1 y la ausencia de GPU dedicada facilitan la iteracion con el nodo del desarrollador.
- Investigacion sobre cuantizacion MoE en INT4: el chequeo de calidad documentado (92 de 96 tokens siguientes identicos al original y 96 de 96 coincidencias dentro del top 5) sirve como punto de partida para evaluar la perdida de precision de INT4 en arquitecturas MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar en la informacion disponible. El autor proporciona un chequeo cualitativo de calidad:

| Metrica | Resultado |
|---|---|
| Tamano del repositorio | 17,8 GB (frente a 128,6 GB del original en 16 bits) |
| Consistencia del siguiente token (32 tokens generados en hindi, ingles y tamil) | 92 de 96 identicos al original |
| Eleccion del original dentro del top 5 | 96 de 96 |
| Peticiones habladas con llamada a herramienta correcta | 5 de 5 en hindi e ingles |
| Memoria maxima observada del agente en GPU | aproximadamente 28 GB |

El autor indica explicitamente que este chequeo no constituye un benchmark.

## Requisitos de hardware

- VRAM/memoria: el modelo necesita alrededor de 28 GB de memoria en GPU durante la ejecucion del agente; el autor recomienda un equipo con 32 GB.
- GPU verificadas: Intel Core Ultra 7 258V (32 GB de memoria unificada) funciona tanto en CPU como en GPU integrada.
- GPU dedicadas: no se dispone de datos de ejecucion en A100, H100 ni RTX 4090.
- Opciones de despliegue: OpenVINO GenAI (version 2026.5.1), con API de Python openvino_genai; no se documentan vLLM, llama.cpp, Ollama ni TGI, dado que el formato es OpenVINO IR.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lagmator22/sarvam-30b-int4-ov | 30.000 millones (MoE) | no disponible | OpenVINO IR INT4 | Apache 2.0 | Hugging Face, 0 descargas, 1 like |
| sarvamai/sarvam-30b | 30.000 millones (MoE) | no disponible | 16 bits (safetensors u otro, no especificado) | Apache 2.0 | Hugging Face, modelo base oficial |
| Alternativas OpenVINO de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa documentada en la card es con el modelo base de Sarvam AI: la version cuantizada reduce el tamano 7,2 veces (de 128,6 GB a 17,8 GB) manteniendo una coincidencia del 95,8 % en el siguiente token y del 100 % en top 5 dentro de la muestra de prueba.

## Limitaciones y advertencias

- Conversion no oficial: el autor remite todo el credito a Sarvam AI; no es un lanzamiento oficial de la compania.
- Fase temprana: en conversaciones largas las respuestas pueden repetir respuestas anteriores; el autor no ha determinado si la causa es el prompt, los ajustes o los pesos en 4 bits.
- Tool calling multi-turno: OpenVINO GenAI 2026.5.1 escribe llamadas previas a herramientas en JSON en lugar del formato nativo de Sarvam, lo que puede degradar el contexto en agentes; use Jinja2 para renderizar estos prompts.
- Diferencias de plantilla: al menos tres modificaciones respecto al modelo original pueden alterar el formato exacto de la salida.
- Sesgos y alucinaciones: no hay informacion publicada sobre sesgos ni de evaluaciones de alucinacion; los riesgos propios del modelo base son los mismos que los del original y no se documentan aqui.
- Contexto e idiomas: se soportan once lenguas indias e ingles, pero no se documenta la longitud maxima de contexto; lenguas fuera de esa lista no estan cubiertas.
- Licencia Apache 2.0: permite uso comercial, siempre que se cumplan las condiciones de atribucion de la licencia.
- Dependencia de version: requiere openvino_genai 2026.5.1; otras versiones no estan verificadas.
- Sin calibracion en la cuantizacion: la cuantizacion INT4 se hizo sin datos de calibracion, lo que puede afectar a la precision en tareas fuera de la muestra de prueba.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/lagmator22/sarvam-30b-int4-ov
- Modelo base: https://huggingface.co/sarvamai/sarvam-30b
- Repositorio Sasayaku (agente de voz y codigo de conversion): https://github.com/Lagmator22/sasayaku
- Codigo de exportacion: https://github.com/Lagmator22/sasayaku/tree/main/convert

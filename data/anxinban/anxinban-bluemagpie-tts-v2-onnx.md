# anxinban/AnXinBan-BlueMagpie-TTS-v2-ONNX

## Resumen

AnXinBan-BlueMagpie-TTS-v2-ONNX es una conversion no oficial a formato ONNX del modelo de sintesis de voz BlueMagpie-TTS-v2, desarrollado por la comunidad OpenFormosa y orientado a texto-a-voz en mandarin de Taiwan y hokkien taiwanes. El repositorio lo publica el usuario anxinban como material de pruebas offline para la aplicacion nativa AnXinBan en iOS, con grafos cuantizados y componentes auxiliares.

El paquete incluye versiones cuantizadas del modelo Barbet, del modulo Flow y del Decoder, ademas de grafos de duracion y condicionamiento, datos de pronunciacion, un prior de condicionamiento sintetico que no requiere hablante de referencia y un grafo adaptado de marca de agua AudioSeal. El tamano del repositorio es de 1,9 GB.

Su relevancia es acotada: no es un modelo nuevo ni un lanzamiento oficial, sino un artefacto de despliegue derivado de BlueMagpie-TTS-v2 y de barbet-1b-structured-sft, pensado para ejecucion en dispositivo con un frontend nativo especifico. La licencia declarada es Apache 2.0, con la politica de uso aceptable de OpenFormosa y la licencia de AudioSeal mencionadas en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivada de BlueMagpie-TTS-v2; incluye Barbet, Flow, Decoder, grafos de duracion y condicionamiento) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | cuantizacion no especificada en la informacion disponible (componentes Barbet, Flow y Decoder cuantizados) |
| Idiomas soportados | no disponible en los metadatos; la model card menciona mandarin de Taiwan y hokkien taiwanes como objetivo de BlueMagpie-TTS V2 |
| Licencia | Apache 2.0 (con NOTICE.md y LICENSE-AudioSeal adicionales) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna de BlueMagpie-TTS-v2. El artefacto ONNX contiene componentes diferenciados: un modelo Barbet cuantizado, un modulo Flow, un Decoder cuantizado, grafos de duracion y condicionamiento, datos de pronunciacion y un grafo de marca de agua basado en AudioSeal adaptado. El modelo base declarado es OpenFormosa/BlueMagpie-TTS-v2, con OpenFormosa/barbet-1b-structured-sft como segundo modelo base, lo que sugiere que el modulo Barbet deriva de un ajuste supervisado estructurado de aproximadamente 1B de parametros.

No se dispone de datos sobre numero de tokens de entrenamiento, composicion del dataset, uso de RLHF o DPO, ni innovaciones tecnicas concretas. La model card indica que el paquete incluye un prior de condicionamiento sintetico que permite sintetizar sin hablante de referencia, y que el grafo de deteccion de la marca de agua AudioSeal tiene un rendimiento de deteccion no verificado.

## Capacidades

- Sintesis de voz (text-to-speech) a partir de texto, con pipeline declarado text-to-speech.
- Ejecucion offline en dispositivo mediante grafos ONNX cuantizados.
- Control de duracion y condicionamiento mediante grafos dedicados.
- Sintesis sin hablante de referencia gracias al prior de condicionamiento sintetico incluido.
- Inclusión de datos de pronunciacion para el frontend nativo.
- Marcado de audio generado mediante un grafo adaptado de AudioSeal, con deteccion no verificada.
- No se documentan capacidades de tool calling, agentes, vision, audio de entrada ni razonamiento multi-paso.

## Casos de uso

- Pruebas de integracion en iOS: el paquete ONNX permite validar el pipeline de sintesis completo dentro de la aplicacion nativa AnXinBan sin depender de servicios en la nube, siempre que se disponga del frontend nativo correspondiente.
- Evaluacion de la marca de agua AudioSeal: util para comprobar el comportamiento del grafo adaptado en entornos controlados, teniendo en cuenta que el rendimiento de deteccion no esta verificado.
- Investigacion sobre TTS para mandarin de Taiwan y hokkien taiwanes: sirve como base para experimentos de sintesis en estas variedades linguisticas, aunque la informacion disponible no detalla el soporte real por idioma.
- Prototipado de sintesis sin hablante de referencia: el prior de condicionamiento sintetico permite generar voces genericas para demostraciones y pruebas de interfaz sin necesidad de grabar un corpus de referencia.
- Despliegue en entornos con recursos limitados: al estar cuantizado y en formato ONNX, puede ejecutarse en dispositivos sin GPU dedicada mediante runtimes ONNX.
- Validacion de grafos de duracion y condicionamiento: permite a desarrolladores probar el control de prosodia y ritmo antes de integrar el modelo en un producto final.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card tampoco aporta metricas de calidad de sintesis, latencia ni evaluaciones de deteccion de la marca de agua.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 1,9 GB, lo que da una cota superior aproximada del espacio en disco y memoria necesario para cargar todos los grafos, pero no se desglosa por componente.
- GPU recomendadas: no disponibles.
- Ejecucion en GPU de consumo: no confirmada; el formato ONNX y la cuantizacion permiten inferencia en CPU mediante ONNX Runtime, pero no hay datos de rendimiento.
- Opciones de despliegue: ONNX Runtime integrado en la aplicacion nativa AnXinBan para iOS; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AnXinBan-BlueMagpie-TTS-v2-ONNX | no disponible | no disponible | ONNX | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| OpenFormosa/BlueMagpie-TTS-v2 | no disponible | no disponible | no disponible | no disponible | Hugging Face (modelo base oficial) |
| OpenFormosa/barbet-1b-structured-sft | aproximadamente 1B (segun el nombre) | no disponible | no disponible | no disponible | Hugging Face (modelo base) |

No se dispone de datos suficientes para comparar rendimiento con alternativas de la misma categoria.

## Limitaciones y advertencias

- Conversion no oficial: el autor la describe como una conversion ONNX no oficial para pruebas offline, no como un lanzamiento soportado.
- Dependencia de frontend: requiere el frontend nativo AnXinBan correspondiente; sin el, los grafos pueden no ser utilizables.
- Deteccion de marca de agua no verificada: la model card indica explicitamente que el rendimiento de deteccion de AudioSeal no esta verificado.
- Idiomas no confirmados en metadatos: la ficha de Hugging Face no lista idiomas; el soporte de mandarin de Taiwan y hokkien taiwanes proviene de la descripcion del modelo base.
- Politica de uso aceptable: la model card prohibe sintetizar voces de personas reales sin consentimiento, suplantar identidades, difundir desinformacion y eludir sistemas de verificacion de voz; los resultados deben etiquetarse como voz sintetizada por IA.
- Riesgo de alucinacion y artefactos: no hay evaluaciones publicadas de calidad de sintesis, por lo que no se puede estimar la tasa de errores de pronunciacion.
- Sin soporte comercial documentado: no se indica mantenimiento, versionado ni garantias por parte del autor del repositorio.

## Enlaces

- https://huggingface.co/anxinban/AnXinBan-BlueMagpie-TTS-v2-ONNX
- https://huggingface.co/OpenFormosa/BlueMagpie-TTS-v2
- https://huggingface.co/OpenFormosa/barbet-1b-structured-sft
- https://openformosa.com/acceptable-use/

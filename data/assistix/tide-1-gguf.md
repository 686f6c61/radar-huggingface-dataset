# ASSISTIX/TIDE-1-GGUF

## Resumen

TIDE-1 es un modelo de lenguaje conversacional desarrollado por ASSISTIX, una organizacion que mantiene una familia de modelos propia (TIDE, FLARE, PINE). Este repositorio concreto, `ASSISTIX/TIDE-1-GGUF`, contiene unicamente las cuantizaciones en formato GGUF del modelo, pensadas para inferencia local en herramientas como LM Studio, llama.cpp y Ollama. Los pesos completos en safetensors, el adaptador LoRA y las configuraciones de entrenamiento residen en un repositorio privado (`ASSISTIX/TIDE-1`) al que no se puede acceder publicamente.

El modelo cuenta con 8.953.803.264 parametros (aproximadamente 9B) y una longitud de contexto declarada de 4096 tokens, una ventana notablemente corta para los estandares actuales. Segun la model card, el entrenamiento se realizo sobre 2.428 dialogos de alta calidad en ingles, ruso e italiano, lo que sugiere un ajuste fino orientado a conversacion mas que un preentrenamiento a gran escala. La licencia es de tipo "other": uso no comercial para investigacion, con necesidad de acuerdo con ASSISTIX para uso comercial.

La relevancia de esta ficha es doble. Por un lado, documenta un modelo pequeno y desplegable en hardware de consumo, lo que interesa a quienes buscan alternativas ligeras para prototipado local. Por otro lado, conviene leerlo con cautela: la informacion publica es escasa, no hay benchmarks, el repositorio de pesos completos es privado y la model card contiene afirmaciones (como "respuestas honestas sin alucinaciones factuales") que no estan respaldadas por datos verificables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (la model card solo indica "9B parameters"; no se especifica transformer, MoE ni variante) |
| Parametros totales | 8.953.803.264 (~9B), dato de safetensors |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 4096 tokens |
| Tipos de cuantizacion | IQ4_XS (~5,0 GB), Q4_K_M (~5,3 GB), Q6_K (~6,9 GB), Q8_0 (~9,5 GB) |
| Idiomas soportados | Ingles y ruso (tags y metadatos); la model card menciona tambien italiano en el texto descriptivo, aunque no figura en los metadatos de idioma |
| Licencia | Other: uso no comercial para investigacion; uso comercial requiere acuerdo con ASSISTIX (team@assistix.org) |
| Formato de pesos | GGUF (este repositorio); safetensors en repositorio privado |

## Arquitectura y entrenamiento

La informacion publica no detalla la arquitectura interna del modelo. La model card unicamente declara "9B parameters, 4096-token context" sin especificar si se trata de un transformer denso, una variante MoE, un modelo hibrido o una arquitectura con atencion lineal. Tampoco se indica la longitud de preentrenamiento, el numero de tokens vistos ni la composicion del corpus base. El dato de parametros totales (8.953.803.264) procede de los metadatos de safetensors y es consistente con un modelo de ~9B.

En cuanto al entrenamiento, la unica cifra disponible es la de 2.428 dialogos de alta calidad en ingles, ruso e italiano. Esto apunta a un ajuste fino supervisado (SFT) sobre un modelo base no identificado, mas que a un entrenamiento desde cero. No se documenta si hubo RLHF, DPO, filtrado de datos, ni que modelo base se utilizo. El adaptador LoRA y las configuraciones de entrenamiento existen pero estan en el repositorio privado, por lo que no son auditables. No se describe ninguna innovacion tecnica destacable (decodificacion especulativa, atencion eficiente, etc.).

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y ruso, con mencion secundaria del italiano en la descripcion.
- Asistencia de programacion: escritura, refactorizacion y depuracion de codigo, segun la model card.
- Traduccion y localizacion entre los idiomas soportados.
- Tareas de planificacion, estructura de ideas y consejo cotidiano.
- Soporte de tool calling / function calling: no disponible (no se menciona en la documentacion).
- Soporte de agentes y razonamiento multi-paso: no disponible (no se menciona).
- Modo thinking explicito: no disponible.
- Vision, audio u otras modalidades: no disponible.
- Capacidades multilingues limitadas a los idiomas declarados; no hay evidencia de cobertura adicional.

## Casos de uso

- Prototipado local de asistentes conversacionales: con la cuantizacion Q4_K_M (~5,3 GB) el modelo cabe en equipos con 8-10 GB de VRAM/RAM, lo que permite montar un chatbot de pruebas en LM Studio u Ollama sin infraestructura cloud.
- Asistencia de programacion en entornos con requisitos de privacidad: al ejecutarse en local, el codigo no sale de la maquina; util para refactorizaciones y depuracion en equipos que no pueden enviar codigo a APIs externas.
- Traduccion y localizacion EN-RU en flujos internos: el modelo declara soporte para ambos idiomas, adecuado para borradores de traduccion que luego revisa un humano.
- Generacion de respuestas en aplicaciones de chat de bajo volumen: con contexto de 4096 tokens encaja en conversaciones cortas de atencion al cliente o asistentes de FAQ, siempre que las respuestas se validen.
- Educacion y experimentacion academica: al ser de uso no comercial para investigacion, sirve para estudiar comportamiento conversacional de modelos de ~9B en ingles y ruso.
- Pruebas de integracion con llama.cpp y Ollama: el repositorio incluye comandos de ejemplo para `llama-cli` y un `Modelfile` de Ollama, lo que facilita evaluar el modelo en pipelines de inferencia local antes de comprometerse con hardware mayor.
- Generacion de ideas y estructura de documentos: para lluvia de ideas y esquemas en ingles o ruso, con temperature 0.7-0.9 segun recomienda el autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye MMLU, HumanEval, GSM8K ni ninguna otra metrica cuantitativa, y no se ofrece comparacion con modelos de referencia.

## Requisitos de hardware

- VRAM/RAM estimada segun cuantizacion: IQ4_XS ~5,0 GB; Q4_K_M ~5,3 GB; Q6_K ~6,9 GB; Q8_0 ~9,5 GB (cifras de tamano de fichero del propio repositorio; el consumo real en inferencia es algo superior por el contexto y los buffers de llama.cpp).
- GPU recomendadas: el autor sugiere 8-10 GB de VRAM/RAM para IQ4_XS, 12+ GB para Q6_K y 16+ GB para Q8_0. No se mencionan modelos concretos de GPU (A100, H100, RTX 4090, etc.).
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas para las cuantizaciones Q4; Q8_0 requiere 12-16 GB. Tambien puede ejecutarse en CPU con llama.cpp, a menor velocidad.
- Opciones de despliegue documentadas: LM Studio, llama.cpp (CLI) y Ollama. No se mencionan vLLM ni TGI; al ser un GGUF, el ecosistema natural es llama.cpp y sus derivados.
- Latencia y throughput: no disponibles. El autor no publica mediciones de tokens por segundo ni de latencia.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparaciones con otros modelos, y no se dispone de benchmarks propios que permitan situar a TIDE-1 frente a alternativas de tamano similar (por ejemplo, modelos de ~7-9B en formato GGUF). Cualquier comparacion seria especulativa.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay evidencia publica de calidad en MMLU, HumanEval, GSM8K ni tareas conversacionales estandar.
- Contexto muy corto: 4096 tokens limita conversaciones largas, documentos extensos y agentes con historial amplio.
- Entrenamiento declarado sobre solo 2.428 dialogos: un volumen muy reducido para un ajuste fino conversacional, lo que sugiere riesgo elevado de sobreajuste al estilo de esos dialogos y poca generalizacion.
- Modelo base no identificado y pesos completos privados: no es posible auditar la procedencia de los pesos, el corpus de preentrenamiento ni las configuraciones de entrenamiento.
- Afirmacion no verificable de "respuestas honestas sin alucinaciones factuales": ningun modelo de este tamano garantiza ausencia de alucinaciones; tratar la afirmacion como marketing, no como especificacion.
- Idiomas: los metadatos declaran solo ingles y ruso; el italiano aparece en el texto de la model card pero no en los tags, lo que genera ambiguedad sobre su cobertura real.
- Licencia restrictiva: uso no comercial para investigacion; cualquier uso comercial requiere acuerdo con ASSISTIX. Verificar los terminos exactos antes de integrar en producto.
- Sesgos: no documentados por el autor; al no haber informacion sobre el corpus de entrenamiento, no es posible evaluar sesgos de genero, culturales o politicos.
- Madurez del proyecto: el repositorio tiene 235 descargas y 1 like en el momento de la consulta, lo que indica adopcion muy baja y poca validacion por parte de la comunidad.
- Fecha de creacion futura en los metadatos (2026-12-06): conviene tratar las fechas del repositorio con cautela.

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/ASSISTIX/TIDE-1-GGUF
- Repositorio de pesos completos (privado): https://huggingface.co/ASSISTIX/TIDE-1
- Dataset de entrenamiento (privado): https://huggingface.co/datasets/ASSISTIX/Tide-dataset
- Organizacion ASSISTIX en Hugging Face: https://huggingface.co/ASSISTIX
- Sitio web: https://assistix.org
- Contacto comercial: team@assistix.org
- Soporte: support@assistix.org

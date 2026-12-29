# MT-25/weightless-v0.18.0-gguf

## Resumen

MT-25/weightless-v0.18.0-gguf es la distribucion en formato GGUF de la version 0.18.0 del modelo weightless, publicada por el usuario MT-25 en Hugging Face. Por los 494.032.768 parametros registrados en los metadatos del Hub y los 0,4 GB del repositorio, se trata de un modelo conversacional de aproximadamente 0,5 mil millones de parametros, por lo que el artefacto esta orientado a inferencia en CPU y GPU de gama baja o integrada.

Su interes practico reside en el binomio tamano-recurso: al ser un modelo de menos de 500 millones de parametros en GGUF, puede ejecutarse en portatiles sin GPU dedicada y en entornos perimetrales, algo que los modelos de 7B o superiores no permiten sin cuantizacion agresiva. La licencia MIT y la etiqueta `endpoints_compatible` facilitan su despliegue tanto self-hosted como en endpoints compatibles.

Ahora bien, la informacion publicada es minima: la model card solo contiene la declaracion de licencia MIT y no documenta arquitectura, datos de entrenamiento, contexto, idiomas ni benchmarks. La ficha recoge todos los datos disponibles y marca explicitamente como "no disponible" lo que no consta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (metadatos del Hub solo indican pipeline conversacional; sin documentar en la model card) |
| Parametros totales | 494.032.768 (metadatos de pesos completos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (formato GGUF; no se listan variantes Q4_K_M, Q8_0, etc.) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (repositorio de 0,4 GB) |

## Arquitectura y entrenamiento

No disponible. La model card publicada no incluye descripcion de arquitectura, numero de capas, dimensiones de atencion, cabeceras, funcion de activacion ni tipo de tokenizador. Tampoco documenta el volumen de tokens de entrenamiento, la composicion del dataset, el uso de RLHF, DPO o cualquier etapa de alineacion, ni innovaciones tecnicas como atencion lineal, decodificacion especulativa o arquitectura hibrida.

Los unicos datos estructurales se derivan de los metadatos del Hub: 494.032.768 parametros en los pesos, etiquetas `gguf`, `conversational`, `endpoints_compatible`, `license:mit` y `region:us`, y un tamano de repositorio de 0,4 GB. La etiqueta `conversational` sugiere un ajuste orientado a dialogo, pero su alcance y datos no se detallan.

## Capacidades

- Generacion de texto y conversacion multi-turno: la unica capacidad indicada por la etiqueta `conversational` del Hub; su calidad no esta documentada.
- Razonamiento, codigo y matematicas: no disponible; no hay evidencia publicada.
- Vision o audio: no disponible; el repositorio es de texto en GGUF.
- Tool calling / function calling: no disponible en la model card; la etiqueta `endpoints_compatible` indica compatibilidad de despliegue, no necesariamente soporte de herramientas.
- Agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible; la ficha del Hub no lista idiomas.
- Modos especiales (pensamiento, planificacion): no disponible.

## Casos de uso

- Asistente conversacional local en portatiles sin GPU dedicada: con unos 494 millones de parametros en GGUF, el modelo cabe en memoria de CPU y puede servir como chatbot offline en aplicaciones de escritorio o extensiones de navegador sin coste por token.
- Clasificacion y enrutado de consultas en backends con recursos limitados: al ser un modelo pequeno con licencia MIT, puede desplegarse como primera capa de un pipeline que decide si una consulta requiere un modelo mayor, reduciendo costes de API.
- Entornos con privacidad estricta (sanidad, legal, banca interna): ejecucion self-hosted en el equipo del usuario o en un servidor local, sin salida de datos a terceros, habilitada por la licencia MIT y el formato GGUF.
- Prototipado rapido de aplicaciones conversacionales: un peso de 0,4 GB permite clonar y probar el modelo en minutos en un portatil, util para validar interfaces antes de escalar a modelos mayores.
- Despliegue en dispositivos perimetrales y sistemas embebidos con memoria reducida: el tamano del fichero GGUF (0,4 GB) encaja en placas con 1-2 GB de RAM o en contenedores ligeros.
- Evaluacion de pipelines GGUF compatibles con `endpoints_compatible`: sirve como modelo de pruebas para validar servidores de inferencia compatibles con endpoints tipo OpenAI antes de cargar modelos mas pesados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye MMLU, HumanEval, GSM8K, ningun otro benchmark ni comparacion con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; por el tamano de 0,4 GB del repositorio, el artefacto GGUF deberia caber en menos de 1 GB de memoria en cuantizaciones bajas, aunque no se especifica la cuantizacion exacta.
- GPU recomendadas: no disponible; por el tamano, funcionaria en cualquier GPU consumer, pero no hay datos oficiales.
- GPU consumer: el modelo cabe previsiblemente en GPU integradas y dedicadas de gama baja (por ejemplo, GTX 1650 o superiores), aunque no se documenta.
- Opciones de despliegue: llama.cpp y Ollama por el formato GGUF; servidores compatibles con endpoints OpenAI segun la etiqueta `endpoints_compatible`. No se confirma compatibilidad con vLLM ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| weightless-v0.18.0-gguf | 494 M (metadatos Hub) | no disponible | MIT | GGUF | Model card casi vacia; fecha de publicacion 2026-12-28 |
| Qwen2.5-0.5B | ~494 M | 32K | Apache 2.0 | safetensors, GGUF | Modelo de referencia comparable por tamano; documentacion y benchmarks publicos |
| SmolLM2-360M | 360 M | 8K | Apache 2.0 | safetensors, GGUF | Alternativa ligeramente menor, con evaluaciones publicadas |
| Gemma 2B | 2,6 B | 8K | Gemma TOS | safetensors, GGUF | Escala superior; no equivalente en tamano |

Comparativa limitada: no hay datos de rendimiento de weightless-v0.18.0-gguf para contrastar calidad frente a estas alternativas. La ventaja diferencial verificable es la licencia MIT, mas permisiva que Apache 2.0 o la licencia de Gemma, y su tamano reducido.

## Limitaciones y advertencias

- Ausencia de documentacion: la model card no describe arquitectura, entrenamiento, contexto ni idiomas, lo que impide evaluar fiabilidad antes de integrarlo en produccion.
- Sin benchmarks ni evaluaciones publicadas: no existe evidencia de calidad conversacional, razonamiento, codigo o matematicas.
- Riesgo de alucinacion: previsible en un modelo de ~500 millones de parametros sin datos de alineacion documentados; debe validarse en cada caso de uso.
- Idiomas no declarados: no se puede asumir soporte de castellano ni de otros idiomas sin pruebas propias.
- Contexto desconocido: no se puede planificar conversaciones multi-turno largas sin medir la ventana real.
- Sesgos: no hay informacion sobre composicion del dataset ni filtros de seguridad.
- Licencia MIT: permite uso comercial, modificacion y redistribucion con permiso, pero requiere conservar el aviso de copyright; no hay garantia de idoneidad.
- Modelo recien publicado (0 descargas, 0 likes en el momento de la consulta): sin validacion de la comunidad.
- Verificar la integridad del fichero GGUF antes de desplegarlo y fijar una cuantizacion concreta, ya que el repositorio no detalla las variantes.

## Enlaces

- Hugging Face: https://huggingface.co/MT-25/weightless-v0.18.0-gguf
- Paper: no disponible
- Blog tecnico: no disponible
- Repositorio de codigo: no disponible
- Demos: no disponible

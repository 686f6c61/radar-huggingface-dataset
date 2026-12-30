# ai-toba/toba-MoE-3.5B

## Resumen

TOBA MoE 3.5B es un modelo de lenguaje base de tipo mezcla de expertos (MoE) desarrollado por el Bandung Fe Institute y publicado por el usuario ai-toba en Hugging Face. Esta disenado para generacion de texto y modelado de lenguaje en indonesio y siete lenguas regionales de Indonesia (batak toba, minangkabau, javanes, sondanes, achenese, balines y macasare), con 3.500.009.424 parametros totales, 24 bloques transformer, 4 flujos residuales y dos capas Engram.

El problema que aborda es la falta de modelos de codigo abierto con cobertura real de lenguas indonesias de baja representacion: en lugar de depender de un vocabulario subpalabra BPE de 100 000 tokens orientado al ingles, emplea tokenizacion silabica con un vocabulario de solo 2 868 IDs. Esta eleccion hace que las variantes flexivas compartan prefijos de token entre lenguas emparentadas.

Es relevante ahora porque se publica como checkpoint base listo para fine-tuning, con codigo de inferencia PyTorch incluido, pesos FP16 en cuatro shards safetensors (7 GB), ventana de contexto de 8 192 tokens y ejecucion offline en CPU o GPU sin claves de API.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE, 24 bloques, 4 flujos residuales, 2 capas Engram |
| Parametros totales | 3.500.009.424 (incluyendo Engram) |
| Parametros activos | no disponible (la model card indica 6 de 32 expertos por token mas un experto compartido, sin cifra oficial de parametros activos) |
| Longitud de contexto | 8 192 tokens (incluyendo token inicial, entrada y continuacion) |
| Tipos de cuantizacion | no disponible; los pesos publicados estan en FP16 |
| Idiomas soportados | indonesio (id), batak toba (bbc), minangkabau (min), javanes (jv), sondanes (su), achenese (ace), balines (ban), macasare (mak) |
| Licencia | no disponible |
| Formato de pesos | safetensors (cuatro shards FP16, indice de pesos, tokenizador, mapa Engram y codigo de inferencia PyTorch) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer con enrutamiento disperso hacia expertos: cada bloque selecciona 6 de 32 expertos para cada token y ejecuta ademas un experto compartido, con seleccion variable de un token a otro. Sobre esa base incorpora cuatro flujos residuales y dos capas Engram, que consultan patrones aprendidos a partir de pares y triples de tokens cercanos mediante un mapa de busqueda distribuido junto al checkpoint y enlazado al tokenizador. La tokenizacion es silabica, con un vocabulario reducido de 2 868 IDs, lo que permite comparar directamente formas flexivas entre lenguas emparentadas (por ejemplo, `meminjam` en indonesio frente a `maminjam` en batak toba solo cambian en el primer token).

El modelo se entreno para prediccion del siguiente token sobre 8 000 millones de objetivos de entrenamiento procedentes de documentos web, libros y material traducido. La ventana de contexto se amplio de forma progresiva de 2 048 a 4 096 y finalmente a 8 192 tokens. La evaluacion publicada cubre prediccion del siguiente token sobre texto apartado en las ocho lenguas y un conjunto reducido de completaciones cortas; no se detalla el uso de RLHF o DPO, ni la composicion exacta del dataset por lengua. Esta version es un checkpoint base previo al ajuste de instrucciones; la variante conversacional es TOBA Multilingual 3.5B.

## Capacidades

- Generacion de texto y completado de pasajes en indonesio y siete lenguas regionales de Indonesia.
- Modelado de lenguaje base: no esta ajustado para instrucciones, preguntas y respuestas conversacionales ni traduccion (remite a TOBA Multilingual 3.5B para esos usos).
- Continuacion con presupuesto de tokens fijo (hasta 512 tokens nuevo por defecto dentro del limite de contexto, 24 por defecto) y modo de parada por fin de frase (punto, interrogacion, exclamacion).
- Inspeccion y analisis del tokenizador silabico sin cargar los pesos, util para estudiar segmentacion morfologica entre lenguas emparentadas.
- Inferencia offline en CPU o GPU con decodificacion voraz (greedy), mediante interfaz de linea de comandos y API de Python (`toba_engine`).
- Salida estructurada en JSON con prefijo normalizado, continuacion, recuento de tokens y motivo de parada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades de vision, audio o modo de pensamiento: no disponibles.

## Casos de uso

- Investigacion linguistica comparada en lenguas austronesias: el tokenizador silabico permite alinear formas flexivas entre indonesio, batak toba y javanes para estudiar cambios de prefijo sin reentrenar el modelo.
- Fine-tuning de asistentes de servicio al ciudadano en administraciones locales indonesias: al partir de un checkpoint base con cobertura de ocho lenguas, el ajuste supervisado en dominios como salud o tramitacion administrativa se hace con menos datos que partiendo de un modelo centrado en ingles.
- Generacion de material didactico y microcuentos en lenguas regionales: el modelo completa aperturas como "Horas ma di hita saluhutna!" y permite generar textos de baja disponibilidad en la web para uso escolar, siempre con revision humana.
- Aumento de datos para entrenamiento de modelos menores: completando documentos en macasare, balines o achenese se puede ampliar corpus paralelos y casi-paralelos a partir de semillas breves.
- Prototipado academico de tecnicas MoE y memoria Engram: el paquete `toba_engine` incluye el codigo de enrutamiento (`toba_engine/model.py`) y el mapa Engram, lo que facilita reproducir y ablar experimentos de analisis de activaciones por experto.
- Experimentos de tokenizacion y compresion: con 2 868 IDs y segmentacion silabica se pueden medir ratios de compresion y estudiar la relacion entre fronteras de token y estructura gramatical en lenguas con poca representacion.
- Evaluacion de continuacion literaria y cultural: el ejemplo publicado compara continuaciones al sustituir "adat istiadat" por "musik tradisional" en un pasaje sobre sociedad batak toba, util para medir sesgos y estereotipos en modelos multilingues.
- Despliegue en entornos con conectividad limitada: al ejecutarse offline en CPU con pesos FP16 de 7 GB, sirve de demostrador de generacion de texto en aulas u oficinas sin acceso a nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo menciona una evaluacion interna de prediccion del siguiente token sobre texto apartado en las ocho lenguas y un conjunto reducido de completaciones cortas, sin cifras ni comparaciones publicadas.

## Requisitos de hardware

- Pesos publicados: cuatro shards FP16 que ocupan aproximadamente 7 GB en disco, mas espacio para PyTorch y memoria de trabajo.
- VRAM estimada para inferencia: no disponible de forma oficial. Con 3.500.009.424 parametros en FP16, el peso bruto ronda los 7 GB; con cuantizacion a 8 bits se situaria en el entorno de 3,5 GB y a 4 bits en torno a 1,8 GB mas overhead (estimaciones basadas en el recuento de parametros, no cifras del autor). Los tipos de cuantizacion soportados no estan disponibles.
- GPU recomendadas: no especificadas por el autor. Por tamano, una GPU con 16 GB o mas permite cargar los pesos FP16 sin inconvenientes (RTX 4090, A100 40/80 GB, H100); una GPU de 8-12 GB requeriria cuantizacion.
- Encaje en GPU de consumo: los pesos FP16 no caben integros en tarjetas de 8 GB; con cuantizacion a 4-6 bits si resultaria viable en tarjetas de 8-12 GB. No hay confirmacion del autor sobre soporte de cuantizacion.
- Opciones de despliegue: el modelo se distribuye con `inference.py` y el paquete `toba_engine` (PyTorch), ejecutable en CPU o CUDA (`--device cpu`, `--device cuda:0`, `load_generator(device="auto")`). Usa decodificacion voraz. Soporte para vLLM, llama.cpp, Ollama o TGI no disponible; al no haber pesos GGUF publicados, llama.cpp y Ollama requeririan conversion.
- Latencia y throughput: no disponibles. Los ejemplos de la model card se generaron en CPU, lo que indica que la inferencia sin GPU es practicable para pasajes cortos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Idiomas foco | Disponibilidad |
|---|---|---|---|---|---|
| TOBA MoE 3.5B (ai-toba) | 3.500.009.424 totales, MoE con 6 de 32 expertos | 8 192 tokens | no disponible | indonesio y 7 lenguas regionales | Hugging Face, safetensors FP16, codigo PyTorch incluido |
| TOBA Multilingual 3.5B (ai-toba) | 3.500.000.000 (aproximado, segun nombre) | no disponible | no disponible | indonesio y multilingue | Hugging Face; orientado a instrucciones, QA conversacional y traduccion |
| Alternativas comparables de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de resultados de benchmarks ni de otros modelos equivalentes en la informacion proporcionada, por lo que no es posible una comparativa cuantitativa con alternativas tipicamente usadas para lenguas indonesias.

## Limitaciones y advertencias

- Es un modelo base previo al ajuste de instrucciones: no responde de forma fiable a preguntas directas ni sigue instrucciones complejas; para QA y traduccion el autor recomienda TOBA Multilingual 3.5B.
- Riesgo de repeticion de frases, cambio de idioma dentro de un mismo pasaje e invencion de datos: la propia model card advierte de que puede repetir, alternar lenguas o fabricar detalles, y recomienda verificar afirmaciones factuales y culturales con fuentes fiables y hablantes nativos.
- Cobertura y fluidez desiguales entre las ocho lenguas: la evaluacion publicada es interna y no cuantifica el rendimiento por lengua.
- Politica de tokenizador no documentada mas alla de que pasa a minusculas y elimina acentos: las fronteras de token no tienen por que coincidir con la estructura gramatical.
- Uso comercial no aclarado: la licencia figura como "no disponible", por lo que no se puede asumir permiso de uso comercial o de redistribucion sin confirmacion del autor.
- Sesgos de dominio: el entrenamiento procede de web, libros y traducciones; los sesgos de esas fuentes se trasladan al modelo.
- Estado de investigacion: marcado por el autor como "Research Preview", con 0 descargas y 0 likes en el momento de la consulta, sin historial de produccion.
- Limitaciones de contexto: 8 192 tokens incluyendo el token inicial, la entrada y la continuacion; el presupuesto maximo de generacion por defecto es de 512 tokens nuevos.
- Ecosistema de despliegue reducido: no hay pesos GGUF ni integraciones con runners de alto rendimiento documentadas, lo que limita el throughput en servicio.
- Dependencias de ejecucion: requiere Python 3.12 en entorno limpio, `huggingface_hub`, PyTorch y espacio adicional en disco para dependencias y memoria de trabajo.

## Enlaces

- Hugging Face: https://huggingface.co/ai-toba/toba-MoE-3.5B
- Organizacion: https://huggingface.co/ai-toba
- TOBA Multilingual 3.5B: https://huggingface.co/ai-toba/toba-multilingual-3.5B
- Sitio del proyecto TOBALM: https://tobalm.org/
- Codigo de enrutamiento incluido en el repo: `toba_engine/model.py` (ruta relativa dentro del directorio de descarga del modelo)
- Descarga: `hf download ai-toba/toba-MOE-3.5b --local-dir toba-MOE-3.5b`
- Paper, blog y demos adicionales: no disponibles en la informacion proporcionada.

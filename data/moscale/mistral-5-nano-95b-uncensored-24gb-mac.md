# MoScale/Mistral-5-Nano-95B-Uncensored-24GB-Mac

## Resumen

MoScale/Mistral-5-Nano-95B-Uncensored-24GB-Mac es un ensamblaje de terceros que permite ejecutar un modelo de mezcla de expertos (MoE) de 95.000 millones de parametros en un MacBook Pro con Apple Silicon y 24 GB de memoria unificada. El modelo parte del checkpoint mistralai/NemoChonk-Nano-95B-A7B-Preview de Mistral y pasa por dos modificaciones previas: un tronco "uncensored" de CreeJee (con ediciones de detectivevoke, Blackfrost Research, synthetic0x y OpenUncensored) y unos expertos enrutados de 1 a 2 bits de Omko. MoScale añade la requantizacion del tronco, el ensamblaje de los ficheros GGUF y mejoras en el motor Splash para transmitir en streaming los expertos de baja precision.

La relevancia del proyecto es de ingenieria de despliegue: el tronco (3,3 GB en Q4_K y Q5_K) permanece residente en memoria y solo 11,5 GB de los 21 GB de expertos se cargan en RAM, leyendo el resto desde el SSD bajo demanda. Con ese esquema el autor reporta 34,0 tok/s escribiendo y 677 tok/s leyendo una peticion nueva, todo ello con 125.000 tokens de contexto llenos, y 131 de 210 problemas medios y dificiles de LiveCodeBench resueltos con una sola intentona en llama.cpp sobre GPU alquilada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) sobre transformer, segun el prefijo A7B del modelo base; detalles completos no disponibles |
| Parametros totales | 95.000 millones (95B) |
| Parametros activos | 7.000 millones (A7B, segun el nombre del checkpoint base) |
| Longitud de contexto | Hasta 128K con `--max-context 128K`; el autor prueba tambien 247,4K en el motor previo; maxima oficial del modelo base no disponible |
| Tipos de cuantizacion | Tronco en Q4_K y Q5_K (3,3 GB); expertos enrutados en 1 a 2 bits (21 GB); draft en GGUF (Modelo `sh0wie/NemoChonk-Nano-95B-A7B-DFlash2-Code`) |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (con restricciones para MaaS y empresas de mas de 1.000 millones de USD de ingresos); los expertos tienen la licencia propia de Omko |
| Formato de pesos | GGUF (`nano-00001-of-00002.gguf` y `nano-00002-of-00002.gguf`, este ultimo generado localmente por `get_experts.py`) |

## Arquitectura y entrenamiento

El modelo es un MoE de 95B parametros totales con 7B activos, heredero de la serie NemoChonk-Nano de Mistral. No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO en ninguna de las etapas. El checkpoint del que parte es una vista previa (Preview) del modelo original.

La modificacion clave es de inferencia, no de entrenamiento: los expertos enrutados se cuantizan a 1-2 bits (21 GB totales), de los cuales el motor mantiene 11,5 GB en RAM y el resto se lee desde el SSD al vuelo. El tronco se requantiza en Q4_K y Q5_K. La ingenieria adicional incluye un modelo draft con DFlash2 (49.152 tokens en `vocab-draft.bin`) para decodificacion especulativa, y en Splash la transmision en streaming de expertos de 1 a 3 bits y el "draft pacing". El autor advierte explicitamente de que la perdida de calidad provocada por cuantizar los expertos a 1-2 bits frente al modelo original no se ha medido.

## Capacidades

- Generacion de texto en modo texto puro; el autor indica que no hay soporte multimodal: "text only, one request at a time".
- Razonamiento de alto esfuerzo configurable mediante el parametro `--default-reasoning-effort` con valores `low`, `high` o `max`; la model card lo menciona como "thinking" y hace referencia a un "thinking fix" del motor, sin detallar la etiqueta exacta.
- Generacion de codigo: 131 de 210 problemas medios y dificiles de LiveCodeBench resueltos con un solo intento.
- Servidor compatible con la API de OpenAI en `http://127.0.0.1:8000/v1`, lo que permite integrarlo en clientes que hablen ese protocolo.
- Ventana de contexto larga: 125K tokens verificados en el motor actual y 247,4K tokens en el motor previo; releer un prompt nuevo de 125K tokens tarda unos 3 minutos a 677 tok/s de lectura.
- Modo "uncensored": el modelo rechaza muchas menos peticiones que el original de Mistral.
- Sin valores confirmados sobre tool calling, function calling, agentes, capacidades multilingues ni vision; la model card no los declara.

## Casos de uso

- Reproduccion local de un MoE de 95B en portatil con 24 GB: el principal caso de uso del paquete, pensado para desarrolladores que quieren probar modelos de gran tamano en Apple Silicon sin alquilar GPU.
- Razonamiento y codigo asistido: con 131/210 en LiveCodeBench, sirve como asistente de programacion local para redactar o depurar codigo de longitud media.
- Analisis de documentos largos: con 128K de contexto y 30,2 tok/s a 247K tokens, es adecuado para preguntar sobre un book o un repositorio extenso en una sola sesion.
- Experimentacion con decodificacion especulativa y cuantizacion sub-2 bits: util para investigar politicas de offloading de expertos a SSD y medir el compromiso calidad/velocidad.
- Evaluacion de modelos "uncensored": util para equipos que necesitan medir rechazos y calidad en dominios sensibles donde el modelo base de Mistral filtra demasiado.
- Servicio interno de un equipo pequeno: con un unico usuario simultaneo (`--max-concurrent-requests 1`) y API OpenAI-compatible, sirve para prototipar backends locales.
- Comparativa de motores de inferencia: el paquete trae metricas reproducibles en Splash, por lo que tambien funciona como referencia para evaluar estrategias de offloading.

## Benchmarks y rendimiento

| Prueba | Resultado | Contexto |
|---|---|---|
| LiveCodeBench (nivel medio y dificil) | 131 de 210 resueltos, 1 intento | Pesos de este repo en llama.cpp sobre GPU alquilada |
| Escritura, contexto 125K | 34,0 tok/s | MacBook Pro M5, 24 GB, 11,5 GB de expertos en RAM, temperatura 0,8, esfuerzo alto |
| Escritura, contexto 125,7K | 33,6 / 33,0 / 35,6 tok/s | Motor previo, 3 muestras |
| Escritura, contexto 247,4K | 30,2 / 29,6 / 29,6 tok/s | Motor previo, 10,8 GB de expertos en RAM |
| Lectura de prompt nuevo | 677 tok/s (125K) / 560 tok/s (247,4K) | Motor actual y previo respectivamente |

No hay datos publicados de MMLU, GSM8K, HumanEval ni de otros benchmarks estandar en la informacion disponible. El autor remarca que los resultados no deben compararse con los que publica Mistral.

## Requisitos de hardware

- RAM/VRAM: se necesita Apple Silicon con 24 GB o mas de memoria unificada; el motor ocupa unos 18 GB y recomienda cerrar navegadores y aplicaciones de chat antes de arrancar.
- Espacio en disco: unos 30 GB libres; el repo pesa 3,3 GB y `get_experts.py` descarga 21 GB adicionales.
- Configuracion probada: MacBook Pro con chip M5, 24 GB, macOS 27.2.1; requisitos declarados macOS 26.4 o superior, Xcode 26 o superior y Python 3.12-3.14.
- Ajuste de memoria: `--expert-memory 11.5G` para 128K de contexto; `10G` deja sitio para navegador; `10.8G` funciona con `--max-context 256K`; `10G` por debajo de 128K da error; no usar `auto` en 24 GB porque subestima la memoria necesaria. Con 21 GB o mas todos los expertos caben en memoria.
- No se ha probado en llama.cpp, LM Studio ni la version estandar de Splash; solo funciona con la rama `nano-24gb` del motor Splash (`github.com/momoha29294324/splash`).
- GPU convencionales, VRAM para inferencia en A100/H100/RTX 4090, y opciones como vLLM, TGI, llama.cpp u Ollama: no disponibles segun la model card.
- Latencia: 3 minutos para leer un prompt nuevo de 125K tokens; una segunda pregunta sobre el mismo texto de 47K tokens tarda 10 s frente a 71 s de la primera.
- Throughput: 34,0 tok/s escribiendo con 125K de contexto lleno, 677 tok/s leyendo prompt nuevo, una peticion concurrente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MoScale/Mistral-5-Nano-95B-Uncensored-24GB-Mac | 95B totales, 7B activos (MoE) | 128K (hasta 247K en pruebas) | 34,0 tok/s escritura y 677 tok/s lectura en M5 24 GB; 131/210 LiveCodeBench | mistral-5-ecosystem-open-weight-license + licencia de Omko para expertos | Hugging Face, requiere compilar Splash rama `nano-24gb` |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B totales, 7B activos | no disponible | no disponible | Mistral license | Hugging Face (modelo base) |
| CreeJee/Concise-NemoChonk-Nano-95B-A7B-Heretic-Uncensored-GSQ-RCO-GGUF | 95B totales, 7B activos | no disponible | no disponible | no disponible | Hugging Face (base del tronco aqui incluido) |
| omko-ai/NemoChonk-Nano-95B-A7B-Preview-llama_cpp-GGUF | 95B totales, 7B activos | no disponible | no disponible | Licencia propia de Omko | Hugging Face (origen de los expertos) |

## Limitaciones y advertencias

- La perdida de calidad por cuantizar los expertos a 1-2 bits no se ha medido frente al modelo original; los resultados no seran equivalentes a los publicados por Mistral.
- Solo texto, sin soporte multimodal declarado, y un unico request concurrente.
- El modelo es "uncensored": rechaza mucho menos que el original; la responsabilidad de uso recae en el operador.
- Licencia de Mistral restringida: requiere acuerdo separado para negocios de modelo como servicio y para grupos con ingresos superiores a 1.000 millones de USD. Los expertos de Omko tienen su propia licencia con mas limites y no pueden alojarse en el repo.
- Solo se ha probado en un MacBook Pro M5 de 24 GB; no hay garantias en otras configuraciones, y en 24 GB el margen de memoria es estrecho (el motor pide ~18 GB).
- No usar `--expert-memory auto` en 24 GB; el parametro subestima la memoria y el motor falla con `engine memory budget exceeded`.
- Cambiar el nivel de razonamiento a mitad de conversacion obliga a releer casi toda la conversacion; conviene fijarlo al inicio.
- La configuracion de muestreo usada en las cifras es temperatura 0,8, mientras que Mistral recomienda temperatura 1,0, top_p 1,0 y min_p 0,005; las velocidades no se han medido con los valores oficiales.
- Idiomas soportados no disponibles; el autor no documenta comportamiento multilingue.
- El paquete requiere recompilar el motor y ejecutar un script de descarga con verificacion SHA-256; el repo pesa 3,3 GB mas 21 GB de expertos en local.

## Enlaces

- Repo Hugging Face: https://huggingface.co/MoScale/Mistral-5-Nano-95B-Uncensored-24GB-Mac
- Modelo base Mistral: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Tronco uncensored de CreeJee: https://huggingface.co/CreeJee/Concise-NemoChonk-Nano-95B-A7B-Heretic-Uncensored-GSQ-RCO-GGUF
- Expertos de Omko: https://huggingface.co/omko-ai/NemoChonk-Nano-95B-A7B-Preview-llama_cpp-GGUF
- Modelo draft de sh0wie: https://huggingface.co/sh0wie/NemoChonk-Nano-95B-A7B-DFlash2-Code
- Motor Splash (rama a usar, `nano-24gb`): https://github.com/momoha29294324/splash
- Motor Splash original: https://github.com/incoai/splash
- Licencia: LICENSE.md dentro del repo de Hugging Face

# kaptionai/cohere-transcribe-2-nano-speechcpp-wasm

## Resumen

Cohere Transcribe 2 Nano es un modelo de reconocimiento automatico del habla (ASR) desarrollado por Cohere, con 455.945.095 parametros (aproximadamente 456 M), disenado para transcripcion multilingue en entornos con recursos limitados. Esta ficha concreta, publicada por kaptionai, redistribuye los pesos del modelo base cuantizados a 8 bits (Q8_0) en el formato GGUF propio de speech.cpp, empaquetados especificamente para ejecutarse dentro de un runtime WebAssembly en el navegador.

La relevancia de esta variante radica en su orientacion a la inferencia en el propio dispositivo (on-device): el autor reporta un factor de tiempo real (RTF) de 0,224 en Chrome sobre un Intel i5-8365U con 4 hilos, lo que significa que procesa audio aproximadamente 4,5 veces mas rapido que el tiempo real, con un heap de unos 0,59 GB. El caso de uso declarado es la transcripcion de notas de voz cortas (por ejemplo, mensajes de WhatsApp) dentro de la extension de navegador y la aplicacion de escritorio de Kaption.

El modelo cubre 14 idiomas (incluido el espanol) y se distribuye bajo licencia Apache 2.0. No es un modelo de lenguaje generativo general, sino un sistema ASR especializado: recibe audio mono a 16 kHz y produce texto. Esta ficha debe interpretarse, por tanto, en clave de transcripcion y no de generacion de texto libre.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ASR basado en transformer (encoder-decoder); detalles internos no disponibles en la informacion proporcionada |
| Parametros totales | 455.945.095 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (8 bits); el autor menciona builds con decoder a 5 bits o mas y un decoder int4 empaquetado en carga para la build de Mac |
| Idiomas soportados | en, fr, de, it, es, pt, nl, pl, el, ar, ja, zh, ko, vi (14 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (formato de speech.cpp, commit 2ed21e9); tamano de fichero 493.259.520 bytes |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base (numero de capas, tipo de encoder, mecanismo de atencion ni estrategia de decodificacion). Se sabe que es un modelo de reconocimiento automatico del habla con encoder y decoder, dado que el autor distingue explicitamente entre "decoder" y "encoder" al describir el impacto de la cuantizacion: los decoders de 4 bits entraban en bucles sobre notas de voz reales en chino, y los encoders de 3 bits perdian significado en chino y en notas muy cortas.

Tampoco se dispone de datos sobre el volumen de tokens de audio de entrenamiento, la composicion del dataset ni si hubo ajuste fino con RLHF o DPO (poco habitual en ASR). La innovacion tecnica destacable de esta publicacion no esta en el modelo sino en el empaquetado: el autor selecciona Q8_0 porque los kernels SIMD de WebAssembly son rapidos con esa cuantizacion y no con K-quants, y aplica un GEMM Q8_0 propio para WASM. Ademas, la aplicacion anade un limite de longitud de salida por segundo de audio y un corta-bucles de n-gramas repetidos como salvaguardas.

## Capacidades

- Transcripcion de voz a texto (ASR) en 14 idiomas, incluido el espanol.
- Procesamiento de audio mono a 16 kHz; la aplicacion pasa el idioma del chat cuando lo conoce.
- Ejecucion en el navegador mediante WebAssembly, sin envio de audio a servidores externos.
- Despliegue en dispositivos de gama media-baja: el autor lo ejecuta en un Intel i5-8365U de 4 hilos.
- Orientado a clips cortos (notas de voz), no a transcripcion de audio largo.
- Deteccion de idioma: no confirmada en la informacion disponible; la aplicacion aporta el idioma de forma explicita.
- Tool calling, function calling, agentes, vision, audio de entrada distinto de voz y modo de razonamiento: no disponibles (fuera del alcance de un modelo ASR).

## Casos de uso

- Transcripcion de notas de voz en mensajeria: el modelo procesa clips cortos de WhatsApp u otras aplicaciones directamente en el navegador del usuario, con un RTF de 0,224 que permite transcribir un audio de 30 segundos en unos 7 segundos en el hardware de referencia.
- Extension de navegador con privacidad por diseno: al ejecutarse en WebAssembly sobre el equipo del usuario, el audio no sale del dispositivo, lo que encaja en escenarios con requisitos de confidencialidad o RGPD.
- Aplicacion de escritorio de dictado: integracion en herramientas de productividad que transcriben dictados en espanol, frances, aleman o portugues sin conexion a internet.
- Subtitulado rapido de clips cortos: generacion de transcripciones para videos breves o mensajes multimedia en 14 idiomas, con revision humana posterior.
- Prototipado y demos en navegador: al no requerir GPU ni backend, permite publicar una demo de ASR en una pagina web estatica con el heap de aproximadamente 0,59 GB.
- Filtrado y busqueda de audio: transcripcion local de notas de voz para indexarlas y hacerlas buscables dentro de una aplicacion, manteniendo los datos en el cliente.
- Uso en equipos sin GPU dedicada: el modelo cabe en CPU y se ejecuta con 4 hilos, lo que lo hace viable en portatiles de oficina y entornos educativos.

## Benchmarks y rendimiento

| Metrica | Valor | Condiciones |
|---|---|---|
| WER | 5,24 | Conjunto de 61 clips en EN/ES/PT, Chrome, Intel i5-8365U, 4 hilos |
| RTF | 0,224 | Mismas condiciones; implica inferencia ~4,5x mas rapida que tiempo real |
| Heap de memoria | ~0,59 GB | Runtime WebAssembly en Chrome |
| CER en chino (8 bits) | 57 % | Notas de voz reales en chino |
| CER en chino (4 bits) | 168 % | Decoder de 4 bits; evidencia de bucles |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros), que ademas no aplican a un modelo ASR. Los datos de WER y CER proceden de mediciones del propio autor de la publicacion, no de una evaluacion independiente.

## Requisitos de hardware

- VRAM: no aplica en la build WASM; se ejecuta en CPU. El heap medido en Chrome es de aproximadamente 0,59 GB.
- GPU recomendadas: no disponibles; el modelo esta pensado para CPU. Para despliegue en GPU habria que usar el modelo base o su GGUF original con speech.cpp u otro runtime compatible.
- Cabe en GPU de consumo: si, en cualquier GPU con al menos 1 GB de memoria si se usa el GGUF en un runtime nativo, aunque no se han publicado mediciones en GPU.
- Opciones de despliegue: runtime WebAssembly de Kaption (build de este repositorio), speech.cpp en nativo, y el GGUF original de sakasegawa/cohere-transcribe-2.0-nano-GGUF. vLLM, llama.cpp, Ollama y TGI no estan confirmados para este formato ASR.
- Latencia y throughput: RTF 0,224 en Chrome con Intel i5-8365U y 4 hilos; no hay datos para otros procesadores.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| Cohere Transcribe 2 Nano (esta build Q8_0 WASM) | ~456 M | 14 | GGUF (speech.cpp) | Apache 2.0 | ASR on-device en navegador |
| CohereLabs/cohere-transcribe-2.0-nano (base) | ~456 M | 14 | safetensors (presumiblemente) | Apache 2.0 | ASR de referencia en precision completa |
| sakasegawa/cohere-transcribe-2.0-nano-GGUF | ~456 M | 14 | GGUF | Apache 2.0 | ASR nativo con speech.cpp |

No se dispone en la informacion proporcionada de datos de otros modelos ASR comparables (por ejemplo, Whisper de OpenAI) ni de sus metricas en el mismo conjunto de evaluacion, por lo que no es posible una comparacion cuantitativa fiable.

## Limitaciones y advertencias

- Solo admite 14 idiomas; con cualquier otro idioma produce texto incorrecto.
- El chino presenta tasas de error notablemente superiores a la precision completa, especialmente en builds de baja cuantizacion.
- Los decoders de 4 bits entran en bucles sobre notas de voz reales en chino (CER del 168 % frente al 57 % a 8 bits); los encoders de 3 bits pierden significado en chino y en notas muy cortas.
- La aplicacion debe limitar la longitud de salida por segundo de audio y cortar bucles de n-gramas repetidos; sin estas salvaguardas el riesgo de repeticion es real.
- No apto para transcripcion critica para la seguridad ni para identificacion de hablantes, segun la propia model card.
- Riesgo de alucinacion y de texto inventado en audio ruidoso o ininteligible, comun en modelos ASR.
- Licencia Apache 2.0: permite uso comercial, pero el autor declara no estar afiliado a Cohere; conviene verificar la atribucion en productos derivados.
- Sin datos publicados sobre sesgos por acento, dialecto o genero; el conjunto de evaluacion del autor es pequeno (61 clips).
- El repositorio registra 0 descargas y 0 likes, por lo que no hay validacion de la comunidad ni evidencia de uso en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kaptionai/cohere-transcribe-2-nano-speechcpp-wasm
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- GGUF de origen: https://huggingface.co/sakasegawa/cohere-transcribe-2.0-nano-GGUF
- speech.cpp: https://github.com/nyosegawa/speech.cpp

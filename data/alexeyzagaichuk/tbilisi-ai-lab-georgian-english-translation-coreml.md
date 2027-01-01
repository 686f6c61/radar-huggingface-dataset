# AlexeyZagaichuk/tbilisi-ai-lab-georgian-english-translation-coreml

## Resumen

`AlexeyZagaichuk/tbilisi-ai-lab-georgian-english-translation-coreml` es una conversion a Core ML del modelo de traduccion georgiano-ingles de Tbilisi AI Lab. El objetivo es ejecutar traduccion neuronal directamente en dispositivos Apple (iPhone y Mac) sin conexion a internet, aprovechando el framework Core ML de iOS 18 y macOS 15 o posteriores. No se ha reentrenado el modelo; se ha transformado el modelo original para que sea ejecutable en hardware Apple.

La conversion divide el modelo en dos artefactos: un codificador (`enc.mlpackage`) y un decodificador (`dec.mlpackage`) autorregresivo con estado persistente, lo que reduce el coste computacional en inferencia movil. Los pesos se han cuantizado a enteros de 8 bits, pasando de 1,6 GB a aproximadamente 280 MB, y se han recortado los vocabularios de salida y entrada a los tokens necessarios para el par georgiano-ingles. El resultado es un paquete de unos 0,3 GB con entradas y salidas de tamano fijo (lotes de 8 frases, hasta 64 tokens cada una).

Es relevante para desarrolladores que necesiten traduccion offline en entornos iOS/macOS, con requisitos estrictos de privacidad o baja latencia, y para investigadores interesados en compresion y despliegue de modelos seq2seq en el ecosistema Apple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer seq2seq (codificador-decodificador) basada en XLM-RoBERTa segun las notas de terceros; convertida a Core ML con codificador y decodificador separados |
| Parametros totales | No disponible (el modelo base no publica el recuento; el repo pesa 0,3 GB con pesos en 8 bits) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 64 tokens por frase; lotes de 8 frases simultaneas |
| Tipos de cuantizacion | Enteros de 8 bits (int8), 280 MB frente a 1,6 GB del original |
| Idiomas soportados | Georgiano (ka) y ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML (`.mlpackage`): codificador `enc.mlpackage` y decodificador `dec.mlpackage` |

## Arquitectura y entrenamiento

El modelo original `tbilisi-ai-lab/georgian-english-translation` no fue reentrenado por el autor de esta conversion. Segun la model card, el decodificador del modelo original esta basado en XLM-RoBERTa (licencia MIT), lo que apunta a una arquitectura transformer seq2seq con codificador y decodificador de tipo encoder-decoder. La conversion a Core ML separa el modelo en dos grafos: un codificador que procesa la frase origen y un decodificador autorregresivo que genera un token cada vez manteniendo su estado interno, disenado para ejecucion eficiente en Apple Neural Engine y GPU integrada.

Los cambios tecnicos introducidos en la conversion son: cuantizacion a enteros de 8 bits (de 1,6 GB a 280 MB), recorte de vocabularios (`source.json` para tokens de entrada del codificador y `target.json` para los tokens de salida que necesita el ingles), formas fijas de entrada (8 frases por lote, hasta 64 tokens por frase) para permitir compilacion estatica en Core ML, y exposicion de dos salidas adicionales en el decodificador: `look` (probabilidades de atencion sobre el origen) y `sure` (confianza del token generado). No se documentan datos de entrenamiento, numero de tokens ni si hubo RLHF o DPO en la informacion disponible.

## Capacidades

- Traduccion automatica neural entre georgiano e ingles.
- Funcionamiento completamente offline en dispositivos Apple (iPhone y Mac), sin envio de datos a servidores.
- Procesamiento por lotes de 8 frases simultaneas con hasta 64 tokens por frase.
- Generacion autorregresiva con estado persistente en el decodificador.
- Salida de atencion (`look`) hacia el texto origen, util para inspeccion o postprocesado.
- Puntuacion de confianza por token (`sure`), util para filtrado o revision humana.
- No se documenta soporte de tool calling, agentes, vision, audio ni modo de razonamiento.

## Casos de uso

- Traduccion offline en un iPhone: aplicaciones de viaje o mensajeria que traducen textos georgianos sin cobertura movil, aprovechando que el modelo pesa 280 MB y se ejecuta en el dispositivo sin conexion.
- Traduccion de documentos en un Mac: herramientas de escritorio que procesan frases en lotes de 8 con hasta 64 tokens, adecuadas para correos, notas o formularios cortos.
- Privacidad de datos en sector sanitario o legal: la inferencia ocurre localmente, por lo que no se envian textos confidenciales a APIs externas.
- Asistentes conversacionales para hablantes de georgiano: integracion en apps de mensajeria que necesitan traducir turnos cortos al ingles en tiempo real.
- Postprocesado con filtrado por confianza: usar la salida `sure` para descartar o marcar frases con baja confianza antes de mostrarlas al usuario.
- Investigacion en compresion de modelos: servir como referencia reproducida de cuantizacion int8 y particion codificador-decodificador en Core ML para comparar con otras tecnicas.
- Subtitulado o traduccion de titulos y textos breves en apps multimedia: las frases de hasta 64 tokens cubren la mayoria de titulares o comentarios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Almacenamiento: el repositorio ocupa 0,3 GB; los pesos en 8 bits requieren aproximadamente 280 MB de disco y memoria.
- Dispositivos: disenado para iPhone y Mac con iOS 18 o macOS 15 o posteriores, donde Core ML puede compilar y ejecutar los `.mlpackage`.
- VRAM/ memoria unificada: no disponible. El peso de los modelos es de unos 280 MB, por lo que deberia caber en dispositivos Apple consumer con memoria unificada suficiente.
- Aceleracion: aprovecha Apple Neural Engine y GPU integrada via Core ML; no se documentan requisitos de NVIDIA, A100 u H100, ya que el formato no es compatible directamente.
- Opciones de despliegue: Core ML (integracion nativa en iOS/macOS). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| AlexeyZagaichuk/tbilisi-ai-lab-georgian-english-translation-coreml | Transformer seq2seq (XLM-RoBERTa) en Core ML | No disponible (repo 0,3 GB, pesos int8 280 MB) | 64 tokens por frase, lotes de 8 | Sin benchmarks publicados | Apache 2.0 | Core ML (iOS/macOS) |
| tbilisi-ai-lab/georgian-english-translation | Transformer seq2seq (XLM-RoBERTa) | No disponible (pesos 1,6 GB) | No disponible | Sin benchmarks publicados en esta ficha | Apache 2.0 | Hugging Face |
| No disponible | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La longitud de contexto por frase es de 64 tokens, lo que limita la traduccion a fragmentos cortos; frases o parrafos mas largos deben dividirse manualmente.
- La salida esta limitada a tokens ingleses filtrados (`target.json`), por lo que la direccion efectiva de traduccion es georgiano a ingles; la direccion inversa no esta garantizada.
- La cuantizacion a 8 bits puede introducir perdida de calidad respecto al modelo original de 1,6 GB; no se han publicado evaluaciones comparativas.
- No hay requisitos de dependencias documentados para reconstruir el conversor, por lo que la reproducibilidad de la conversion depende de las herramientas que el autor haya usado.
- La licencia Apache 2.0 permite uso comercial, pero debe conservarse `THIRD_PARTY_NOTICES.txt` por las dependencias del modelo original (XLM-RoBERTa, MIT).
- Requiere iOS 18 o macOS 15 o superior; dispositivos con versiones anteriores no pueden ejecutar estos paquetes.
- Al ser un modelo de traduccion puro, no tiene capacidades de razonamiento, tool calling ni atencion a instrucciones complejas; cualquier flujo conversacional debe construirse externamente.
- Riesgo de alucinacion y sesgos inherentes al modelo base no evaluados en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/AlexeyZagaichuk/tbilisi-ai-lab-georgian-english-translation-coreml
- Modelo base: https://huggingface.co/tbilisi-ai-lab/georgian-english-translation

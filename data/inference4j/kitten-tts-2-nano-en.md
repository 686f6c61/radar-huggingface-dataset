# inference4j/kitten-tts-2-nano-en

## Resumen

Kitten TTS 2 Nano (English) es un modelo de síntesis de voz (text-to-speech) de tamano reducido desarrollado originalmente por KittenML y redistribuido en este repositorio por inference4j como espejo en formato ONNX. El modelo convierte fonemas en audio de 24 kHz y cuenta con 17 millones de parametros, lo que lo situa en la categoria de modelos ultraligeros aptos para inferencia en CPU o dispositivos con recursos limitados.

La arquitectura combina un codificador de texto basado en ALBERT, un predictor de duraciones y un decodificador iSTFTNet (variante `istftnet_mini_2`). El grafo ONNX incluido es la exportacion int8 original de KittenML, sin modificaciones, acompanado de los paquetes de voz como ficheros float32 independientes y un `config.json` con el vocabulario de fonemas y las constantes de inferencia.

Su relevancia radica en dos factores: la licencia Apache 2.0, que permite uso comercial sin restricciones adicionales, y su integracion con inference4j, una biblioteca de inferencia para Java. Esto lo hace atractivo para proyectos Java que necesiten sintesis de voz local sin depender de servicios en la nube. No obstante, la procedencia de los datos de entrenamiento no esta documentada por el autor original, lo que supone una advertencia importante para entornos donde la trazabilidad de datos sea un requisito.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ALBERT text encoder + duration predictor + iSTFTNet decoder (`istftnet_mini_2`) |
| Parametros totales | 17 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (maximo de 350 fonemas por fragmento segun las instrucciones de inferencia) |
| Tipos de cuantizacion | int8 simetrica por canal de salida (pesos), activaciones float32 |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`model.onnx`), voces en float32 little-endian (`.bin`), configuracion en JSON |

## Arquitectura y entrenamiento

El modelo sigue un diseno en tres etapas: un codificador de texto tipo ALBERT que procesa los identificadores de fonemas, un predictor de duraciones que estima la longitud de cada frame (600 muestras por frame a 24 kHz) y un decodificador iSTFTNet en su variante mini que genera la forma de onda final. La entrada incluye `input_ids` (int64, `[1, T]`), un vector de estilo de 256 dimensiones y un escalar de velocidad. La salida proporciona la forma de onda en float32 a 24 kHz y las duraciones en int64.

Los pesos estan cuantizados a int8 de forma simetrica por canal de salida mediante nodos `DequantizeLinear`, mientras que las activaciones permanecen en float32. El grafo incluye un nodo `RandomNormalLike` sin semilla, por lo que la misma entrada produce formas de onda ligeramente distintas en cada ejecucion (aproximadamente 35 dB de diferencia), aunque la salida de duraciones es determinista. KittenML no documenta los datos de entrenamiento; la model card original solo indica que las voces inglesas llevan los nombres de los mismos personajes que KittenTTS 2, un modelo mayor con otra licencia, sin aclarar si se uso su salida para entrenar este modelo. No se menciona RLHF, DPO ni innovaciones como decodificacion especulativa.

## Capacidades

- Sintesis de voz a partir de fonemas en el alfabeto de misaki, con salida de audio a 24 kHz.
- Diez voces predefinidas (ficheros `voices/*.bin`, cada uno float32 `[510, 256]`), listadas en `config.json`.
- Control de velocidad mediante el parametro `speed` (1.0 es normal; valores mayores aceleran el habla).
- Procesamiento por fragmentos de hasta 350 fonemas, con union de fragmentos mediante 0.15 s de silencio.
- Post-procesado integrado: recorte de muestras de inicio y fin segun duraciones, recorte a [-1, 1] y fundidos lineales de `min(120, len // 8)` muestras en ambos extremos.
- Integracion con la biblioteca inference4j para Java mediante la clase `KittenSynthesizer`.
- No soporta tool calling, function calling, agentes, vision, audio de entrada ni modo de razonamiento.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Lectura de notificaciones y alertas en aplicaciones Java: el modelo puede sintetizar mensajes cortos en local con `KittenSynthesizer`, sin latencia de red ni coste por peticion, gracias a sus 17 M de parametros y su formato ONNX.
- Asistentes de voz embebidos en dispositivos con recursos limitados: al caber en CPU y requerir poca memoria, es adecuado para sistemas empotrados o entornos de escritorio donde no hay GPU disponible.
- Generacion de audiolibros o contenido narrado por lotes: las diez voces permiten alternar narradores; la velocidad ajustable facilita adaptar el ritmo, aunque la calidad sera la de un modelo nano.
- Pruebas automatizadas de interfaces de voz: al ser determinista en duraciones, se pueden generar audios de referencia estables para tests de integracion en pipelines de CI.
- Prototipado rapido de funcionalidades TTS en proyectos Java: la licencia Apache 2.0 y la integracion con inference4j permiten incorporar sintesis de voz sin dependencias de servicios externos.
- Accesibilidad en aplicaciones de escritorio: lectura en voz alta de texto de interfaz para usuarios con discapacidad visual, ejecutandose completamente en local y preservando la privacidad del contenido.
- Generacion de avisos pregrabados para sistemas de telefonia o mensajeria: fragmentos cortos de hasta 350 fonemas encajan con mensajes breves y repetitivos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 17 M de parametros en int8, el modelo ocupa del orden de decenas de MB, por lo que puede ejecutarse en CPU sin GPU.
- GPU recomendadas: no requiere GPU; cualquier GPU moderna (RTX 4090, A100, H100) puede ejecutarlo, pero no aporta ventaja significativa frente a CPU para este tamano.
- Cabe en cualquier GPU de consumo e incluso en dispositivos sin GPU dedicada.
- Opciones de despliegue: ONNX Runtime (via inference4j en Java), o cualquier runtime compatible con ONNX; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Kitten TTS 2 Nano (English) | 17 M | hasta 350 fonemas por fragmento | ingles | Apache 2.0 | ONNX |
| KittenTTS 2 (modelo mayor de KittenML) | no disponible | no disponible | no disponible | otra licencia (segun la model card) | no disponible |
| Alternativas TTS ligeras (p. ej. Piper, Coqui) | no disponible | no disponible | varios | variable | ONNX / otros |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada; la comparativa se limita a parametros, licencia y formato.

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues.
- La procedencia de los datos de entrenamiento no esta documentada por KittenML, lo que puede ser un problema en entornos que exijan trazabilidad de datos.
- El grafo incluye ruido aleatorio sin semilla: la misma entrada produce formas de onda ligeramente distintas en cada ejecucion (aproximadamente 35 dB de diferencia), lo que impide reproducibilidad exacta del audio.
- El fonemizador no forma parte de este repositorio; es necesario aportar uno compatible con el alfabeto de misaki (lexicon, CMUdict y un pequeno modelo BART G2P en el caso original).
- Limite de 350 fonemas por fragmento, con necesidad de concatenar fragmentos y gestionar fundidos y silencios manualmente.
- Calidad de audio propia de un modelo nano de 17 M de parametros; no apta para produccion de alta fidelidad.
- Riesgo de alucinacion o pronunciacion incorrecta en palabras fuera del lexico o en nombres propios, dado el uso de G2P.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones de los ficheros G2P empaquetados en el modelo original antes de redistribuirlos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/inference4j/kitten-tts-2-nano-en
- Modelo original: https://huggingface.co/KittenML/kitten-tts-2-nano
- Repositorio de codigo de KittenML: https://github.com/KittenML/KittenTTS
- Biblioteca inference4j: https://github.com/inference4j/inference4j

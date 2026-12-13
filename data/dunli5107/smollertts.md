# dunli5107/SmollerTTS

## Resumen

SmollerTTS es un modelo de síntesis de voz (text-to-speech) en inglés desarrollado por Dun Li Chan, diseñado específicamente para ejecutarse en la CPU de un navegador web mediante ONNX Runtime Web con backend WASM. Con tan solo 2,81 millones de parámetros totales, representa un ejercicio de minimización extrema del tamaño del modelo manteniendo una inteligibilidad aceptable, lo que lo sitúa en una categoría propia frente a los TTS convencionales que requieren GPU o modelos de cientos de millones de parámetros.

El sistema combina un modelo acústico propio de 1.882.807 parámetros, entrenado desde inicialización aleatoria sobre el corpus LJSpeech, con el vocoder preentrenado HiFi-GAN LJ_V2 de 925.985 parámetros. La release incluye los pesos ONNX en FP32 (aproximadamente 11,34 MB distribuidos en tres grafos) junto con el código de inferencia para navegador. La arquitectura sigue un esquema clásico de TTS neuronal no autorregresivo: normalización de texto, diccionario de pronunciación, encoder de fonemas, predictor de duración y prosodia, regulador de longitud y decoder convolucional que proyecta 80 canales mel hacia el vocoder.

Su relevancia actual reside en la viabilidad de TTS completamente local en el cliente, sin llamadas a API ni GPU, con latencia y consumo propios de un entorno web. No obstante, sus métricas de calidad (UTMOS 3,77) quedan por debajo de alternativas ligeras como Tiny Voca, y su cobertura lingüística se limita al inglés con una única voz.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS neuronal no autorregresivo: encoder de fonemas con atencion/convolucion, predictor de duracion y prosodia, regulador de longitud, decoder convolucional y vocoder HiFi-GAN V2 |
| Parametros totales | 2.808.792 (modelo acustico 1.882.807 + vocoder 925.985) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no aplica ventana de contexto textual) |
| Tipos de cuantizacion | FP32 unicamente en esta release (no se publican variantes INT8/FP16) |
| Idiomas soportados | Ingles (una sola voz) |
| Licencia | MIT |
| Formato de pesos | ONNX (tres grafos, FP32, ~11,34 MB) |
| Frecuencia de muestreo | 22.050 Hz, mono |
| Runtime | ONNX Runtime Web, WASM CPU, un solo hilo |
| Fecha de creacion | 2026-11-18 |

## Arquitectura y entrenamiento

El pipeline es un TTS en dos etapas. La primera etapa, el modelo acustico, parte de tokens de fonema y estres generados por normalizacion de texto y un diccionario de pronunciacion. Emplea embeddings de anchura 160, cuatro bloques de texto con atencion y convolucion, predictores de duracion y prosodia a nivel de fonema, un regulador de longitud y seis bloques convolucionales de frames. La proyeccion final produce 80 canales mel. El decoder predice tono (pitch), sonoridad (voicing) y energia como parte de su condicionamiento. La segunda etapa es el vocoder HiFi-GAN LJ_V2 preentrenado, que permanece congelado y convierte el mel en forma de onda a 22.050 Hz.

El entrenamiento del componente acustico se realizo desde inicializacion aleatoria sobre 12.134 grabaciones de entrenamiento de LJSpeech, con 10.000 actualizaciones y semilla fija 2718. Durante el entrenamiento el decoder acustico se condiciona a la prosodia grabada; en inferencia utiliza sus propias predicciones. No se empleo audio sintetico de profesor en esta ejecucion. La model card indica que el sistema completo incorpora pesos preentrenados (el vocoder), mientras que solo el componente acustico se entreno desde cero. No se documenta el uso de RLHF ni DPO, algo esperable en un TTS.

## Capacidades

- Sintesis de voz en ingles a partir de texto, con salida mono a 22.050 Hz.
- Control de entrega (delivery) mediante ajuste de velocidad, tono (pitch) y energia.
- Preprocesamiento en navegador de horas, fechas, precios y unidades comunes.
- Estimacion de pronunciacion para palabras desconocidas y manejo automatico de compuestos limitado a cuatro palabras no familiares previamente probadas.
- Ejecucion completamente local en CPU del navegador mediante ONNX Runtime Web (WASM, un hilo).
- Integracion mediante Web Worker (`worker.mjs`) con verificacion de hashes de assets descargados y devolucion de chunks de audio en `Float32Array`.
- Generacion de WAV descargable desde la demo y el ejemplo incluido.
- No soporta tool calling, function calling, agentes, vision, audio de entrada ni modo de razonamiento: es exclusivamente un modelo TTS.
- No soporta multiples voces ni estilos emocionales aprendidos.

## Casos de uso

- Lectura por voz de articulos y documentacion en el navegador: el modelo puede sintetizar parrafos completos sin salir del cliente, aprovechando su ejecucion en CPU WASM y su tamano de ~11 MB, lo que permite cargarlo como asset estatico.
- Accesibilidad web para usuarios con discapacidad visual: al ejecutarse localmente y sin cuenta ni GPU, se puede integrar en sitios que requieran lectura de contenido sin enviar texto a servidores externos, reduciendo exposicion de datos.
- Aplicaciones educativas de idiomas: la sintesis de frases en ingles con control de velocidad y tono permite generar ejemplos de pronunciacion ajustables, aunque la calidad UTMOS 3,77 limita su uso como referencia nativa.
- Prototipado rapido de interfaces de voz: equipos que necesiten validar flujos conversacionales pueden usar el modelo como placeholder local antes de integrar un TTS de mayor calidad, gracias a su licencia MIT y a la demo lista para servir con `python -m http.server`.
- Sistemas offline o de baja conectividad: al no requerir API en la nube, encaja en escenarios de campo, kioscos o aplicaciones PWA donde la conectividad es intermitente y el coste de GPU es prohibitivo.
- Generacion de avisos y notificaciones cortas en ingles: la capacidad de preprocesar horas, fechas y precios lo hace util para leer alertas estructuradas (por ejemplo, "el pedido llega el 12 de marzo a las 18:00") en paneles de administracion.
- Integracion en herramientas de desarrollo como previsualizacion de texto a voz en editores o generadores de contenido, donde el coste por inferencia debe ser cero y la latencia no critica.

## Benchmarks y rendimiento

La model card reporta una evaluacion sobre 48 textos fijos en ingles repartidos en seis categorias, con UTMOS22 como juez automatico y Whisper small.en a 16 kHz mono para el calculo de WER. Los 48 outputs de SmollerTTS se completaron correctamente.

| Modelo / voz | Parametros | UTMOS (intervalo 95%) | WER de corpus |
|---|---:|---:|---:|
| SmollerTTS | 2,81 M | 3,77 (3,68-3,86) | 0,92% |
| Tiny Voca F2 | 4,54 M | 4,43 (4,41-4,46) | 0,26% |
| Tiny Voca M2 | 4,54 M | 4,33 (4,28-4,37) | 0,39% |

Los intervalos se obtuvieron con 10.000 replicas de bootstrap estratificado sobre el panel de textos, no sobre variabilidad de semilla o hablante. El WER original de SmollerTTS era 1,71% antes de aplicar una pasada simetrica de formateo para puntuacion temporal y abreviaturas de unidades. El recuento de parametros de Tiny Voca excluye su modelo de pronunciacion separado. La model card advierte que UTMOS es un predictor automatico de calidad, no un MOS humano, y que un WER bajo no implica habla natural. No se realiza comparacion de velocidad entre el runtime de navegador y el runtime nativo en PyTorch de Tiny Voca.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo corre en CPU. Los pesos FP32 ocupan ~11,34 MB en disco y una cantidad similar en memoria, mas los assets de runtime y diccionarios.
- GPU recomendadas: ninguna necesaria. El diseno apunta a CPU de navegador.
- Cabe en cualquier CPU consumer moderna, incluidos portatiles de gama baja y dispositivos moviles con soporte WASM; el requisito practico es un navegador con WebAssembly y Web Workers.
- Opciones de despliegue: ONNX Runtime Web (WASM, un hilo) mediante `worker.mjs`; servidor estatico local (`python -m http.server`) o HTTPS. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles. La model card no publica mediciones de velocidad y advierte que no compara su runtime de navegador con el de Tiny Voca.
- Nota de configuracion: mantener desactivadas las optimizaciones de grafo de ONNX Runtime, tal como se configura en `engine.mjs`; otras opciones de fusion alteraron la salida en las pruebas de paridad del modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Idioma / voces | UTMOS | WER | Licencia | Entorno |
|---|---:|---|---:|---:|---|---|
| SmollerTTS | 2,81 M | Ingles / 1 voz | 3,77 | 0,92% | MIT | Navegador, CPU WASM |
| Tiny Voca F2 | 4,54 M | Ingles / 1 voz | 4,43 | 0,26% | no disponible | Runtime nativo PyTorch |
| Tiny Voca M2 | 4,54 M | Ingles / 1 voz | 4,33 | 0,39% | no disponible | Runtime nativo PyTorch |

La comparativa se limita a Tiny Voca, las unicas alternativas con datos en la informacion disponible. SmollerTTS es el mas pequeno y el unico disenado explicitamente para navegador, pero obtiene peor UTMOS y WER que ambas voces de Tiny Voca. Para otros TTS ligeros (Piper, VITS reducidos) no se dispone de datos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Calidad limitada: UTMOS 3,77 frente a 4,33-4,43 de Tiny Voca; la model card subraya que un WER bajo no garantiza habla natural.
- Una sola voz y un solo idioma (ingles); no hay soporte multilingue ni cambio de hablante.
- Los controles de entrega ajustan duracion, tono y energia, pero no anaden hablantes ni estilos emocionales aprendidos.
- Manejo automatico de compuestos limitado a cuatro palabras no familiares previamente probadas; el resto depende de estimaciones de pronunciacion, con riesgo de errores en terminos tecnicos o nombres propios.
- Preprocesamiento de texto limitado a horas, fechas, precios y unidades comunes; no se documenta cobertura de otros formatos (por ejemplo, numeros romanos o notacion cientifica).
- Riesgo de alucinacion acustica y artefactos propios de un modelo entrenado solo con 10.000 actualizaciones y 12.134 grabaciones de LJSpeech: posible inestabilidad en frases largas o atipicas.
- Sesgos derivados del corpus LJSpeech (lectura de un unico hablante en ingles, dominio de audiolibros), que pueden trasladarse a la prosodia y al estilo.
- Licencia MIT permite uso comercial, pero el vocoder preentrenado HiFi-GAN LJ_V2 conserva su propia procedencia; conviene verificar los terminos del vocoder y del corpus LJSpeech antes de un despliegue comercial.
- No es un modelo de Transformers `pipeline()`: requiere un pipeline ONNX personalizado y no ofrece endpoint de inferencia en Hugging Face.
- La configuracion de ONNX Runtime debe mantener las optimizaciones de grafo desactivadas; otras fusiones alteran la salida segun las pruebas de paridad del autor.
- El repositorio figura con 0 descargas y 5 likes en el momento de la consulta; es un proyecto reciente y poco contrastado por la comunidad.
- No se publican mediciones de latencia ni throughput, lo que dificulta planificar presupuestos de rendimiento en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dunli5107/SmollerTTS
- Demo en vivo: https://dunlichan.com/projects/smollertts/
- Repositorio de codigo fuente: https://github.com/Ehdunhackme/SmollerTTS
- Sitio del autor: https://dunlichan.com/
- Diagrama interactivo de arquitectura: https://dunlichan.com/projects/smollertts/#architecture-title
- Textos de evaluacion: https://huggingface.co/dunli5107/SmollerTTS/blob/main/evaluation/prompts.json
- Resultados por clip: https://huggingface.co/dunli5107/SmollerTTS/blob/main/evaluation/results.json
- Protocolo de evaluacion: https://huggingface.co/dunli5107/SmollerTTS/blob/main/evaluation/protocol.json
- Paper HiFi-GAN (arXiv:2006.04558): https://arxiv.org/abs/2006.04558
- Paper de referencia sobre TTS (arXiv:2204.02152): https://arxiv.org/abs/2204.02152

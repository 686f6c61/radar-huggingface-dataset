# mmalicki/kanade-tiny-25hz

## Resumen

Kanade Tiny 25 Hz es un modelo generativo de audio (vocoder neuronal) desarrollado por el usuario mmalicki, disenado para convertir una secuencia de identificadores discretos de contenido Kanade a 25 Hz en audio PCM mono a 24 kHz. Cada identificador representa 40 ms de audio, equivalentes a 960 muestras, y el modelo actua como decodificador de voz: el frontend de texto o el generador de tokens queda fuera de su alcance.

El modelo se entrena mediante destilacion sobre el dataset LJSpeech (pares de entrenamiento en mmalicki/kanade-25hz-clean-distill) usando una unica voz de referencia (LJ001-0015), por lo que solo aprende una identidad vocal. La variante Tiny tiene 1.031.042 parametros en el generador y se distribuye con exportacion a ONNX y soporte WASM para ejecucion en navegador. Su relevancia actual radica en la sintesis de voz de baja latencia en el cliente: los benchmarks publicados muestran un coste medio de 2,57 ms por identificador en CPU, dentro del presupuesto de 40 ms por paso.

Existen dos versiones: v1 con checkpoints de forma de onda y GAN, y v2 con excitacion armonica y fuente de fase continua. El modelo esta etiquetado solo para ingles y su licencia no esta declarada en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Generador neuronal de audio (vocoder) con decodificacion por identificadores; v2 usa excitacion armonica con fuente de fase continua |
| Parametros totales | 1.031.042 (variante Tiny v1); variante Base: 2.141.058 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 52 identificadores pasados y 4 futuros (160 ms de futuro); 1 identificador = 40 ms = 960 muestras |
| Tipos de cuantizacion | No disponible (exportacion ONNX en FP32) |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | PyTorch (.pt), ONNX, WASM |

## Arquitectura y entrenamiento

El modelo es un vocoder generativo que consume identificadores Kanade en el rango 0 a 12799 y produce 24 kHz mono PCM. La variante Tiny emplea canales de 128 / 96 / 64 a 25 / 50 / 100 Hz respectivamente, frente a 192 / 128 / 96 de la variante Base. La version v2 sustituye parte del pipeline por excitacion armonica con una fuente de fase continua.

El entrenamiento se realiza en tres fases con objetivos distintos: fase acustica (30.000 actualizaciones por defecto, con mel del profesor, log F0 en frames sonoros y BCE sonoro/sordo), fase de forma de onda (30.000 actualizaciones con magnitud multirresolucion, log mel, convergencia espectral y perdidas acusticas auxiliares) y fase GAN (100.000 actualizaciones con perdida hinge y feature matching). Se usa batch 8, hasta 96 identificadores objetivo por ejemplo y autocast BF16 en GPUs compatibles, con FFT y perdidas de reconstruccion en FP32. La validacion usa 16 enunciados fijos cada 2.000 actualizaciones y en cada frontera de fase.

## Capacidades

- Sintesis de voz a partir de identificadores discretos Kanade a 25 Hz (conversion de tokens a audio PCM mono a 24 kHz).
- Generacion de audio en tiempo real en navegador mediante ONNX Runtime Web y WASM.
- Una unica voz de referencia (LJ001-0015): no soporta clonacion ni multiples hablantes.
- Soporte de inferencia en CPU y GPU con exportacion ONNX verificada frente a PyTorch en 1, 8, 25 y 97 identificadores.
- Procesamiento por chunks y por enunciados completos, incluidos streams cortos.
- No soporta tool calling, agentes, vision, audio de entrada ni razonamiento multi-paso: es exclusivamente un decodificador de audio.

## Casos de uso

- Sintesis de voz en el navegador: el modelo se ejecuta con ONNX Runtime Web y WASM en Chromium headless, con 2,57 ms de media por identificador, lo que permite reproducir voz generada en el cliente sin servidor de inferencia.
- Integracion en pipelines TTS: un frontend de texto o generador de tokens externo produce los identificadores Kanade y Kanade Tiny los convierte a PCM de 24 kHz para aplicaciones de lectura en voz alta.
- Asistentes de voz de baja latencia: el presupuesto de 40 ms por identificador y la ventana de 4 identificadores futuros (160 ms) permiten streaming casi en tiempo real con buffering minimo.
- Prototipado de sistemas de voz en investigacion: al ser un modelo pequeno (1,03 M de parametros) y entrenable con un script incluido, sirve como base para experimentar con destilacion de vocoders.
- Generacion de audio para pruebas automatizadas: la exportacion ONNX y la verificacion frente a PyTorch facilitan la inclusion en tests de regresion de pipelines de audio.
- Aplicaciones embebidas o de borde: el tamano reducido del generador y la ejecucion en CPU permiten desplegar sintesis de voz en dispositivos sin GPU dedicada.

## Benchmarks y rendimiento

| Variante | Canales 25 / 50 / 100 Hz | Parametros del generador | Media por ID | p95 por ID | Primera llamada |
|---|---|---:|---:|---:|---:|
| Base | 192 / 128 / 96 | 2.141.058 | 3,04 ms | 3,70 ms | 85,8 ms |
| Tiny | 128 / 96 / 64 | 1.031.042 | 2,57 ms | 3,60 ms | 74,3 ms |

Mediciones realizadas con Chromium headless 134, Intel Xeon Gold 6133, ONNX Runtime Web 1.22.0, FP32, WASM con un hilo y sintesis en JavaScript. Cada medicion usa 5 llamadas de calentamiento y 30 medidas. La primera llamada alimenta cinco identificadores para emitir los primeros 40 ms e incluye la inicializacion del historial, excluyendo la carga del modelo y el tiempo de obtencion de los identificadores. No se han publicado resultados de benchmarks de calidad (MOS, MCD u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 1,03 M de parametros en FP32 el generador ocupa unos pocos MB, pero el repo completo pesa 1,5 GB por incluir checkpoints, datos y artefactos.
- GPU recomendadas: no se especifican; el entrenamiento usa BF16 en GPUs compatibles y se ha probado con PyTorch 2.8.0+cu128.
- Cabe en GPU de consumo: si, dado el tamano del generador; no se indican modelos concretos.
- Opciones de despliegue: ONNX Runtime Web (WASM), PyTorch, exportacion ONNX mediante export.py y setup_web.py.
- Latencia y throughput: 2,57 ms de media por identificador (Tiny) y 3,04 ms (Base) en CPU Xeon Gold 6133 con WASM de un hilo; primera llamada de 74,3 ms (Tiny) y 85,8 ms (Base).
- Almacenamiento para entrenamiento completo: unos 15 GB libres adicionales para shards, cache y checkpoints.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. La unica comparacion interna disponible es entre las variantes Base y Tiny del propio modelo:

| Variante | Parametros | Media por ID | Primera llamada |
|---|---:|---:|---:|
| Base | 2.141.058 | 3,04 ms | 85,8 ms |
| Tiny | 1.031.042 | 2,57 ms | 74,3 ms |

## Limitaciones y advertencias

- Una sola voz: el modelo aprende unicamente la voz de referencia LJ001-0015; no permite clonacion ni cambio de hablante.
- Solo ingles: el modelo esta etiquetado para en y no se declaran otros idiomas.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; conviene contactar con el autor antes de usarlo en produccion.
- Dependencia de un frontend externo: el modelo no genera texto ni identificadores; necesita un generador de tokens Kanade externo.
- Latencia adicional en produccion: la red requiere 4 identificadores futuros (160 ms) y hay que sumar el buffering de reproduccion y la generacion de tokens.
- Riesgo de artefactos: los pesos de smoke-test no estan entrenados y producen ruido; solo deben usarse los checkpoints best-wave.pt o best-gan.pt tras escuchar ambos.
- Reproducibilidad numerica: distintos dispositivos pueden dar resultados numericos diferentes aunque se reutilice la misma receta.
- Sin benchmarks de calidad publicados: no hay datos de MOS ni de fidelidad espectral en la informacion disponible.
- Sesgos: no se documentan sesgos conocidos, pero al entrenarse con LJSpeech (lectura de un solo hablante) hereda las caracteristicas de ese corpus.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mmalicki/kanade-tiny-25hz
- Dataset de entrenamiento: https://huggingface.co/datasets/mmalicki/kanade-25hz-clean-distill
- Modelo profesor Kanade Clean: https://huggingface.co/frothywater/kanade-25hz-clean
- Checkpoints v1: https://huggingface.co/mmalicki/kanade-tiny-25hz/tree/main/runs/base/checkpoints
- Run de entrenamiento v2: https://huggingface.co/mmalicki/kanade-tiny-25hz/tree/main/runs/v2
- Instrucciones v2: https://huggingface.co/mmalicki/kanade-tiny-25hz/blob/main/runs/v2/README.md
- Log de metricas Base: https://huggingface.co/mmalicki/kanade-tiny-25hz/blob/main/checks/base-metrics.jsonl
- Log de metricas Tiny: https://huggingface.co/mmalicki/kanade-tiny-25hz/blob/main/checks/tiny-metrics.jsonl

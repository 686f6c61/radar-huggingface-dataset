# mmalicki/kanade-tiny-25hz

## Resumen

Kanade Tiny 25 Hz es un generador neuronal de voz (vocoder) desarrollado por el usuario de Hugging Face mmalicki. Su funcion es convertir una secuencia de identificadores discretos de contenido Kanade (IDs en el rango 0-12799, uno cada 40 ms, es decir 960 muestras a 24 kHz) en audio PCM mono a 24 kHz. No incluye frontend de texto ni generador de tokens: esos componentes son externos.

El modelo se ha destilado a partir de Kanade Clean (frothywater/kanade-25hz-clean) usando pares de entrenamiento de LJSpeech con una unica voz de referencia (LJ001-0015), de modo que el estudiante aprende una sola voz y en inferencia solo recibe IDs. La variante Tiny tiene 1.031.042 parametros en el generador y se distribuye con exportacion a ONNX y soporte WASM para ejecucion en navegador.

Es relevante por su enfoque de despliegue en el borde: el proyecto publica mediciones en Chromium headless con ONNX Runtime Web (FP32, WASM, un hilo) donde la variante Tiny cumple el presupuesto de 40 ms por ID (media de 2,57 ms, p95 de 3,60 ms). No obstante, el propio autor advierte de que los pesos de voz entrenados estan pendientes y que la calidad del habla no se ha evaluado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Generador neuronal de audio (vocoder) con modulos a 25/50/100 Hz; detalles internos no disponibles |
| Parametros totales | 1.031.042 (variante Tiny); 2.141.058 (variante Base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; ventana de 52 IDs pasados y 4 futuros (160 ms de futuro) |
| Tipos de cuantizacion | No disponible (exportacion ONNX en FP32) |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | PyTorch (.pt) y ONNX; ejecucion web via ONNX Runtime Web + WASM |

## Arquitectura y entrenamiento

El modelo es un generador de forma de onda que opera sobre IDs discretos de Kanade a 25 Hz. Cada ID representa 40 ms (960 muestras a 24 kHz) y el rango valido es 0-12799. El generador procesa una ventana con 52 IDs de historial y 4 IDs futuros (160 ms), que se excluyen de las perdidas de objetivo y se usan solo como contexto. La arquitectura interna (tipo de bloques, atencion, convoluciones) no se detalla en la informacion disponible.

El entrenamiento es por destilacion desde Kanade Clean sobre pares de LJSpeech con una unica embedding de referencia (LJ001-0015). El proceso tiene tres fases: acustica (30.000 actualizaciones por defecto, con perdidas de mel del profesor, log F0 en tramas sonoras y BCE voiced/unvoiced), forma de onda (30.000 actualizaciones, con perdidas multi-resolucion de magnitud, log mel, convergencia espectral y auxiliares acusticas) y GAN (100.000 actualizaciones, con perdida hinge de generador y feature matching). Se usa batch 8, hasta 96 IDs objetivo por ejemplo y autocast BF16 en GPU, con FFT y perdidas de reconstruccion en FP32. El autor indica que las comprobaciones publicadas corresponden a seis pasos de optimizacion sobre un subconjunto pequeno y miden correccion de implementacion y velocidad, no calidad.

## Capacidades

- Sintesis de voz a partir de IDs discretos Kanade (0-12799), salida PCM mono a 24 kHz.
- Generacion en tiempo real: la variante Tiny cumple el presupuesto de 40 ms por ID en CPU de servidor con WASM de un hilo.
- Ejecucion en navegador mediante ONNX Runtime Web y WebAssembly.
- Exportacion a ONNX con verificacion numerica frente a PyTorch (error absoluto maximo de PCM inferior a 2e-8 en el fixture de humo).
- Voz unica fija (la de referencia LJ001-0015); no hay control de hablante ni de estilo.
- No soporta tool calling, agentes, vision, audio de entrada ni razonamiento multi-paso: es exclusivamente un decodificador de audio.
- Soporte de ingles unicamente, condicionado por el dataset LJSpeech.

## Casos de uso

- Sintesis de voz en el navegador: el modelo se ejecuta con ONNX Runtime Web y WASM, por lo que puede integrarse en aplicaciones web que reciban IDs Kanade de un servidor y reproduzcan audio localmente sin enviar PCM por la red.
- Vocoder en pipelines TTS de dos etapas: un generador de tokens Kanade (externo) produce IDs a 25 Hz y Kanade Tiny los convierte en audio a 24 kHz con una latencia de red de 160 ms de futuro mas el buffering de reproduccion.
- Prototipado de sistemas de voz en el borde: al ocupar 1,03 M de parametros y ejecutarse en CPU con WASM, es adecuado para dispositivos con recursos limitados donde no cabe un vocoder de mayor tamano.
- Evaluacion de latencia y presupuesto de tiempo real: el proyecto incluye benchmark.py y fixtures de verificacion, utiles para medir el cumplimiento del presupuesto de 40 ms por ID en hardware objetivo antes de desplegar.
- Investigacion en destilacion de vocoders: el codigo de entrenamiento en tres fases (acustica, forma de onda, GAN) y los registros de metricas permiten reproducir y comparar recetas de destilacion sobre LJSpeech.
- Generacion de audio de referencia para pruebas de integracion: los scripts decode.py y export.py permiten producir WAV y ONNX a partir de checkpoints para validar cadenas de procesamiento de audio.
- No es adecuado para atencion al cliente, generacion de codigo ni tareas de texto: carece de frontend de texto y de generador de tokens.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad de voz en la informacion disponible. El autor indica explicitamente que la calidad del habla queda sin evaluar. Los unicos datos publicados son de velocidad e implementacion:

| Variante | Canales a 25 / 50 / 100 Hz | Parametros del generador | Media por ID | p95 por ID | Primera llamada |
|---|---|---|---|---|---|
| Base | 192 / 128 / 96 | 2.141.058 | 3,04 ms | 3,70 ms | 85,8 ms |
| Tiny | 128 / 96 / 64 | 1.031.042 | 2,57 ms | 3,60 ms | 74,3 ms |

Mediciones con Chromium headless 134, Intel Xeon Gold 6133, ONNX Runtime Web 1.22.0, FP32, WASM con un hilo y sintesis en JavaScript. Cada tiempo usa 5 llamadas de calentamiento y 30 mediciones. La primera llamada alimenta cinco IDs para emitir los primeros 40 ms e incluye la inicializacion del historial, pero excluye la carga del modelo y el tiempo de obtencion de los IDs.

## Requisitos de hardware

- VRAM estimada: no disponible; con 1,03 M de parametros en FP32 el peso del modelo es de aproximadamente 4 MB, por lo que cabe en cualquier GPU consumer y en CPU.
- GPU recomendadas: no se especifican; el entrenamiento usa BF16 en GPU y el benchmark se ha hecho en CPU (Intel Xeon Gold 6133). Cualquier GPU con soporte de PyTorch 2.8.0+cu128 sirve para las comprobaciones.
- Cabe en GPU consumer: si, con margen amplio; el cuello de botella es la latencia de ejecucion, no la memoria.
- Opciones de despliegue: PyTorch (decode.py), exportacion a ONNX (export.py), ONNX Runtime Web con WASM en navegador (setup_web.py, benchmark.py) y Playwright con Chromium para las pruebas.
- Latencia y throughput: 2,57 ms de media y 3,60 ms p95 por ID en la variante Tiny en el hardware de prueba; primera llamada de 74,3 ms. A esto se anaden 160 ms de futuro (4 IDs) y el buffering de reproduccion.
- Almacenamiento para entrenamiento completo: unos 15 GB libres adicionales al entorno de Python para shards, cache y checkpoints.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de otros vocoders ni comparativas con modelos de la misma categoria.

## Limitaciones y advertencias

- Los pesos de voz entrenados estan pendientes: el repositorio publica codigo, checks y resultados de prueba, no un modelo listo para produccion.
- La calidad del habla no se ha evaluado; las comprobaciones publicadas usan seis pasos de optimizacion y miden correccion de implementacion y velocidad.
- Las salidas del modo smoke son ruido sin entrenar y no deben reproducirse.
- Voz unica fija (LJ001-0015): no hay control de hablante, estilo ni prosodia.
- Solo ingles, condicionado por LJSpeech.
- Requiere un frontend de texto y un generador de tokens Kanade externos; el modelo no procesa texto.
- La licencia no esta indicada en la informacion disponible, por lo que no puede confirmarse el uso comercial.
- La latencia real incluye 160 ms de futuro, buffering de reproduccion y el tiempo de generacion de tokens, ademas de los tiempos medidos por ID.
- Las diferencias numericas entre dispositivos pueden variar aunque se reutilice la misma receta de entrenamiento.
- El proyecto no publica datos de sesgos; al estar entrenado solo con LJSpeech, la cobertura de acentos y variedades del ingles es limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mmalicki/kanade-tiny-25hz
- Dataset de destilacion: https://huggingface.co/datasets/mmalicki/kanade-25hz-clean-distill
- Modelo profesor Kanade Clean: https://huggingface.co/frothywater/kanade-25hz-clean
- Checks de la variante Base: ./checks/base.json
- Checks de la variante Tiny: ./checks/tiny.json
- Registro de metricas Base: ./checks/base-metrics.jsonl
- Registro de metricas Tiny: ./checks/tiny-metrics.jsonl

# FixedSeed/lattice-audio

## Resumen

Lattice audio es un repositorio de exportaciones ONNX de modelos de analisis musical empleados por la aplicacion Lattice, desarrollada por FixedSeed. No se trata de un modelo de lenguaje, sino de un paquete de dos modelos especializados de audio: Beat This (seguimiento de pulsos y tiempos fuertes) y Hybrid Transformer Demucs (separacion de fuentes musicales). Ambos se distribuyen como pesos ONNX en fp32, listos para inferencia con ONNX Runtime, y se descargan bajo demanda desde la aplicacion.

El interes del repositorio es practico: ofrece versiones portables y verificadas numericamente de dos modelos de referencia en el estado del arte de la investigacion musical (ISMIR 2024 e ICASSP 2023), con tolerancias documentadas frente a las implementaciones originales en PyTorch (1e-5 para Beat This y 2e-4 para HTDemucs). Esto facilita su integracion en aplicaciones de escritorio, moviles o servicios sin depender del ecosistema PyTorch.

El repositorio ocupa 0,3 GB y no incluye pipeline declarado en Hugging Face. La licencia es MIT, heredada de los modelos originales, lo que permite uso comercial. No hay informacion sobre idiomas ni sobre benchmarks propios mas alla de las tolerancias de exportacion y la calidad de separacion reportada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Beat This: red neuronal para beat tracking sin postprocesado DBN. HTDemucs: transformer hibrido (rama temporal convolucional + rama espectral con atencion) para separacion de fuentes |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; Beat This procesa fragmentos de 1500 frames (30 s) y HTDemucs segmentos de 7,8 s |
| Tipos de cuantizacion | solo fp32 (opset 17) |
| Idiomas soportados | no disponible (audio, no texto) |
| Licencia | MIT |
| Formato de pesos | ONNX (opset 17, fp32) |

## Arquitectura y entrenamiento

Beat This es un modelo de seguimiento de pulsos que evita el postprocesado con redes bayesianas dinamicas (DBN) habitual en sistemas anteriores. Trabaja sobre espectrogramas log-mel de audio mono a 22,05 kHz: STFT de 1024 muestras con ventana Hann periodica, hop de 441 (50 frames por segundo), 128 bandas mel slaney entre 30 Hz y 11 kHz, y escala logaritmica con `log(1 + 1000 * x)`. Produce logits por frame para pulso y tiempo fuerte. Se entreno con fragmentos de 1500 frames (30 s); para piezas mas largas se trocea en bloques con solape de 6 frames en cada borde y se seleccionan picos maximos en ±3 frames con logit superior a 0. La exportacion a ONNX reproduce la salida de PyTorch con error maximo de 1e-5.

HTDemucs es el modelo de separacion de fuentes de Meta AI, un transformer hibrido con una rama temporal y otra espectral. La exportacion ONNX omite las STFT e inverse STFT, que ONNX no puede expresar con numeros complejos, por lo que el usuario debe calcularlas fuera del grafo. La entrada `mix` es un segmento estereo de 7,8 s a 44,1 kHz (343980 muestras) y `spec` es su espectrograma con STFT de 4096, hop de 1024 y ventana Hann periodica, con partes real e imaginaria por canal. Las salidas son los stems en dominio espectral y temporal, que se combinan mediante inverse STFT. Las canciones se dividen en segmentos con solape de un cuarto y mezcla triangular, como en `demucs.apply.apply_model`. La separacion completa coincide con la referencia a 45-53 dB SDR por stem.

## Capacidades

- Seguimiento de pulsos (beat tracking) y deteccion de tiempos fuertes (downbeats) sobre audio musical.
- Separacion de fuentes en cuatro stems: bateria, bajo, otros y voz.
- Procesamiento de audio mono a 22,05 kHz (Beat This) y estereo a 44,1 kHz (HTDemucs).
- Inferencia via ONNX Runtime en multiples plataformas, sin dependencia de PyTorch.
- Procesamiento por bloques con solape para piezas de duracion arbitraria.
- No soporta tool calling, agentes, texto ni vision; son modelos puramente de audio.

## Casos de uso

- Aplicaciones de DJ y mezcla: Beat This permite alinear pulsos entre pistas para beatmatching automatico, con deteccion de downbeats que facilita el phrase matching.
- Edicion musical asistida: HTDemucs separa una cancion en stems para remezclas, karaoke (aislar voz) o practica instrumental (silenciar bajo o bateria).
- Analisis musicologico: extraccion de rejilla ritmica y estructura de compases para estudios de tempo, swing o metrica en corpus musicales.
- Sincronizacion audiovisual: uso de los downbeats para cortar montajes o animaciones al ritmo de la musica.
- Herramientas de transcripcion y anotacion: preanotacion de pulsos y stems que un usuario revisa despues, reduciendo trabajo manual.
- Produccion musical en el navegador o en movil: al ser ONNX, los modelos pueden ejecutarse con ONNX Runtime Web o en dispositivos sin GPU dedicada, integrados en apps de escritorio como Lattice.
- Investigacion en MIR (music information retrieval): referencia reproducible para comparar sistemas propios frente a Beat This y HTDemucs.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente documenta la fidelidad de la exportacion: Beat This coincide con PyTorch dentro de 1e-5 y HTDemucs dentro de 2e-4, y la separacion completa de una cancion alcanza 45-53 dB SDR por stem frente a `apply_model` con shifts 0.

## Requisitos de hardware

- VRAM estimada: no disponible con precision; el repositorio pesa 0,3 GB en fp32, por lo que la inferencia cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU con soporte ONNX Runtime (CUDA o DirectML); para HTDemucs conviene al menos 4-8 GB de VRAM para procesar segmentos de 7,8 s con margen.
- Cabe en GPU de consumo: si, incluidas RTX 3060, RTX 4060 o superiores; tambien puede ejecutarse en CPU, con mayor latencia.
- Opciones de despliegue: ONNX Runtime (CPU, CUDA, DirectML, CoreML, Web), integracion en aplicaciones de escritorio y moviles.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tarea | Parametros | Contexto/ventana | Licencia | Formato |
|---|---|---|---|---|---|
| Lattice audio (Beat This + HTDemucs) | Beat tracking y separacion de fuentes | no disponible | 30 s (beat) / 7,8 s (stems) | MIT | ONNX |
| Beat This original (PyTorch) | Beat tracking | no disponible | 30 s | MIT | PyTorch |
| HTDemucs original (PyTorch) | Separacion de fuentes | no disponible | 7,8 s | MIT | PyTorch |
| Demucs v3 / v4 (referencia) | Separacion de fuentes | no disponible | variable | MIT | PyTorch |

La ventaja de Lattice audio frente a los originales es la portabilidad ONNX y la verificacion numerica documentada; la desventaja es la ausencia de las STFT integradas en HTDemucs, que obliga a implementarlas fuera del grafo.

## Limitaciones y advertencias

- HTDemucs no incluye STFT ni inverse STFT en el grafo ONNX; el usuario debe calcularlas con la configuracion exacta indicada o los resultados diferiran.
- Beat This espera un preprocesado muy especifico (ventana, hop, bandas mel, escala); un preprocesado distinto degrada la deteccion de pulsos.
- La calidad de separacion puede variar segun el genero musical y la mezcla; la cifra de 45-53 dB SDR es de fidelidad frente a la referencia, no de calidad absoluta.
- No hay informacion sobre sesgos, idiomas ni rendimiento en dominios no musicales.
- Aunque la licencia es MIT, conviene revisar las licencias de los modelos originales y de los datos de entrenamiento para uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria independiente.
- No apto para tareas de texto, razonamiento o vision.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/FixedSeed/lattice-audio
- Aplicacion Lattice: https://fixedseed.com/lattice
- Beat This (codigo original): https://github.com/CPJKU/beat_this
- Demucs (codigo original): https://github.com/facebookresearch/demucs

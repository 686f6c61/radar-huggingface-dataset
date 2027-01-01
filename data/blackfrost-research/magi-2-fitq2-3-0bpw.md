# Blackfrost-Research/MAGI-2-FITQ2-3.0bpw

## Resumen

MAGI-2-FITQ2-3.0bpw es una cuantizacion comunitaria de alta fidelidad del modelo `sand-ai/MAGI-2`, un DiT (Diffusion Transformer) MoE conjunto de audio y video de 482.000 millones de parametros totales, con 27.000 millones activos. Lo publica Blackfrost-Research, un tercero independiente que no mantiene ninguna relacion oficial con Sand AI, y constituye una conversion pura de pesos sin reentrenamiento, sin adaptadores y sin modificaciones de alineamiento.

El modelo base resuelve la generacion conjunta de video y audio (la pipeline declarada en el Hub es image-to-video) con calidad de audio y video sincronizados. La contribucion de esta version es reducir el tamaño nativo en BF16 de 898,81 GiB (965,09 GB) hasta 175,18 GiB (188,09 GB), un factor de 5,13x, aplicando cuantizacion trellis FITQ 2.0 a unos 3,06 bits por peso. Esto permite ejecutar un modelo de ese orden en hardware compacto: la ficha verifica carga y ejecucion en topologias de 2x y 4x NVIDIA DGX Spark de 128 GB, con picos de memoria reservada de 104,12 GiB y 60,81 GiB por rango respectivamente.

Es relevante ahora porque demuestra que un DiT MoE de 482B destinado a generacion de audio-video puede ejecutarse en nodos basados en Blackwell de memoria unificada con perdida de calidad acustica y visual muy contenida, con cosenos de latentes de 0,9542 (video) y 0,9796 (audio) frente a BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) MoE de atencion multi-cabeza conjunta para audio y video ("Multi-Head MoE DiT") |
| Parametros totales | 482.000 millones (47.022.675.328 por metadatos de pesos del Hub en este repositorio cuantizado) |
| Parametros activos | 27.000 millones |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FITQ 2.0 trellis sin LUT (V = 4, L = 32), aproximadamente 3,06 bits por peso efectivos: `fq3` en capas MoE enrutadas y `fq4p5` en capas densas, atencion y compartidas, con normas, routers, mHC y adaptadores en F32 exacto |
| Idiomas soportados | Ingles y chino (`en`, `zh`) |
| Licencia | MAGI Model Community License Agreement v1.0 (licencia "other"; terminos comunitarios no comerciales y autorizacion obligatoria para uso comercial segun la Seccion III) |
| Formato de pesos | Safetensors (repositorio PyTorch; 3.744 tensores distribuidos en 47 shards) |

## Arquitectura y entrenamiento

El modelo base es un Diffusion Transformer (DiT) con mezcla de expertos (MoE) y atencion multi-cabeza que genera de forma conjunta pistas de video y audio, con un total de 482B de parametros y 27B activos por paso. La ficha del cuantizador indica que los pesos provienen intactos del commit `43a3c128df8df62625dde2742306ce401c3cef34` de `sand-ai/MAGI-2`, sin ajuste fino ni adaptadores LoRA. No se detalla en la informacion disponible el corpus de entrenamiento del modelo base (numero de tokens, composicion del dataset o uso de RLHF/DPO).

La innovacion de esta version esta en la cuantizacion: se aplica FITQ 2.0 con calibracion mediante heuristicas reales de denoising, es decir, matrices de Hessian de entrada (X^T X) calculadas en FP64 a lo largo de trayectorias completas de denoising de 16 pasos del modelo original. El resultado reportado es un error cuadratico medio ponderado (WMSE) medio del 2,52% en `W_gate_up` y del 3,02% en `W_down` de las capas MoE, aproximadamente la mitad que la variante de 2,5 bpw. La conversion pasa la verificacion externa `reader2` (`fitq_read.py`) con 3.744 tensores, 47 shards, 0 filas nulas y valores finitos.

## Capacidades

- Generacion conjunta de video y audio (pipeline `image-to-video`: imagen a video con audio asociado).
- Difusion con trayectorias de denoising de 16 pasos verificadas en la calibracion del cuantizador.
- Generacion de video en resolucion y longitud de 65 fotogramas segun la evaluacion publicada (SSIM de 0,7951 medido sobre los 65 fotogramas).
- Capacidad de audio sincronizado: la ficha reporta correlacion STFT de 0,9493 y delta RMS de -0,84 dB frente al modelo BF16.
- Soporte multilingue limitado a ingles y chino (`en`, `zh`).
- Ejecucion distribuida en topologias multi-nodo de DGX Spark (2x y 4x), con kit de despliegue y decodificador GPU en PyTorch puro incluidos.
- No se documenta en la informacion disponible soporte de tool calling, function calling ni razonamiento multi-paso: es un modelo de generacion generativa, no un asistente de texto.

## Casos de uso

- Generacion de video a partir de imagen con audio sintetico: el modelo produce de forma conjunta la pista de video y la banda sonora, por lo que encaja en flujos de creacion de videos cortos con sonido sincronizado sin un modelo de audio independiente.
- Prototipado de produccion audiovisual en local: con 175,18 GiB de pesos en disco y un pico de 60,81 GiB por rango en un nodo de 4x DGX Spark, un equipo pequeno puede ejecutar el modelo sin depender de API externas.
- Investigacion sobre cuantizacion de DiT MoE: la publicacion incluye metodologia de calibracion por Hessian de entrada en FP64 y mediciones de WMSE, lo que la convierte en una referencia reproducible para estudiar cuantizacion trellis en modelos de difusion grandes.
- Evaluacion de hardware Blackwell y memoria unificada: los datos de carga (25,02 s con ws = 2 y 17,55 s con ws = 4) sirven para planificar despliegues en nodos DGX Spark y validar estrategias de particionado de pesos por rango.
- Conversion de video a video / image-to-video en el sector creativo: la pipeline declarada y los 65 fotogramas evaluados permiten generar clips cortos con audio para storyboards, pruebas de concepto y montajes.
- Benchmarking de fidelidad frente al modelo original: los metricos de PSNR (24,51 dB medio, 45,18 dB en el fotograma 0), SSIM y coseno de latentes permiten comparar esta variante con las de 2,5 bpw y con el BF16 nativo en estudios de calidad.
- Sistema de generacion en local con requisitos de licencia comunitaria: el uso comunitario no comercial esta cubierto por la licencia venida con el modelo; cualquier uso comercial requiere autorizacion segun la Seccion III.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks clasicos (MMLU, HumanEval, GSM8K) en la informacion disponible. La ficha publica unicamente metricas de fidelidad de reconstruccion frente al modelo BF16 nativo:

| Metrica | Valor |
|---|---|
| Tamaño en BF16 nativo (referencia) | 898,81 GiB (965,09 GB) |
| Tamaño cuantizado FITQ 2.0 | 175,18 GiB (188,09 GB), factor 5,13x |
| Bits por peso efectivos | 3,06 bpw |
| PSNR medio (video) | 24,51 dB |
| PSNR en fotograma 0 | 45,18 dB |
| SSIM (65 fotogramas) | 0,7951 |
| Coseno de latentes de video | 0,9542 |
| Coseno de latentes de audio | 0,9796 |
| Correlacion STFT (audio) | 0,9493 |
| Delta RMS (audio) | -0,84 dB |
| WMSE MoE `W_gate_up` | 2,52% |
| WMSE MoE `W_down` | 3,02% |
| Carga en 2x DGX Spark (ws = 2) | 25,02 s; 93,47 GiB de pesos; 104,12 GiB de pico reservado por rango |
| Carga en 4x DGX Spark (ws = 4) | 17,55 s; 52,02 GiB de pesos; 60,81 GiB de pico reservado por rango |

No se reportan tiempos de inferencia por paso de denoising ni throughput de generacion.

## Requisitos de hardware

- VRAM / memoria estimada: 175,18 GiB de pesos en disco. En inferencia distribuida, 93,47 GiB de pesos por rango con `ws = 2` (pico reservado de 104,12 GiB) y 52,02 GiB por rango con `ws = 4` (pico reservado de 60,81 GiB).
- GPU recomendadas: nodos NVIDIA DGX Spark de 128 GB con arquitectura Blackwell, en configuracion de 2x o 4x. La ficha no documenta otra configuracion de GPU.
- Cabe en GPU de consumo: no. Con 175,18 GiB de pesos, ninguna GPU consumer con memoria estandar de 24 o 32 GB puede cargar el modelo; no se documenta una variante que quepa en consumer.
- Opciones de despliegue: decodificador GPU en PyTorch puro incluido en `deployment-kit/`, con lanzador para 2x y 4x Spark. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: tiempos de carga medidos de 25,02 s (ws = 2) y 17,55 s (ws = 4). No se publica latencia por fotograma ni tiempo total de generacion.

## Comparativa con modelos similares

| Aspecto | MAGI-2-FITQ2-3.0bpw | MAGI-2-FITQ2-2.5bpw (Blackfrost-Research) | sand-ai/MAGI-2 (base) |
|---|---|---|---|
| Parametros totales | 482.000 M | 482.000 M | 482.000 M |
| Parametros activos | 27.000 M | 27.000 M | 27.000 M |
| Bits por peso | 3,06 bpw | 2,5 bpw | 16 bits (BF16) |
| Tamaño en disco | 175,18 GiB (188,09 GB) | 147,12 GiB | 898,81 GiB (965,09 GB) |
| Pico de memoria en 2x DGX Spark | 104,12 GiB por rango | 89,51 GiB por rango | No disponible en la informacion dada |
| Calidad frente a BF16 | 24,51 dB PSNR; 0,9542 coseno video; 0,9796 coseno audio | No detallado en la informacion disponible | Referencia |
| Licencia | MAGI Model Community License v1.0 | MAGI Model Community License v1.0 | MAGI Model Community License v1.0 |
| Pipeline | image-to-video | image-to-video | image-to-video |
| Idiomas | en, zh | en, zh | en, zh |

No se dispone de informacion sobre modelos comparables de la misma categoria (otros DiT MoE audio-video de 482B) en la busqueda proporcionada.

## Limitaciones y advertencias

- Licencia comunitaria, no abierta: la MAGI Model Community License Agreement v1.0 impone terminos no comerciales para la redistribucion comunitaria y exige autorizacion expresa para uso comercial (Seccion III), ademas de restricciones de entrenamiento y destilacion (Seccion V.2) y una politica de uso aceptable (Anexo 1). Hay que revisar `LICENSE` y `NOTICE` antes de cualquier despliegue en produccion.
- Modelo no oficial: es una cuantizacion comunitaria de un tercero y no ha sido certificada ni respaldada por Sand AI. No conviene referenciarlo como version oficial de MAGI-2.
- Riesgo de alucinacion: no aplica en el sentido de texto, pero en generacion de video y audio existe riesgo de artefactos visuales y acusticos; la perdida medida (PSNR medio de 24,51 dB, SSIM de 0,7951, delta RMS de -0,84 dB) implica diferencias perceptibles frente al BF16 en fotogramas y audio.
- Cobertura limitada de idiomas: solo ingles y chino; no se documenta soporte de castellano ni de otros idiomas para prompts.
- Sin datos de contexto: no se publica longitud de contexto, lo que limita la planificacion de prompts largos o generaciones de duracion extendida.
- Requisitos de hardware muy especificos: la ejecucion verificada se limita a nodos DGX Spark de 128 GB en configuracion 2x o 4x; no hay verificacion en otras GPU, lo que restringe la portabilidad del despliegue.
- No se publican benchmarks estandar ni tiempos de inferencia, por lo que la comparacion con alternativas fuera de las metricas de fidelidad no es posible con los datos disponibles.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: conviene validar la integridad de los shards y el cumplimiento de la verificacion `reader2` en local antes de confiar en el build.

## Enlaces

- Hugging Face: https://huggingface.co/Blackfrost-Research/MAGI-2-FITQ2-3.0bpw
- Modelo base: https://huggingface.co/sand-ai/MAGI-2
- Variante de 2,5 bpw: https://huggingface.co/Blackfrost-Research/MAGI-2-FITQ2-2.5bpw
- Kit de despliegue (ruta en el repositorio): `deployment-kit/`
- Licencia (ruta en el repositorio): `LICENSE`
- Aviso de atribucion (ruta en el repositorio): `NOTICE`
- Verificador FITQ reader2 citado por el autor: `Morrowmake/fitq` (`reader2/fitq_read.py`)

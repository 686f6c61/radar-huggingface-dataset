# jenila-ai/htdemucs-onnx

## Resumen

HTDemucs (ONNX, FP32 e INT8) es una exportación a formato ONNX del modelo de separación de fuentes musicales HTDemucs de Meta AI, que divide una mezcla estéreo en cuatro pistas (batería, bajo, otros y voz). Lo publica la cuenta jenila-ai y deriva del export FP32 de Ghilda/htdemucs-onnx, a su vez convertido desde los pesos MIT originales de Meta.

La aportación principal es una versión cuantizada dinámicamente a INT8 (pesos de MatMul y Gemm, convoluciones en FP32) pensada para ejecutar el modelo con ONNX Runtime en CPU de teléfono. El resultado reduce el tamaño del fichero a la mitad (de 174 MB a 85 MB) con una diferencia de 35-41 dB SNR respecto al FP32 y un 18 % más de velocidad en un Apple M1 con cuatro hilos.

El modelo tiene una forma de entrada fija (segmento estéreo de 7,8 s a 44,1 kHz, 343.980 muestras) y no incluye STFT/iSTFT: el llamador debe calcular el espectrograma y reconstruir las pistas. Es, por tanto, una pieza de infraestructura para pipelines de separación de audio en dispositivos con recursos limitados, no un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HTDemucs (red híbrida espectro-temporal de Meta AI para separación de fuentes) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de audio; segmento fijo de 7,8 s, 343.980 muestras) |
| Tipos de cuantizacion | FP32 y INT8 (cuantización dinámica de pesos MatMul y Gemm; convoluciones en FP32) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | ONNX (`htdemucs.onnx`, `htdemucs_int8.onnx`) |

## Arquitectura y entrenamiento

HTDemucs es la red híbrida de Demucs de Meta AI que combina una rama espectral (procesamiento sobre STFT) y una rama temporal (procesamiento sobre la forma de onda) para separar una mezcla musical en cuatro pistas. El export ONNX mantiene la topología de la red original, pero fija las formas de entrada: `mix` de forma 1 x 2 x 343.980 (estéreo a 44,1 kHz, 7,8 s) y `mag` de forma 1 x 4 x 2048 x 336 (STFT con n_fft 4096 y hop 1024, representada como canales complejos). La STFT y la iSTFT quedan fuera del grafo, de modo que el usuario debe calcularlas y reconstruir las pistas.

El fichero `htdemucs.onnx` es idéntico byte a byte al export FP32 del commit `850cd894` de Ghilda/htdemucs-onnx, incluido aquí para no depender de otra cuenta. Sobre ese FP32 se aplicó `quantize_dynamic` de ONNX Runtime para obtener `htdemucs_int8.onnx`, cuantizando solo los pesos de MatMul y Gemm a INT8 y dejando las convoluciones en FP32. No se dispone de información sobre el dataset de entrenamiento original, el número de tokens (no aplica) ni si hubo etapas de ajuste fino posteriores; esos datos corresponden al trabajo original de Meta AI y no se detallan en la model card.

## Capacidades

- Separación de fuentes musicales en cuatro pistas: batería, bajo, otros y voz.
- Procesamiento de audio estéreo a 44,1 kHz sobre segmentos de 7,8 s (343.980 muestras).
- Ejecución en CPU mediante ONNX Runtime, con variante INT8 optimizada para CPU de teléfono.
- Entrada espectral precomputada (`mag`, STFT con n_fft 4096 y hop 1024) más forma de onda (`mix`).
- Inferencia determinista con formas de entrada fijas (no admite longitudes variables sin troceado externo).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.
- No incluye STFT/iSTFT; el pipeline de espectrograma y reconstrucción es responsabilidad del llamador.

## Casos de uso

- Separación de pistas en apps móviles de karaoke o edición musical: el modelo INT8 (85 MB) cabe en el almacenamiento de un teléfono y se ejecuta en CPU con ONNX Runtime, procesando la canción por ventanas de 7,8 s con solapamiento.
- Eliminación de voz para crear bases instrumentales: se ejecuta el modelo y se descartan las pistas de voz, conservando batería, bajo y otros; útil en apps de práctica musical o generación de versiones instrumentales.
- Aislamiento de voz para transcripción o doblaje: extraer la pista de voz antes de pasar el audio a un sistema ASR mejora la relación señal-ruido en entornos con música de fondo.
- Extracción de batería o bajo para muestras y remezclas: productores que necesitan stems limpios de un tema concreto pueden obtenerlos localmente sin subir el audio a servicios en la nube.
- Procesamiento por lotes en servidores sin GPU: al ser ONNX, se puede integrar en pipelines con ONNX Runtime en CPU para separar catálogos de canciones, eligiendo FP32 para máxima fidelidad o INT8 para mayor velocidad y menor huella.
- Integración en dispositivos embebidos o edge con presupuesto de memoria reducido: la variante INT8 y la ausencia de dependencias de PyTorch facilitan el despliegue en hardware con pocos recursos.
- Prototipado de investigación en separación de fuentes: el export ONNX permite comparar la calidad del modelo original con la versión cuantizada midiendo diferencias en SNR (35-41 dB) sin montar el stack de PyTorch.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta métricas internas de fidelidad de la cuantización frente al export FP32:

| Metrica | Valor |
|---|---|
| Diferencia SNR, rama espectral (INT8 vs FP32) | 37-41 dB |
| Diferencia SNR, rama temporal (INT8 vs FP32) | 35-40 dB |
| Reduccion de tamano (INT8 vs FP32) | ~50 % (174 MB -> 85 MB) |
| Aceleracion en Apple M1, 4 hilos | ~18 % |

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: no disponible de forma explícita; el fichero INT8 ocupa 84,9 MB y el FP32 174,3 MB, por lo que la memoria de trabajo es del orden de cientos de MB según el runtime.
- GPU recomendadas: no se especifican; el modelo está orientado a CPU (ONNX Runtime) y la cuantización INT8 se hizo pensando en CPU de teléfono.
- Cabe en cualquier GPU consumer (RTX 4090, etc.) y en CPU de portátil o móvil; el caso de uso declarado es CPU móvil.
- Opciones de despliegue: ONNX Runtime (librería declarada `onnxruntime`), en CPU o con ejecución en otros proveedores compatibles con ONNX. No se mencionan vLLM, llama.cpp ni Ollama (no aplican a un modelo de audio).
- Latencia y throughput: solo se conoce un ~18 % de mejora de velocidad del INT8 frente al FP32 en un Apple M1 con cuatro hilos; no hay cifras absolutas de latencia ni de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Cuantizacion | Licencia | Formato |
|---|---|---|---|---|---|
| jenila-ai/htdemucs-onnx (este) | no disponible | Segmento fijo 7,8 s, 44,1 kHz estéreo | FP32 e INT8 | MIT | ONNX |
| Ghilda/htdemucs-onnx | no disponible | Segmento fijo 7,8 s, 44,1 kHz estéreo | FP32 | MIT (heredada de Meta) | ONNX |
| HTDemucs original (facebookresearch/demucs) | no disponible | Variable, con STFT incluida | FP32 (PyTorch) | MIT | PyTorch |

La diferencia clave frente al original de Meta es el formato (ONNX sin STFT/iSTFT y con forma fija) y la disponibilidad de una variante INT8 para CPU. Frente al export de Ghilda, este repositorio replica el FP32 byte a byte y añade el INT8. No se dispone de datos de benchmarks comparativos entre estas variantes más allá de las cifras de SNR y velocidad citadas.

## Limitaciones y advertencias

- La entrada tiene forma fija (7,8 s, 343.980 muestras); procesar audio más largo exige trocear en ventanas y gestionar solapamientos y reconstrucción por parte del llamador.
- No incluye STFT ni iSTFT: hay que calcular el espectrograma con n_fft 4096 y hop 1024 y reconstruir las pistas externamente; un error en esta parte degrada la calidad.
- La cuantización INT8 introduce una diferencia de 35-41 dB SNR respecto al FP32; para usos que exijan máxima fidelidad conviene usar la variante FP32.
- Solo se han publicado métricas de fidelidad de cuantización, no métricas de calidad de separación (SDR, SIR, SAR) en este repositorio; no se puede evaluar el rendimiento musical a partir de la información disponible.
- No hay información sobre sesgos, idiomas ni dominios musicales cubiertos; el modelo está entrenado para música estéreo a 44,1 kHz y puede degradarse en otros formatos o contenidos.
- Licencia MIT: permite uso comercial con atribución y sin garantía; conviene revisar el fichero LICENSE del repositorio y la licencia de los pesos originales de Meta.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia comunitaria de uso ni validación independiente.
- No es un modelo de lenguaje: no admite prompts, tool calling ni razonamiento; cualquier expectativa de ese tipo es inaplicable.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jenila-ai/htdemucs-onnx
- Licencia: https://huggingface.co/jenila-ai/htdemucs-onnx/blob/main/LICENSE
- Export FP32 de referencia: https://huggingface.co/Ghilda/htdemucs-onnx
- Repositorio original de Demucs (Meta AI): https://github.com/facebookresearch/demucs
- Sitio del autor: https://www.jenila.com

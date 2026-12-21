# ahmedihamdy/Ternary-Bonsai-2-4B-MLX-2bit-vision-DFLASH2

## Resumen

Ternary-Bonsai-2-4B-MLX-2bit-vision-DFLASH2 es un paquete de inferencia para Apple Silicon que combina el modelo multimodal de 4B parámetros con pesos ternarios (2 bits) de Prism ML, `prism-ml/Ternary-Bonsai-2-4B-mlx-2bit`, con el drafter DFlash2 entrenado específicamente por Prism ML para esta familia y extraído de `prism-ml/Ternary-Bonsai-2-4B-gguf`. El autor del repositorio, ahmedihamdy, realiza una conversión sin pérdida del drafter BF16 a safetensors y lo empaqueta a 4 bits, integrando ambos componentes en el formato MLX para su uso en macOS.

El problema que resuelve es concreto: los drafters genéricos de Qwen3.5-4B sufren deriva de estados ocultos cuando se emparejan con pesos ternarios de 2 bits, lo que degrada la decodificación especulativa. Al usar el drafter oficial entrenado por Prism ML junto con un árbol de borradores compacto de 8 filas (`[1, 4, 8]`), el paquete alcanza entre 204 y 333 tok/s con una huella en disco de 2,40 GB y 1,8 GB de memoria activa, manteniendo la salida del modelo objetivo 100 % sin pérdida.

Es relevante porque demuestra que la decodificación especulativa funciona de forma fiable sobre cuantización ternaria extrema (2 bits) en hardware de consumo Apple Silicon, un escenario donde hasta ahora los drafters genéricos no rendían. El modelo base es multimodal (image-text-to-text), con 32 capas y 262K de contexto según la telemetría publicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Qwen3.5) con pesos ternarios de 2 bits; drafter DFlash2 de 6 capas (5 de atención deslizante de 4096 + 1 de atención completa, `block_size=16`) |
| Parametros totales | 4B (según el nombre del modelo base; recuento no verificado por el autor del repo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262K (según telemetría de la model card) |
| Tipos de cuantizacion | 2 bits ternario (modelo objetivo); 4 bits (drafter DFlash2, 0,58 GB) + selector Q8 |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (96 safetensors BF16 para el drafter convertido, empaquetados a 4 bits); modelo base también disponible en GGUF |

## Arquitectura y entrenamiento

El modelo objetivo es un transformer multimodal de la familia Qwen3.5 con 32 capas y pesos ternarios de 2 bits, lo que reduce drásticamente la huella de memoria (1,8 GB activos en RAM para las 32 capas según la telemetría). El componente diferencial es el drafter DFlash2: una red de 6 capas con atención deslizante de 4096 tokens en 5 de ellas y una capa de atención completa, con `block_size=16`, entrenada por Prism ML específicamente sobre la familia Bonsai-2-4B en BF16. El autor del repositorio la convierte sin pérdida a 96 safetensors BF16 y la empaqueta a 4 bits (0,58 GB) mediante `astronomical quantize drafter`.

La innovación técnica principal es la combinación de decodificación especulativa con árbol de borradores compacto de 8 filas (`[1, 4, 8]`, `b=7` de verificación) y un motor Metal con registro ordenado para 2 bits. La model card no detalla el número de tokens de entrenamiento del modelo base ni si hubo RLHF o DPO; esa información no está disponible en el repositorio. El drafter se entrenó específicamente para evitar la deriva de estados ocultos que afecta a los drafters genéricos de Qwen3.5-4B sobre pesos ternarios.

## Capacidades

- Generación de texto y razonamiento en inglés, con modo de razonamiento (la model card muestra razonamiento de 4B en tareas de código).
- Generación de código: la model card incluye ejemplos de funciones Python con doctests y fusionado de intervalos.
- Capacidad multimodal image-text-to-text: descripción y resumen de imágenes y capturas de pantalla mediante el flag `--image`.
- Decodificación especulativa con drafter DFlash2 entrenado específicamente, con árbol de borradores compacto y salida 100 % sin pérdida respecto al modelo objetivo.
- Contexto largo de hasta 262K tokens según la telemetría publicada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente, aunque el modo de razonamiento del modelo base es compatible.
- Capacidades multilingües: limitadas al inglés según la etiqueta `language: en`.
- Optimizado para Apple Silicon (MLX, Metal); no se mencionan otras plataformas.

## Casos de uso

- Asistente de código local en Mac: el paquete alcanza 332,8 tok/s en tareas cortas de código con `T=0,7` y 203,8 tok/s en código de 2K tokens, lo que permite usar el modelo como asistente interactivo en un portátil Apple Silicon sin GPU dedicada.
- Resumen y análisis de capturas de pantalla: la capacidad image-text-to-text permite enviar una imagen con `--image screen.png` y obtener una descripción o resumen, útil para documentación técnica o accesibilidad.
- Chat privado con contexto largo: con 262K de contexto y 1,8 GB de memoria activa, el modelo puede mantener conversaciones extensas o procesar documentos largos íntegramente en local, sin enviar datos a la nube.
- Generación de código en pipelines de CI/CD locales: la velocidad de decodificación (271,9 tok/s en modo greedy) hace viable ejecutar el modelo en scripts de generación o revisión de código en máquinas de desarrollo Apple Silicon.
- Prototipado de aplicaciones multimodales: la API local de Astronomical permite integrar el modelo en aplicaciones propias mediante peticiones locales, útil para demos de visión y texto sin coste de API externa.
- Evaluación de cuantización ternaria en investigación: el repositorio sirve como referencia reproducible para estudiar el comportamiento de la decodificación especulativa sobre pesos de 2 bits y comparar drafters específicos frente a genéricos.
- Despliegue en entornos con memoria muy limitada: 2,40 GB en disco y 1,8 GB de RAM activa permiten ejecutar un modelo multimodal de 4B en Macs con 8 GB de memoria unificada.

## Benchmarks y rendimiento

La model card publica mediciones de velocidad de decodificación en Apple Silicon con el motor Metal de Astronomical (2 bits, árbol de borradores de 8 filas, `b=7`, DFlash2 a 4 bits + selector Q8, trayectorias de muestreo idénticas):

| Carga de trabajo | 1 token plano | Qwen3.5-4B genérico (SpaceB-Lab) | DFlash2 oficial PrismML Bonsai-2-4B | Ganancia vs genérico | Aceleración vs plano |
|---|---:|---:|---:|---:|---:|
| Código corto (`T=0,7`) | 93,2 tok/s | 289,2 tok/s (5,95 k/r) | 332,8 tok/s (6,21 k/r) | +15,1 % | 3,57× |
| Corto greedy (`T=0,0`) | 98,6 tok/s | 236,6 tok/s (4,61 k/r) | 271,9 tok/s (4,94 k/r) | +14,9 % | 2,76× |
| Código largo 2K (`T=0,7`, 2 semillas) | 83,4 tok/s | 177,8 tok/s (4,29 k/r) | 203,8 tok/s (4,90 k/r, 24,0 ms/r) | +14,6 % | 2,44× |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Memoria activa en RAM: 1,8 GB para las 32 capas del modelo objetivo según la telemetría de la model card.
- Huella en disco: 2,40 GB totales (modelo + drafter empaquetado a 4 bits de 0,58 GB); el tamaño del repo en Hugging Face es de 2,6 GB.
- Hardware objetivo: Apple Silicon (macOS 14+), con motor Metal de 2 bits y registro ordenado de Astronomical.
- Cabe en cualquier Mac Apple Silicon con memoria unificada suficiente; la model card destaca "headroom sin esfuerzo en cualquier Mac Apple Silicon".
- Opciones de despliegue: aplicación Astronomical para Mac (descarga con un clic desde Observatory o CLI `astronomical models download`), API local de Astronomical; el modelo base está disponible también en MLX y GGUF, aunque la decodificación especulativa con DFlash2 descrita depende de Astronomical.
- Latencia y throughput: 0,1 s hasta el primer token en el ejemplo de chat publicado; 204–333 tok/s de decodificación según carga; 24,0 ms por ronda en código largo de 2K.
- No se proporcionan requisitos para GPU NVIDIA (A100, H100, RTX 4090) ni opciones de despliegue como vLLM, llama.cpp o TGI para este paquete concreto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en decodificación | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ternary-Bonsai-2-4B-MLX-2bit-vision-DFLASH2 | 4B (ternario 2 bits) | 262K | 204–333 tok/s con DFlash2 oficial | Apache 2.0 | MLX, Apple Silicon (Astronomical) |
| Ternary-Bonsai-2-4B-MLX-2bit (base, sin drafter) | 4B (ternario 2 bits) | 262K | Inferencia plana 1 token: 83–99 tok/s | Apache 2.0 | MLX |
| Ternary-Bonsai-2-4B-gguf (base con drafter BF16) | 4B (ternario 2 bits) | No disponible | No disponible en la información | Apache 2.0 | GGUF |
| Qwen3.5-4B con drafter genérico SpaceB-Lab | 4B | No disponible | 177,8–289,2 tok/s | No disponible | DFlash2 genérico |

La comparativa se limita a variantes de la misma familia y al drafter genérico citado en la model card; no se dispone de datos de otros modelos multimodales de 4B para comparar.

## Limitaciones y advertencias

- Idioma: solo inglés (`language: en`); no hay soporte multilingüe declarado.
- Plataforma: el paquete está diseñado para Apple Silicon y MLX; no se documenta funcionamiento en GPU NVIDIA ni en otros backends.
- Cuantización ternaria de 2 bits: la model card advierte que los drafters genéricos de Qwen3.5-4B sufren deriva de estados ocultos con estos pesos, por lo que el rendimiento de la decodificación especulativa depende de usar el drafter oficial; otros drafters pueden degradar la velocidad o la calidad.
- Recuento de parámetros no verificado: la información de Hugging Face indica explícitamente que el recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- Riesgo de alucinación: no se documenta en la model card; al ser un modelo de 4B cuantizado a 2 bits, es previsible un mayor riesgo que en modelos de mayor tamaño, pero no hay datos publicados.
- Sesgos conocidos: no disponible.
- Restricciones de licencia: Apache 2.0, permisiva para uso comercial, pero el paquete depende de componentes de Prism ML y Astronomical cuya licencia y condiciones de uso deben verificarse por separado.
- Dependencia de Astronomical: las velocidades publicadas se midieron con el motor Metal de Astronomical y su árbol de borradores; otros entornos de ejecución pueden no reproducir esas cifras.
- Sin benchmarks de calidad publicados: no hay datos de MMLU, HumanEval ni similares para evaluar la precisión del modelo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ahmedihamdy/Ternary-Bonsai-2-4B-MLX-2bit-vision-DFLASH2
- Modelo base MLX: https://huggingface.co/prism-ml/Ternary-Bonsai-2-4B-mlx-2bit
- Modelo base GGUF (origen del drafter DFlash2): https://huggingface.co/prism-ml/Ternary-Bonsai-2-4B-gguf
- Astronomical (aplicación para Mac): https://getastronomical.com/
- Repositorio GitHub de Astronomical: https://github.com/aosama/astronomical
- Última release de macOS: https://github.com/aosama/astronomical/releases/latest
- Documentación de la API local: https://getastronomical.com/local-api.html
- Discord de Astronomical: https://discord.gg/E8a5qmhRhr

# junpyungk/Z-Image-Turbo-NF4-INT8

## Resumen

Z-Image-Turbo-NF4-INT8 es una cuantización comunitaria del modelo de generación de imágenes Tongyi-MAI/Z-Image-Turbo, publicada por el usuario junpyungk en Hugging Face. La ficha reduce el peso en disco del modelo original de 32,665 GB a 7,888 GB (un 75,9 % menos) cuantizando el transformer a NF4 con capas residuales en BF16 y el codificador de texto Qwen3 a INT8 con partes en BF16.

El modelo hereda el pipeline text-to-image de Z-Image-Turbo y la licencia Apache 2.0 del modelo base. Su relevancia ahora radica en que permite ejecutar un modelo de difusión de alta calidad en GPUs de consumo: el autor generó todas las imágenes de comparación a 1024 × 1024 en una única RTX 4080 con 9 pasos de inferencia y CFG 0.

La cuantización no es transparente: el autor documenta desplazamientos visuales perceptibles en los pares comparativos (cambios en el hocico del zorro, en el texto de la cámara vintage y en la posición de una cabaña en la escena del lago alpino). No se dispone de otros datos técnicos del modelo base en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (transformer de difusion + codificador de texto Qwen3, segun los archivos descritos) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no consta que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NF4 + BF16 para el transformer; INT8 + BF16 para el codificador de texto Qwen3 |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La informacion disponible indica que el paquete contiene dos componentes cuantizados: un transformer de difusion y un codificador de texto Qwen3. El transformer original se distribuia en FP32 (24,620 GB) y el codificador Qwen3 en BF16 (8,045 GB); esta ficha los convierte a NF4 + BF16 (3,474 GB) e INT8 + BF16 (4,414 GB) respectivamente. El tokenizador, el scheduler y el VAE no se modifican y son los mismos que en el modelo original.

El autor no detalla el proceso de cuantizacion (algoritmo, calibracion, granularidad), ni los datos de entrenamiento del modelo base. Las comparativas se reproducen con scheduler FlowMatch Euler, 9 pasos de inferencia, CFG 0, computo en BF16 y sin prompt negativo, en un entorno Windows con PyTorch 2.15.0+cu132, Diffusers 0.42.1 y Transformers 5.22.2. No consta que se haya realizado ajuste fino posterior a la cuantizacion.

## Capacidades

- Generacion de imagenes texto-a-imagen a 1024 × 1024, segun los ejemplos de la ficha (fotografia de fauna, retrato, producto, paisaje).
- Inferencia rapida: las muestras se generan con 9 pasos FlowMatch Euler y CFG 0, lo que indica un modo destilado o turbo con muy pocos pasos.
- Ejecucion en una unica GPU de consumo (RTX 4080) sin necesidad del modelo completo en memoria.
- No se informa de soporte de tool calling, agentes, multimodabilidad de entrada (imagen-a-imagen), control por condicionamiento estructural ni audio.
- El autor no aporta datos sobre el soporte multilingue de prompts, aunque el codificador Qwen3 sugiere capacidad de comprension textual multifuncion.

## Casos de uso

- Prototipado rapido en estacion local: desarrolladores con una RTX 4080 o similar pueden experimentar con Z-Image-Turbo sin superar el espacio de VRAM que exige el modelo original de 32,7 GB.
- Generacion de bocetos para diseño grafico: con 9 pasos y 1024 × 1024, es adecuado para iterar sobre conceptos de producto (el ejemplo de la camara vintage) antes de encargar un render final.
- Generacion de imagenes de fondo para interfaces y presentaciones: escenas paisajisticas como el lago alpino demuestran que puede producir fondos realistas sin infraestructura de servidor dedicada.
- Evaluacion de estrategias de cuantizacion: este repositorio sirve como caso practico para medir la deriva visual NF4 frente a BF16 en modelos de difusion, gracias a los pares con semilla y prompt identicos.
- Integracion en pipelines de difusion con Diffusers: al conservar tokenizador, scheduler y VAE originales, puede cargarse como checkpoint cuantizado en un flujo existente (Compatibilidad con la API de Diffusers 0.42.1 documentada).
- Pruebas de concepto de arte conceptual en equipos pequeños: equipos de una o dos personas pueden generar renderizaciones de retratos y productos sin acceso a A100/H100.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Tamano en disco de los archivos de pesos: 7,888 GB combinados (transformer 3,474 GB + codificador Qwen3 4,414 GB). El repositorio completo ocupa 7,9 GB.
- VRAM estimada para inferencia: no disponible como cifra explicita; el autor confirma ejecucion en una sola RTX 4080 (16 GB) con compute BF16. Para la referencia con pesos originales en BF16 fue necesario el offloading parcial de capas a CPU.
- GPU recomendadas: RTX 4080 validada por el autor; GPU de consumo con al menos 16 GB de VRAM es el escenario realista documentado.
- Opciones de despliegue: pipeline de Diffusers (version probada 0.42.1) con Transformers 5.22.2 y PyTorch 2.15.0+cu132. No se documentan soportes especificos para llama.cpp, Ollama, vLLM ni TGI (son frameworks orientados a LLM, no se confirma compatibilidad con modelos de difusion).
- Latencia y throughput: no disponibles; solo se indica que se usan 9 pasos de inferencia por imagen.
- Nota de reproducibilidad: el autor advierte que los resultados pueden variar entre hardware y versiones de software.

## Comparativa con modelos similares

| Modelo | Formato y cuantizacion | Tamano en disco | Licencia | Contexto/calidad | Disponibilidad |
|---|---|---|---|---|---|
| Tongyi-MAI/Z-Image-Turbo (original) | FP32 transformer + BF16 Qwen3 | 32,665 GB | apache-2.0 (segun este repo) | Referencia de calidad documentada en los pares | Hugging Face oficial de Tongyi-MAI |
| junpyungk/Z-Image-Turbo-NF4-INT8 | NF4+BF16 / INT8+BF16, safetensors | 7,888 GB | apache-2.0 | Deriva visual pequena a moderada en los casos reportados | Hugging Face, 0 descargas, 1 like a la fecha |
| Otros modelos de difusion comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de informacion en la busqueda proporcionada sobre alternativas cuantizadas equivalentes de Z-Image-Turbo ni sobre otros modelos de la misma categoria con los que comparar cifras.

## Limitaciones y advertencias

- La cuantizacion introduce cambios perceptibles en la salida: el autor documenta variaciones en el hocico del zorro, en el texto de la camara vintage y en la colocacion de una cabaña (de izquierda a derecha) en la escena del lago alpino. No es una reduccion sin perdida.
- No hay evaluacion cuantitativa de la degradacion (CLIP score, FID, similitud perceptual); la validacion se limita a cinco pares cualitativos.
- Atencion al limite de la ficha: la cadena del ejemplo de la camara parece truncarse en "So..." al final de la model card proporcionada; no se dispone del prompt completo.
- Las imagenes de referencia se generaron con offloading parcial del transformer original en CPU, mientras que las cuantizadas caben en GPU; la comparacion pura de calidad podria verse influida por detalles de ejecucion no explicitados.
- Riesgo de alucinacion inherente a los modelos de generacion de imagenes (lettering incorrecto, disposicion espacial alterada), como muestra el ejemplo del texto en la camara.
- Licencia Apache 2.0 heredada del modelo base; el uso comercial parece permitido, pero debe verificarse la ficha del modelo original antes de produccion.
- Repositorio de muy baja traccion (0 descargas, 1 like, subido el 27 de diciembre de 2026): falta validacion comunitaria y mantenimiento continuado.
- No hay informacion sobre sesgos, idiomas de prompt soportados ni robustez frente a prompt engineering adversarial.

## Enlaces

- [Repositorio Hugging Face de junpyungk/Z-Image-Turbo-NF4-INT8](https://huggingface.co/junpyungk/Z-Image-Turbo-NF4-INT8)
- [Modelo base Tongyi-MAI/Z-Image-Turbo](https://huggingface.co/Tongyi-MAI/Z-Image-Turbo)
- [Archivos originales del modelo base (tree f332072...)](https://huggingface.co/Tongyi-MAI/Z-Image-Turbo/tree/f332072aa78be7aecdf3ee76d5c247082da564a6)
- [Archivos cuantizados (tree dec1ea0...)](https://huggingface.co/junpyungk/Z-Image-Turbo-NF4-INT8/tree/dec1ea0b368c340a302c0642ef6c585a4adf35f6)
- [Comparativa zorro BF16](https://huggingface.co/junpyungk/Z-Image-Turbo-NF4-INT8/resolve/main/comparisons/fox-bf16.png)
- [Comparativa zorro NF4](https://huggingface.co/junpyungk/Z-Image-Turbo-NF4-INT8/resolve/main/comparisons/fox-nf4.png)
- [Comparativa retrato BF16](https://huggingface.co/junpyungk/Z-Image-Turbo-NF4-INT8/resolve/main/comparisons/portrait-bf16.png)
- [Comparativa retrato NF4](https://huggingface.co/junpyungk/Z-Image-Turbo-NF4-INT8/resolve/main/comparisons/portrait-nf4.png)
- [Comparativa cafe BF16](https://huggingface.co/junpyungk/Z-Image-Turbo-NF4-INT8/resolve/main/comparisons/cup-bf16.png)
- [Comparativa cafe NF4](https://huggingface.co/junpyungk/Z-Image-Turbo-NF4-INT8/resolve/main/comparisons/cup-nf4.png)
- [Comparativa camara BF16](https://huggingface.co/junpyungk/Z-Image-Turbo-NF4-INT8/resolve/main/comparisons/camera-bf16.png)
- [Comparativa camara NF4](https://huggingface.co/junpyungk/Z-Image-Turbo-NF4-INT8/resolve/main/comparisons/camera-nf4.png)
- [Comparativa lago alpino BF16](https://huggingface.co/junpyungk/Z-Image-Turbo-NF4-INT8/resolve/main/comparisons/peaks-bf16.png)
- [Comparativa lago alpino NF4](https://huggingface.co/junpyungk/Z-Image-Turbo-NF4-INT8/resolve/main/comparisons/peaks-nf4.png)

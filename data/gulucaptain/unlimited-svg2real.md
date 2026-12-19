# gulucaptain/Unlimited-SVG2Real

## Resumen

Unlimited-SVG2Real es un adaptador (LoRA de rango 64, junto con un codificador de rutas visibles y cuatro embeddings de abstracción aprendidos) publicado por el usuario gulucaptain sobre el modelo base black-forest-labs/FLUX.2-klein-base-4B. Su tarea es convertir un dibujo vectorial SVG en una fotografía realista manteniendo la composición original: las rutas visibles del SVG guían el layout, el color y la oclusión, y opcionalmente una descripción textual de la escena orienta materiales e iluminación. El pipeline declarado en el Hub es image-to-image.

El modelo se distribuye como dos checkpoints en formato PyTorch (.pt): B512, entrenado para salidas de unos 512x512 píxeles, y B1024, que continúa el entrenamiento de B512 con tamaños mixtos de 512 y 1024 píxeles para generar a unos 1024x1024. El repositorio ocupa 3,2 GB e incluye el estado del optimizador en ambos checkpoints. La licencia es Apache 2.0.

Es relevante porque propone un puente directo entre el diseño vectorial (SVG) y la imagen fotorrealista, un flujo poco cubierto por los modelos texto-a-imagen habituales, y lo hace como adaptador ligero sobre un modelo base de 4B parámetros, lo que reduce el coste de entrenamiento y de almacenamiento frente a un modelo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rango 64) sobre transformer FLUX.2-klein-base-4B con flow matching; incluye codificador de rutas visibles y cuatro embeddings de abstracción |
| Parametros totales | No disponible (el modelo base FLUX.2-klein-base-4B tiene 4B; el adaptador no declara su recuento) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de imagen; no se declara ventana de texto) |
| Tipos de cuantizacion | No disponible (los checkpoints se publican en BF16/PyTorch .pt; no se documentan cuantizaciones GGUF ni FP8) |
| Idiomas soportados | No disponible (las descripciones de escena se pasan como texto al pipeline del modelo base) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (.pt): B512/ckpt_003000.pt (1,18 GB) y B1024/ckpt_005000.pt (1,58 GB), ambos con estado del optimizador incluido |

## Arquitectura y entrenamiento

El modelo es un adaptador de tipo LoRA de rango 64 acoplado al transformer de FLUX.2-klein-base-4B, un modelo de generación de imagen basado en flow matching. Además del LoRA, el adaptador aprende un codificador de rutas visibles que codifica la geometría del SVG (trazados, colores y relaciones de oclusión) y cuatro embeddings de abstracción que corresponden a cuatro representaciones de entrenamiento: `original-trace` (traza original), `pruned-trace` (rutas pequeñas eliminadas con presupuesto de 64 colores), `merged-regions` (regiones adyacentes fusionadas y retrazadas con presupuesto de 16 colores) y `sparse-silhouettes` (siluetas suavizadas con presupuesto de ocho colores). El usuario selecciona el embedding mediante el flag `--level`.

El entrenamiento se organiza en dos fases: B512 se entrenó con buckets de relación de aspecto de unos 512x512 píxeles (checkpoint en el paso 3000) y B1024 continúa desde B512 con tamaños mixtos de 512 y 1024 píxeles (checkpoint en el paso 5000). La inferencia usa 28 pasos de muestreo con CFG 4 y semilla configurable, en precisión BF16 sobre GPU NVIDIA. No se declaran en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Conversión SVG a fotografía manteniendo composición, layout, color y oclusión definidos por las rutas visibles del SVG.
- Generación a dos resoluciones: aproximadamente 512x512 (checkpoint B512) y aproximadamente 1024x1024 (checkpoint B1024), con buckets de relación de aspecto.
- Guiado opcional por descripción textual de la escena para controlar materiales e iluminación; si se omite, se aplica una instrucción fotográfica por defecto.
- Cuatro modos de abstracción del dibujo de entrada (`original-trace`, `pruned-trace`, `merged-regions`, `sparse-silhouettes`) para adaptarse a distintos estilos y niveles de detalle del SVG.
- Control de reproducibilidad mediante semilla (`--seed`).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión de entrada ni audio.

## Casos de uso

- Prototipado de producto y mobiliario: a partir de un SVG de boceto de un mueble o una habitación, generar una fotografía realista con materiales e iluminación plausibles para presentar la idea a clientes antes de fabricar.
- Previsualización arquitectónica: convertir planos o alzados vectoriales de una vivienda en imágenes fotorrealistas de exterior o interior, usando la descripción de escena para fijar hora del día y acabados.
- Ilustración editorial y conceptual: transformar ilustraciones vectoriales planas en imágenes fotográficas para portadas, artículos o campañas, conservando la composición original del diseñador.
- Diseño de escenarios para videojuegos y animación: generar fondos fotorrealistas a partir de blocking vectorial de composición, manteniendo la disposición de elementos marcada por el artista.
- Creación de material de marketing: producir variantes fotográficas de un logotipo o composición vectorial para redes y web, con control de escena mediante caption.
- Educación y documentación técnica: ilustrar conceptos con dibujos esquemáticos convertidos en imágenes realistas para manuales, presentaciones o material didáctico.
- Exploración de estilo: usar los cuatro niveles de abstracción para comparar cómo distintos grados de simplificación del SVG afectan al resultado final antes de fijar un flujo de producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- GPU NVIDIA con soporte BF16; el autor indica Linux y una GPU NVIDIA capaz de BF16 como requisito.
- VRAM estimada: no disponible de forma explícita. Como referencia, el modelo base FLUX.2-klein-base-4B más el adaptador y los componentes del pipeline (text encoder, VAE, scheduler) requieren una GPU de gama alta; no se ha publicado una cifra exacta.
- El repositorio ocupa 3,2 GB y cada checkpoint pesa 1,18 GB (B512) y 1,58 GB (B1024), ambos con estado del optimizador incluido.
- No se documenta compatibilidad con GPU de consumo (RTX 4090 u otras); el requisito declarado es BF16, lo que excluye GPUs sin soporte BF16 nativo.
- Opciones de despliegue: inferencia mediante el repositorio de GitHub `gulucaptain/Unlimited-SVG2Real` (CLI `python -m svg2real.infer` o script Python con `SVG2Real.from_checkpoint`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (son herramientas orientadas a modelos de texto).
- Latencia y throughput: no disponibles. La inferencia usa 28 pasos de muestreo con CFG 4 en BF16.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Unlimited-SVG2Real | Adaptador LoRA sobre FLUX.2-klein-base-4B para SVG a imagen | Base 4B; adaptador no declarado | Salida ~512x512 (B512) y ~1024x1024 (B1024) | Apache 2.0 | Hugging Face y GitHub |
| black-forest-labs/FLUX.2-klein-base-4B | Modelo base texto-a-imagen / image-to-image | 4B | No disponible en la informacion | No disponible en la informacion | Hugging Face |
| black-forest-labs/FLUX.2-klein-4B | Modelo base con pipeline completo | 4B | No disponible en la informacion | No disponible en la informacion | Hugging Face |

No se dispone de datos de benchmarks ni de otros adaptadores SVG-a-imagen comparables en la información proporcionada, por lo que la comparación se limita a los modelos base referenciados.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible; al heredar el modelo base, es previsible que arrastre los sesgos de su dataset de entrenamiento, pero no hay datos concretos.
- Riesgo de alucinación: propio de los modelos generativos de imagen; el resultado puede añadir o modificar elementos no presentes en el SVG, especialmente con dibujos muy abstractos o poco detallados.
- Limitaciones de contexto o idioma: no se declara ventana de texto ni idiomas soportados; el caption se procesa con el text encoder del modelo base.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base FLUX.2-klein-base-4B, cuya licencia no se detalla en la información disponible.
- Los checkpoints publicados incluyen estado del optimizador, lo que aumenta el tamaño de descarga sin ser necesario para inferencia.
- El modelo está pensado para Linux con GPU NVIDIA BF16; no se documenta soporte para CPU, Apple Silicon ni GPUs sin BF16.
- El CLI renderiza a unos 512x512; para 1024x1024 hay que usar el checkpoint B1024 desde Python con un bucket de tamaño 1024.
- El repositorio tiene 0 descargas y 2 likes en el momento de la consulta, lo que indica un modelo muy reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/gulucaptain/Unlimited-SVG2Real
- GitHub e código de inferencia: https://github.com/gulucaptain/Unlimited-SVG2Real
- Informe técnico (PDF): https://github.com/gulucaptain/Unlimited-SVG2Real/blob/main/assets/Unlimited-SVG2Real.pdf
- Checkpoint B512: https://huggingface.co/gulucaptain/Unlimited-SVG2Real/resolve/main/B512/ckpt_003000.pt
- Checkpoint B1024: https://huggingface.co/gulucaptain/Unlimited-SVG2Real/resolve/main/B1024/ckpt_005000.pt
- SVG de ejemplo (snowy cabin): https://github.com/gulucaptain/Unlimited-SVG2Real/blob/main/examples/snowy_cabin_flat.svg
- Modelo base: https://huggingface.co/black-forest-labs/FLUX.2-klein-base-4B
- Pipeline completo del modelo base: https://huggingface.co/black-forest-labs/FLUX.2-klein-4B

# infosave/LFM3-VL-2B-cmf

## Resumen

LFM3-VL-2B es un modelo de visión y lenguaje de 2.000 millones de parámetros desarrollado por Liquid AI. Combina un codificador visual convolucional y de atención de 14 capas que procesa imágenes a resolución nativa con el modelo de texto LFM3-1.7B, basado en convoluciones cortas y atención completa con ventana deslizante. El resultado es un modelo compacto capaz de describir imágenes, leer gráficos, comparar pares de imágenes y analizar vídeo, con modo de razonamiento activado por defecto.

La ficha que nos ocupa no es el checkpoint original, sino una cuantización publicada por el usuario infosave en formato CMF (un contenedor de pesos propio) para el motor de inferencia cortiq, escrito en Rust y sin dependencias de Python ni de frameworks de aprendizaje automático. Se ofrecen dos variantes: una de 8 bits para el modelo de lenguaje con codificador visual en 16 bits (2,14 GB) y otra de 4 bits con el mismo codificador en 16 bits (1,31 GB). El modelo base conserva la licencia LFM1.0 de Liquid AI.

Su relevancia radica en la combinación de tamaño reducido, capacidades multimodales (imagen, vídeo y texto) y despliegue en hardware muy modesto: ambos ficheros caben en cualquier GPU con 2 GB de memoria libre, y el motor funciona sobre Vulkan, DX12, CUDA, Metal y CPU. Está pensado para entornos de borde (*edge*) donde no se dispone de una pila de Python ni de grandes aceleradores.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje híbrido convolución-atención (LFM3-1.7B) con codificador visual convolucional y de atención de 14 capas; parches de 16×16 píxeles, cada bloque 2×2 equivale a un token de lenguaje |
| Parámetros totales | 2.000 millones (aproximado, según denominación del modelo base) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantización | q8_2f (8 bits en el modelo de lenguaje, 16 bits en visión) y q4tp (4 bits en el modelo de lenguaje, 16 bits en visión) |
| Idiomas soportados | en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl |
| Licencia | LFM1.0 (licencia propia de Liquid AI, etiquetada como "other") |
| Formato de pesos | CMF (contenedor propio del motor cortiq); no se distribuyen safetensors ni GGUF en este repositorio |
| Tamaño del repositorio | 3,4 GB |
| Biblioteca de inferencia | cortiq (Rust), versión 0.9.41 o superior |

## Arquitectura y entrenamiento

El modelo base LFM3-VL-2B ensambla dos componentes. Por un lado, un codificador visual de 14 capas que mezcla convoluciones y atención y opera sobre imágenes a resolución nativa, dividiéndolas en parches de 16×16 píxeles donde cada bloque de 2×2 se proyecta como un único token de lenguaje. Por otro, el modelo de texto LFM3-1.7B, que emplea convoluciones cortas junto con atención completa y de ventana deslizante, y que tiene el razonamiento activado por defecto. El codificador visual y el proyector se mantienen en 16 bits en ambas cuantizaciones y se ejecutan en coma flotante de 32 bits.

No se detalla en la información disponible el volumen de tokens de entrenamiento, la composición del corpus ni si se aplicaron técnicas de RLHF o DPO. Sí se documenta el preprocesado de vídeo: se muestrean 2 fotogramas por segundo (entre 4 y 768), se procesan dos fotogramas consecutivos por paso visual y cada paso va precedido de su marca temporal; un único presupuesto de píxeles cubre todos los fotogramas, de modo que un vídeo más largo produce fotogramas de menor resolución. La cuantización CMF reproduce el preprocesado de Transformers de forma exacta en imágenes PNG y con diferencias mínimas en JPEG.

## Capacidades

- Generación de texto y razonamiento con modo *thinking* activado por defecto; la etiqueta think consume tokens del límite de salida y puede desactivarse con `--no-think`.
- Descripción y análisis de imágenes a resolución nativa, incluyendo lectura de gráficos y comparación entre varias imágenes.
- Procesamiento de vídeo: ficheros Y4M o directorios de fotogramas con tasa de refresco configurable, con marcas temporales por paso visual.
- Entrada multimodal combinada: varias imágenes y texto en el mismo prompt, con las imágenes situadas antes del texto.
- Llamadas a herramientas (*tool calling*) en peticiones de solo texto, heredadas de LFM3-1.7B.
- Capacidades multilingües en 16 idiomas, entre ellos español, inglés, árabe, chino, francés, alemán, italiano, japonés, coreano, portugués, vietnamita, tailandés, indonesio, hindi, ruso y polaco.
- Servidor compatible con la API de OpenAI (`/v1/chat/completions`) con partes de imagen por URL HTTP(S), URL `data:` o ruta local, y partes de vídeo por ruta local.

## Casos de uso

- Descripción automática de imágenes en catálogos de producto: el modelo procesa la imagen a resolución nativa y genera descripciones textuales; su tamaño de 2,14 GB permite ejecutarlo en la misma máquina que sirve el catálogo sin GPU dedicada.
- Lectura de gráficos y tablas en informes: con `--no-think` se obtiene una respuesta directa de los valores de un gráfico, útil para pipelines de extracción de datos donde la latencia importa más que el razonamiento extendido.
- Comparación de imágenes por pares: la posibilidad de pasar varias imágenes en un mismo prompt permite detectar cambios entre dos fotografías, por ejemplo en control de calidad visual o monitorización de obra.
- Análisis de vídeo de vigilancia o tráfico: el muestreo a 2 fotogramas por segundo con marcas temporales y el presupuesto de píxeles compartido permiten contar personas o describir eventos en clips de duración moderada sobre hardware de borde.
- Asistencia multimodal en el escritorio: al ejecutarse sobre Metal en Apple silicon o sobre Vulkan en GPU de consumo, puede integrarse en aplicaciones locales que respondan preguntas sobre capturas de pantalla sin enviar datos a la nube.
- Servicio interno compatible con OpenAI: el comando `cortiq serve` expone un endpoint de chat con imágenes y vídeo, lo que facilita sustituir un proveedor externo en prototipos sin reescribir el cliente.
- Procesamiento por lotes en CPU: con `CMF_GPU=0` el modelo funciona sin acelerador, adecuado para tareas de etiquetado de imágenes por la noche en servidores sin GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. Sí se documentan métricas de rendimiento de inferencia con el motor cortiq:

| Métrica | q8_2f | q4tp |
|---|---:|---:|
| Decodificación en A40 (Vulkan), tok/s | 167 | 213 |
| Decodificación con contexto de 4k, tok/s | 127 | 162 |
| Prompt de 4k tokens, tok/s | 670 | 598 |
| Decodificación en Apple M4 (Metal), tok/s | no disponible | 82 |
| Decodificación en RTX A5000 (CUDA), tok/s | no disponible | 278,4–280,1 |
| Decodificación en RTX A5000 (Vulkan), tok/s | no disponible | 263,0–273,3 |

Codificador visual (cortiq 0.9.41, mediana de 30 imágenes tras calentamiento):

| Imagen | Tokens de lenguaje | A100 CUDA | A100 Vulkan | MacBook Air M4 (Metal) |
|---|---:|---:|---:|---:|
| 640×480 | 300 | 45 ms | 66 ms | 0,20 s |
| 1296×864 | 1080 | 270 ms | 303 ms | 0,91 s |

En cuanto a fidelidad, la generación voraz de 48 tokens coincide con Transformers en float32 en 3 de 4 imágenes de prueba para el fichero de 8 bits, y en 0 de 4 para el de 4 bits (mismo contenido con otras palabras).

## Requisitos de hardware

- Ambos ficheros caben en cualquier GPU con 2 GB de memoria libre; el de 4 bits ocupa 1,31 GB y el de 8 bits 2,14 GB.
- GPU compatibles: NVIDIA, AMD e Intel mediante Vulkan o DX12; NVIDIA también mediante CUDA (requiere compilar `cortiq-cli` con la característica `cuda` y disponer de driver NVIDIA y bibliotecas CUDA 12.x); Apple silicon mediante Metal; CPU con `CMF_GPU=0`.
- Cabe en GPU de consumo: una RTX A5000 (24 GB) decodifica a unos 278 tok/s con CUDA; un MacBook Air M4 sin ventilador alcanza 82 tok/s con el fichero de 4 bits.
- En Linux sin entorno gráfico hay que instalar `libvulkan1 libglvnd0 libegl1 libgl1 libglx0` y definir `XDG_RUNTIME_DIR=/tmp`.
- Opciones de despliegue: el motor cortiq (CLI `cortiq run` y servidor `cortiq serve` con API compatible con OpenAI); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, dado que el formato CMF es específico de cortiq.
- Latencia del codificador visual: 45 ms en A100 con CUDA para una imagen de 640×480 y 0,91 s en un MacBook Air M4 para una de 1296×864.

## Comparativa con modelos similares

No se dispone de datos de benchmarks del modelo base en la información proporcionada, por lo que la comparación se limita a características estructurales.

| Modelo | Parámetros | Contexto | Modalidad | Licencia | Formatos |
|---|---|---|---|---|---|
| LFM3-VL-2B (esta cuantización CMF) | ~2B | no disponible | Imagen, vídeo y texto | LFM1.0 | CMF |
| LiquidAI/LFM3-VL-2B (original) | ~2B | no disponible | Imagen, vídeo y texto | LFM1.0 | safetensors (presumiblemente) |
| infosave/LFM3-1.7B-cmf | ~1,7B | no disponible | Solo texto | LFM1.0 | CMF |

No se han identificado en la información disponible otros modelos comparables de la misma categoría con datos verificables de rendimiento.

## Limitaciones y advertencias

- La licencia LFM1.0 es una licencia propia de Liquid AI; es necesario revisar sus términos antes de un uso comercial, ya que puede imponer restricciones adicionales a las de una licencia permisiva estándar.
- El formato CMF solo es compatible con el motor cortiq; no se puede cargar directamente en vLLM, llama.cpp, Transformers ni Ollama sin conversión, y no se documenta ninguna herramienta de conversión.
- La cuantización de 4 bits no reproduce la salida voraz del modelo original en ninguna de las cuatro imágenes de prueba (aunque mantiene el contenido), lo que desaconseja su uso en tareas que exijan fidelidad estricta al checkpoint original.
- La decodificación de JPEG difiere ligeramente de la de PIL (unos pocos niveles por píxel), lo que puede alterar filas individuales de la representación visual.
- El modo de razonamiento está activado por defecto y consume tokens del límite de salida; con el valor predeterminado de 256 tokens, respuestas largas pueden truncarse si no se ajusta `--max-tokens`.
- No se documentan sesgos conocidos, tasas de alucinación ni evaluaciones de seguridad en la información disponible.
- El procesamiento de vídeo comparte un único presupuesto de píxeles entre todos los fotogramas, de modo que clips largos se analizan a menor resolución y pueden perder detalle.
- La longitud de contexto no se especifica; el rendimiento medido a 4k tokens sugiere que la ventana es al menos de esa magnitud, pero no se confirma el máximo.

## Enlaces

- Repositorio de la cuantización: https://huggingface.co/infosave/LFM3-VL-2B-cmf
- Modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Cuantización del modelo de texto: https://huggingface.co/infosave/LFM3-1.7B-cmf
- Motor de inferencia cortiq (repositorio CMF): https://github.com/infosave2007/cmf
- Binarios precompilados de cortiq: https://github.com/infosave2007/cmf/releases

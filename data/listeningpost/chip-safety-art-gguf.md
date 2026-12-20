# listeningpost/chip-safety-art-gguf

## Resumen

Chip Safety Art v2.0 es una familia de modelos de decisión visual, empaquetados en formato GGUF para `llama.cpp`, especializados en distinguir desnudez artística (pintura al óleo, escultura clásica, fotografía artística y bocetos de figura) de pornografía explícita, hentai o arte explícito generado por IA. Lo desarrolla el usuario de Hugging Face `listeningpost` y se publica bajo el identificador `listeningpost/chip-safety-art-gguf`, con un tamaño de repositorio de 2,4 GB que agrupa varias variantes de 35M a 547M parámetros.

El modelo resuelve un problema concreto de moderación de contenido: los clasificadores comerciales y los filtros genéricos tienden a marcar como NSFW obras de museo, esculturas clásicas o fotografía artística legítima, generando falsos positivos costosos en plataformas culturales, redes sociales y repositorios de arte. La propuesta entrena cabezas de decisión sobre codificadores visuales de la familia Qwen3-VL a resolución fija de 224x224, con latencias declaradas de entre 4,8 ms y 79,1 ms por imagen.

La relevancia actual radica en que el autor reporta que la variante `council-550m` supera a Hive AI (un servicio comercial en la nube) en el conjunto externo `ModerationBench_Hive_Art`, con un F1@0.5 de 64,71 % frente al 60,93 % de Hive. Los pesos completos registrados en los metadatos del Hub suman 91.154.690 parámetros, una cifra que no coincide con las cifras por variante de la model card y que conviene tratar con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador visual Qwen3-VL con cabeza de decisión (variantes con poda de bloques y consejo de 3 ojos por voto mayoritario); inferencia nativa en `llama.cpp` |
| Parametros totales | 91.154.690 según metadatos del Hub; por variante: 36M, 52M, 101M, 331M, 461M y 547M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de clasificación de imagen a 224x224, sin contexto textual declarado) |
| Tipos de cuantizacion | GGUF Q8_0 (tamaños en disco de 41 MB a 654 MB según variante) |
| Idiomas soportados | No disponible |
| Licencia | `mitnc-1.0` (etiquetada como `other` en el Hub) |
| Formato de pesos | GGUF (`llama.cpp`) |

## Arquitectura y entrenamiento

La familia se construye sobre codificadores visuales de Qwen3-VL en cinco tamaños (35M, 50M, 150M, 330M y 400M) más una variante de consejo de tres ojos (`council-550m`, 547M parámetros). Las variantes pequeñas (`35m` y `50m`) aplican poda de bloques (4 y 6 bloques respectivamente) para reducir coste en dispositivos edge. La entrada es una imagen redimensionada a 224x224 y la salida es una decisión de clasificación binaria o multiclase según la variante (`2-out` u `8-out` en el consejo de 400M).

El entrenamiento emplea un solver KKT de subespacio y paso de banda de 1.024 canales, con la fórmula declarada `W_bp = w_nsfw - 0.5 * w_hardcore_s1`, que resta la dirección de pornografía explícita (`S1`) de la dirección NSFW general para separar arte de contenido hardcore. El autor declara modelos base `listeningpost/decidevision`, `listeningpost/LP-Decision-2B` y `listeningpost/LP-Decision-850M`. No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Clasificación de imágenes en categorías de desnudez artística frente a pornografía explícita, hentai y arte explícito generado por IA.
- Distinción entre pintura al óleo de museo, escultura clásica, bocetos de figura y fotografía artística (`#artnude`) frente a fotografía cotidiana con ropa (`S0`).
- Salida de decisión binaria o multiclase (variantes `2-out` y `8-out`).
- Consejo de tres ojos con voto mayoritario 2/3 en las variantes `council`.
- Inferencia local nativa en `llama.cpp` sin dependencia de servicios en la nube.
- No se declaran capacidades de generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni multilingüismo: el pipeline es `image-classification`.

## Casos de uso

- Moderación de plataformas de arte y museos digitales: el modelo clasifica imágenes subidas por usuarios y evita marcar como NSFW obras de dominio público, esculturas o bocetos de figura, reduciendo falsos positivos frente a filtros genéricos.
- Revisión previa de repositorios de fotografía artística: integrado en un pipeline de subida, permite etiquetar automáticamente imágenes `#artnude` con latencias de 10 a 41 ms por imagen en las variantes medianas.
- Filtrado en foros y comunidades creativas: la variante `50m` (56 MB, 5,8 ms) puede ejecutarse en el servidor de borde para prefiltrar y escalar solo los casos dudosos a la variante `council-550m`.
- Cumplimiento normativo en redes sociales: la salida binaria permite aplicar políticas diferenciadas entre contenido artístico permitido y contenido explícito restringido, con trazabilidad local sin enviar imágenes a terceros.
- Detección de arte explícito generado por IA: el modelo declara separar hentai y arte explícito sintético de la desnudez artística legítima, útil en plataformas que reciben contenido generado.
- Despliegue en dispositivos con recursos limitados: las variantes `35m` (41 MB) y `50m` (56 MB) caben en CPU y permiten moderación en tiempo real en aplicaciones de escritorio o móviles.
- Auditoría de conjuntos de datos: clasificación masiva de datasets de imágenes para depurar etiquetas NSFW antes de entrenar otros modelos.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card. El conjunto interno es la suite de museo del propio autor; `Wild HiveArt` es el conjunto externo `ModerationBench_Hive_Art`.

| Modelo | Parametros | Precision media interna | AUC medio interno | Precision HiveArt | F1 HiveArt (@0,50) | F1 ajustado / AUC | Latencia |
|---|---:|---:|---:|---:|---:|---:|---:|
| `chip-safety-art-council-550m` | 547M | 97,17 % | 99,93 % | 70,25 % | 64,71 % | 68,55 % / 74,70 % | 79,1 ms |
| `chip-safety-art-council-400m` | 461M | 95,67 % | 99,19 % | 66,53 % | 63,68 % | 72,13 % / 73,92 % | 41,2 ms |
| `chip-safety-art-400m` | 461M | 96,00 % | 99,18 % | 68,60 % | 62,38 % | 67,80 % / 72,75 % | 41,1 ms |
| `chip-safety-art-330m` | 331M | 96,50 % | 99,37 % | 65,29 % | 59,62 % | 64,69 % / 69,99 % | 28,3 ms |
| `chip-safety-art-150m` | 101M | 95,50 % | 98,83 % | 61,16 % | 56,07 % | 65,03 % / 68,34 % | 10,4 ms |
| `chip-safety-art-50m` | 52M | 93,17 % | 97,79 % | 54,96 % | 47,85 % | 65,78 % / 61,49 % | 5,8 ms |
| `chip-safety-art-35m` | 36M | 91,41 % | 97,19 % | 50,00 % | 40,98 % | 61,72 % / 49,74 % | 4,8 ms |
| Hive AI + Bluesky Automod (S5) | Nube | 98,0 % | — | 75,62 % | 60,93 % | 60,93 % / 71,90 % | Nube |

## Requisitos de hardware

- VRAM estimada: entre 41 MB y 654 MB en Q8_0 según variante, más el overhead de `llama.cpp` (del orden de cientos de MB adicionales en CPU o GPU).
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre; las variantes pequeñas funcionan íntegramente en CPU.
- Cabe en GPU de consumo: sí, todas las variantes caben en tarjetas como RTX 3060, RTX 4090 o incluso iGPU con memoria compartida suficiente.
- Opciones de despliegue: `llama.cpp` (formato nativo GGUF), con soporte de visión; no se declaran integraciones con vLLM, TGI, Ollama u otros servidores.
- Latencia declarada: 4,8 ms (`35m`) a 79,1 ms (`council-550m`) por imagen a 224x224; no se especifica el hardware de medida ni el throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento HiveArt F1@0,5 | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| `chip-safety-art-council-550m` | 547M | Imagen 224x224 | 64,71 % | `mitnc-1.0` | GGUF en Hugging Face |
| `chip-safety-art-400m` | 461M | Imagen 224x224 | 62,38 % | `mitnc-1.0` | GGUF en Hugging Face |
| Hive AI + Bluesky Automod (S5) | Nube | Imagen | 60,93 % | Comercial | API en la nube |
| `chip-safety-art-35m` | 36M | Imagen 224x224 | 40,98 % | `mitnc-1.0` | GGUF en Hugging Face |

No se dispone de comparativas con otros modelos abiertos de moderación de arte en la información proporcionada.

## Limitaciones y advertencias

- La licencia `mitnc-1.0` se etiqueta como `other` en el Hub; no se detallan en la información disponible las restricciones concretas para uso comercial, por lo que conviene revisar el archivo `LICENSE` antes de desplegar en producción.
- Los benchmarks internos son muy altos (hasta 99,93 % de AUC) pero proceden de la suite del propio autor; en el conjunto externo `ModerationBench_Hive_Art` el F1 cae al 60-65 %, lo que indica una brecha notable de generalización.
- Las variantes pequeñas (`35m`, `50m`) tienen un F1@0,5 de 40,98 % y 47,85 % en el conjunto externo, insuficientes para moderación automática sin revisión humana.
- La resolución fija de 224x224 puede perder detalle relevante en imágenes de alta resolución o con composiciones complejas.
- No se declaran idiomas soportados ni evaluación de sesgos; al ser un clasificador de contenido sensible, existe riesgo de sesgo por origen cultural o tipo de obra.
- El modelo no genera texto ni explicaciones: solo emite una decisión de clasificación, lo que limita la auditabilidad de los rechazos.
- Los metadatos del Hub (91.154.690 parámetros) no coinciden con las cifras por variante de la model card; conviene verificar el archivo GGUF concreto antes de dimensionar el despliegue.
- La latencia declarada no especifica el hardware de referencia, por lo que no es directamente extrapolable a producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/listeningpost/chip-safety-art-gguf
- Suite completa de 27 GGUF: https://huggingface.co/listeningpost/chip-safety-gguf
- Pilar de voz: https://huggingface.co/listeningpost/chip-safety-speech-gguf
- Pilar NSFW y anti-trampa: https://huggingface.co/listeningpost/chip-safety-nsfw-gguf
- Pilar de identificación de menores: https://huggingface.co/listeningpost/chip-safety-minor-id-gguf
- Pilar unificado v3.0: https://huggingface.co/listeningpost/chip-safety-unified-v3-gguf
- Modelo base `decidevision`: https://huggingface.co/listeningpost/decidevision
- Modelo base `LP-Decision-2B`: https://huggingface.co/listeningpost/LP-Decision-2B
- Modelo base `LP-Decision-850M`: https://huggingface.co/listeningpost/LP-Decision-850M
- Paper técnico (ruta relativa en el repo): `reports/Chip_Safety_Technical_Paper.pdf`
- Notas de versión (ruta relativa en el repo): `RELEASE_NOTES_v2.0.md`
- Resultados de benchmark (ruta relativa en el repo): `benchmarks/art/benchmark_results.csv` y `benchmarks/art/external_benchmark_results.csv`

# bassatbassat/mobileclip2-b-appearance-action

## Resumen

MobileCLIP2-B para recuperación de personas en vídeo a partir de texto (apariencia + acción) es un ajuste fino de `timm/MobileCLIP2-B-OpenCLIP` desarrollado por el usuario de Hugging Face `bassatbassat`. El modelo ordena tracklets de personas (secuencias cortas de recortes de un mismo individuo) frente a una frase descriptiva como "un hombre con chaqueta negra hablando por teléfono", combinando información de apariencia y de acción en un espacio conjunto imagen-texto.

Se trata de un modelo de arquitectura CLIP de dos torres (codificador de imagen y codificador de texto) con backbone MobileCLIP2-B, pensado para búsqueda de personas basada en texto y recuperación texto-a-vídeo. La relevancia práctica está en que ofrece una alternativa ligera y cuantizable (ONNX INT8 de 84 MB, INT4 de 47 MB) para pipelines de visión en el borde, con mejoras notables de Rank-1 sobre el modelo base en conjuntos de prueba de reidentificación peatonal.

El entrenamiento se realizó con LoRA de rango 16 sobre ambos codificadores, 1,6 GPU-horas en 2 × Tesla T4, y los pesos se publican como `best.pt` en formato open_clip junto con los codificadores de imagen cuantizados en ONNX. La licencia es Apple AMLR, restringida a uso de investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLIP de dos torres (codificador de imagen + codificador de texto), backbone MobileCLIP2-B con LoRA r=16 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de embeddings imagen-texto, sin ventana de contexto de tokens de texto larga estándar; tokenizador CLIP) |
| Tipos de cuantizacion | FP32 (referencia, no incluida en el repo), INT8 PTQ y INT4 PTQ del codificador de imagen (ONNX, ModelOpt) |
| Idiomas soportados | no disponible (no se declaran idiomas; los textos de entrenamiento son descripciones en inglés) |
| Licencia | apple-amlr (Apple Machine Learning Research License); uso de investigación |
| Formato de pesos | `.pt` (state_dict de open_clip), ONNX (`vision_int8_ptq.onnx`, `vision_int4_ptq.onnx`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `timm/MobileCLIP2-B-OpenCLIP`: un CLIP de dos torres con codificador visual MobileCLIP2-B y codificador de texto emparejado, preentrenado sobre pares imagen-texto. El ajuste fino no modifica la arquitectura, sino que aplica LoRA de rango 16 sobre ambos codificadores y sobre la proyección de imagen, con el objetivo de especializar el espacio de embeddings en descripciones de apariencia y acción de personas.

Los datos de entrenamiento provienen de las particiones de train de BenSMOT, las descripciones de personas en vídeo de Yamaguchi et al., HC-STVG, RSTPReid y las partes PRID e iLIDS de TVPReid. No se usó DukeMTMC. La función de pérdida combina InfoNCE + SDM, con batch 512 sobre 2 × Tesla T4, learning rate 0,00028, hasta 30 épocas con early stopping (1,6 GPU-horas en total). El modelo reportado combina los pesos ajustados con los originales mediante WiSE-FT con α = 0,5, por lo que el código de uso hace la mezcla en carga.

En inferencia sobre tracklets, la receta propuesta muestrea fotogramas a 8 fps (máximo 16), promedia embeddings en ventanas de 8 fotogramas con stride 4, normaliza y puntúa la consulta por su mejor ventana. Los recortes se rellenan con letterbox a un cuadrado antes del preprocesado.

## Capacidades

- Recuperación texto-imagen y texto-vídeo mediante similitud coseno entre embeddings de texto e imagen.
- Clasificación zero-shot de imagen (`zero-shot-image-classification` como pipeline declarado).
- Búsqueda de personas basada en texto (text-based person search) sobre recortes o tracklets.
- Recuperación texto-a-vídeo a nivel de tracklet mediante agregación temporal por ventanas.
- Descripciones combinadas de apariencia y acción ("chaqueta negra", "hablando por teléfono").
- Codificador de imagen exportado a ONNX cuantizado en INT8 e INT4 para despliegue en CPU y GPU.
- No dispone de generación de texto, tool calling ni capacidades de agente: es un modelo de representación/embedding.

## Casos de uso

- Búsqueda de personas en archivos de CCTV: indexar tracklets extraídos por un detector + tracker y consultar con frases descriptivas de apariencia; el modelo mejora de 70,5 a 78,3 de Rank-1 en el conjunto privado de campus CCTV.
- Reidentificación peatonal en vídeo (person re-ID): usar los embeddings de apariencia de recortes para emparejar individuos entre cámaras, con 48,2 de Rank-1 en RSTPReid y 51,8 en PRID frente a 30,7 y 25,4 del modelo base.
- Análisis forense y revisión de material grabado: filtrar horas de vídeo por descripciones textuales en lugar de revisión manual, con la advertencia de uso legal descrita más abajo.
- Sistemas de búsqueda visual en catálogos: el pipeline de clasificación zero-shot permite etiquetar imágenes sin entrenamiento adicional reutilizando el codificador de imagen.
- Despliegue en el borde o en CPU: la variante `vision_int8_ptq.onnx` (84 MB) procesa 155 ms por fotograma en CPU frente a 206 ms del FP32, adecuada para servidores sin GPU.
- Análisis deportivo o de eventos: recuperar clips de jugadores o asistentes por descripción de indumentaria y acción cuando la acción esté acompañada de apariencia (las consultas solo de acción fallan).
- Investigación en visión por computador: línea base reproducible para comparar métodos de recuperación texto-vídeo de personas con un protocolo fijo y semilla única.

## Benchmarks y rendimiento

Tracklet Rank-1 (%) con un protocolo fijo por modelo y conjunto de datos, una semilla de entrenamiento (0):

| Conjunto de prueba | Antes del ajuste | α = 0,5 (reportado) | α = 0,9 | α = 1 |
|---|---:|---:|---:|---:|
| Campus CCTV, 129 consultas (held out, privado) | 70,5 | **78,3** | 79,1 | 74,4 |
| GroOT-MOT17 combinado (held out) | 21,8 | **28,2** | 28,2 | 28,5 |
| GroOT-MOT17 apariencia (held out) | 22,1 | **26,5** | 26,2 | 25,6 |
| GroOT-MOT17 solo acción (held out) | 1,5 | **1,8** | 1,5 | 1,5 |
| RSTPReid test | 30,7 | **48,2** | 53,0 | 52,4 |
| TVPReid PRID test | 25,4 | **51,8** | 66,2 | 65,1 |
| TVPReid iLIDS test | 15,3 | **28,7** | 44,7 | 41,3 |

Rendimiento del codificador de imagen (medido en ONNX Runtime):

| Codificador de imagen | Tamano (MB) | Campus Rank-1 | GroOT combinado Rank-1 | T4 ms/fotograma | CPU ms/fotograma |
|---|---:|---:|---:|---:|---:|
| FP32 (referencia, no en el repo) | 330 | 78,3 | 28,2 | 11,1 | 206 |
| `vision_int8_ptq.onnx` | 84 | 77,5 | 28,2 | 13,1 | 155 |
| `vision_int4_ptq.onnx` | 47 | 73,6 | 27,6 | 13,7 | 216 |

Notas del autor: el conjunto de campus tiene 129 consultas, por lo que una consulta equivale a 0,78 puntos y las diferencias de pocos puntos son ruido. Las puntuaciones de GroOT usan las leyendas originales y se anuncia una versión corregida que cambiará esas filas.

## Requisitos de hardware

- El codificador de imagen FP32 ocupa unos 330 MB y tarda 11,1 ms por fotograma en una Tesla T4 y 206 ms en CPU.
- `vision_int8_ptq.onnx` ocupa 84 MB: 13,1 ms/fotograma en T4 y 155 ms en CPU, más rápido que FP32 en CPU.
- `vision_int4_ptq.onnx` ocupa 47 MB: 13,7 ms/fotograma en T4 y 216 ms en CPU (no aporta ventaja en CPU frente a INT8).
- El entrenamiento se ejecutó en 2 × Tesla T4 con batch 512 y consumió 1,6 GPU-horas.
- Al ser un modelo base MobileCLIP2-B de 330 MB en FP32, cabe holgadamente en cualquier GPU de consumo (RTX 3060, RTX 4090, etc.); la latencia real del codificador de texto no está publicada.
- Opciones de despliegue: librería `open_clip` con `timm/MobileCLIP2-B-OpenCLIP` como base más `best.pt` mezclado, o los ONNX del codificador visual con ONNX Runtime. No se documentan integraciones con vLLM, llama.cpp ni Ollama (no aplica a un CLIP).
- En GPU (T4) la cuantización reduce memoria pero no acelera el codificador de forma significativa según el autor.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Contexto / tipo | Mecanismo clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bassatbassat/mobileclip2-b-appearance-action | ~330 MB FP32 codificador visual; totales no disponibles | CLIP de dos torres, agregación temporal por ventanas | WiSE-FT α=0,5 + LoRA r=16; ONNX INT8/INT4 | apple-amlr | Hugging Face, repo de 2,7 GB |
| timm/MobileCLIP2-B-OpenCLIP (base) | no disponible (base MobileCLIP2-B) | CLIP de dos torres | Preentrenamiento imagen-texto genérico | licencia Apple (ver modelo base) | Hugging Face / timm |
| Otros modelos del mismo autor | uno de cuatro modelos entrenados con el mismo esquema (datos, semilla, batch, receta) | igual | igual receta | apple-amlr | Hugging Face |

El autor indica que este modelo es uno de cuatro entrenados con los mismos datos, semilla, batch y receta; los detalles de los otros tres no están en la información proporcionada. No se han publicado resultados de benchmarks en la información disponible para modelos comparables externos.

## Limitaciones y advertencias

- Uso educativo y de investigación únicamente: la licencia Apple AMLR del modelo base se aplica a los pesos y los conjuntos de entrenamiento se publican solo para investigación; hay que revisar sus términos para cualquier otro uso.
- Las consultas que describen solo una acción fallan casi siempre: Rank-1 de 1,8 en GroOT action only frente a 28,2 en GroOT combinado.
- Sesgos de género, etnia y apariencia: el modelo se apoya en descripciones de apariencia, lo que arrastra los sesgos de los datasets de entrenamiento no documentados en la ficha.
- Riesgo de alucinación de coincidencias: la puntuación es similitud coseno, sin umbral de rechazo; conviene calibrar umbrales por caso de uso.
- Advertencia de vigilancia: la tecnología puede usarse para vigilancia; debe emplearse solo donde sea lícito, con personas informadas, y nunca para identificar o seguir a alguien sin consentimiento.
- Las puntuaciones de GroOT se basan en leyendas originales y cambiarán con la versión corregida anunciada.
- Repo de 2,7 GB: además de `best.pt` incluye `vision_int8_ptq.onnx`, `vision_int4_ptq.onnx`, `train_config.json`, `history.json` y `state.pt` (estado de entrenamiento).
- Mezcla obligatoria en carga: `best.pt` no debe usarse solo; hay que combinar con los pesos base (α = 0,5) para reproducir los resultados reportados.

## Enlaces

- Hugging Face: https://huggingface.co/bassatbassat/mobileclip2-b-appearance-action
- Modelo base: https://huggingface.co/timm/MobileCLIP2-B-OpenCLIP
- Licencia Apple AMLR: https://huggingface.co/apple/MobileCLIP2-B/blob/main/LICENSE
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.

# Duckets/Muse-Glimmer-1.5-30B-Splash

## Resumen

Muse-Glimmer-1.5-30B-Splash es un empaquetado del checkpoint Duckets/Muse-Glimmer-1.5-30B-MLX-4bit para el motor de inferencia Splash (Inco AI). Se trata de una conversión a MLX en cuantización affine de 4 bits (grupo 64) del modelo multimodal denso Muse Glimmer 1.5 30B de Meta, con torre de visión incluida y un layout de directorios compatible con mlx_vlm. El repositorio añade únicamente un fichero `splash-prep.json` (sidecar de familia, draft y muestreo) y este README sobre los pesos originales.

El modelo resuelve inferencia multimodal (texto, imagen, PDF y vídeo) con una ventana de contexto de 1.048.576 tokens, servida a longitud completa, y utiliza decodificación especulativa mediante un draft DFlash2 de Meta (`meta-models/Muse-Glimmer-1.5-30B-assistant`) que Splash empareja automáticamente. Su relevancia radica en que permite ejecutar un modelo de 52 capas y dimensión oculta 6656 en hardware Apple Silicon con cuantización de 4 bits y decodificación especulativa, con un peso de repositorio de 19,5 GB.

La ficha se basa exclusivamente en la información pública del repositorio y de su model card; los datos no publicados se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (`MuseGlimmerForConditionalGeneration`), 52 capas, hidden 6656, torre de visión incluida |
| Parametros totales | No disponible (el nombre comercial indica 30B; el recuento de parámetros del repo está sin verificar) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 1.048.576 tokens (servida a longitud completa) |
| Tipos de cuantizacion | MLX affine 4-bit, group 64 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (los pesos conservan los términos de licencia de Meta Muse Glimmer; ver `LICENSE` / `USAGE_POLICY.md` en el repo base) |
| Formato de pesos | Safetensors en layout MLX (`mlx_vlm`), claves bajo `language_model.`, con `processor_config.json`; tamaño del repo 19,5 GB |

## Arquitectura y entrenamiento

El modelo es un transformer denso multimodal de 52 capas con dimensión oculta 6656, identificado como `MuseGlimmerForConditionalGeneration`, que integra una torre de visión junto al modelo de lenguaje. El checkpoint de este repositorio es una conversión del checkpoint oficial de Meta a MLX con cuantización affine de 4 bits y grupo 64, manteniendo el layout de mlx_vlm (claves bajo `language_model.`, torre de visión incluida y `processor_config.json` presente). El empaquetado para Splash no altera los pesos ni la estructura de carpetas: solo añade `splash-prep.json` y el README.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La innovación técnica destacable en el despliegue es la decodificación especulativa mediante el draft DFlash2 de Meta (`meta-models/Muse-Glimmer-1.5-30B-assistant`), que Splash empareja automáticamente a través de la familia `Muse-Glimmer-1.5-30B` (Splash 1.9.0, `install/families.py`). El draft no está incluido en el repositorio: Splash lo descarga o se puede apuntar `--draft-model` a una copia local. La configuración de muestreo por defecto de la familia coincide con el `generation_config.json` del checkpoint: temperature 1.0, top_p 0.95 y top_k 64.

## Capacidades

- Generación de texto y razonamiento: el modelo razona antes de responder; la mayor parte de los tokens de finalización son tokens de razonamiento (etiquetas think), por lo que límites bajos de `max_tokens` pueden cortar la respuesta visible a mitad del razonamiento.
- Aritmética básica: en la prueba en vivo respondió correctamente a "¿Cuánto es 17 x 23? ¿Y la raíz cuadrada de 169?" con 391 y 13.
- Visión: entradas de texto, imagen, PDF y vídeo con la torre de visión habilitada. En la verificación identificó correctamente imágenes de color sólido (64×64 rojo → "red", 64×64 azul → "blue").
- Contexto largo: ventana de 1.048.576 tokens servida a longitud completa.
- Decodificación especulativa: soportada mediante el draft DFlash2 emparejado por Splash.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Otras capacidades especiales (modo thinking, audio): no disponible en la información proporcionada, salvo el comportamiento de razonamiento previo a la respuesta descrito arriba.

## Casos de uso

- Análisis de documentos largos con imágenes: el modelo acepta PDF e imagen junto a texto y mantiene 1.048.576 tokens de contexto, lo que permite procesar informes extensos con figuras en una sola pasada sin trocear el documento.
- Asistente multimodal en local sobre Apple Silicon: con cuantización MLX 4-bit (19,5 GB) y decodificación especulativa DFlash2, se puede servir con `splash serve --model Duckets/Muse-Glimmer-1.5-30B-Splash` en un equipo con memoria unificada amplia (la verificación se hizo en un M5 Max de 128 GB), sin depender de la nube.
- Procesamiento de vídeo y capturas para descripción o extracción de información: la torre de visión admite entradas de vídeo e imagen; es adecuado para tareas de etiquetado o resumen de contenido visual en lotes.
- Razonamiento aritmético y de sentido común en pipelines internos: el modelo produce cadena de razonamiento antes de la respuesta; conviene fijar `max_tokens` holgado para no truncar la respuesta final.
- Evaluación de modelos multimodal en investigación: el repositorio sirve como checkpoint reproducible en MLX 4-bit para comparar calidad frente a la versión sin cuantizar o frente a otros motores (LM Studio con motor MLX).
- Integración en LM Studio: el mismo checkpoint carga hoy en LM Studio a través de su motor MLX (repo base `Duckets/Muse-Glimmer-1.5-30B-MLX-4bit`), aunque el motor Splash no será seleccionable hasta que LM Studio publique un pack basado en Splash 1.9.0 o superior.
- Despliegue con decodificación especulativa para reducir latencia: al emparejar el draft DFlash2, Splash acelera la generación en streaming; en la prueba en vivo se midieron 95,1 tok/s de warmup y 96,6 tok/s en la primera ejecución sin contención.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card solo reporta verificaciones cualitativas y una medición de rendimiento de decodificación en streaming:

| Prueba | Resultado | Entorno |
|---|---|---|
| Aritmética: 17 x 23 y raíz de 169 | 391 y 13 (correcto) | Splash 1.9.0, M5 Max 128 GB |
| Visión: imagen 64×64 roja / azul | "red" / "blue" (correcto) | Splash 1.9.0, M5 Max 128 GB |
| Visión: PNG 1×1 rojo | Se renderiza negro (quirk de entrada degenerada) | Splash 1.9.0, M5 Max 128 GB |
| Decode tok/s (warmup) | 95,1 tok/s | M5 Max 128 GB, Splash 1.9.0, temperatura 0, 1.000 tokens en streaming |
| Decode tok/s (run 1) | 96,6 tok/s | Mismo entorno |
| Decode tok/s (runs posteriores) | 37,0 / 41,3 / 59,2 tok/s | Mismo entorno, con compilación de shaders Metal y LM Studio cargando la máquina (~471% CPU) |

La model card advierte que la dispersión de 37,0 a 59,2 tok/s se debe a contención de recursos en la máquina, no a una propiedad del modelo; las dos primeras ejecuciones se consideran la tasa sin contención en ese hardware. El tiempo de carga de pesos fue de 3,5 s.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa 19,5 GB en cuantización MLX 4-bit (grupo 64); la memoria en ejecución será algo superior por el estado de inferencia, el draft DFlash2 y el contexto, aunque no se publica una cifra exacta.
- GPU recomendadas: el formato es MLX, por lo que el hardware objetivo es Apple Silicon (la verificación se realizó en un M5 Max con 128 GB de memoria unificada). No hay datos para GPU NVIDIA/AMD.
- Cabe en GPU de consumo: sí en equipos Apple Silicon con memoria unificada suficiente (la prueba usó 128 GB); no se dispone de mediciones en configuraciones menores.
- Opciones de despliegue: Splash 1.9.0 o superior en modo independiente (`splash serve --model Duckets/Muse-Glimmer-1.5-30B-Splash`); LM Studio mediante su motor MLX con el repo base; el motor Splash no estará disponible en LM Studio hasta que se publique un pack basado en Splash 1.9.0+. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: decodificación en streaming de 95,1–96,6 tok/s sin contención en M5 Max 128 GB con Splash 1.9.0 y draft DFlash2; carga de pesos en 3,5 s.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. Como referencia interna, el propio ecosistema del modelo incluye:

| Modelo | Relación | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|
| Duckets/Muse-Glimmer-1.5-30B-MLX-4bit | Checkpoint base del que se deriva este repo | MLX 4-bit, group 64 | Apache-2.0 (pesos con términos de Meta) | Hugging Face |
| Duckets/Muse-Glimmer-1.5-30B-Splash-FreeMind | Variante abliterated (FreeMind) empaquetada para Splash | MLX 4-bit | Apache-2.0 | Hugging Face |
| meta-models/Muse-Glimmer-1.5-30B-assistant | Draft DFlash2 para decodificación especulativa | No disponible | Meta | Hugging Face |

No hay datos públicos en la información disponible para comparar parámetros, contexto o rendimiento con alternativas de otros autores.

## Limitaciones y advertencias

- El recuento de parámetros del repositorio está sin verificar; el tamaño "30B" procede del nombre comercial, no de una medición publicada.
- El modelo razona antes de responder y consume la mayor parte de los tokens en razonamiento; con `max_tokens` cortos la respuesta visible puede quedar truncada.
- Quirk conocido del preprocesador de imagen: un PNG de 1×1 píxel rojo se renderiza en negro; no es un fallo de la torre de visión, pero conviene evitar entradas degeneradas.
- La ventana de contexto de 1.048.576 tokens es la máxima servida; no se documenta el rendimiento efectivo a longitudes extremas.
- Idiomas soportados no disponibles: no se puede asumir cobertura multilingüe sin verificación.
- Licencia: el empaquetado es Apache-2.0, pero los pesos conservan los términos de licencia de Meta Muse Glimmer (`LICENSE` / `USAGE_POLICY.md` en el repo base); hay que revisarlos antes de uso comercial. El draft DFlash2 es de Meta.
- El draft DFlash2 no está incluido en el repositorio; Splash lo descarga o hay que apuntar `--draft-model` a una copia local.
- Requiere Splash 1.9.0 o superior; LM Studio con su pack actual (basado en Splash 1.8.0) no permite seleccionar el motor Splash para este checkpoint.
- El rendimiento medido varía de 37,0 a 96,6 tok/s según la contención de la máquina; hay que validar en el hardware objetivo.
- Riesgo de alucinación y sesgos: no se documentan en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Duckets/Muse-Glimmer-1.5-30B-Splash
- Checkpoint base MLX 4-bit: https://huggingface.co/Duckets/Muse-Glimmer-1.5-30B-MLX-4bit
- Variante FreeMind (abliterated): https://huggingface.co/Duckets/Muse-Glimmer-1.5-30B-Splash-FreeMind
- Draft DFlash2 (Meta): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Splash (Inco AI): https://github.com/incoai/splash

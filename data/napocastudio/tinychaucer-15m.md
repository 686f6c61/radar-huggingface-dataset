# napocastudio/tinychaucer-15m

## Resumen

TinyChaucer-15M es un modelo de lenguaje de dominio muy especifico: ingles medio (codigo de idioma `enm`), entrenado desde cero por el usuario napocastudio. Con 12,6 millones de parametros reales (el nombre comercial "15M" corresponde a la guia original), emplea una arquitectura tipo Llama con atencion de consulta agrupada, RoPE, RMSNorm y SwiGLU. Su proposito declarado es didactico: ilustrar el ciclo completo de preentrenamiento (limpieza de corpus, tokenizador BPE propio, empaquetado de secuencias y esquema Warmup-Stable-Decay) a una escala reproducible en minutos.

El modelo se entreno en 87 segundos sobre una unica GPU NVIDIA L4 de Google Colab, con 2,35 millones de tokens procedentes de once volumenes de dominio publico de Project Gutenberg (Chaucer, Malory, Gower, Langland, *Sir Gawain* y *The Forme of Cury*, entre otros). Su ventana de contexto es de 512 tokens y su tokenizador byte-level BPE de 8.192 tokens fue entrenado sobre el propio corpus, de modo que grafias como *knyght* o *thurgh* y el caracter `þ` tienen tokens propios.

Es relevante ahora no por su rendimiento (es un modelo base diminuto que no sigue instrucciones ni conoce hechos), sino como referencia pedagogica de bajo coste para entender el preentrenamiento de LLM y como banco de pruebas para experimentos de tokenizacion y arquitectura en un idioma historico poco representado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (RoPE, RMSNorm, SwiGLU, atencion de consulta agrupada con 6 cabezas de consulta y 2 de clave/valor), 6 capas, dimension oculta 384, embeddings de entrada y salida compartidos |
| Parametros totales | 12.587.904 (12,6 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | F16 y Q8_0 (GGUF); el resto de cuantizaciones GGUF no estan documentadas en la model card |
| Idiomas soportados | Ingles medio (`enm`); mezcla algo de ingles moderno por las introducciones y glosas de las ediciones y por el Malory en ortografia moderna |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Transformers) y GGUF (Ollama) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Llama en miniatura: 6 capas, dimension oculta 384, atencion de consulta agrupada (6 cabezas de consulta y 2 de clave/valor) con RoPE, normalizacion RMSNorm, activacion SwiGLU y embeddings de entrada y salida atados. El tokenizador es un BPE byte-level de 8.192 tokens entrenado sobre el propio corpus; `þ` y grafias como *knyght* o *thurgh* tienen tokens dedicados, mientras que el caracter mas raro `ȝ` se almacena como sus dos bytes UTF-8.

El entrenamiento uso 1 GPU NVIDIA L4 (Google Colab) con autocast en bf16, 1.360 pasos (5 epocas de 272 lotes de 16 x 512 tokens, unos 8.000 tokens por paso), optimizador AdamW con betas (0,9, 0,95), weight decay 0,1 y recorte de gradiente 1,0. El esquema de tasa de aprendizaje fue Warmup-Stable-Decay: calentamiento lineal del 10 % hasta 1e-3, fase estable del 75 % y decaimiento final del 15 %, que por si solo bajo la perdida de validacion de 4,04 a 3,84. El corpus consta de 2,35 millones de tokens (unos 7,9 millones de caracteres tras limpieza) de once volumenes de Project Gutenberg; se eliminaron cabeceras, licencias y aparato editorial (numeros de linea, marcas de notas, variantes de Skeat y Macaulay), pero no las introducciones ni glosas en ingles moderno. Los bloques de 512 tokens se barajaron y se dividieron 95/5 en entrenamiento y validacion, de modo que los bloques de validacion provienen de los mismos libros que los de entrenamiento.

## Capacidades

- Generacion de texto en ingles medio a partir de un prefijo (continuacion de versos, discursos, recetas), no de instrucciones.
- Modelo base: no esta ajustado para seguir ordenes ni para conversar.
- Reproduce la forma de textos medievales concretos: versos con rima y estructura similar a *The Canterbury Tales* o *Piers Plowman*, y recetas con la estructura de *The Forme of Cury*.
- Tokenizacion especifica para grafias medievales (`þ`, *knyght*, *thurgh*), aunque `ȝ` se descompone en bytes.
- Capacidades multilingues: no disponibles; el modelo esta limitado a ingles medio con contaminacion de ingles moderno.
- Tool calling / function calling: no disponible.
- Razonamiento multi-paso y uso como agente: no disponible.
- Modo de pensamiento, vision o audio: no disponible.

## Casos de uso

- Docencia de preentrenamiento de LLM: el modelo y su tutorial permiten recorrer limpieza de corpus, entrenamiento de tokenizador BPE, empaquetado de secuencias y esquema Warmup-Stable-Decay en una sesion de Colab de pocos minutos, con una perdida de validacion de 3,839 (perplejidad 46,5) como metrica de referencia.
- Experimentos de tokenizacion para lenguas historicas: al tener un vocabulario de 8.192 tokens entrenado sobre textos medievales, sirve para comparar como distintas normalizaciones de `þ`, `ȝ` y grafias variables afectan a la longitud de secuencia y a la perplejidad.
- Generacion de texto sintetico de estilo medieval para prototipos: continuar versos al estilo de Chaucer o recetas al estilo de *The Forme of Cury* para demos, juegos o material didactico, aceptando que el contenido sera incoherente a nivel factual.
- Banco de pruebas de cuantizacion: con 12,6 M de parametros y versiones F16 (25 MB) y Q8_0 (14 MB) en GGUF, es un caso barato para medir el impacto de la cuantizacion en perplejidad y en latencia.
- Validacion de pipelines de despliegue: su tamano permite probar de extremo a extremo Transformers, text-generation-inference, Ollama y llama.cpp en entornos sin GPU dedicada antes de escalar a modelos mayores.
- Estudio de contaminacion train/validation: al compartir libros entre ambos conjuntos, sirve como ejemplo practico de por que una perdida de validacion baja no garantiza generalizacion a textos nuevos.
- Investigacion sobre mezcla de variedades linguisticas: permite analizar como un corpus con introducciones modernas y un texto en ortografia moderna (Malory) contamina la salida de un modelo entrenado para ingles medio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El unico dato de evaluacion es la perdida de validacion del autor:

| Metrica | Valor |
|---|---|
| Perdida de validacion | 3,839 |
| Perplejidad de validacion | 46,5 |
| Perdida de validacion antes del decaimiento final (15 % de pasos) | 4,04 |

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 100 MB en F16 (25 MB de pesos) y menos de 50 MB en Q8_0 (14 MB), mas la memoria del runtime y de la cache KV para 512 tokens.
- GPU recomendadas: cualquier GPU consumer o integrada; el entrenamiento se hizo en una NVIDIA L4 de Colab, pero la inferencia funciona en CPU.
- Cabe en cualquier GPU consumer (RTX 4090, RTX 3060, GTX 1650, incluso iGPU) y en CPU.
- Opciones de despliegue: Transformers (`AutoModelForCausalLM`), Ollama (`zwfiles/tinychaucer` en F16 y `zwfiles/tinychaucer:q8_0` en Q8_0, o `hf.co/zwfiles/tinychaucer-15m:F16`), GGUF con llama.cpp y text-generation-inference (el repo esta marcado como compatible con endpoints).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; el autor solo documenta que el preentrenamiento completo tardo 87 segundos en una L4.
- Parametros de muestreo recomendados por el autor: temperatura 0,8, top-p 0,92, penalizacion de repeticion 1,15 y parada en `<|endoftext|>`.

## Comparativa con modelos similares

No se han encontrado modelos comparables documentados en la informacion proporcionada (modelos base de 10-20 M de parametros especializados en ingles medio). Como referencia estructural, el propio autor lo describe como una arquitectura Llama reducida, pero no se aportan datos de otros modelos para comparar parametros, contexto, rendimiento o licencia.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| TinyChaucer-15M | 12,6 M | 512 | Apache 2.0 | Hugging Face y Ollama |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un modelo base, no un modelo de chat: no sigue instrucciones, no responde preguntas y no conoce hechos; solo continua texto.
- Riesgo alto de alucinacion y de incoherencia: con 12,6 M de parametros y 2,35 M de tokens de entrenamiento, las continuaciones son localmente plausibles pero sin coherencia global ni factual.
- La validacion procede de los mismos libros que el entrenamiento (division 95/5 de bloques barajados), por lo que la perplejidad de 46,5 no mide generalizacion a textos nuevos.
- Contaminacion de ingles moderno: las introducciones y glosas de las ediciones y el Malory en ortografia moderna no se eliminaron, de modo que la salida mezcla variedades.
- Cobertura limitada del caracter `ȝ`, que se almacena como dos bytes UTF-8 y no tiene token propio.
- Ventana de contexto muy corta (512 tokens), insuficiente para documentos largos o conversaciones multi-turno.
- Un solo idioma (`enm`); no hay soporte multilingue.
- Licencia Apache 2.0: permite uso comercial y modificacion con atribucion, pero el modelo no es apto para tareas de produccion que requieran fiabilidad factual.
- Al ser un modelo didactico, no hay garantia de mantenimiento, soporte ni actualizaciones.
- Las etiquetas especiales de la model card (etiquetas think) no aplican a este modelo, que no tiene modo de razonamiento.

## Enlaces

- Hugging Face: https://huggingface.co/napocastudio/tinychaucer-15m
- Tutorial para principiantes: `tutorial/README.md` dentro del repositorio de Hugging Face
- Muestras de generacion: `samples.json` dentro del repositorio de Hugging Face
- Ollama: `ollama run zwfiles/tinychaucer` (F16) y `zwfiles/tinychaucer:q8_0` (Q8_0)
- Corpus de Project Gutenberg utilizado:
  - The Canterbury Tales: https://www.gutenberg.org/ebooks/22120
  - Morte Darthur, volumen 1: https://www.gutenberg.org/ebooks/1251
  - Morte Darthur, volumen 2: https://www.gutenberg.org/ebooks/1252
  - Sir Gawain and the Green Knight: https://www.gutenberg.org/ebooks/14568
  - The Forme of Cury: https://www.gutenberg.org/ebooks/8102
  - Piers Plowman, volumen 1: https://www.gutenberg.org/ebooks/43660
  - Piers Plowman, volumen 2: https://www.gutenberg.org/ebooks/43661
  - Chaucer, volumen 1 (Romaunt of the Rose y poemas menores): https://www.gutenberg.org/ebooks/43089
  - Chaucer, volumen 2 (Boece y Troilus): https://www.gutenberg.org/ebooks/44833
  - Chaucer, volumen 3 (House of Fame, Legend of Good Women, Astrolabe): https://www.gutenberg.org/ebooks/45027
  - Gower, Confessio Amantis: https://www.gutenberg.org/ebooks/266

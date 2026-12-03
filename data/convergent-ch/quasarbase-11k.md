# Convergent-ch/QuasarBase-11K

## Resumen

QuasarBase-11K es un modelo de lenguaje de tipo base, extremadamente pequeno, desarrollado por Convergent (organizacion Convergent-ch) y publicado en Hugging Face bajo licencia Apache 2.0. Con solo 10.896 parametros, es el hermano menor de QuasarBase-256K (252.864 parametros) dentro de la familia QuasarBase. No es un chatbot ni un asistente: es una plantilla de preentrenamiento disenada para fine-tuning especifico de tareas en practicamente cualquier dispositivo, incluidos moviles, Raspberry Pi o CPUs sin GPU.

El modelo emplea una arquitectura decoder estilo Llama con tokenizacion byte-level pura (260 tokens: los 256 bytes mas BOS, EOS, SEP y PAD), lo que elimina la necesidad de un tokenizer y permite codificar cualquier idioma, codigo o notacion sin vocabulario previo. Se preentreno sobre 1.000 millones de bytes de una mezcla fija de siete dominios: texto en ingles, codigo, matematicas, ajedrez, datos estructurados, aleman y logica. La ventana de contexto es de 256 bytes.

Su relevancia actual no reside en el rendimiento bruto, sino en su valor como banco de pruebas reproducible: entrena en minutos en una sola GPU consumer (RTX 3060 Ti), sirve para estudiar dinamicas de preentrenamiento a escala minima y demuestra que el preentrenamiento aporta ventajas medibles incluso con 10.000 parametros en tareas como suma de tres digitos o normalizacion de fechas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder estilo Llama (RMSNorm, RoPE, SwiGLU, embedding atado) |
| Parametros totales | 10.896 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 256 bytes |
| Tipos de cuantizacion | No disponible (modelo de 10.896 parametros, cabe en cualquier precision) |
| Idiomas soportados | Ingles y aleman (declarados); el tokenizador byte-level permite cualquier idioma |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tambien .pt segun la model card) |

## Arquitectura y entrenamiento

El modelo sigue un diseno decoder-only de 2 capas con anchura 16, 2 cabezas de atencion y MLP de dimension 48 con activacion SwiGLU. Usa RMSNorm y rotary position embeddings (RoPE). El vocabulario es byte-level puro de 260 tokens (256 bytes + BOS=256, EOS=257, SEP=258, PAD=259), sin tokenizer, lo que constituye la innovacion conceptual mas destacable: cualquier secuencia de bytes es representable, incluidos idiomas no vistos, binarios o notaciones formales. El embedding de entrada y salida esta atado, lo que reduce aun mas el recuento de parametros.

El preentrenamiento uso 1.000 millones de bytes (aproximadamente 92.000 tokens por parametro, muy por encima de la ratio Chinchilla de ~20), con mezcla fija: ingles 35%, codigo 15%, matematicas 10%, ajedrez 10%, estructurados 10%, aleman 10%, logica 10%. Se entreno en bf16 con AdamW fusionado y un schedule warmup-stable-decay con decaimiento lineal en el 20% final. La tasa de aprendizaje (3e-2 para 11K) se selecciono mediante barrido sobre 0,13B tokens. El codigo se filtro a licencias permisivas (MIT, Apache-2.0, BSD, ISC, CC0, Unlicense). El ajedrez proviene de la base Lichess (SAN, cada quinto juego tambien en UCI) y sus puzzles (CC0). No se menciona RLHF ni DPO: es un modelo puramente base.

## Capacidades

- Continuacion de texto a nivel de byte: genera secuencias en ingles, aleman, codigo, matematicas, ajedrez, JSON/CSV y logica tras un fine-tune breve.
- Modelado de lenguaje puro: no hay instruccion ni dialogo nativo; la utilidad aparece tras fine-tuning supervisado con formato `<bos> input <sep> output <eos>`.
- Razonamiento aritmetico basico: suma de tres digitos (97,6% exact-match tras fine-tune) y evaluacion de expresiones Python (91,5%).
- Normalizacion de fechas a ISO 8601 (100% exact-match tras fine-tune).
- Clasificacion ligera: sentimiento binario (SST-2, 57,0%) e intenciones (CLINC150, 6,4%).
- Codificacion de cualquier idioma o notacion gracias al vocabulario byte-level, aunque la calidad fuera de ingles/aleman es marginal.
- No soporta tool calling, function calling, agentes, vision, audio ni modo thinking de forma nativa.
- Capacidad multilingue limitada por datos: solo ingles y aleman tienen peso en el preentrenamiento.

## Casos de uso

- Docencia y experimentacion en preentrenamiento: entrenar el modelo completo en minutos en una RTX 3060 Ti (~7,4M tokens/s) permite reproducir curvas de perdida, barridos de learning rate y estudios de mezcla de datos sin infraestructura.
- Fine-tuning de clasificadores de texto ultraligeros: con 1.500 pasos y batch 64 se obtiene un clasificador de sentimiento (57% en SST-2) desplegable en microcontroladores o navegador, util para demos educativas o filtros embebidos.
- Normalizacion de datos estructurados: fine-tune para convertir fechas a ISO 8601 (100% exact-match) en pipelines ETL donde el coste de inferencia debe ser practicamente nulo.
- Generacion de notacion de ajedrez: continuacion de partidas en formato SAN/UCI tras fine-tune, adecuada para prototipos de analisis de partidas o generacion de puzzles, no como motor de ajedrez.
- Evaluacion de tecnicas de fine-tuning: comparar arranque desde checkpoint preentrenado frente a inicializacion aleatoria (el modelo documenta ganancias de hasta +21,9 puntos en suma de tres digitos) para validar metodologias antes de escalar.
- Prototipado de modelos byte-level: servir como referencia para estudiar tokenizacion sin vocabulario en tareas de codigo o datos binarios, con contexto de 256 bytes suficiente para fragmentos cortos.
- Educacion en arquitecturas transformer: con 2 capas y anchura 16, el modelo es inspeccionable por completo, ideal para cursos que explican atencion, RoPE o SwiGLU con pesos reales.

## Benchmarks y rendimiento

Resultados de validacion en bits por byte (menor es mejor) y exact-match tras fine-tuning, segun la model card:

| Metrica | QuasarBase-11K | QuasarBase-256K |
|---|---|---|
| Perdida mezcla (bits/byte) | 2,842 | 1,519 |
| Ingles (bits/byte) | 3,207 | 1,953 |
| Codigo (bits/byte) | 3,948 | 2,105 |
| Matematicas (bits/byte) | 1,993 | 0,822 |
| Ajedrez (bits/byte) | 2,123 | 0,992 |
| Estructurados (bits/byte) | 1,786 | 0,628 |
| Aleman (bits/byte) | 3,623 | 2,246 |
| Logica (bits/byte) | 1,751 | 0,515 |
| SST-2 (exact-match) | 57,0% | 78,4% |
| CLINC150 (exact-match) | 6,4% | 68,5% |
| Suma tres digitos | 97,6% | 100% |
| Evaluacion expresiones Python | 91,5% | 100% |
| Normalizacion ISO 8601 | 100% | 100% |
| Puzzle ajedrez, primer movimiento | 1,4% | 3,5% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 1 MB en cualquier precision; el modelo cabe holgadamente en CPU y en cualquier GPU, incluida una iGPU.
- GPU recomendadas: ninguna especifica; el preentrenamiento completo se ejecuto en una RTX 3060 Ti a ~7,4M tokens/s. Para fine-tuning basta una GTX 1650 o incluso CPU.
- Cabe en cualquier GPU consumer y en dispositivos embebidos (Raspberry Pi, moviles) dada su huella de parametros.
- Opciones de despliegue: carga directa con PyTorch y `safetensors.torch.load_model`; los scripts `generate.py` y `finetune.py` del autor cubren inferencia y ajuste. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI (formatos no estandar para estos runners).
- Latencia y throughput: el preentrenamiento corre a ~7,4M tokens/s en RTX 3060 Ti; la inferencia es practicamente instantanea por su tamano, aunque no se publican cifras de latencia por token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| QuasarBase-11K | 10.896 | 256 bytes | Base byte-level, fine-tuning | Apache 2.0 | Hugging Face |
| QuasarBase-256K | 252.864 | 512 bytes | Base byte-level, fine-tuning | Apache 2.0 | Hugging Face |
| Pico 1 | 254.400 | No disponible | Chat (modelo previo de Convergent) | No disponible | Referenciado en model card |

No se dispone de comparaciones con modelos de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- No es un chatbot ni un asistente: sin fine-tuning solo continua texto y produce salidas incoherentes para uso conversacional.
- Contexto de solo 256 bytes: insuficiente para documentos, dialogos multi-turno o fragmentos de codigo extensos.
- Calidad muy baja en tareas generales: perdida de 2,842 bits/byte en la mezcla y 3,948 en codigo; el rendimiento en clasificacion de intenciones (6,4%) es marginal.
- Riesgo alto de alucinacion y salidas sin sentido en generacion libre, inherente a su escala.
- Sesgos: heredados de FineWeb-Edu y FineWeb-2, con posible sobrerrepresentacion de contenido educativo en ingles; no se documenta auditoria de sesgos.
- Cobertura idiomatica real limitada a ingles y aleman; otros idiomas son codificables pero no aprendidos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero los datos de preentrenamiento tienen licencias propias (ODC-By 1.0 para FineWeb, CC0 para Lichess) que conviene revisar en produccion.
- No apto para produccion en tareas de alta precision: el propio autor advierte que no es un motor de ajedrez y que el rendimiento en puzzles es debil (1,4%).
- El repositorio ocupa 0.0 GB y tiene 132 descargas y 0 likes, lo que sugiere escasa validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Convergent-ch/QuasarBase-11K
- Modelo hermano QuasarBase-256K: https://huggingface.co/Convergent-ch/QuasarBase-256K
- Paper de referencia sobre ratios de entrenamiento (Chinchilla, Hoffmann et al., 2022): https://arxiv.org/abs/2203.15556
- FineWeb-Edu (dataset de preentrenamiento): no disponible enlace directo en la informacion proporcionada
- FineWeb-2 (dataset aleman): no disponible enlace directo en la informacion proporcionada
- Base de datos Lichess: no disponible enlace directo en la informacion proporcionada

# Lemmy45/Qwen4-35B-A3B-langleak-mlfix-LoRA

## Resumen

Qwen4-35B-A3B-langleak-mlfix-LoRA es un adaptador PEFT (LoRA) que actúa como parche combinado sobre el modelo base Qwen/Qwen4-35B-A3B, un transformer MoE de 35.000 millones de parámetros totales y 3.000 millones activos desarrollado por Alibaba Qwen. El adaptador no entrena nada nuevo: fusiona dos LoRAs previos de autores distintos (langleak-fix de Baguvics y Multilingual-Fix de LPFchan) que tocan módulos disjuntos, de modo que su unión es exacta y cada módulo conserva sus matrices A y B con escala 1.0. Lo publica Lemmy45 como workaround para el issue QwenLM/Qwen4#15, en el que el modelo base filtra caracteres chinos y palabras en inglés dentro de respuestas escritas en otros idiomas.

El problema que resuelve es concreto: la fuga de tokens de scripts ajenos (chino, inglés) en generaciones multilingües. El autor reporta que, en 33 respuestas a 11 prompts en alemán evaluadas a ciegas por un LLM juez, las fugas de script extranjero o inglés bajan a 0 de 33 en el motor MTP y 1 de 33 en Splash, frente a 8 de 33 del build sin adaptador. Es una ficha de nicho, con mantenimiento mínimo y orientada a uso personal, pero relevante para quien despliegue Qwen4-35B-A3B en producción multilingüe y sufra este defecto.

El adaptador está pensado para cargarse en oMLX 0.8.6rc2 o superior sobre el build mlx-community/Qwen4-35B-A3B-oQ8e-mtp, en el motor MLX con MTP y, con Splash 1.8.1 o posterior, bajo Splash. El repo pesa 0,1 GB y la licencia es Apache-2.0 en todos los componentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE Qwen4-35B-A3B; el adaptador toca 190 proyecciones de atención y Gated DeltaNet (rango 16) más `lm_head` (rango 37) |
| Parametros totales | No disponible para el adaptador (el modelo base Qwen4-35B-A3B tiene 35B totales) |
| Parametros activos | No disponible para el adaptador (el modelo base tiene 3B activos, según el nombre A3B) |
| Longitud de contexto | No disponible en la información proporcionada (heredada del modelo base, sin dato concreto) |
| Tipos de cuantizacion | El adaptador se almacena en F32; se usa sobre el build oQ8e (8 bits) del modelo base en MLX |
| Idiomas soportados | ru, uk, de, fr, es, hu, el, ar, he, hi, th, ko, ja, zh, en |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA); para llama.cpp se usan los dos GGUFs originales de los autores |

## Arquitectura y entrenamiento

El adaptador no entrena parámetros nuevos: es una unión exacta de dos LoRAs ya existentes. Por un lado, langleak-fix v1.0 de Baguvics, con rango 16, cubre 190 proyecciones de atención y Gated DeltaNet del tronco. Por otro, Multilingual-Fix v3.2 de LPFchan, con rango 37, actúa solo sobre `lm_head`. Como ambos tocan módulos disjuntos, la combinación preserva las matrices A y B y la escala 1.0 de cada módulo, con `rank_pattern`/`alpha_pattern` específicos para `lm_head`, todo almacenado en F32. El modelo base es un transformer MoE con atención y capas Gated DeltaNet, según se deduce de los módulos afectados por el adaptador.

No se detalla en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si los LoRAs originales usaron RLHF o DPO; las model cards de los adaptadores originales describen qué corrigen y cómo se evaluaron, pero esos datos no se incluyen aquí. La innovación técnica relevante es la estrategia de fusión: al ser módulos disjuntos, la unión es matemáticamente exacta y evita el redondeo que degradaba el build anterior con el adaptador horneado en los pesos (Lemmy45/Qwen4-35B-A3B-langleak-mlfix-oQ8e-mtp), donde el redondeo a 8 bits conservaba solo parte del adaptador del tronco.

## Capacidades

- Corrección de fuga de script: reduce la aparición de caracteres chinos y palabras en inglés en respuestas generadas en otros idiomas, que es el defecto del modelo base.
- Generación de texto multilingüe en 15 idiomas: ruso, ucraniano, alemán, francés, español, húngaro, griego, árabe, hebreo, hindi, tailandés, coreano, japonés, chino e inglés.
- Entrada imagen-texto: el pipeline declarado es image-text-to-text, por lo que hereda la capacidad multimodal del modelo base Qwen4-35B-A3B.
- Compatibilidad con el modo thinking del modelo base (el autor desactiva el thinking para sus pruebas de calidad, lo que implica que el modelo lo soporta).
- Inferencia con decodificación especulativa MTP (multi-token prediction) en el motor MLX, según la configuración de uso descrita.
- No se documentan en la información disponible capacidades de tool calling, function calling ni razonamiento agéntico específicas del adaptador; se heredarían, en su caso, del modelo base.

## Casos de uso

- Atención al cliente multilingüe: desplegar Qwen4-35B-A3B con este adaptador en un chatbot que responda en español, alemán o francés sin que se cuelen caracteres chinos o palabras en inglés, que es exactamente el fallo que corrige.
- Localización de contenido: generar textos de marketing o documentación en los 15 idiomas soportados con menor riesgo de contaminación de script, útil en pipelines de traducción automática.
- Asistentes de soporte técnico en Europa del Este y Asia: cubre ruso, ucraniano, húngaro, griego, tailandés y coreano con la corrección de fuga aplicada.
- Procesamiento de documentos con imagen: al heredar el pipeline image-text-to-text, sirve para extraer y resumir información de capturas o escaneos en idiomas distintos del inglés.
- Despliegue en hardware Apple Silicon: el adaptador está pensado para oMLX sobre el build oQ8e-mtp, de modo que encaja en estaciones de trabajo Mac con M5 Max para prototipado e inferencia local.
- Evaluación de calidad multilingüe: usar el adaptador como referencia en pruebas A/B ciegas con LLM juez para medir fugas de script, replicando la metodología del autor.
- Investigación sobre parches LoRA componibles: caso de estudio de fusión exacta de adaptadores disjuntos sobre un MoE, útil para quien investigue edición de comportamiento sin reentrenamiento.

## Benchmarks y rendimiento

Los datos disponibles son mediciones propias del autor en un M5 Max con oMLX 0.8.6rc2 y el build oQ8e, con thinking desactivado para la prueba de calidad. El propio autor advierte que son números pequeños y una pista, no una prueba.

| Metrica | Sin adaptador | Con adaptador (MTP) | Con adaptador (Splash) |
|---|---|---|---|
| Fugas de script/inglés (33 respuestas, 11 prompts en alemán) | 8 de 33 | 0 de 33 | 1 de 33 |
| Palabras alemanas inventadas o rotas | 13 | 14 | 15 |
| Decode a 2k contexto (tok/s) | 152 (Splash) | 125 → 113 | 152 → 138 |
| Decode a 16k contexto (tok/s) | 145 (Splash) | 119 → 114 | 145 → 137 |

En velocidad, el decode es un 4-10 % más lento que el mismo build sin adaptador y el prefill un 4-15 % más lento, con memoria sin cambios. Las cifras son mediana de tres ejecuciones, con dispersión diaria de hasta el 8 %. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM: no disponible de forma específica; el adaptador pesa 0,1 GB y se suma al modelo base cuantizado a 8 bits (build oQ8e).
- GPU recomendadas: el autor valida en Apple Silicon (M5 Max) con oMLX; no se documentan GPU NVIDIA en la información disponible.
- Cabe en GPU de consumo: el adaptador en sí es mínimo, pero el modelo base de 35B en 8 bits exige memoria considerable; no se confirma en qué GPU de consumo encaja.
- Opciones de despliegue: oMLX 0.8.6rc2 o superior como `lora_adapter` (ruta absoluta de la carpeta), en el motor MLX con MTP y bajo Splash 1.8.1 o posterior; para llama.cpp se cargan los dos GGUFs originales de los autores en lugar de este adaptador.
- Latencia y throughput: decode de 113-138 tok/s y prefill un 4-15 % más lento que el build sin adaptador, según las mediciones del autor en M5 Max.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Correccion de fuga | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | MoE | 35B totales / 3B activos | No disponible | No (8 de 33 fugas) | Apache-2.0 | Hugging Face |
| langleak-fix LoRA (Baguvics) | LoRA sobre tronco | Rango 16, 190 proyecciones | No disponible | Parcial (solo tronco) | Apache-2.0 | Hugging Face |
| Multilingual-Fix LoRA (LPFchan) | LoRA sobre `lm_head` | Rango 37 | No disponible | Parcial (solo `lm_head`) | Apache-2.0 | Hugging Face |
| Este adaptador (unión) | LoRA combinado | Rango 16 + 37 | No disponible | 0-1 de 33 fugas | Apache-2.0 | Hugging Face |

La comparativa se limita a los componentes del propio ecosistema del modelo, ya que no se dispone de datos de benchmarks frente a modelos alternativos de la misma categoría.

## Limitaciones y advertencias

- Mantenimiento mínimo: el autor lo describe como "apenas mantenido, construido para uso personal" y lo comparte tal cual, sin garantías.
- Solo corrige fugas de script e inglés; no mejora la calidad léxica: las palabras alemanas inventadas o rotas se mantienen en 14 frente a 13-15 del build sin adaptador.
- Dependencia de runtime concreto: validado en oMLX 0.8.6rc2 sobre el build oQ8e-mtp; en otros runtimes o cuantizaciones el comportamiento no está garantizado.
- Solo un adaptador por runtime: está pensado para runtimes que aceptan un único adaptador PEFT; con llama.cpp hay que cargar los dos GGUFs originales por separado.
- Coste de rendimiento: decode un 4-10 % más lento y prefill un 4-15 % más lento que el build sin adaptador.
- Evaluación limitada: 33 respuestas en alemán juzgadas por un LLM, sin pruebas en el resto de los 15 idiomas declarados.
- Riesgo de alucinación y sesgos: no se documentan en la información disponible; se heredan los del modelo base Qwen4-35B-A3B.
- Licencia Apache-2.0 permite uso comercial, pero las atribuciones deben respetarse según el fichero `NOTICE`.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/Lemmy45/Qwen4-35B-A3B-langleak-mlfix-LoRA
- Issue que motiva el parche: https://github.com/QwenLM/Qwen4/issues/15
- langleak-fix LoRA (Baguvics): https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- Multilingual-Fix LoRA (LPFchan): https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Build anterior con adaptador horneado (obsoleto): https://huggingface.co/Lemmy45/Qwen4-35B-A3B-langleak-mlfix-oQ8e-mtp
- Modelo base cuantizado para MLX: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ8e-mtp
- Runtime oMLX: https://github.com/jundot/omlx
- Pull request de soporte de adaptadores LM head en oMLX: https://github.com/jundot/omlx/pull/6227

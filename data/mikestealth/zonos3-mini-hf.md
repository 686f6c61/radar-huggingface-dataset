# mikestealth/ZONOS3-Mini-hf

## Resumen

ZONOS3-Mini-hf es un paquete para `transformers` del modelo de síntesis de voz ZONOS3-Mini de Zyphra, un TTS compacto que cubre 43 idiomas y admite clonación de voz. El repositorio, publicado por el usuario mikestealth, integra en un único checkpoint el modelo de lenguaje, el decodificador de códec iSTFT multi-resolución causal (`keep2_plain`), el codificador de hablante MECT-B2, el tokenizador SuperBPE y las 27 voces de la release, de modo que se puede generar audio a 44,1 kHz en mono con solo `torch` y `transformers` (código remoto, `trust_remote_code=True`).

La arquitectura se apoya en un backbone de aproximadamente 800 millones de parámetros con unos 100 millones de parámetros activos por token, lo que indica un diseño de mezcla de expertos. Los metadatos del Hub registran 1.041.465.640 parámetros en los pesos completos y un tamaño de repositorio de 2,4 GB. El modelo base es Zyphra/ZONOS3-Mini y la licencia es Apache 2.0.

Es relevante porque ofrece clonación de voz y cobertura multilingüe amplia (incluido castellano) en un formato compatible con la librería estándar de Hugging Face, con pesos en safetensors y ejecución tanto en CPU como en GPU, lo que simplifica su integración en pipelines existentes de `transformers` sin depender de runtimes nativos adicionales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje con mezcla de expertos (aproximadamente 100 M de parámetros activos por token) acoplado a un decodificador de códec iSTFT multi-resolución causal (`keep2_plain`) y un codificador de hablante MECT-B2 |
| Parámetros totales | 1.041.465.640 (metadatos del Hub); aproximadamente 800 M en el backbone según la model card |
| Parámetros activos | Aproximadamente 100 M por token |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (el checkpoint se distribuye en bfloat16 para el LM y float32 para el decodificador de códec y el codificador de hablante; los runtimes nativos mencionan ggml, CUDA, MLX y WebGPU) |
| Idiomas soportados | 43 idiomas: inglés (`en_us`, `en_gb`), francés, español, alemán, italiano, portugués, neerlandés, griego, sueco, danés, noruego, finés, polaco, checo, eslovaco, húngaro, rumano, búlgaro, ruso, ucraniano, turco, árabe, hebreo, georgiano, chino mandarín, japonés, coreano, vietnamita, indonesio, malayo, tailandés, tagalo, hindi, bengalí, tamil, telugu, marathi, guyaratí, kannada, malabar, panyabí, odia y urdú |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (librería `transformers`, con código personalizado) |

## Arquitectura y entrenamiento

El modelo combina un backbone de lenguaje de tipo mezcla de expertos, con aproximadamente 800 millones de parámetros totales y unos 100 millones activos por token, con dos componentes de audio: un decodificador de códec iSTFT multi-resolución causal (identificado como `keep2_plain` en la model card) y el codificador de hablante MECT-B2. Todo ello se empaqueta junto con el tokenizador SuperBPE y las 27 voces de la release en un único checkpoint para `transformers`. La salida es voz mono a 44,1 kHz.

La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO, por lo que esos datos no están disponibles. Sí se especifica que el LM se almacena en bfloat16 (el dtype de la release) y que el decodificador de códec y el codificador de hablante permanecen siempre en float32. La normalización de texto usa gramáticas de NeMo mediante `zyphra_textnorm` para inglés, chino mandarín, japonés, coreano, alemán, español, francés, italiano y portugués; el resto de idiomas se procesa tal cual, con los saltos de línea colapsados, y no requieren el normalizador opcional. El parámetro `language` selecciona la normalización, no un token de idioma en el prompt.

## Capacidades

- Síntesis de voz multilingüe en 43 idiomas, con dos locales para el inglés (`en_us` y `en_gb`).
- Clonación de voz mediante cuatro vías: voz de la release, clip de audio (`speaker_audio`), embedding de hablante de 192 dimensiones (`speaker_embedding`) o códigos de códec precalculados (`speaker_reference_codes`, hasta 60 segundos).
- Refuerzo de la voz mediante guía libre de clasificador con `speaker_cfg_scale` (por defecto 1,0), que añade una segunda pasada del LM por paso.
- 27 voces de la release con estilos y géneros variados: `Cillian`, `Imogen`, `Jett`, `Morgana`, `Rupert`, `Sakura`, `Savannah`, `Thaddeus`, `Willow`, `Wyatt` (inglés), `Gaspard` (francés), `Liesel` y `Wolfgang` (alemán), `Ananya` y `Arjun` (hindi) y `Ginevra` (italiano), entre otras.
- Normalización de texto avanzada para números, fechas, monedas y unidades en nueve idiomas mediante `zyphra-textnorm`.
- Inferencia en CPU y GPU con solo `torch` y `transformers`, sin runtimes adicionales obligatorios.
- Control de reproducibilidad mediante semilla (`seed`) en `generate`.
- No se mencionan capacidades de tool calling, agentes, visión, audio de entrada más allá de la referencia de hablante ni modo de razonamiento.

## Casos de uso

- Atención al cliente automatizada: el modelo sintetiza respuestas en 43 idiomas con voces de la release o voces clonadas de marca, integrándose en un pipeline de `transformers` sobre GPU o CPU sin runtimes nativos adicionales.
- Audiolibros y narración: las voces con estilos concretos como `Thaddeus` (locutor), `Willow` (ASMR) o `Savannah` (inglés americano) permiten generar narraciones consistentes por capítulo reutilizando el mismo embedding de hablante.
- Doblaje y localización de contenidos: para castellano se usa el código `es` con normalización de números, fechas y unidades vía `zyphra-textnorm`, y se reutiliza la misma voz clonada en el resto de idiomas con `speaker_embedding`.
- Clonación de voz para formación y e-learning: un clip de referencia corto (se usan hasta 60 segundos en forma de códigos de códec) permite generar lecciones con la voz del formador mediante `speaker_audio` o su embedding de 192 dimensiones.
- Asistentes de voz embebidos y avisos automáticos: la generación a 44,1 kHz en CPU con solo `torch` y `transformers` hace viable desplegar avisos cortos y mensajes de estado en servidores sin GPU.
- Prototipado de interfaces conversacionales: el playground del navegador y la interfaz de clonación lite permiten evaluar voces y estilos antes de integrar el modelo en la aplicación, y la API HTTP completa está en el repositorio oficial.
- Accesibilidad: lectura en voz alta de contenido para usuarios con discapacidad visual en idiomas de Europa, Asia y Oriente Medio cubiertos por la lista de 43.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite al blog y al informe técnico (arXiv:2611.16525) para las evaluaciones, pero los valores concretos no figuran en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 1.041.465.640 parámetros en bfloat16 el peso bruto ronda los 2 GB, y el repositorio completo ocupa 2,4 GB.
- GPU recomendadas: no se especifican modelos concretos en la información disponible.
- Compatibilidad con GPU de consumo: no confirmada con cifras de VRAM; la model card indica ejecución en CPU o GPU, y el tamaño de pesos sugiere que puede caber en GPU de consumo, pero no se da una lista de tarjetas.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (clase `AutoModel` o `AutoModelForTextToWaveform`); los runtimes nativos CUDA, MLX, ggml y WebGPU están en el repositorio de Zyphra, y hay API HTTP y servicio en Zyphra Cloud.
- Dtype: el LM se carga en bfloat16 en transformers 5 y en float32 en transformers 4.x salvo que se pase `dtype=torch.bfloat16`; `dtype=torch.float32` ofrece la numerica de referencia en CPU.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de parámetros, contexto ni rendimiento de modelos alternativos en la información proporcionada, por lo que no es posible construir una comparativa cuantitativa.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ZONOS3-Mini-hf (mikestealth) | 1.041.465.640 totales, aproximadamente 100 M activos | No disponible | Apache 2.0 | Hugging Face (`mikestealth/ZONOS3-Mini-hf`) |
| Zyphra/ZONOS3-Mini | No disponible en la información proporcionada | No disponible | No disponible en la información proporcionada | Hugging Face (modelo base) |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible.
- Riesgo de alucinación: no aplica del mismo modo que en tareas de texto, pero la calidad prosódica y de pronunciación no está cuantificada con benchmarks en los datos disponibles.
- Idiomas: la normalización de números, fechas, monedas y unidades solo está disponible para nueve idiomas (inglés, chino mandarín, japonés, coreano, alemán, español, francés, italiano y portugués); en el resto el texto se procesa tal cual, lo que puede degradar la lectura de cifras y unidades.
- Clonación desde clip: codificar un clip de audio en códigos de códec requiere el codificador de códec de los runtimes nativos; en el paquete de `transformers` la clonación desde audio se hace mediante el embedding de hablante.
- Longitud de referencia: en `speaker_reference_codes` se usan como máximo 60 segundos del clip.
- Rendimiento: `speaker_cfg_scale` mayor que 1 duplica una pasada del LM por paso, encareciendo la generación.
- Licencia: Apache 2.0 permite uso comercial; conviene revisar las condiciones de los runtimes nativos y de los servicios en la nube de Zyphra.
- El repositorio se publica el 2026-12-31 con 0 descargas y 0 likes en el momento de la consulta, por lo que su validación por la comunidad es aún inexistente.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del repositorio en local; debe auditarse antes de usarlo en producción.

## Enlaces

- Repositorio del paquete: https://huggingface.co/mikestealth/ZONOS3-Mini-hf
- Modelo base: https://huggingface.co/Zyphra/ZONOS3-Mini
- Blog de Zyphra: https://www.zyphra.com/our-work/zonos3-mini
- Informe técnico: https://arxiv.org/abs/2611.16525
- Repositorio de runtimes nativos y API HTTP: https://github.com/Zyphra/ZONOS3-Mini
- Playground en navegador: https://zyphra.com/zonos3-mini/localplayground#cast
- Interfaz de clonación de voz lite: https://zyphra.com/zonos3-mini/localplayground/lite
- Zyphra Cloud: https://cloud.zyphra.com/models/zyphra/ZONOS3-Mini

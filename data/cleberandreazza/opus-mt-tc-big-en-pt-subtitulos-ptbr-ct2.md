# cleberandreazza/opus-mt-tc-big-en-pt-subtitulos-ptbr-ct2

## Resumen

`opus-mt-tc-big-en-pt-subtitulos-ptbr-ct2` es un modelo de traducción automática neuronal inglés → portugués de Brasil, derivado de `Helsinki-NLP/opus-mt-tc-big-en-pt` mediante un ajuste fino con LoRA (r=16, alpha=32) y posterior conversión a CTranslate2 en cuantización int8. Lo publica el usuario `cleberandreazza` y está orientado específicamente a la traducción de subtítulos, incluido lenguaje coloquial y jerga estadounidense, para el traductor local del proyecto Telinha do Botecão.

El modelo conserva la arquitectura Transformer encoder-decoder de la familia Opus-MT "tc-big" de Helsinki-NLP y añade una capa de especialización en registro de subtítulos y portugués brasileño coloquial, un dominio donde los modelos genéricos suelen fallar al perder matices de jerga o producir un portugués europeo excesivamente formal. Su empaquetado en CTranslate2 int8 reduce el coste de inferencia y permite ejecutarlo en CPU o en GPU de gama media.

Es relevante ahora porque muestra un patrón práctico de especialización low-cost: partir de un modelo Apache-2.0, aplicar LoRA con datos de dominio (OpenSubtitles2024 y pares de jerga curados manualmente) y servir el resultado con CTranslate2, sin necesidad de entrenar desde cero ni de redistribuir los datos originales.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (familia Opus-MT tc-big), ajuste con LoRA (r=16, alpha=32) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (formato CTranslate2) |
| Idiomas soportados | en (origen), pt (destino, con token `>>pob<<` para portugués de Brasil) |
| Licencia | Apache-2.0 |
| Formato de pesos | CTranslate2 (`model.bin`) + SentencePiece (`source.spm`, `target.spm`) + `shared_vocabulary.json` |

## Arquitectura y entrenamiento

Modelo base `Helsinki-NLP/opus-mt-tc-big-en-pt`, un Transformer encoder-decoder multilingüe de la serie "tc-big" de Helsinki-NLP (licencias Apache-2.0 / CC-BY 4.0). Sobre ese base se ha aplicado un ajuste fino con LoRA de rango 16 y alpha 32, entrenado con datos derivados de `Helsinki-NLP/OpenSubtitles2024` (división `dev`, inglés → pt-BR, filtrados) más 1.992 pares de jerga y expresiones americanas curados manualmente para el ajuste (489 ejemplos de la v4 y 1.503 nuevos, algunos inspirados en términos de UrbanDictionary y en anotaciones de Genius/rapgenius).

El checkpoint publicado corresponde a la versión v6g, que combina los adaptadores v6d (85 %) y v5 (15 %). El idioma de destino se controla con el token `>>pob<<`. Posteriormente el modelo se convirtió a CTranslate2 con cuantización int8, lo que reduce el tamaño del repositorio a 0,7 GB y acelera la inferencia. No se han publicado cifras de tokens de entrenamiento, hiperparámetros completos ni detalles del proceso de filtrado más allá de lo indicado.

## Capacidades

- Traducción automática inglés → portugués de Brasil, con especial atención al registro de subtítulos.
- Manejo de lenguaje coloquial, gírias y expresiones estadounidenses inyectadas mediante el conjunto de ajuste de 1.992 pares curados.
- Control explícito de variedad dialectal mediante el token de idioma `>>pob<<` (portugués do Brasil).
- Inferencia eficiente mediante CTranslate2 int8, apta para ejecución en CPU y GPU de gama media.
- No incluye, según la información disponible, tool calling, visión, audio ni modo de razonamiento (etiquetas think).

## Casos de uso

- Traducción local de subtítulos de vídeo: el modelo está ajustado con datos de `OpenSubtitles2024` y jerga americana, por lo que puede integrarse en un traductor de subtítulos (como el mencionado Telinha do Botecão) para generar pistas en pt-BR a partir de ficheros SRT o VTT en inglés.
- Localización de series y películas de plataformas: el token `>>pob<<` permite fijar de forma determinista el portugués de Brasil, evitando derivas hacia el portugués europeo en diálogos informales.
- Traducción de contenido con jerga o slang: gracias a los 1.992 pares curados con expresiones americanas, es adecuado para material con argot informal (contenido de entretenimiento, entrevistas, música) que los modelos genéricos tienden a traducir de forma literal.
- Servicios de subtitulado en directo con presupuesto bajo: el formato CTranslate2 int8 permite ejecutar en CPU con buenas latencias para transcripciones segmentadas, útil en canales de streaming o eventos pequeños sin GPU dedicada.
- Pipeline de postproducción en CI/CD: al ser un repositorio pequeño (0,7 GB) y de código abierto, puede integrarse en scripts automáticos de traducción de subtítulos tras la fase de ASR (por ejemplo, Whisper → Opus-MT CTranslate2 → revisión humana).
- Aplicaciones educativas y de autoaprendizaje: traducción de fragmentos de diálogo para estudiantes de inglés que necesitan apoyo en jerga estadounidense, con un modelo ligero ejecutable en portátil.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al estar cuantizado a int8 y ocupar 0,7 GB el repositorio, cabe holgadamente en memorias de 1-2 GB de VRAM o incluso en ejecución exclusivamente CPU.
- GPU recomendadas: cualquier GPU moderna con al menos 2-4 GB de VRAM; no requiere A100 ni H100 para uso típico de subtitulado.
- Cabe en GPU de consumo (RTX 3050, 3060, 4060, etc.) y en CPU moderna con bastante margen, dado el tamaño reducido.
- Opciones de despliegue: CTranslate2 (formato nativo del repositorio) expuesto con `ctranslate2.Server`, `ct2-transformers-converter` o mediante frameworks que usen CTranslate2 por debajo, como `faster-whisper`-style pipelines. También es posible reexportar los pesos al formato original de Hugging Face si se necesita Transformers, aunque el repositorio no incluye los ficheros safetensors.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `cleberandreazza/opus-mt-tc-big-en-pt-subtitulos-ptbr-ct2` | no disponible | no disponible | sin benchmarks publicados | Apache-2.0 | HF, CTranslate2 int8 |
| `Helsinki-NLP/opus-mt-tc-big-en-pt` (modelo base) | no disponible | no disponible | benchmarks originales del autor no incluidos aquí | Apache-2.0 / CC-BY 4.0 | HF, Transformers |
| Otros modelos Opus-MT en→pt (p. ej. `Helsinki-NLP/opus-mt-en-pt`) | no disponible | no disponible | no disponible | Apache-2.0 / CC-BY 4.0 | HF, Transformers |

No se dispone de números de benchmark que permitan comparar objetivamente el rendimiento del ajuste frente al base o frente a otras alternativas.

## Limitaciones y advertencias

- No se han publicado benchmarks; la mejora respecto al base en calidad de traducción no está cuantificada oficialmente.
- El modelo está orientado a subtítulos y registro coloquial; puede no ser óptimo para textos técnicos, jurídicos o formales no presentes en el conjunto de entrenamiento.
- El ajuste con jerga y expresiones estadounidenses puede introducir sesgos de dominio (argot, referencias culturales) que no se traducen bien fuera del contexto de subtítulos.
- Riesgo de alucinación o traducciones creativas en frases muy cortas o sin contexto, como ocurre en todos los modelos de traducción automática.
- Solo están soportados inglés como origen y portugués de Brasil como destino con la etiqueta `>>pob<<`; otras combinaciones no están documentadas.
- El repositorio no redistribuye las leyendas brutas de OpenSubtitles2024; los usuarios que deseen reproducir o extender el ajuste deben cumplir las condiciones de uso de ese conjunto de datos.
- La licencia Apache-2.0 cubre el repositorio derivado, pero el modelo base declara Apache-2.0 / CC-BY 4.0, por lo que conviene verificar la compatibilidad de las atribuciones al redistribuir.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/cleberandreazza/opus-mt-tc-big-en-pt-subtitulos-ptbr-ct2
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-en-pt
- Conjunto de datos de subtítulos referenciado: `Helsinki-NLP/OpenSubtitles2024` (división `dev`)

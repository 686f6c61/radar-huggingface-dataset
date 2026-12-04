# BureaucraTT/telugu-script-gemma-4-12b-lora

## Resumen

El modelo `BureaucraTT/telugu-script-gemma-4-12b-lora` es un adaptador LoRA (QLoRA de 4 bits) entrenado sobre `google/gemma-4-12B-it` por el usuario BureaucraTT. Su objetivo es generar guiones audiovisuales en telugu natural y idiomático, en escritura Unicode correcta (`తెలుగు లిపి`), cubriendo seis formatos (largometrajes y cortometrajes, documentales, anuncios y vídeos corporativos, explicativos de YouTube y reels) y cinco registros dialectales regionales (estándar/Tollywood, Telangana/Hyderabad, Coastal Andhra, Rayalaseema y Uttarandhra).

El adaptador resuelve un problema concreto: los modelos generalistas tienden a producir transliteraciones, mezclas de inglés y telugu o estructuras de guion poco realistas. El ajuste fino refuerza la pureza Unicode del telugu hablado, la adherencia a formatos profesionales (encabezados `INT.`/`EXT.`, tablas de dos columnas `| VISUAL | AUDIO |`, estructura Hook/Body/Outro) y la autenticidad dialectal.

Es relevante para equipos de producción audiovisual, creadores de contenido y desarrolladores que necesiten generar borradores de guion en telugu de forma automatizada. El adaptador pesa 0,6 GB y se distribuye con licencia Apache 2.0, aunque hereda las restricciones del modelo base. El entrenamiento se realizó con 351 ejemplos de entrenamiento y 28 de validación, con una pérdida de validación que bajó de 1,5566 a 0,9874.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (QLoRA 4 bits) sobre transformer decoder-only `google/gemma-4-12B-it` |
| Parametros totales | No disponible (el adaptador ocupa 0,6 GB; el modelo base tiene 12B según su denominación) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base `gemma-4-12B-it`) |
| Tipos de cuantizacion | QLoRA 4 bits para entrenamiento; inferencia en 4 bits (`--load-in-4bit`) o BF16 |
| Idiomas soportados | Telugu (te) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se entrena mediante QLoRA de 4 bits con la librería Unsloth, con rango `r=32`, `alpha=32`, aplicado a las capas de atención y MLP, y con enmascaramiento de respuesta solo en turnos del asistente (*assistant-only response masking*). El modelo base es `google/gemma-4-12B-it`, un transformer decoder-only instruction-tuned de 12B parámetros.

El dataset de entrenamiento consta de 351 ejemplos de entrenamiento y 28 de validación. Se compone de contexto destilado de un profesor de 31B, semillas de oro escritas manualmente, pares de pulido léxico y aproximadamente un 14 % de instrucciones generales limpias en telugu procedentes de AI4Bharat `indic-align` y Telugu-LLM-Labs. La pérdida de validación pasó de 1,5566 a 0,9874 en el mejor checkpoint. No se documenta el número de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Generación de guiones de cine y cortometrajes con estructura estándar `INT.`/`EXT.`, líneas de acción visuales, subtexto y diálogo natural en telugu.
- Guiones de documental con narración `VO` cinematográfica y marcas `[VISUAL / B-ROLL]`, `[ARCHIVE]` y `[SFX / BGM]`.
- Anuncios, vídeos corporativos y PSA en tablas Markdown de dos columnas `| VISUAL | AUDIO |` con marcas de tiempo (`00:00–00:15`) y cues `VO` / `DIALOGUE` / `SFX` / `BGM`.
- Explicativos de YouTube y reels cortos con estructura `### Hook`, `### Body`, `### Outro` y ganchos de alta retención.
- Control de registro dialectal: estándar/Tollywood por defecto, con cambio limpio a Telangana/Hyderabad, Coastal Andhra, Rayalaseema o Uttarandhra bajo petición.
- Escritura en Unicode telugu puro, evitando transliteraciones y mezclas léxicas con inglés.
- Soporte bilingüe telugu-inglés.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio.

## Casos de uso

- Preproducción de cine y series: generar borradores de guion con estructura `INT.`/`EXT.`, acción visual y diálogo en telugu para que el equipo creativo itere sobre ellos antes de la versión final.
- Producción de documentales: crear narraciones `VO` con marcas de B-roll, archivo y música que el editor pueda mapear directamente a la línea de tiempo.
- Publicidad y vídeos corporativos: producir guiones en tabla de dos columnas con marcas de tiempo y cues de audio para agencias que trabajan con clientes telugu-parlantes.
- Creación de contenido en YouTube y redes: generar guiones de explicativos y reels con gancho, cuerpo y cierre temático, útiles para creadores que publican en telugu.
- Localización dialectal: adaptar un mismo guion al registro de Telangana, Coastal Andhra, Rayalaseema o Uttarandhra para audiencias regionales específicas.
- Formación y doblaje: producir diálogos en telugu natural para actores de doblaje o locutores, con pureza Unicode alta que reduce la corrección manual.
- Herramientas editoriales: integrar el adaptador en un pipeline de generación asistida de guiones para estudios que necesitan volumen de borradores en telugu.

## Benchmarks y rendimiento

Evaluación comparativa controlada en BF16 frente al modelo base `gemma-4-12B-it`.

Fase 2, evaluación multi-formato y dialectal (n = 24):

| Metrica | Base `gemma-4-12B-it` | LoRA ajustado |
|---|---:|---:|
| Pureza Unicode del telugu hablado | 93,10 % | 99,70 % |
| Adherencia multi-formato | 79,2 % | 91,7 % |
| Autenticidad dialectal regional | 50,0 % (1,6 aciertos) | 71,4 % (2,4 aciertos) |
| Cierres anti-cliché en YouTube/Reel | 100,0 % | 100,0 % |
| Limpieza léxica (0 deslices base) | 100,0 % | 100,0 % |
| Velocidad efectiva en telugu | 17,9 ch/s | 19,4 ch/s |

Fase 1, evaluación original (n = 30):

| Metrica | Base `gemma-4-12B-it` | LoRA ajustado |
|---|---:|---:|
| Ratio Unicode del cuerpo en telugu | 99,70 % | 99,97 % |
| Adherencia Hook / Body / Outro | 100,0 % | 96,7 % |
| Outros anti-cliché | 0,0 % | 3,3 % |
| Limpieza léxica | 90,0 % | 100,0 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: viable en GPU de 16-24 GB con carga en 4 bits (`--load-in-4bit`), según la model card.
- GPU recomendadas: L4, T4, RTX 4090, A10G para el modo 4 bits; A100 o H100 para inferencia en BF16.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) con cuantización de 4 bits.
- Opciones de despliegue: `transformers` (>=5.17.0) con `peft` (>=0.22.0), `accelerate`, `bitsandbytes` y `sentencepiece`; el adaptador se puede cargar directamente desde Hugging Face Hub.
- Latencia y throughput: velocidad efectiva de 19,4 ch/s en telugu medida en la evaluación del autor; no se documentan más métricas de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `BureaucraTT/telugu-script-gemma-4-12b-lora` | Adaptador sobre 12B | No disponible | Guion audiovisual en telugu | Apache 2.0 | Hugging Face |
| `google/gemma-4-12B-it` (base) | 12B | No disponible | Instrucciones generales | Términos de Gemma | Hugging Face |
| Alternativas específicas de guion en telugu | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre otros adaptadores o modelos comparables de guion en telugu en la documentación proporcionada.

## Limitaciones y advertencias

- El adaptador se entrenó con solo 351 ejemplos de entrenamiento, lo que limita la cobertura de géneros, formatos y registros no representados.
- La autenticidad dialectal regional alcanza un 71,4 % (2,4 aciertos sobre el criterio de evaluación), por lo que el cambio de registro no es perfecto y requiere revisión humana.
- La adherencia a la estructura Hook/Body/Outro bajó del 100,0 % al 96,7 % en la fase 1, lo que indica regresiones puntuales en el formato.
- Los cierres anti-cliché en fase 1 solo alcanzan el 3,3 %, por lo que pueden aparecer cierres genéricos en algunos casos.
- Riesgo de alucinación en contenido factual dentro de guiones documentales o corporativos; requiere verificación.
- Licencia Apache 2.0 para el adaptador, pero el uso comercial está sujeto a los términos del modelo base `google/gemma-4-12B-it`, que deben revisarse por separado.
- Idiomas limitados a telugu e inglés; no se documenta soporte para otros idiomas.
- No se documentan sesgos específicos, pero al derivar de un modelo generalista puede heredar sesgos del modelo base.
- La longitud de contexto no está documentada en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/BureaucraTT/telugu-script-gemma-4-12b-lora
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Dataset AI4Bharat `indic-align`: no disponible
- Dataset Telugu-LLM-Labs: no disponible
- Unsloth: no disponible
- PEFT: no disponible

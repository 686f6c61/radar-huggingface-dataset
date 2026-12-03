# johnlockejrr/Inkling-2-Mini-Cyber-loom

## Resumen

Inkling-2-Mini-Cyber-loom es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) para el checkpoint GGUF cuantizado `Inkling-2-Mini-Cyber-UD-Q4_K_XL.gguf`, un ajuste fino orientado a ciberseguridad del modelo Inkling-2-Mini. Lo publica el usuario johnlockejrr, no el autor original del modelo base, y su proposito no es reentrenar nada: empaqueta el GGUF sin modificar para que pueda servirse con el runtime Loom sobre hardware AMD, en concreto una APU Ryzen AI Max+ 395 "Strix Halo" con grafica Radeon 8060S.

La relevancia del artefacto es de infraestructura mas que de modelado. La model card reporta una comparativa directa frente a llama.cpp ROCm sobre la misma maquina y los mismos prompts: 48,4 tok/s de decodificacion frente a 22,9 (+111 %), y 2205,1 tok/s de prefill con documento de 8k frente a 229,5 (+861 %). Estas cifras se obtienen con decodificacion especulativa DFlash activada por defecto (profundidad 3, drafter `unsloth/Inkling-2-Mini-GGUF`) y espera activa de completaciones GPU.

El modelo subyacente es un transformer denso de tamano "Mini" del que la informacion disponible no detalla numero de parametros, contexto nativo ni composicion del dataset. La licencia declarada es Apache 2.0 y el repo tiene 0,0 GB, lo que sugiere que los pesos se materializan al vuelo con `loom-fetch` en lugar de estar alojados completos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Inkling-2, tag `inkling2_loop`); detalles no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32768 tokens en la configuracion de referencia de llama.cpp (`-c 32768`); contexto nativo del modelo no disponible |
| Tipos de cuantizacion | UD-Q4_K_XL (GGUF); familia UD-raw tambien usada en la comparativa |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF, empaquetado como programa Loom (`.loom` + `model.json`) |

## Arquitectura y entrenamiento

El checkpoint es un ajuste fino de ciberseguridad sobre Inkling-2-Mini, cuantizado en GGUF con el esquema UD-Q4_K_XL. La model card no aporta informacion sobre la arquitectura interna del modelo original (numero de capas, dimension de atencion, si usa atencion lineal o hibrida), ni sobre el volumen de tokens de entrenamiento, la composicion del dataset de ajuste fino o si se aplicaron fases de RLHF o DPO. El tag `inkling2_loop` sugiere una variante de la familia con algun tipo de bucle o recurrencia, pero no se detalla.

La innovacion tecnica documentada esta en la capa de serving, no en el modelo. Loom sirve el paquete con decodificacion especulativa DFlash de profundidad 3 activada por defecto, usando como drafter `unsloth/Inkling-2-Mini-GGUF`. La comparativa se ejecuta con `completion_spin_ns=4294967295` (espera activa de completaciones GPU, consumiendo CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (pool de memoria comprometido por adelantado). En llama.cpp ROCm se uso `-ngl 99 -c 32768 -np 4 --kv-unified` con FlashAttention desactivada en esa build para `inkling2_loop`, y sin drafting, por lo que la comparativa no aisla el efecto de la decodificacion especulativa.

## Capacidades

- Generacion de texto y razonamiento con modo thinking activado por defecto; se desactiva con `chat_template_kwargs: {"enable_thinking": false}`.
- Control de esfuerzo de razonamiento mediante `reasoning_effort` con siete niveles: none, minimal, low, medium, high, xhigh y max (por defecto high).
- Tool calling estilo OpenAI: acepta `tools` y devuelve `tool_calls` en el endpoint `/v1/chat/completions`.
- API compatible con OpenAI (`/v1/chat/completions`), lo que facilita integracion con clientes existentes.
- Especializacion declarada en ciberseguridad por el ajuste fino Cyber del modelo base.
- Entrada de imagen: no determinada (el `mmproj` de la variante Cyber no esta cableado).
- Entrada y salida de audio: no determinada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Decodificacion especulativa DFlash integrada en el runtime con drafter externo.

## Casos de uso

- Analisis de alertas de seguridad: el modelo, ajustado en ciberseguridad, puede resumir y clasificar eventos de un SIEM con prompts de hasta 32k tokens, suficiente para incluir trazas y contexto de multiples alertas correlacionadas en una sola peticion.
- Asistencia en triaje de incidentes: con tool calling se puede conectar a APIs de ticketing o de enriquecimiento de IoCs y encadenar consultas multi-paso antes de emitir una conclusion, ajustando `reasoning_effort` a high o max para casos complejos.
- Explicacion de vulnerabilidades y CVEs: generacion de resumenes tecnicos y recomendaciones de mitigacion a partir de descripciones de CVE y fragmentos de codigo, aprovechando el ajuste fino especifico del dominio.
- Despliegue en estaciones de trabajo AMD sin GPU dedicada: el paquete esta pensado para una APU Strix Halo con Radeon 8060S, de modo que un analista puede ejecutar inferencia local a 48,4 tok/s de decodificacion sin depender de la nube.
- Servicio multi-cliente para equipos pequenos: con 4 streams agregados a 101,3 tok/s, el runtime soporta varias sesiones concurrentes en una sola maquina, adecuado para un equipo de seguridad interno.
- Automatizacion de revision de configuraciones: el prefill de 2205,1 tok/s con documentos de 8k permite procesar ficheros de configuracion, politicas o logs extensos en pipelines por lotes con latencia de segundos.
- Prototipado de agentes de seguridad: la combinacion de thinking mode, niveles de esfuerzo y tool calling permite construir agentes de reconocimiento o respuesta que razonan en varios pasos sobre el contexto acumulado.

## Benchmarks y rendimiento

Mediciones publicadas en la model card, sobre AMD Ryzen AI Max+ 395 con Radeon 8060S, Pop!_OS 24.04, hrx-loom 0.3.0, comparando Loom frente a llama.cpp ROCm `strix-llama.cpp/b13602`:

| Metrica | llama.cpp | Loom | Margen vs mejor llama.cpp | Roofline | Loom % del roofline |
|---|---|---|---|---|---|
| Decode tok/s, prompt corto | 22,9 | 48,4 | +111 % | 98,5 | 49 % |
| Decode tok/s, contexto 2k | no medido | no medido | no disponible | 93,8 | no disponible |
| Decode tok/s, contexto 32k | no medido | no medido | no disponible | 78,0 | no disponible |
| Prefill tok/s, documento 1k | no medido | no medido | no disponible | 9583,4 | no disponible |
| Prefill tok/s, documento 2k | no medido | no medido | no disponible | 9283,9 | no disponible |
| Prefill tok/s, documento 8k | 229,5 | 2205,1 | +861 % | 8991,6 | 25 % |
| Prefill tok/s, documento 16k | no medido | no medido | no disponible | 8642,8 | no disponible |
| Prefill tok/s, documento 32k | no medido | no medido | no disponible | 8020,5 | no disponible |
| 4 streams, decode agregado tok/s | 48,2 | 101,3 | +110 % | 379,1 | 27 % |
| Decodificacion especulativa, tokens aceptados | no aplica | no disponible | no disponible | no aplica | no aplica |

Advertencias metodologicas: valores medianos de una sola sesion (4 streams: mediana de 4), sin barrido de tuning en ninguno de los dos motores, y con elecciones asimetricas (Loom con DFlash profundidad 3, llama.cpp sin drafting). No se publican resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K ni similares) en la informacion disponible.

## Requisitos de hardware

- Hardware de referencia: AMD Ryzen AI Max+ 395 con grafica integrada Radeon 8060S (plataforma Strix Halo), memoria unificada; no se especifica el reparto exacto de VRAM.
- VRAM estimada para inferencia: no disponible; el checkpoint es UD-Q4_K_XL, pero el numero de parametros no se publica, por lo que no puede calcularse el footprint.
- GPU recomendadas: el paquete esta orientado a AMD (runtime ROCm via hrx-loom); no se documenta soporte para A100, H100 ni RTX 4090.
- Compatibilidad con GPU de consumo: se ejecuta en una APU de consumo de gama alta (Strix Halo); no hay datos para tarjetas discretas Nvidia o AMD.
- Opciones de despliegue: `loom-serve` mediante `pipx install "hrx-loom[hf]>=0.3.0"`, con `loom-fetch` para materializar el paquete. En hrx-loom 0.3.x debe omitirse `--parameter_mode=preload` (exclusivo de 0.2). La comparativa usa llama.cpp ROCm como alternativa.
- Latencia y throughput: 48,4 tok/s de decodificacion en prompt corto con un stream; 101,3 tok/s agregados con 4 streams; 2205,1 tok/s de prefill con documento de 8k.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-Cyber-loom (Loom) | no disponible | 32k en config de referencia | 48,4 tok/s decode; 2205,1 tok/s prefill 8k (Strix Halo) | Apache 2.0 | Hugging Face, runtime Loom |
| Inkling-2-Mini-Cyber-GGUF (llama.cpp ROCm) | no disponible | 32k en config de referencia | 22,9 tok/s decode; 229,5 tok/s prefill 8k (misma maquina) | Apache 2.0 (segun modelo base) | Hugging Face |
| Inkling-2-Mini-GGUF (unsloth, usado como drafter) | no disponible | no disponible | no disponible (solo actua como drafter) | no disponible | Hugging Face |

No se dispone de datos de benchmarks de calidad ni de parametros que permitan comparar con modelos de la misma categoria fuera de la familia Inkling.

## Limitaciones y advertencias

- El paquete no es un modelo nuevo: es un envoltorio de serving sobre el GGUF de `johnlockejrr/Inkling-2-Mini-Cyber-GGUF`; la calidad del modelo depende integramente de ese checkpoint.
- La comparativa frente a llama.cpp no es simetrica: Loom usa decodificacion especulativa DFlash y espera activa de GPU, mientras que llama.cpp corre sin drafting y con FlashAttention desactivada en esa build. El margen de +111 % y +861 % no debe atribuirse solo al runtime.
- Mediciones de una unica sesion y sin barrido de tuning; la varianza no se reporta.
- El tag `region:us` y el tamano de repo de 0,0 GB implican que los pesos no estan alojados completos en este repositorio; la materializacion depende de `loom-fetch` y de la disponibilidad del repo base.
- Soporte multimodal (imagen y audio) sin determinar; el `mmproj` de la variante Cyber no esta cableado.
- Idiomas soportados no declarados: riesgo de comportamiento degradado fuera del ingles si el ajuste fino fue monocultural.
- Riesgo de alucinacion no cuantificado: no se publican evaluaciones de fidelidad ni de tasas de error en tareas de ciberseguridad, dominio donde una salida incorrecta puede tener consecuencias operativas.
- Sesgos conocidos: no documentados.
- Aunque la licencia es Apache 2.0, conviene verificar la licencia del checkpoint base original de Inkling-2-Mini antes de un uso comercial en produccion.
- Dependencia de un runtime poco extendido (hrx-loom 0.3.x) y de hardware AMD especifico; la portabilidad a otros stacks no esta garantizada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/johnlockejrr/Inkling-2-Mini-Cyber-loom
- Checkpoint GGUF base: https://huggingface.co/johnlockejrr/Inkling-2-Mini-Cyber-GGUF
- Modelo Cyber original (sergiogmn): https://huggingface.co/sergiogmn/Inkling-2-Mini-Cyber-GGUF
- Drafter para decodificacion especulativa: https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- Runtime Loom (ROCm): https://github.com/ROCm/hrx-system
- Flujo de trabajo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Apoyo al autor: https://ko-fi.com/johnlockejrr

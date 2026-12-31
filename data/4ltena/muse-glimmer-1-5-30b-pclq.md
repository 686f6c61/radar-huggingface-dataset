# 4ltena/Muse-Glimmer-1.5-30B-PCLQ

## Resumen

Muse-Glimmer-1.5-30B-PCLQ es una cuantizacion post-entrenamiento (PTQ) de 4 bits del modelo base `meta-models/Muse-Glimmer-1.5-30B`, publicada por el usuario 4ltena. Emplea un esquema propio denominado Polar-Coded Lattice Quantization (PCLQ), que combina cuantizacion de retícula con codigos polares y un bitstream canonico de prefijo de doble flujo (0-ANS / 0-Mul) con N=16.384 y L=16, para comprimir el decoder a 4,00514 bpw.

El resultado ocupa 11,733 GB en 52 capas cuantizadas, aproximadamente 12,6 GB de repositorio completo, frente a los 30B de parametros del modelo original. La evaluacion de vocabulario completo (V=202.048, 49.056 tokens objetivo) reporta una divergencia KL de 0,017491 con el LM head en BF16, una tasa de acuerdo top-1 del 96,01% y un dNLL de +0,005273, con verificacion de empaquetado/desempaquetado bit-exacta (max_bit_diff = 0,0, cero desbordamientos).

Su relevancia practica es que permite desplegar un modelo de 30B en formato 4 bits sobre GPUs de consumo de 16 GB, ademas de incluir un overlay opcional de 18,47 MB (`polish_overlay.pt`) que reduce el dNLL a +0,002181 sin modificar los bitstreams. La cuantizacion completa se realizo en 0,614 h sobre una unica RTX 5070 Ti de 16 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Variante del modelo base `meta-models/Muse-Glimmer-1.5-30B`; el tipo de arquitectura (transformer, MoE, hibrida) no esta especificado en la informacion disponible |
| Parametros totales | 25.163.726.848 parametros en el decoder cuantizado (52 capas); el modelo base se denomina 30B, cifra exacta no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | PCLQ 4 bit (4,00 bpw objetivo, 4,00514 bpw reales), formato `pclq_n16k_prefix_v1`, N=16.384, L=16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pt` por capa (`layers/L00.pt` a `layers/L51.pt`) en bitstream PCLQ, mas `final_norm.pt`, `polish_overlay.pt`, `config.json` y tokenizer |

## Arquitectura y entrenamiento

No se dispone de detalles de la arquitectura original de `meta-models/Muse-Glimmer-1.5-30B` en la informacion proporcionada, salvo que es un modelo de generacion de texto con 52 capas en el decoder, vocabulario de 202.048 tokens y RMSNorm final. El repositorio incluye `config.json`, `tokenizer.json`, `chat_template.jinja`, `generation_config.json` y `processor_config.json`, lo que indica soporte de plantilla de chat y tokenizador propio.

La innovacion tecnica del propio repositorio es el esquema PCLQ: cuantizacion de retícula codificada con codigos polares y un bitstream canonico de prefijo de doble flujo sin multiplicaciones (0-ANS / 0-Mul), con tamanos N=16.384 y L=16. El proceso es PTQ puro (sin reentrenamiento), con verificacion bit-exacta del empaquetado y desempaquetado y cero desbordamientos. Se realizo en 0,614 h (42,31 s por capa) sobre una RTX 5070 Ti de 16 GB con pico de 9,98 GB de VRAM. Ademas se ofrece un overlay opcional de 18,47 MB (`polish_overlay.pt`, "Option-A") con escalas y normas continuas que reduce el dNLL de +0,005273 a +0,002181 sin tocar los bitstreams `pkt`.

## Capacidades

- Generacion de texto en pipeline `text-generation`, segun los metadatos del repositorio.
- Conversacion multi-turno: el repositorio incluye `chat_template.jinja`, lo que indica soporte de plantilla de chat.
- Evaluacion de modelo de lenguaje a escala de vocabulario completo (V=202.048), con metricas de divergencia KL, dNLL y acuerdo top-1 frente al modelo original.
- Cuantizacion de 4 bits con verificacion bit-exacta de empaquetado y desempaquetado.
- Overlay opcional de refinado de escalas y normas para reducir la perdida de fidelidad.
- Razonamiento, codigo, matematicas, tool calling, agentes, vision, audio y capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Despliegue de un modelo de 30B en GPU de consumo: los 11,733 GB del decoder caben en una RTX 5070 Ti o RTX 4090 de 16 GB, con 0,21 GB de margen en la primera, permitiendo inferencia local de un modelo que en BF16 no cabria.
- Inferencia local en estaciones de trabajo: con cuantizacion de 4,00514 bpw y verificacion bit-exacta, se puede ejecutar el modelo en un unico equipo de gama alta sin infraestructura de servidor, utilizando el overlay opcional para mejorar la fidelidad.
- Investigacion sobre cuantizacion de retícula: el repositorio expone `pclq_manifest.json` y bitstreams reproducibles, por lo que sirve como referencia para replicar o comparar esquemas PCLQ frente a otros metodos de 4 bits.
- Evaluacion de fidelidad de cuantizacion: las metricas KL, dNLL y acuerdo top-1 sobre vocabulario completo permiten a equipos de investigacion validar degradaciones de forma comparable con el modelo base.
- Servicio conversacional auto-alojado: el `chat_template.jinja` incluido y el pipeline de generacion de texto permiten montar un chatbot con inferencia local cuando la longitud de contexto del modelo base lo permita (dato no disponible en este repositorio).
- Prototipado de aplicaciones de NLP con requisitos de privacidad: al ejecutarse en local sobre una GPU de 16 GB, se evita enviar datos a la API del modelo original.
- Formato de iteracion de ideas: debido a que la cuantizacion es PTQ pura y facil de reproducir (0,614 h en 16 GB), se pueden generar variantes del mismo modelo base para comparativas controladas.

## Benchmarks y rendimiento

| Variante | LM Head | Forward KLD (IC 95%) | dNLL | Acuerdo top-1 | Fresh3 KLD | OOD3 KLD |
|---|---|---|---|---|---|---|
| Pure PTQ (L=16) | BF16 | 0,017491 [0,011573, 0,023408] | +0,005273 | 96,01% | 0,013089 | 0,021893 |
| Pure PTQ (L=16) | INT8 | 0,017537 [0,011619, 0,023454] | +0,005342 | 95,98% | 0,013139 | 0,021934 |
| + Overlay Option-A | BF16 | 0,017603 [0,011726, 0,023481] | +0,002181 | 96,02% | 0,013112 | 0,022094 |
| + Overlay Option-A | INT8 | 0,017654 [0,011773, 0,023535] | +0,002182 | 95,95% | 0,013165 | 0,022142 |

Los datos proceden de `eval_96` sobre vocabulario completo (V=202.048, 49.056 tokens objetivo). No se han publicado en esta informacion resultados de benchmarks habituales (MMLU, HumanEval, GSM8K) ni cifras de latencia o throughput.

## Requisitos de hardware

- VRAM para inferencia: el decoder cuantizado ocupa 11,733 GB; la cuantizacion completa requirio un pico de 9,98 GB de VRAM sobre una RTX 5070 Ti de 16 GB. La inferencia anadira el coste del cache KV, dependiente del contexto del modelo base (no disponible).
- GPUs recomendadas: RTX 5070 Ti 16 GB (usada por el autor), RTX 4090 24 GB, A100 40/80 GB, H100 80 GB. Cualquier GPU con al menos 16 GB de VRAM es candidata, con margen ajustado en las de 16 GB.
- Cabe en GPU de consumo: si, en modelos de 16 GB o superiores; en 12 GB no, salvo inferencia parcial con offload.
- Opciones de despliegue: no especificadas en la model card. El formato es `.pt` por capa con bitstream PCLQ, por lo que no hay soporte nativo en vLLM, llama.cpp, Ollama ni TGI indicado; requiere el cargador compatible con `pclq_n16k_prefix_v1` del autor.
- Latencia y throughput estimados: no disponibles.
- Tiempo de cuantizacion: 0,614 h (42,31 s por capa) en una RTX 5070 Ti 16 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-PCLQ (este) | 25,16B en decoder (30B base) | 4,00514 bpw, PCLQ | no disponible | Apache 2.0 | Hugging Face, 12,6 GB, 0 descargas |
| `meta-models/Muse-Glimmer-1.5-30B` | 30B | BF16 (formato original) | no disponible | Apache 2.0 | Hugging Face (modelo base) |
| Otros modelos cuantizados de 30B (AWQ/GPTQ/GGUF 4 bit) | no disponible | ~4 bpw | no disponible | variable | estandar en vLLM, llama.cpp, Ollama |

La comparativa con metodologias de cuantizacion alternativas no puede detallarse con numeros: la informacion proporcionada solo incluye la evaluacion PCLQ frente al modelo base, sin cifras de AWQ, GPTQ, bitsandbytes o GGUF para este modelo.

## Limitaciones y advertencias

- La evaluacion publicada se limita a divergencia KL, dNLL, acuerdo top-1 y Fresh3/OOD3 KLD; no hay resultados en benchmarks de razonamiento, codigo o matematicas, por lo que el impacto en tareas agente o tool calling es desconocido.
- El repositorio no declara los idiomas soportados; no se puede asumir multilingue.
- No se indica la longitud de contexto del modelo base, dato critico para planificar despliegues.
- La cuantizacion PTQ introduce una degradacion cuantificable (dNLL +0,005273 en BF16, KLD 0,017491); en usos sensibles a la exactitud puede requerirse el overlay Option-A, que reduce el dNLL a +0,002181 pero empeora ligeramente la KLD (0,017603).
- El repositorio no ofrece convertidores a GGUF ni integracion en frameworks comunes; el uso requiere implementar el cargador del formato `pclq_n16k_prefix_v1`.
- Los archivos son `.pt` con bitstreams por capa, lo que complica auditorias de seguridad y despliegue estandarizado.
- Riesgo de sesgos heredados del modelo base; no se documentan en esta ficha por ausencia de datos.
- Licencia Apache 2.0 con `USAGE_POLICY.md` adicional del modelo base: conviene revisar dicho documento antes de uso comercial.
- El estado del repositorio (0 descargas, 2 likes, creado el 2026-12-30) indica que no hay validacion externa de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/4ltena/Muse-Glimmer-1.5-30B-PCLQ
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- No se dispone de paper, blog, demo ni otro enlace adicional en la informacion proporcionada.

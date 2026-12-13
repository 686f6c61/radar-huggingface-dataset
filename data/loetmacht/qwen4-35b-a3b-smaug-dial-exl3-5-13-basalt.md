# loetmacht/Qwen4-35B-A3B-Smaug-Dial-exl3-5.13-basalt

## Resumen

Qwen4-35B-A3B-Smaug-Dial-exl3-5.13-basalt es un empaquetado en formato basalt de un modelo de lenguaje de tipo mezcla de expertos (MoE) derivado de la familia Qwen4. La cadena de autoría parte del modelo base Qwen/Qwen4-35B-A3B (equipo Qwen de Alibaba, licencia Apache 2.0), sobre el que Abacus.AI aplicó una edición de dial de rechazo (refusal dial) para producir Smaug-Qwen4-35B-A3B-Uncensored-Dial. Posteriormente, el usuario unidaikon lo cuantizó a EXL3 con 5,13 bits por peso (bpw) usando ExLlamaV3 v1.7.0, y finalmente loetmacht lo convirtió al formato basalt mediante la herramienta jesdga/basalt.

El modelo conserva la arquitectura MoE del original, con 35 mil millones de parámetros totales y aproximadamente 3 mil millones activos por token (según la nomenclatura A3B). Su principal particularidad es la mencionada edición del dial de rechazo, que modifica únicamente 80 tensores de proyección descendente de expertos, dejando el resto de los pesos idénticos al modelo base. Esto lo orienta a escenarios donde se requiere menor censura en las respuestas, aunque con las implicaciones éticas y de seguridad que ello conlleva.

Este empaquetado es relevante para desarrolladores que trabajan con el motor basalt y necesitan un artefacto único de 45 GB optimizado para inferencia local con decodificación especulativa (drafter) y una tabla de ngramas integrada. La licencia Apache 2.0 facilita su uso comercial, aunque las limitaciones derivadas de la edición del dial de rechazo deben evaluarse con cuidado en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), derivada de Qwen4-35B-A3B |
| Parámetros totales | 35 mil millones (35B) |
| Parámetros activos | aproximadamente 3 mil millones (3B) por token |
| Longitud de contexto | no disponible |
| Tipos de cuantización | EXL3 a 5,13 bpw (incluido en el pack basalt) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | basalt (archivo único `.basalt` de 45 GB; backbone 25,17 GB + tabla ngram 20,80 GB) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer con mezcla de expertos (MoE) de la familia Qwen4, con 35B parámetros totales y aproximadamente 3B activos por token. Sobre esta base, Abacus.AI aplicó una edición de dial de rechazo que modifica exclusivamente 80 tensores de proyección descendente de expertos, manteniendo el resto de los pesos bit a bit idénticos al modelo original. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO en la edición del dial.

La cuantización EXL3 a 5,13 bpw fue realizada por unidaikon con ExLlamaV3 v1.7.0, utilizando calibración auto-muestreada de 384 secuencias de 4096 tokens. El empaquetado basalt se generó con la herramienta `convert.py --exl3` del repositorio jesdga/basalt (licencia MIT), aplicando dos parches locales. El pack incluye una tabla de ngramas de 20,80 GB que habilita decodificación especulativa (drafter) para acelerar la inferencia.

## Capacidades

- Generación de texto y razonamiento general, heredados del modelo base Qwen4-35B-A3B.
- Modo de conversación con menor tendencia al rechazo gracias a la edición del dial de rechazo (uncensored).
- Capacidad de decodificación especulativa mediante la tabla de ngramas incluida en el pack basalt (drafter).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre alineación y censura: el modelo permite estudiar el efecto de ediciones quirúrgicas en los pesos (80 tensores) sobre el comportamiento de rechazo, comparando directamente con el modelo base sin editar.
- Generación creativa sin filtros: útil para escritura de ficción, guiones o narrativa donde se requiere explorar temáticas que los modelos alineados suelen rechazar, con la advertencia de revisión humana posterior.
- Inferencia local de alto rendimiento: el pack basalt con drafter alcanza 275 tok/s en una RTX 5070 Ti con 64 GB de RAM, lo que lo hace adecuado para estaciones de trabajo con GPU de consumo y gran cantidad de memoria del sistema.
- Despliegue en pipelines con el motor basalt: al ser un artefacto único, simplifica la distribución y el arranque en entornos donde ya se utiliza este motor, evitando la gestión de múltiples archivos de pesos.
- Evaluación comparativa de cuantizaciones: la métrica de perplejidad (8,187 frente a 8,192 en BF16) y el KLD medio (0,029) permiten usar el modelo como referencia para estudiar el impacto de EXL3 a 5,13 bpw en modelos MoE.
- Experimentación con decodificación especulativa: la tabla de ngramas integrada sirve para analizar el rendimiento del drafter en distintos dominios y longitudes de contexto.
- Prototipado de asistentes conversacionales en entornos controlados: para pruebas internas donde la ausencia de filtros de rechazo sea un requisito explícito y se cuente con supervisión.

## Benchmarks y rendimiento

| Métrica | Valor | Referencia |
|---|---|---|
| Perplejidad (WikiText-2) | 8,187 | BF16 Smaug-Dial: 8,192 |
| Acuerdo top-1 de token | 93,1 % | respecto a BF16 Smaug-Dial |
| KLD medio | 0,029 | respecto a BF16 Smaug-Dial |
| Velocidad de decodificación | 275 tok/s | RTX 5070 Ti / 64 GB RAM, motor basalt con drafter |

Nota: las métricas de KLD y acuerdo top-1 se midieron contra el BF16 editado (Smaug-Dial), no contra el Qwen4-35B-A3B original, por lo que no reflejan el efecto de la edición del dial de rechazo. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el pack basalt ocupa 45 GB en disco (backbone 25,17 GB + tabla ngram 20,80 GB); se requiere memoria suficiente para cargar el backbone cuantizado, estimada en torno a 25-30 GB de VRAM o memoria unificada, aunque el dato exacto no está disponible.
- GPU recomendadas: el rendimiento reportado se midió en una RTX 5070 Ti con 64 GB de RAM del sistema, lo que sugiere que el modelo puede ejecutarse en GPU de consumo con apoyo de memoria del sistema; para carga completa en VRAM se recomiendan GPU profesionales (A100, H100) o GPUs de consumo con 24 GB o más combinadas con RAM abundante.
- ¿Cabe en GPU de consumo? Sí, según la medición del autor en una RTX 5070 Ti con 64 GB de RAM, aunque probablemente con descarga parcial a memoria del sistema.
- Opciones de despliegue: motor basalt (con soporte de drafter); no se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: 275 tok/s de decodificación en la configuración medida (RTX 5070 Ti, 64 GB RAM, drafter activado).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Smaug-Dial-exl3-5.13-basalt | 35B totales / ~3B activos | no disponible | Apache 2.0 | basalt (EXL3 5,13 bpw) | Edición de dial de rechazo, drafter integrado |
| Qwen/Qwen4-35B-A3B | 35B totales / ~3B activos | no disponible | Apache 2.0 | safetensors (BF16) | Modelo base sin editar |
| abacusai/Smaug-Qwen4-35B-A3B-Uncensored-Dial | 35B totales / ~3B activos | no disponible | Apache 2.0 | safetensors (BF16) | Edición de dial de rechazo en BF16 |
| unidaikon/Qwen4-35B-A3B-Uncensored-Dial-exl3-5.13bpw | 35B totales / ~3B activos | no disponible | Apache 2.0 | EXL3 5,13 bpw | Cuantización EXL3 sin empaquetar en basalt |

## Limitaciones y advertencias

- La edición del dial de rechazo reduce la censura del modelo; esto puede producir respuestas inapropiadas, dañinas o inexactas en contextos sensibles, y requiere supervisión humana y filtros adicionales en producción.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones específicas de fidelidad factual para esta variante.
- Las métricas de calidad (perplejidad, KLD, acuerdo top-1) se midieron contra el BF16 editado, no contra el modelo base original, por lo que no cuantifican el impacto de la edición del dial de rechazo.
- No se dispone de información sobre sesgos conocidos, idiomas soportados ni longitud de contexto; estos datos deben verificarse antes de un despliegue multilingüe o de contexto largo.
- El formato basalt es específico del motor homónimo; la portabilidad a otros motores de inferencia (vLLM, llama.cpp, TGI) no está documentada.
- El tamaño del pack (45 GB) y la tabla de ngramas (20,80 GB) imponen requisitos de almacenamiento y memoria considerables; la latencia y el throughput medidos corresponden a una configuración concreta y pueden variar en otros entornos.
- Aunque la licencia es Apache 2.0 y permite uso comercial, el usuario debe evaluar el cumplimiento normativo y ético derivado del comportamiento sin filtros del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/loetmacht/Qwen4-35B-A3B-Smaug-Dial-exl3-5.13-basalt
- Modelo base de la cuantización: https://huggingface.co/unidaikon/Qwen4-35B-A3B-Uncensored-Dial-exl3-5.13bpw
- Modelo Smaug-Dial (BF16): https://huggingface.co/abacusai/Smaug-Qwen4-35B-A3B-Uncensored-Dial
- Modelo original Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Herramienta de conversión basalt: https://github.com/jesdga95/basalt

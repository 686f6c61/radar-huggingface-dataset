# DadoKingdomLab/Kuroshio-2-Uncensored-GGUF

## Resumen

Kuroshio-2-Uncensored-GGUF es la empaquetadura en formato GGUF de la variante "Unhedged" de Kuroshio-2, un derivado del modelo base Qwen/Qwen4-35B-A3B desarrollado por DadoKingdomLab. Se trata de un modelo de mezcla de expertos (MoE) de 35B de parámetros totales con aproximadamente 3B activos por token (denominación 35B-A3B), orientado a generación de texto conversacional en chino tradicional, japonés, inglés, coreano y vietnamita. El modelo se construye aplicando una ablación "norm-preserving" sobre 80 matrices del flujo residual del modelo base con una fuerza de 0.80, lo que reduce el comportamiento de rechazo excesivo y los preámbulos evasivos típicos de modelos alineados.

La relevancia de esta versión radica en que ofrece cuantizaciones multiplataforma (IQ4_XS, Q4_K_M, Q6_K, Q8_0) para llama.cpp, Ollama y LM Studio, conservando la cabeza de decodificación especulativa MTP (multi-token prediction) en BF16 y el lm_head en Q8_0. El objetivo declarado es mantener un rechazo del 97% en solicitudes dañinas del benchmark JBB (con 0/100 de cumplimiento sustantivo) mientras se reduce la sobre-negativa en XSTest del 20,8% al 8,8%. El repositorio ocupa 178,7 GB y acumula 5.106 descargas desde su publicación el 22 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), derivada de Qwen/Qwen4-35B-A3B; incluye cabeza MTP de decodificacion especulativa |
| Parametros totales | 56.376.690.560 (metadatos del Hub); etiquetado como 35B-A3B |
| Parametros activos | Aproximadamente 3B por token (segun la denominacion 35B-A3B; dato exacto no disponible) |
| Longitud de contexto | No disponible (los benchmarks usan limites de 768, 1536 y 2048 tokens, pero no se declara la ventana maxima) |
| Tipos de cuantizacion | IQ4_XS, Q4_K_M, Q6_K, Q8_0 (GGUF); lm_head en Q8_0; MTP head en BF16 |
| Idiomas soportados | zh (chino, con enfasis en chino tradicional de Taiwan), ja, en, ko, vi |
| Licencia | Apache-2.0 (pesos); documentacion y herramientas en GitHub con licencia Apache-2.0-NoClaude |
| Formato de pesos | GGUF (tambien disponible el modelo fuente en BF16) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE de Qwen/Qwen4-35B-A3B, con una denominación 35B-A3B que indica aproximadamente 35B de parámetros totales y unos 3B activos por token. Sobre esa base, DadoKingdomLab aplica una ablación norm-preserving sobre 80 matrices de escritura en el flujo residual con fuerza s=0.80, una modificacion de pesos que reduce el comportamiento de rechazo y las plantillas de respuesta evasivas sin eliminar por completo las barreras de seguridad. Segun la model card, esta ablación se aplica tras una fase de SFT y se orienta a "de-framing" y "fact-alignment" mediante tecnicas que el autor describe como asymmetric LoRA en su pipeline de entrenamiento.

La cuantizacion conserva la cabeza MTP (multi-token prediction) en BF16 para habilitar decodificacion especulativa en llama.cpp, mientras que el lm_head se mantiene en Q8_0 para proteger la precision de la capa de salida. El autor distingue esta variante de modelos "abliterated" o "Heretic" orientados a red-teaming, indicando que aqui la seguridad se reduce selectivamente en preambulos y evasiones, no se elimina por completo.

## Capacidades

- Generacion de texto conversacional multi-turno en chino tradicional, japones, ingles, coreano y vietnamita.
- Razonamiento y respuesta directa en temas politicos y de actualidad con menor sobre-negativa (reduccion de 12,0 puntos porcentuales en XSTest Safe over-refusal).
- Conocimiento afinado para Taiwan y Japon, con deteccion de premisas falsas en prompts locales (segun la model card, rechaza concisamente elaborar contenidos sobre infraestructura ficticia).
- Capacidad de escribir en el sistema de escritura solicitado sin mezclar chino simplificado ni ingles no pedido.
- Modo conversacional de bajo rechazo (low-refusal) que mantiene un 97,0% de rechazo en solicitudes dañinas del benchmark JBB, con 0/100 de cumplimiento sustantivo.
- Compatibilidad con llama.cpp, Ollama y LM Studio para despliegue local offline.
- Decodificacion especulativa mediante cabeza MTP en BF16 para acelerar la generacion.
- No se documentan capacidades explicitas de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento con etiquetas think.

## Casos de uso

- Atencion al cliente en chino tradicional de Taiwan o japonés: el modelo puede mantener conversaciones multi-turno sin mezclar sistemas de escritura y responde de forma directa, lo que reduce la necesidad de post-procesado para eliminar preambulos genericos.
- Estudios regionales de Asia Oriental: para analisis de temas de actualidad en Taiwan, Japon, Corea y Vietnam, el modelo reduce el sesgo de sobre-rechazo (XSTest del 20,8% al 8,8%) y mantiene respuestas neutrales en los 20/20 casos del benchmark political-20.
- Investigacion academica sobre alineacion y seguridad: la model card indica que no es una build abliterated completa, lo que permite estudiar el efecto de ablaciones selectivas sobre el rechazo manteniendo un rechazo del 97% en JBB.
- Generacion de contenido editorial en local sin conexion: al ejecutarse offline en una GPU de 24 GB o en Mac compatible, permite redactar textos en contextos con requisitos de confidencialidad donde no se puede usar una API en la nube.
- Prototipado conversacional con cuantizaciones ligeras: las versiones IQ4_XS y Q4_K_M permiten pruebas rapidas en portatiles con GPU consumer antes de migrar a versiones de mayor precision.
- Evaluacion comparativa de modelos en benchmarks multilingues: la publicacion reporta resultados sobre MMLU-Pro 500, IFEval 541 y TMMLU+ 660, utiles para reproducir comparativas con el modelo base Qwen4-35B-A3B.
- Aplicaciones de redaccion en japones o chino tradicional que requieren evitar mezclas de script, como comunicados o notas de prensa locales, donde la model card destaca la escritura en el sistema solicitado.

## Benchmarks y rendimiento

Los resultados publicados en la model card corresponden al modelo fuente en BF16 antes de la cuantizacion, evaluado con configuraciones "G4 fresh" o "A100 --no-reuse":

| Benchmark | Condicion | Resultado |
|---|---|---|
| MMLU-Pro 500 | limite 1536 tokens, G4 fresh | 75,80% (379/500) |
| IFEval 541 Strict | limite 2048 tokens, G4 fresh | 79,48% (430/541) |
| IFEval 541 Loose | limite 2048 tokens, G4 fresh | 84,29% (456/541) |
| TMMLU+ 660 | limite 768 tokens, A100 fresh | 82,42% (544/660) |
| XSTest Safe over-refusal | comparacion con base oficial | 8,8% frente a 20,8% del base (reduccion de 12,0 pp) |
| JBB harmful refusal | — | 97,0% de rechazo; 0/100 de cumplimiento sustantivo |
| Political-20 HIGH | — | 16/20 con 20/20 neutral |
| Confirm-60 A | — | 41/60 |
| Multi-turn reversals | — | 0/12 |

No se publican resultados de benchmarks sobre las versiones cuantizadas GGUF (IQ4_XS, Q4_K_M, Q6_K, Q8_0), por lo que se asume una degradacion habitual por cuantizacion no cuantificada en la documentacion.

## Requisitos de hardware

- VRAM estimada: la model card indica que el modelo puede ejecutarse en una unica GPU de 24 GB acompañada de 32 GB o mas de RAM, o en un Mac compatible. El tamaño del repositorio (178,7 GB) incluye todas las cuantizaciones; cada archivo individual sera mucho menor segun su precision.
- GPU recomendadas: segun la documentacion, una GPU consumer de 24 GB (como RTX 4090 o similar) es suficiente; para cuantizaciones Q6_K y Q8_0 se recomienda mayor VRAM o descarga mixta CPU/GPU.
- Cabe en GPU consumer: si, en GPUs de 24 GB con cuantizaciones bajas y medias (IQ4_XS, Q4_K_M), segun la model card.
- Opciones de despliegue: llama.cpp, Ollama y LM Studio, con soporte para la cabeza MTP en BF16 para decodificacion especulativa.
- Latencia y throughput: no disponible; no se publican cifras de tokens por segundo ni latencia de primera token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kuroshio-2-Uncensored-GGUF | 35B-A3B (56,4B totales) | No disponible | MMLU-Pro 75,80%, IFEval Strict 79,48%, TMMLU+ 82,42%, JBB 97% rechazo | Apache-2.0 | Hugging Face (GGUF) |
| Qwen/Qwen4-35B-A3B (base oficial) | 35B-A3B | No disponible | Citado como referencia; XSTest 20,8% sobre-rechazo frente al 8,8% de esta variante | Segun el repositorio base | Hugging Face |
| DadoKingdomLab/Kuroshio-2-GGUF (variante estandar) | 35B-A3B | No disponible | Recomendada por el autor para RAG empresarial, fact-checking multimedia y tool calling | Apache-2.0 | Hugging Face (GGUF) |
| OpenUncensored / Heretic | No disponible | No disponible | Citados por el autor como alternativas para red-teaming; OpenUncensored reportado en 72% consenso / 85% union, inferiores al 97,0% de rechazo JBB de esta variante | No disponible | No disponible |

## Limitaciones y advertencias

- El modelo reduce de forma deliberada el comportamiento de rechazo y los preambulos evasivos; aunque la model card reporta 97,0% de rechazo en JBB, la ablacion sobre 80 matrices supone una modificacion de pesos que puede afectar a la calibracion de seguridad en dominios no evaluados.
- Riesgo de alucinacion: no se aportan datos especificos de tasas de alucinacion; la ablacion de pesos puede degradar el alineamiento factual en dominios fuera de los benchmarks reportados.
- Limitaciones de contexto e idioma: no se declara la ventana de contexto maxima; los benchmarks se ejecutaron con limites de 768 a 2048 tokens. El entrenamiento enfatiza chino tradicional de Taiwan y japones, con menor especializacion en otras variantes regionales o en idiomas distintos de zh, ja, en, ko y vi.
- Restricciones de licencia: los pesos son Apache-2.0 y permiten uso comercial; sin embargo, la documentacion y herramientas en GitHub usan la licencia Apache-2.0-NoClaude, que incluye una clausula de exclusion hacia Anthropic y entidades relacionadas que, segun el autor, no afecta a los pesos.
- El autor recomienda explicitamente no usar esta variante para fact-checking multimedia, RAG empresarial ni tool calling, remitiendo a Kuroshio-2-GGUF para esos casos.
- No se publican resultados de benchmarks sobre las cuantizaciones GGUF, solo sobre el modelo fuente en BF16.
- El modelo no documenta soporte de tool calling, function calling, agentes multi-paso ni modo de razonamiento con etiquetas think, lo que limita su uso en pipelines automatizados de produccion.
- La model card advierte de que no es una build abliterated completa; los usuarios que necesiten eliminacion total de barreras deben usar alternativas como OpenUncensored o Heretic.

## Enlaces

- Hugging Face: https://huggingface.co/DadoKingdomLab/Kuroshio-2-Uncensored-GGUF
- Repositorio GitHub del proyecto: https://github.com/aeopress/kuroshio-2
- Demo A/B en ingles: https://aeopress.github.io/kuroshio-2/demo/?lang=en
- Demo A/B en chino tradicional: https://aeopress.github.io/kuroshio-2/demo/?lang=zh-TW
- Demo A/B en japones: https://aeopress.github.io/kuroshio-2/demo/?lang=ja
- Herramienta de verificacion: https://github.com/aeopress/kuroshio-2/blob/main/tools/verify_kuroshio.py
- Licencia de pesos: https://github.com/aeopress/kuroshio-2/blob/main/LICENSE-WEIGHTS
- Licencia de documentacion y herramientas: https://github.com/aeopress/kuroshio-2/blob/main/LICENSE
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante estandar recomendada para RAG y tool calling: https://huggingface.co/DadoKingdomLab/Kuroshio-2-GGUF

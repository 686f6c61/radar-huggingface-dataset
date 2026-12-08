# Bosalt/TranslateGemma-4-26B-A4B-v2-LoRA

## Resumen

TranslateGemma-4-26B-A4B-v2-LoRA es un adaptador LoRA de traducción automática desarrollado por Bosalt sobre el modelo base `unsloth/gemma-4-26B-A4B-it`, una variante de arquitectura Mixture of Experts (MoE) de la familia Gemma 4 con 26.000 millones de parámetros totales y 4.000 millones activos por token. El adaptador está especializado en traducción multilingüe y se distribuye como pesos PEFT en formato safetensors, con un tamaño de repositorio de 3,0 GB.

El modelo aborda la traducción automática de alta fidelidad entre inglés y nueve lenguas de destino (japonés, coreano, indonesio, ruso, chino, alemán, español, francés y árabe), incorporando además un enfoque específico en documentación técnica en Markdown. El autor declara un entrenamiento con curación Belnap `SIXTEEN_3` y pérdida de solo completación (completion-only loss), sin filas de `google/wmt24pp` en el conjunto de entrenamiento, lo que permite una evaluación con fuga cero sobre dicho benchmark.

Su relevancia actual radica en que demuestra que un adaptador LoRA sobre un MoE de 26B con solo 4B activos puede alcanzar métricas competitivas en WMT24++ (chrF++ 48,07 y COMET 0,8324 en 9 pares) y una fidelidad técnica del 99,2 % en documentación Markdown, con un coste de inferencia contenido gracias a la activación dispersa del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) sobre transformer, adaptador LoRA (PEFT) |
| Parámetros totales | 26.000 millones (modelo base); adaptador LoRA de tamaño no disponible |
| Parámetros activos | 4.000 millones (modelo base MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (el adaptador se distribuye en safetensors; el base admite cuantizaciones habituales del ecosistema Gemma) |
| Idiomas soportados | en, ja, ko, id, ru, zh, de, es, fr, ar |
| Licencia | gemma |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `unsloth/gemma-4-26B-A4B-it`, un modelo base de tipo Mixture of Experts con 26B parámetros totales y 4B activos por token, lo que reduce el coste computacional de inferencia respecto a un denso equivalente. El adaptador en sí es un LoRA PEFT entrenado sobre este base, por lo que hereda la arquitectura del transformer subyacente y añade matrices de bajo rango para especializar la tarea de traducción.

El entrenamiento utilizó `Unbabel/TowerBlocks-v0.2`, `Helsinki-NLP/un_pc` (las seis lenguas oficiales de la ONU), `Helsinki-NLP/opus-100` y documentación técnica Markdown de Basalt. El autor declara curación con lógica Belnap `SIXTEEN_3` y pérdida de solo completación (completion-only loss), y afirma que no se empleó ninguna fila de `google/wmt24pp` durante el entrenamiento, lo que sustenta la evaluación con fuga cero. No se especifican el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo fases de RLHF o DPO.

## Capacidades

- Traducción automática entre inglés y nueve lenguas de destino: japonés, coreano, indonesio, ruso, chino, alemán, español, francés y árabe.
- Traducción de documentación técnica en Markdown preservando estructura y terminología (fidelidad técnica declarada del 99,2 %).
- Traducción multilingüe con cobertura de las seis lenguas oficiales de la ONU en el conjunto de entrenamiento.
- Generación de texto y razonamiento heredados del modelo base Gemma 4 26B-A4B.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponible en la información proporcionada.
- Modo de razonamiento explícito (etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- Traducción de documentación técnica: el adaptador está entrenado específicamente con Markdown técnico y declara un 99,2 % de fidelidad técnica, por lo que es adecuado para traducir READMEs, guías de API y manuales preservando bloques de código, enlaces y formato.
- Localización de productos de software: permite traducir cadenas de interfaz y documentación a japonés, coreano, indonesio y ruso con un único adaptador, reduciendo la necesidad de pipelines por idioma.
- Traducción de contenido editorial multilingüe: con cobertura de las seis lenguas de la ONU más ja, ko, id y de, sirve para publicar artículos o notas de prensa en varios mercados desde un solo modelo.
- Atención al cliente multilingüe: puede traducir conversaciones y tickets entre inglés y los nueve idiomas soportados, apoyándose en la eficiencia del MoE de 4B activos para mantener costes de inferencia contenidos.
- Investigación en traducción automática: al ser un adaptador LoRA reproducible sobre un base público, es útil para experimentar con curación de datos, pérdida de solo completación y evaluación con fuga cero en WMT24++.
- Traducción de documentación legal o institucional: la inclusión de `Helsinki-NLP/un_pc` en el entrenamiento lo hace adecuado para textos de registro formal en las lenguas oficiales de la ONU.
- Integración en pipelines de CI/CD de documentación: al distribuirse como adaptador PEFT de 3 GB, puede cargarse junto al base en servidores de despliegue para traducir documentación en cada release.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente) en WMT24++ con decodificación greedy determinista (`do_sample=False`) sobre 40 segmentos de cola reservados por par (360 segmentos en total):

| Par | Segmentos | sacrebleu chrF++ | Unbabel/wmt22-comet-da |
|---|---:|---:|---:|
| en-ja_JP | 40 | 33,26 | 0,8783 |
| en-ko_KR | 40 | 39,17 | 0,8800 |
| en-id_ID | 40 | 61,84 | 0,8687 |
| en-ru_RU | 40 | 48,82 | 0,8214 |
| en-zh_CN | 40 | 31,26 | 0,8368 |
| en-de_DE | 40 | 59,69 | 0,8312 |
| en-es_MX | 40 | 65,33 | 0,8301 |
| en-fr_FR | 40 | 60,87 | 0,7854 |
| en-ar_EG | 40 | 32,37 | 0,7594 |
| **Global (9 pares)** | **360** | **48,07** | **0,8324** |

Comparativa declarada en traducción de Markdown técnico (README × 4 locales: ja, ko, id, ru):

| Modelo | ja chrF++ (fidelidad) | ko chrF++ (fidelidad) | id chrF++ (fidelidad) | ru chrF++ (fidelidad) | chrF++ global | Fidelidad técnica |
|---|---:|---:|---:|---:|---:|---:|
| google/translategemma-12b-it (Gemma 3) | 70,20 (100,0 %) | 73,90 (98,1 %) | 79,24 (95,6 %) | 73,77 (97,3 %) | 74,27 | 97,8 % |
| Bosalt/TranslateGemma-4-12B-Pilot | 74,96 (100,0 %) | 77,61 (96,9 %) | 87,56 (98,3 %) | 81,92 (98,3 %) | 80,51 | 98,4 % |
| unsloth/gemma-4-12b-it (base) | 76,17 (100,0 %) | 80,45 (98,3 %) | 87,34 (100,0 %) | 81,59 (96,7 %) | 81,39 | 98,8 % |
| Bosalt/TranslateGemma-4-26B-A4B-Pilot-LoRA | 81,88 (100,0 %) | 77,32 (100,0 %) | 86,04 (100,0 %) | 87,10 (100,0 %) | 83,08 (+8,81 vs TG-12B) | 100,0 % |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada para el adaptador; al tratarse de un LoRA sobre un MoE de 26B totales y 4B activos, el peso del base domina el consumo y depende de la cuantización elegida.
- GPU recomendadas: no especificadas por el autor. Por el tamaño del base (26B), se requiere al menos una GPU con suficiente memoria para los pesos completos o cuantizados; un MoE de 26B en FP16 no cabe en GPU de consumo.
- ¿Cabe en GPU de consumo? No disponible de forma explícita; con cuantizaciones agresivas del base podría intentarse en GPUs de 24 GB, pero el autor no lo documenta.
- Opciones de despliegue: al ser un adaptador PEFT, requiere cargar el base `unsloth/gemma-4-26B-A4B-it` y aplicar el adaptador. El autor no documenta soporte específico para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | chrF++ global (Markdown técnico) | Fidelidad técnica | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Bosalt/TranslateGemma-4-26B-A4B-v2-LoRA | 26B totales / 4B activos (MoE) + LoRA | no disponible | 83,08 | 100,0 % | gemma | Hugging Face (48 descargas) |
| google/translategemma-12b-it (Gemma 3) | 12B | no disponible | 74,27 | 97,8 % | gemma | Hugging Face |
| Bosalt/TranslateGemma-4-12B-Pilot | 12B + LoRA | no disponible | 80,51 | 98,4 % | gemma | Hugging Face |
| unsloth/gemma-4-12b-it (base) | 12B | no disponible | 81,39 | 98,8 % | gemma | Hugging Face |

## Limitaciones y advertencias

- Los resultados de benchmarks están declarados por el autor y marcados como no verificados (`verified: false`); no han sido validados de forma independiente.
- El modelo es un adaptador LoRA, no un modelo autónomo: requiere cargar el base `unsloth/gemma-4-26B-A4B-it`, lo que añade complejidad y consumo de memoria al despliegue.
- La licencia `gemma` impone las condiciones de uso de Google Gemma; es necesario revisar sus restricciones para uso comercial antes de integrarlo en producción.
- Cobertura limitada a las direcciones inglés → lenguas de destino documentadas; el rendimiento en direcciones inversas o pares entre lenguas no inglesas no está documentado.
- Los chrF++ más bajos se observan en en-zh_CN (31,26) y en-ar_EG (32,37), lo que sugiere menor calidad en esos pares.
- Riesgo de alucinación y de deriva terminológica en dominios muy especializados no representados en el entrenamiento (TowerBlocks, un_pc, opus-100 y documentación Basalt).
- No se documentan sesgos conocidos, longitud de contexto soportada ni comportamiento en textos largos.
- El repositorio tiene 48 descargas y 0 likes, por lo que la validación por parte de la comunidad es todavía muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/Bosalt/TranslateGemma-4-26B-A4B-v2-LoRA
- Modelo base: https://huggingface.co/unsloth/gemma-4-26B-A4B-it
- Dataset WMT24++: https://huggingface.co/datasets/google/wmt24pp
- Dataset TowerBlocks: https://huggingface.co/datasets/Unbabel/TowerBlocks-v0.2
- Dataset un_pc: https://huggingface.co/datasets/Helsinki-NLP/un_pc
- Dataset opus-100: https://huggingface.co/datasets/Helsinki-NLP/opus-100
- Métrica COMET: https://huggingface.co/Unbabel/wmt22-comet-da
- Modelo comparable: https://huggingface.co/google/translategemma-12b-it

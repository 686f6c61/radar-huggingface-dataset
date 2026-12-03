# jashepp/Qwen3.8-27B-5x-ties-merge-brilliance-coder390-omnisre-cybersecurity-veriloop-GGUF

## Resumen

Este modelo es un merge de cinco variantes de la familia Qwen3.8 de 27B de parámetros, combinadas mediante el método TIES (Trim, Elect Sign & Merge) con la herramienta mergekit. Lo publica el usuario jashepp como un modelo orientado a tareas técnicas: razonamiento estructurado, ingeniería de software, análisis de seguridad, decompilación, diagnóstico SRE y verificación lógica. La receta del merge está documentada de forma explícita, con densidades y pesos por bloque para cada modelo fuente, lo que permite reproducir o ajustar la combinación.

El modelo base es una variante "uncensored" de Qwen3.8-27B de DavidAU, sobre la que se inyectan deltas de cuatro especializaciones: OmniSRE (diagnóstico y remediación de sistemas), Coder390-EfficientThink (código y razonamiento de casos límite), Qwensploit-V2 (seguridad ofensiva, binarios y parches) y VeriLoop-E2 (verificación lógica y de cotas). El resultado es un modelo denso de 27.318.209.536 parámetros, con licencia Apache 2.0 y pesos distribuidos en formato GGUF cuantizado.

La relevancia de esta ficha radica en que el modelo se distribuye ya cuantizado (mxfp4, q4, q6, q8) y con soporte para llama.cpp y LM Studio, lo que lo hace desplegable en hardware de consumo. Con 12.995 descargas en pocos días, es un ejemplo típico de la práctica comunitaria de merges especializados sobre modelos abiertos, orientada a pipelines locales de desarrollo y análisis técnico sin depender de APIs externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3.8), merge TIES de 5 modelos |
| Parametros totales | 27.318.209.536 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | mxfp4, q4, q6, q8 (ademas de bfloat16/bf16 como referencia) |
| Idiomas soportados | Ingles (segun la model card); resto no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 138,0 GB); el modelo base original se distribuye en safetensors |

## Arquitectura y entrenamiento

El modelo no se entrena desde cero: es un merge de pesos en espacio de parámetros mediante TIES (paper arXiv:2306.01708), implementado con mergekit. La receta ancla la estructura del modelo base (DavidAU/Qwen3.8-27B-Ultimate-Heretic-Uncensored) como `base_model` y `tokenizer_source`, preservando embeddings, capas de normalización, `lm_head` y la mayor parte de las capas de atención. Los deltas de los cuatro modelos especializados se inyectan principalmente en los bloques `mlp` intermedios, con ajustes ligeros en atención.

Los parámetros del merge son concretos: OmniSRE con densidad 0,44 y peso máximo en `mlp` de 0,30; Coder390 con densidad 0,44 y 0,28; Qwensploit-V2 con densidad 0,38 y 0,16; y VeriLoop-E2 con densidad 0,22 y 0,06. Los pesos de atención y routing son mínimos (0,00–0,05) en todos los casos, lo que concentra la especialización en las capas feed-forward. El autor indica que la configuración renovada del merge mejora la estabilidad del razonamiento estructurado y la calidad de la salida respecto a versiones anteriores. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO en los modelos fuente.

## Capacidades

- Generación de texto y razonamiento multi-paso con modo "thinking" y cadena de pensamiento explícita.
- Generación y revisión de código, con énfasis en ingeniería de software y resolución de casos límite.
- Razonamiento matemático y lógico, incluida la verificación de invariantes y cotas.
- Análisis de seguridad: decompilación, razonamiento sobre binarios y parches, internals de sistemas.
- Diagnóstico y remediación de tipo SRE, con salidas estructuradas en tablas o informes.
- Soporte de tool calling y function calling, orientado a flujos agénticos.
- Capacidad de planificación estructurada y razonamiento agéntico multi-paso.
- Multilingüe: la model card declara únicamente inglés; no hay datos sobre otros idiomas.
- Compatible con clientes agénticos como Pi, OpenCode o Hermes, con adaptadores LoRA complementarios publicados por el mismo autor.

## Casos de uso

- Asistencia a desarrollo en local: el modelo puede generar y revisar código en un IDE o CLI sin conexión, gracias a su formato GGUF y a la compatibilidad con llama.cpp y LM Studio, lo que encaja en entornos con requisitos de confidencialidad.
- Diagnóstico de incidentes SRE: con el delta de OmniSRE inyectado en las capas MLP, el modelo produce análisis de causa raíz y planes de remediación estructurados a partir de logs y trazas, con formato de informe fácil de revisar.
- Análisis de seguridad y pentesting: el componente Qwensploit-V2 aporta razonamiento sobre binarios, parches y decompilación, útil para triaje de vulnerabilidades y revisión de cambios en código de bajo nivel.
- Verificación formal ligera: el delta de VeriLoop-E2 permite comprobar invariantes, cotas y casos límite en especificaciones o funciones, como paso previo a pruebas más costosas.
- Agentes de ingeniería autónomos: con soporte de tool calling, el modelo puede integrarse en pipelines que invocan compiladores, linters o ejecutores de tests, y encadenar varios pasos de razonamiento.
- Revisión de código en CI/CD: el modelo puede analizar diffs y generar informes de riesgo con severidad y recomendaciones, aprovechando su estilo de salida en tablas.
- Formación y documentación técnica: explicación de código ofuscado o binarios, y generación de documentación de arquitectura a partir de fuentes técnicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con cuantización q4, en torno a 15–17 GB para los 27,3B parámetros; con q6, aproximadamente 22–24 GB; con q8, alrededor de 29–31 GB; en bf16, unos 55 GB. Son estimaciones por tamaño de pesos, no medidas publicadas.
- GPU recomendadas: para q4, una RTX 4090 (24 GB) o RTX 3090 (24 GB) es suficiente; para q6, una RTX 4090 o A100 40 GB; para q8 o bf16, A100 80 GB o H100.
- Cabe en GPU de consumo: sí, en configuraciones q4 y q6 con GPUs de 24 GB; la variante q4 es la más adecuada para equipos de gama alta domésticos.
- Opciones de despliegue: llama.cpp, LM Studio, y servidores compatibles con la API de endpoints (el repo incluye la etiqueta `endpoints_compatible`). vLLM y TGI no están confirmados para este repo GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| Este modelo (5x TIES) | 27,3B | No disponible | Código, seguridad, SRE, lógica | Apache 2.0 | GGUF |
| jashepp 4x TIES (mismo autor) | 27,3B | No disponible | Código, seguridad, lógica | Apache 2.0 | GGUF |
| jashepp 2x TIES (mismo autor) | 27,3B | No disponible | Código e instrucciones | Apache 2.0 | GGUF |
| DavidAU Qwen3.8-27B-Ultimate-Heretic-Uncensored (base) | 27,3B | No disponible | Razonamiento e instrucciones | No disponible | Safetensors |

La comparación con modelos de otras familias no está disponible en la información proporcionada. Las diferencias entre las variantes 2x, 4x y 5x están documentadas por el autor: la 2x prioriza limpieza en instrucciones y código; la 4x añade seguridad y verificación lógica; la 5x incorpora OmniSRE como motor principal de diagnóstico estructurado.

## Limitaciones y advertencias

- El modelo base es una variante "uncensored", lo que puede implicar menor alineación de seguridad y mayor probabilidad de generar contenido no filtrado.
- Riesgo de alucinación inherente a los modelos de 27B, especialmente en razonamiento técnico especializado y en referencias a APIs o binarios concretos.
- Idiomas: solo se declara inglés; el rendimiento en castellano no está documentado.
- Longitud de contexto no especificada; no se debe asumir una ventana larga sin verificarla en el modelo base.
- Licencia Apache 2.0 permite uso comercial, pero las licencias de los cinco modelos fuente deben verificarse individualmente antes de un despliegue en producción.
- El merge puede degradar capacidades del modelo base: el propio autor señala que la variante 4x tiene un instruction-following algo más suave que la 2x.
- El formato GGUF limita el despliegue a llama.cpp y compatibles; no hay pesos safetensors de este merge en el repo.
- No hay benchmarks publicados, por lo que las afirmaciones de rendimiento del autor no están verificadas de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jashepp/Qwen3.8-27B-5x-ties-merge-brilliance-coder390-omnisre-cybersecurity-veriloop-GGUF
- Modelo base 1: https://huggingface.co/DavidAU/Qwen3.8-27B-Ultimate-Heretic-Uncensored
- Modelo base 2: https://huggingface.co/w3joe/OmniSRE
- Modelo base 3: https://huggingface.co/nerkyor/Qwen3.8-27B-Coder390-EfficientThink-Opus5.5-GPT6Astra-Grok4.7-DSV4Pro-K3-SFT-RLOO-MTP-DFlash2
- Modelo base 4: https://huggingface.co/xtools-at/Qwensploit-V2-27B-CyberSecurity-Qwen3.8
- Modelo base 5: https://huggingface.co/tsinghua-sigs-robot-lab/VeriLoop-E2
- Variante 4x del mismo autor: https://huggingface.co/jashepp/Qwen3.8-27B-4x-ties-merge-brilliance-coder390-cybersecurity-veriloop-GGUF
- Variante 2x del mismo autor: https://huggingface.co/jashepp/Qwen3.8-27B-2x-ties-merge-brilliance-coder390-GGUF
- LoRA super-adapter: https://huggingface.co/jashepp/Qwen3.8-27B-super-adapter-Quants-LoRA-GGUF
- LoRAs de Weight-Space-Programming: https://huggingface.co/jstarks/Qwen3.8-27B-Weight-Space-Programming#4-quickstart-usage-llamacpp--llama-server
- Paper TIES: https://arxiv.org/abs/2306.01708
- mergekit: https://github.com/arcee-ai/mergekit

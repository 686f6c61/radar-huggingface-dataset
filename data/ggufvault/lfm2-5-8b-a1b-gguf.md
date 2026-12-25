# ggufvault/LFM2.5-8B-A1B-GGUF

## Resumen

LFM2.5-8B-A1B es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por LiquidAI, con aproximadamente 8,47 mil millones de parámetros totales y una arquitectura `Lfm2MoeForCausalLM` (identificador `lfm2_moe`). Está diseñado para generación de texto conversacional y despliegue en entornos de borde o recursos limitados, dada su naturaleza MoE y su amplia ventana de contexto de 125.000 tokens.

El repositorio analizado, `ggufvault/LFM2.5-8B-A1B-GGUF`, no contiene los pesos originales, sino conversiones cuantizadas en formato GGUF realizadas por el usuario ggufvault mediante `llama.cpp`, en cuantizaciones estáticas Q8_0, Q6_K, Q5_K_M y Q4_K_M. Esto permite su ejecución local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI sin necesidad de GPUs de gran capacidad, manteniendo compatibilidad con el modelo base de LiquidAI.

La relevancia actual radica en la combinación de contexto extendido, soporte multilingüe declarado (inglés, árabe, chino, francés, alemán, japonés, coreano y español), plantilla de chat compatible con tool calling y disponibilidad en local. El repositorio cuenta con aproximadamente 1.489 descargas y fue actualizado en diciembre de 2026.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Lfm2MoeForCausalLM (lfm2_moe, mezcla de expertos) |
| Parámetros totales | 8.467.856.832 (8,47B) |
| Parámetros activos | no disponible |
| Longitud de contexto | 125.000 tokens (según model card; 128.000 en el badge) |
| Tipos de cuantización | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estáticas K-Quants); variantes IQ disponibles en repositorio separado i1-GGUF |
| Idiomas soportados | en, ar, zh, fr, de, ja, ko, es |
| Licencia | other |
| Formato de pesos | GGUF (generado con llama.cpp); modelo base original en formato transformers |

Notas adicionales: tamaño del repositorio 27,3 GB. Plantilla de chat ChatML (Qwen / Thinking-Ready) con soporte de `--jinja`. Configuración de muestreo por defecto: `temperature=0.2`, `top_k=80`, `repetition_penalty=1.05`. Tokens de parada/EOS: `<|im_end|>`, `<|im_start|>`.

## Arquitectura y entrenamiento

La arquitectura es `Lfm2MoeForCausalLM`, un transformer con mezcla de expertos (MoE) perteneciente a la familia LFM2.5 de LiquidAI. Se trata de un modelo derivado del modelo base `LiquidAI/LFM2.5-8B-A1B`, con linaje que incluye `LiquidAI/LFM2.5-8B-A1B-Base`. La model card no desglosa el número de expertos, los parámetros activos por token ni el mecanismo de enrutamiento, por lo que estos datos no están disponibles.

En cuanto al entrenamiento, la información disponible es muy limitada: no se especifica el número de tokens empleados, la composición del dataset, ni si se aplicaron etapas de RLHF, DPO o SFT. Tampoco se detallan innovaciones técnicas concretas más allá de la propia naturaleza MoE y la ventana de contexto extendida. La plantilla de chat soporta un modo "thinking" (compatible con etiquetas think), lo que sugiere un entrenamiento orientado a razonamiento, aunque no se aportan detalles adicionales. Las cuantizaciones GGUF incluidas en el repositorio son estáticas K-Quants generadas con llama.cpp, sin calibración adicional (a diferencia de los iQuants disponibles en el repositorio i1-GGUF).

## Capacidades

- Generación de texto conversacional con plantilla ChatML (compatible con la convención Qwen).
- Soporte de tool calling / function calling, con formato definido mediante etiquetas `<tool_call>` y bloques `<tools>` en el prompt de sistema.
- Compatibilidad con modo "thinking" a través de la plantilla (etiquetas think), sin habilitación explícita detallada.
- Capacidad multilingüe declarada para ocho idiomas: inglés, árabe, chino, francés, alemán, japonés, coreano y español.
- Ventana de contexto larga de hasta 125.000/128.000 tokens, adecuada para conversaciones multi-turno extensas y documentos largos.
- Ejecución local y en entornos de borde gracias a cuantizaciones Q4_K_M a Q8_0 en GGUF.
- Compatibilidad con múltiples runtimes: llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- No se declara soporte de visión, audio ni modalidades adicionales.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 125.000 tokens, permitiendo mantener historiales largos y documentación de referencia sin truncar.
- Asistentes locales de programación o consultas técnicas: con cuantización Q4_K_M o Q5_K_M, puede ejecutarse en hardware consumer y apoyar tareas de autocompletado o explicación de código, aunque no se declara una especialización específica ni se publican resultados de benchmarks de código.
- Despliegue en dispositivos con recursos restringidos: la variante Q4_K_M (alrededor de 5 GB en disco) permite inferencia en portátiles y equipos sin GPU dedicada de gran memoria, usando llama.cpp o Ollama.
- Procesamiento de documentos extensos: la ventana de 125.000 tokens facilita resúmenes, extracción de información y preguntas sobre documentos largos en un único contexto.
- Integración en agentes con tool calling: la plantilla admite definición de herramientas y salida estructurada `<tool_call>`, lo que permite construir flujos agenticos (por ejemplo, consulta de APIs o ejecución de funciones) en pipelines locales.
- Soporte multilingüe en entornos corporativos: la cobertura de ocho idiomas, incluido español, permite usar el modelo en atención o clasificación de contenidos en inglés, árabe, chino, francés, alemán, japonés, coreano y español mediante un único modelo.
- Prototipado y evaluación experimental en investigación: al estar disponible en GGUF y con integración en transformers, sirve para experimentar con arquitecturas MoE y técnicas de cuantización antes de optar por despliegues mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada (orientativa según cuantización, sin datos oficiales del repositorio):
  - Q8_0: aproximadamente 8-9 GB de VRAM.
  - Q6_K: aproximadamente 7 GB.
  - Q5_K_M: aproximadamente 6 GB.
  - Q4_K_M: aproximadamente 5-5,5 GB.
- GPUs recomendadas: no se especifican modelos concretos; por tamaño, una RTX 4090 (24 GB) o RTX 4080 (16 GB) permitirían ejecutar las cuantizaciones superiores; GPUs con 8-12 GB (RTX 3060 12 GB, RTX 4060 Ti 16 GB) son suficientes para Q4_K_M o Q5_K_M.
- Cabida en GPU consumer: sí, especialmente en cuantizaciones Q4_K_M y Q5_K_M; también puede ejecutarse en CPU mediante llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI, además de integrarse con transformers mediante los archivos GGUF. La plantilla de chat soporta `--jinja`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato disponible | Notas |
|---|---|---|---|---|---|
| LFM2.5-8B-A1B (este repositorio GGUF) | 8,47B (MoE) | 125.000/128.000 tokens | other | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | Multilingüe (8 idiomas), tool calling en plantilla |
| LiquidAI/LFM2.5-8B-A1B (base original) | 8,47B (MoE) | 125.000/128.000 tokens | other | transformers | Modelo fuente sin cuantizar |
| ggufvault/LFM2.5-8B-A1B-i1-GGUF | 8,47B (MoE) | 125.000/128.000 tokens | other | GGUF (IQ4_NL, IQ4_XS, IQ3_M, etc.) | Variantes iQuant calibradas |
| No disponible | — | — | — | — | No se han proporcionado comparativas con otros modelos de la misma categoría |

## Limitaciones y advertencias

- La licencia es `other`, sin detalle de los términos; es necesario revisar las condiciones del modelo base en LiquidAI/LFM2.5-8B-A1B antes de uso comercial.
- No se declaran resultados de benchmarks, por lo que el rendimiento real en tareas concretas (razonamiento, código, matemáticas) es incierto.
- El riesgo de alucinación es propio de los modelos de lenguaje generativos; no se documentan evaluaciones de fiabilidad.
- No se especifica cuántos parámetros están activos en la arquitectura MoE, lo que dificulta estimar el coste computacional real por token.
- La cifra de contexto aparece con dos valores distintos (125.000 en la model card y 128.000 en el badge); conviene verificar el límite real en el modelo base.
- Aunque se listan ocho idiomas, no se aporta información sobre la calidad por idioma ni sobre el volumen de datos de entrenamiento en cada uno.
- Las cuantizaciones son estáticas (K-Quants), sin calibración adicional; pueden presentar mayor degradación que las variantes iQuant del repositorio i1-GGUF en tareas sensibles.
- Es un repositorio de terceros (ggufvault) y no un lanzamiento oficial de LiquidAI; conviene validar integridad y procedencia de los archivos.
- No se dispone de información sobre sesgos conocidos ni sobre limitaciones específicas documentadas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/LFM2.5-8B-A1B-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-8B-A1B
- Modelo base (linaje): https://huggingface.co/LiquidAI/LFM2.5-8B-A1B-Base
- Variantes iQuant (i1-GGUF): https://huggingface.co/ggufvault/LFM2.5-8B-A1B-i1-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp

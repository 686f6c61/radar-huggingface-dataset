# ggufvault/cellgemma-e4b-GGUF

## Resumen

cellgemma-e4b-GGUF es la versión cuantizada en formato GGUF del modelo google/cellgemma-e4b, un modelo de lenguaje derivado de la familia Gemma 4 de Google (linaje google/gemma-4-E4B-it) y especializado en dominios de biología, transcriptómica de célula única y predicción de perturbaciones de expresión génica. Lo publica el usuario ggufvault, que actúa como cuantizador y no como autor del modelo original; el modelo base es de Google y la licencia declarada es Apache 2.0.

El modelo cuenta con 7.730.531.626 parámetros totales (7,73 mil millones) y una ventana de contexto de 131.072 tokens, según los metadatos de la model card. La arquitectura declarada es Gemma4ForCausalLM (variante gemma4_text) y se distribuye en cuatro cuantizaciones estáticas K-Quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M) generadas con llama.cpp, pensadas para ejecución local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

Su relevancia radica en que permite desplegar localmente un modelo de la familia Gemma 4 orientado a tareas biológicas con contexto muy largo (128K tokens), algo útil para manejar secuencias de genes o transcripciones extensas, sin depender de infraestructura en la nube. El repositorio ocupa 28,8 GB e incluye la plantilla de chat canónica de Gemma 4 lista para usar con `--jinja`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Gemma4ForCausalLM (gemma4_text) |
| Parámetros totales | 7.730.531.626 (7,73B) |
| Parámetros activos | no disponible |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantización | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estáticos); IQ4_NL, IQ4_XS, IQ3_M disponibles en repositorio separado |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (conversión con llama.cpp); librería declarada: transformers |

Datos adicionales: modelo base google/cellgemma-e4b, linaje google/gemma-4-E4B-it, plantilla de chat Gemma 4 Turn Format copiada de google/gemma-4-E4B-it, tokens de parada `<turn|>` y `<eos>`, y valores por defecto de muestreo en generation_config.json: temperature=1.0, top_p=0.95, top_k=64.

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Gemma 4 en su variante de texto (gemma4_text), implementada como Gemma4ForCausalLM con 7,73B de parámetros. No se dispone de información detallada sobre la composición del dataset de entrenamiento del modelo base, el número de tokens utilizados ni sobre si se aplicaron técnicas de ajuste como RLHF o DPO en la fase original de Google.

La parte documentada corresponde al proceso de cuantización: ggufvault ha generado los ficheros GGUF mediante K-Quants estáticos de llama.cpp, usando como corpus de calibración el denominado `bartowski_v6` (GGUFVault v6 Hybrid), una mezcla estratificada de chat multi-turno, tool calling, matemáticas con cadena de pensamiento y código. La composición concreta de ese corpus incluye `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con parámetros de calibración `--chunks 40` y `--chunk 512` (aproximadamente 20.480 tokens). Las variantes con iMatrix ponderado (IQ4_NL, IQ4_XS, IQ3_M) se publican por separado en el repositorio ggufvault/cellgemma-e4b-i1-GGUF.

## Capacidades

- Generación de texto en inglés y otros idiomas potenciales, aunque los idiomas soportados no están declarados en los metadatos.
- Tareas de dominio biológico indicadas por las etiquetas: single-cell, transcriptomics, predicción de perturbaciones y expresión génica.
- Soporte de tool calling y function calling, evidenciado por la plantilla de chat Jinja2 embebida con macros `format_parameters` y la corrección explícita de bucles de tool calling en la plantilla.
- Manejo de conversaciones mult-turno mediante el formato Gemma 4 Turn Format, con roles system, user y model.
- Contexto muy largo de 131.072 tokens, adecuado para entradas extensas como listas de genes o transcripciones.
- El modelo base pertenece a la familia Gemma 4, que incluye capacidades de razonamiento y contenido "thinking" según referencias en la plantilla, si bien no se detallan en la información disponible.
- Compatibilidad con endpoints de la plataforma (etiqueta endpoints_compatible) y con pipelines de text-generation de transformers.

## Casos de uso

- Análisis de transcriptómica de célula única: el modelo puede procesar descripciones extensas de perfiles de expresión génica y generar interpretaciones o anotaciones, aprovechando su ventana de 128K tokens para incluir múltiples genes y condiciones experimentales en un mismo prompt.
- Predicción de perturbaciones génicas: en un flujo de trabajo de investigación, se le pueden presentar los efectos observados de una perturbación y pedirle inferir respuestas de expresión génica en genes relacionados, como asistente de hipótesis.
- Atención a usuarios especializados en bioinformática: conversaciones multi-turno con contexto largo para resolución de dudas sobre pipelines de procesamiento de datos ómicos, con la ventaja de poder adjuntar fragmentos largos de documentación técnica.
- Integración como asistente en herramientas de análisis: al soportar tool calling, puede invocarse desde un agente que consulte bases de datos biológicas o ejecute scripts de análisis, devolviendo llamadas estructuradas en el formato Gemma 4.
- Generación y revisión de código para análisis de datos: la cuantización se calibró con código Python y el modelo puede asistir en la escritura de scripts de procesamiento de matrices de expresión, integrable en entornos de desarrollo local.
- Despliegue local en estaciones de trabajo de laboratorio: gracias a los GGUF Q4_K_M y Q5_K_M, se puede ejecutar en una GPU de consumo o incluso en CPU mediante Ollama o llama.cpp, sin enviar datos sensibles de investigación a servicios en la nube.
- Educación y prototipado en ciencias biológicas: uso como modelo de demostración para explorar cómo los LLM abordan la predicción de expresión génica, ejecutándolo en LM Studio o Jan sin infraestructura dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 7,73B parámetros, Q8_0 requiere aproximadamente 8-9 GB de VRAM; Q6_K en torno a 6,5-7,5 GB; Q5_K_M entre 5,5-6,5 GB; y Q4_K_M entre 4,5-5,5 GB, además del espacio del contexto KV cache, que crece con la longitud de la ventana usada (hasta 131K tokens, lo que puede añadir varios GB adicionales según la implementación).
- GPU recomendadas para mayor rendimiento: A100, H100 o L40S; para uso profesional en estaciones de trabajo, RTX 4090, RTX 4080 o RTX 3090.
- Cabe en GPU de consumo: sí, especialmente con Q4_K_M o Q5_K_M en GPUs con 8 GB o más de VRAM; con Q8_0 se recomienda 12 GB o más. También es viable en CPU (llama.cpp) con suficiente RAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI, y servidores compatibles con endpoints; también puede cargarse con transformers usando la librería indicada.
- Latencia y throughput: no disponible; no se han publicado mediciones concretas. El rendimiento dependerá de la cuantización elegida, la GPU y la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cellgemma-e4b-GGUF (este) | 7,73B | 131.072 | Biología, célula única, transcripción | Apache 2.0 | GGUF en HF (Ollama, llama.cpp, LM Studio) |
| google/cellgemma-e4b (base) | 7,73B | 131.072 (según derivado) | Biología, célula única | Apache 2.0 | Pesos originales en HF |
| google/gemma-4-E4B-it | no disponible | no disponible | Generalista, instrucciones, chat | no disponible en esta ficha | HF (linaje declarado) |
| ggufvault/cellgemma-e4b-i1-GGUF | 7,73B | 131.072 | Variante con iMatrix ponderado | Apache 2.0 | GGUF en HF |

La comparación con alternativas de la misma categoría (modelos biológicos o especializados en célula única) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se dispone de información específica sobre sesgos del modelo; al derivar de Gemma 4, puede heredar sesgos del corpus general de entrenamiento, no documentados aquí.
- Riesgo de alucinación: como cualquier LLM de 7,73B, puede producir afirmaciones biológicas incorrectas o plausibles pero no verificadas; en aplicaciones científicas se requiere validación experimental o revisión experta.
- Limitaciones de contexto o idioma: los idiomas soportados no están declarados; posible sesgo hacia inglés y rendimiento inferior en otras lenguas. El contexto de 131.072 tokens reales efectivos puede degradar la calidad en longitudes extremas.
- Restricciones de licencia: la licencia declarada es Apache 2.0, que permite uso comercial, pero al derivar de modelos de Google podría estar sujeto a condiciones adicionales de la licencia de Gemma no reflejadas en esta ficha; conviene verificar la licencia de google/cellgemma-e4b antes de uso comercial.
- Cuantizaciones agresivas (Q4_K_M) pueden introducir pérdida de precisión en tareas sensibles de razonamiento biológico; se recomienda Q6_K o Q8_0 si la VRAM lo permite.
- Repositorio de terceros: ggufvault no es el autor del modelo; la calidad de la cuantización depende de su proceso de calibración y no está respaldada por Google.
- No se han publicado benchmarks del modelo cuantizado ni del modelo base; el rendimiento real en tareas biológicas debe validarse internamente.
- La plantilla de chat y los tokens de parada son específicos de Gemma 4; usar plantillas diferentes puede degradar el funcionamiento.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/cellgemma-e4b-GGUF
- Modelo base: https://huggingface.co/google/cellgemma-e4b
- Linaje: https://huggingface.co/google/gemma-4-E4B-it
- Variante con iMatrix: https://huggingface.co/ggufvault/cellgemma-e4b-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Recursos de marca: https://huggingface.co/datasets/ggufvault/brand-assets

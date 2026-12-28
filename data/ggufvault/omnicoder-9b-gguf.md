# ggufvault/OmniCoder-9B-GGUF

## Resumen

OmniCoder-9B-GGUF es la version cuantizada en formato GGUF del modelo Tesslate/OmniCoder-9B, publicada por el repositorio ggufvault el 15 de diciembre de 2026. El modelo base es un modelo multimodal de tipo image-text-to-text con aproximadamente 9,41 mil millones de parametros (8.953.803.264 segun los metadatos del Hub), derivado de la linea Qwen/Qwen3.5-9B y afinado mediante SFT para tareas de codigo y agentes.

El repositorio ofrece cuantizaciones estaticas K-Quants (Q8_0, Q6_K, Q5_K_M y Q4_K_M) generadas con llama.cpp, junto con el proyector multimodal mmproj necesario para el procesamiento de imagenes. Esto permite ejecutar el modelo en entornos locales con Ollama, llama.cpp, LM Studio, Jan o Open WebUI sin necesidad de GPU de gama alta, algo relevante para desarrolladores que quieren un asistente de codigo con vision en su propia maquina.

La relevancia actual reside en la combinacion de tres factores: licencia Apache 2.0 (permisiva para uso comercial), soporte de tool calling mediante plantilla ChatML compatible con el formato de herramientas de Qwen, y disponibilidad en cuantizaciones de 4 a 8 bits que reducen el requisito de memoria frente a los pesos completos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal, text + vision) |
| Parametros totales | 9,41B (8.953.803.264 segun metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estaticas K-Quants); variantes iMatrix iQuants (IQ4_NL, IQ4_XS, IQ3_M) en repositorio separado |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (con mmproj para vision) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Qwen3_5ForConditionalGeneration, un transformer multimodal que procesa texto e imagenes (y, segun la plantilla Jinja embebida, tambien video). La plantilla de chat es ChatML con soporte de modo pensamiento y de llamadas a herramientas en formato `<tool_call>`, con tokens de parada `<|im_end|>` e `<|im_start|>`. El modelo base Tesslate/OmniCoder-9B se obtuvo mediante SFT sobre Qwen/Qwen3.5-9B, segun las etiquetas del repositorio.

La cuantizacion se realizo con llama.cpp usando calibracion estatica sobre el corpus `bartowski_v6` (mezcla de chat multi-turno, tool calling, razonamiento matematico y codigo), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con 40 chunks de 512 tokens (aproximadamente 20.480 tokens de calibracion). No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base ni sobre el uso de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en ingles.
- Generacion y analisis de codigo, con enfasis en tareas de programacion segun las etiquetas del modelo.
- Razonamiento matematico, con resultados reportados en AIME 2025 (ver seccion de benchmarks).
- Capacidad multimodal de vision: procesamiento de imagenes mediante el proyector mmproj y tokens especiales `<|vision_start|>`, `<|image_pad|>` y `<|vision_end|>`.
- Soporte de video en la plantilla de chat (tokens `<|video_pad|>`), aunque no se detallan capacidades especificas.
- Tool calling / function calling con formato `<tool_call>` y bloque `<tools>` en el mensaje de sistema.
- Modo pensamiento ("thinking-ready") mediante la plantilla ChatML de Qwen.
- Uso conversacional multi-turno.

## Casos de uso

- Asistente de codigo local: ejecutable con Ollama o llama.cpp en un portatil o estacion de trabajo, permite autocompletado, explicacion y refactorizacion de codigo sin enviar datos a servicios externos, gracias a las cuantizaciones Q4_K_M y Q5_K_M.
- Revision de capturas de pantalla y diagramas: el soporte de vision con mmproj permite analizar imagenes de interfaces, errores de compilacion en pantalla o diagramas de arquitectura y generar codigo asociado.
- Agentes con tool calling: la plantilla ChatML con bloque `<tools>` y `<tool_call>` facilita integrar el modelo en flujos de agentes que invocan funciones externas (APIs, busqueda, ejecucion de comandos) en pasos multiples.
- Generacion de codigo en pipelines de desarrollo: puede integrarse en scripts de CI/CD o pre-commit hooks para generar tests, documentacion o sugerencias de correccion, con la ventaja de la licencia Apache 2.0 para uso comercial.
- Educacion y resolucion de problemas matematicos: los resultados reportados en AIME 2025 sugieren utilidad en problemas de razonamiento matematico de nivel competitivo, aplicable a tutoria automatizada.
- Chat conversacional multimodal en local: despliegue en LM Studio o Open WebUI para conversaciones que combinan texto e imagenes, con la privacidad de la inferencia local.
- Prototipado rapido de aplicaciones image-text-to-text: el pipeline declarado image-text-to-text y la compatibilidad con transformers facilitan pruebas iniciales antes de pasar a pesos sin cuantizar.

## Benchmarks y rendimiento

Los unicos datos disponibles son los reportados por el modelo base Tesslate/OmniCoder-9B, copiados en la model card del repositorio GGUF:

| Benchmark | Resultado |
|---|---|
| AIME 2025 (pass@5) | 90 |
| AIME 2025 (pass@1) | 83,8 |
| AIME 2025 (pass@3) | 86,4 |
| AIME 2025 (pass rate) | 28,1 |

No se han publicado resultados de benchmarks especificos para las cuantizaciones GGUF de este repositorio (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; como referencia, un modelo de 9,41B en Q4_K_M ocupa del orden de 5-6 GB de pesos, en Q5_K_M alrededor de 6-7 GB, en Q6_K unos 7-8 GB y en Q8_0 cerca de 9-10 GB, a lo que se suma el proyector mmproj y la cache KV (sin datos oficiales del repositorio).
- GPU recomendadas: no especificadas en la informacion disponible; por tamano, modelos consumer de 8-16 GB de VRAM (gama RTX 4060 Ti, 4070, 4080, 4090) y GPUs de datacenter (A100, H100) son capaces de ejecutar las cuantizaciones.
- Cabe en GPU consumer: si, previsiblemente en las cuantizaciones Q4_K_M y Q5_K_M para GPUs de 8 GB o mas, aunque no hay confirmacion oficial en la ficha.
- Opciones de despliegue: Ollama, llama.cpp, LM Studio, Jan y Open WebUI, segun la model card; el repositorio es compatible con endpoints y la libreria transformers.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| ggufvault/OmniCoder-9B-GGUF | 9,41B | no disponible | si (mmproj) | apache-2.0 | GGUF | Cuantizaciones Q8_0 a Q4_K_M |
| Tesslate/OmniCoder-9B | 9,41B | no disponible | si | apache-2.0 | safetensors (presumible) | Modelo base sin cuantizar |
| Qwen/Qwen3.5-9B | no disponible | no disponible | no disponible | no disponible | no disponible | Linea upstream citada en la model card |

No se dispone de datos suficientes para comparar rendimiento numerico con alternativas de la misma categoria (benchmarks equivalentes, contexto, disponibilidad); la model card solo referencia los modelos de la propia linea.

## Limitaciones y advertencias

- Idioma: el modelo declara unicamente ingles; el rendimiento en castellano u otros idiomas no esta documentado.
- Longitud de contexto: no se especifica en la informacion disponible, por lo que no debe asumirse una ventana amplia en produccion sin verificacion.
- Alucinacion: como la mayoria de modelos de lenguaje, puede generar codigo o respuestas plausibles pero incorrectas; no hay datos de evaluacion especificos para las cuantizaciones.
- Impacto de la cuantizacion: las versiones Q4_K_M y Q5_K_M introducen perdida de precision frente a los pesos originales; no se han publicado benchmarks que cuantifiquen esa degradacion.
- Mode: los benchmarks AIME 2025 corresponden al modelo base Tesslate/OmniCoder-9B, no a las cuantizaciones GGUF de este repositorio.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero conviene verificar las condiciones de la licencia del modelo base Tesslate/OmniCoder-9B y de Qwen3.5-9B, no detalladas en la ficha.
- Vision y video: aunque la plantilla Jinja contempla imagenes y video, no se documentan capacidades ni limites concretos (resolucion, numero de imagenes, ventanas de video).
- Produccion: no hay informacion sobre latencia, throughput ni estabilidad en despliegues concurrentes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/OmniCoder-9B-GGUF
- Modelo base: https://huggingface.co/Tesslate/OmniCoder-9B
- Linea upstream citada: https://huggingface.co/Qwen/Qwen3.5-9B
- Variante iMatrix iQuants: https://huggingface.co/ggufvault/OmniCoder-9B-i1-GGUF
- Perfil del autor de la cuantizacion: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Activos de marca del autor: https://huggingface.co/datasets/ggufvault/brand-assets

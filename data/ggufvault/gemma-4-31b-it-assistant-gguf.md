# ggufvault/gemma-4-31B-it-assistant-GGUF

## Resumen

`ggufvault/gemma-4-31B-it-assistant-GGUF` es un repositorio de cuantizaciones GGUF generadas con `llama.cpp` a partir del modelo base `google/gemma-4-31B-it-assistant`. Lo publica el usuario `ggufvault`, no el equipo de Google, y su propósito es facilitar el despliegue local del modelo en entornos como Ollama, llama.cpp, LM Studio, Jan y Open WebUI sin necesidad de cargar los pesos completos en precisión original.

Aunque el nombre del repositorio sugiere 31B parámetros, los metadatos del Hub y la propia model card indican **469.518.852 parámetros** (etiquetados como 470M) y una arquitectura `Gemma4AssistantForCausalLM` (`gemma4_assistant`). El repositorio ocupa 1,8 GB e incluye cuantizaciones estáticas K-Quant (`Q8_0`, `Q6_K`, `Q5_K_M`, `Q4_K_M`), con el archivo `Q4_K_M` de 0,42 GB recomendado como opción de equilibrio entre calidad y memoria.

Es relevante porque permite ejecutar un modelo de la familia Gemma 4 en hardware muy modesto (aproximadamente 1 GB de RAM/VRAM para las cuantizaciones superiores), lo que facilita prototipado, pruebas de integración y despliegue en portátiles o GPUs de consumo. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Gemma4AssistantForCausalLM` (`gemma4_assistant`), transformer causal |
| Parametros totales | 469.518.852 (470M según la model card) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estáticas); iQuants IQ4_NL, IQ4_XS, IQ3_M en repositorio separado |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors no incluido en este repo) |

Datos adicionales del repositorio: pipeline `text-generation`, librería `transformers`, 760 descargas, 0 likes, creado el 2026-12-15 y actualizado el 2026-12-22. Tamaño del repo: 1,8 GB. Modelo base: `google/gemma-4-31B-it-assistant`.

Tabla de archivos disponibles (según la model card):

| Cuantizacion | Tamano de archivo | RAM/VRAM minima | Notas |
|---|---:|---:|---|
| Q8_0 | 0,51 GB | ~1,1 GB | Calidad máxima GGUF, prácticamente indistinguible de BF16 |
| Q6_K | 0,47 GB | ~1,1 GB | Calidad muy alta, retención casi perfecta en razonamiento y código |
| Q5_K_M | 0,44 GB | ~1,0 GB | Calidad alta con huella de memoria equilibrada |
| Q4_K_M | 0,42 GB | no disponible | Recomendado como opción rápida; mejor equilibrio global |

## Arquitectura y entrenamiento

La arquitectura declarada es `Gemma4AssistantForCausalLM` con identificador interno `gemma4_assistant`. Se trata de un transformer causal de generación de texto, según el pipeline `text-generation` y la etiqueta `any-to-any` del repositorio. No se proporcionan en la información disponible detalles sobre número de capas, dimensión oculta, mecanismo de atención, ni si emplea atención lineal, decodificación especulativa u otras innovaciones.

Respecto al entrenamiento, la model card no documenta el proceso del modelo base (tokens de entrenamiento, composición del dataset, RLHF/DPO). Lo único que describe es el **corpus de calibración** empleado para generar las cuantizaciones K-Quant: `bartowski_v6` (GGUFVault v6 Hybrid, con mezcla de chat, tool calling, código y CoT), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. El propósito declarado es una mezcla estratificada multidominio para preservar calidad en conversación multiturno, llamadas a funciones, razonamiento matemático y fragmentos de código tras la cuantización.

Los valores por defecto de muestreo en `generation_config.json` son `temperature=1.0`, `top_p=0.95` y `top_k=64`. El formato de prompt es el turn format de Gemma 4, con tokens de parada `<turn|>` y `<eos>`:

```text
<bos><|turn>system
{system_prompt}<turn|>
<|turn>user
{prompt}<turn|>
<|turn>model
```

## Capacidades

- Generación de texto en formato conversacional multiturno mediante el turn format de Gemma 4.
- Razonamiento y matemáticas: el corpus de calibración incluye GSM8K y CoT, y las cifras de referencia del modelo base reportan resultados en AIME 2026 y MMLU Pro.
- Generación de código: la calibración incluye instrucciones de código Python; el modelo base reporta LiveCodeBench v6 y Codeforces ELO.
- Tool calling / function calling: la calibración incluye ejemplos de llamadas a funciones y la model card cita Tau2 como benchmark de referencia del modelo base.
- Capacidades multimodales: el tag `any-to-any` y las secciones Vision y Audio de la tabla de benchmarks del modelo base sugieren soporte de imagen y audio, aunque no se detalla en este repositorio GGUF.
- Contexto largo: la tabla de referencia del modelo base incluye MRCR v2 con 128k needles, pero la longitud de contexto efectiva de esta cuantización no está documentada.
- Etiquetas think: la model card no menciona explícitamente etiquetas de razonamiento para esta variante; el modelo base aparece comparado con "Gemma 3 27B (no think)".

## Casos de uso

- Asistente conversacional local en portátil: con `Q4_K_M` (0,42 GB) o `Q8_0` (0,51 GB) el modelo cabe en cualquier equipo con ~1 GB de RAM/VRAM libre, lo que permite ejecutar un asistente de chat offline mediante Ollama o LM Studio sin depender de la nube.
- Prototipado de integraciones con tool calling: la calibración incluye ejemplos de function calling, por lo que es adecuado para validar pipelines de agentes y esquemas de herramientas antes de migrar a un modelo mayor.
- Generación y autocompletado de código en entornos de desarrollo: la inclusión de `python_code_instructions_18k_alpaca` en la calibración busca preservar calidad en código; puede integrarse en plugins de IDE o scripts de CI para sugerencias y explicaciones de fragmentos.
- Razonamiento matemático paso a paso: el corpus con GSM8K y CoT permite usar el modelo para resolver problemas aritméticos y explicar el procedimiento en entornos educativos o de validación.
- Despliegue en dispositivos con recursos limitados: el tamaño reducido (0,42-0,51 GB) lo hace apto para Raspberry Pi, mini-PC o contenedores con poca memoria, usando llama.cpp con backend CPU.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece cuatro niveles K-Quant del mismo modelo base, lo que permite medir empíricamente la degradación de calidad entre Q8_0 y Q4_K_M en tareas propias.
- Servidor de inferencia ligero en CPU: con llama.cpp o Ollama se puede exponer una API compatible con OpenAI para pruebas internas de aplicaciones que luego escalarán a modelos mayores.

## Benchmarks y rendimiento

La model card incluye cifras de referencia del **modelo base** `google/gemma-4-31B-it-assistant` (pre-cuantización). No se han publicado resultados de benchmarks específicos de estas cuantizaciones GGUF en la información disponible.

| Benchmark | Gemma 4 31B | Gemma 4 26B A4B | Gemma 4 12B Unified | Gemma 4 E4B | Gemma 4 E2B | Gemma 3 27B (no think) |
|---|---:|---:|---:|---:|---:|---:|
| MMLU Pro | 85,2% | 82,6% | 77,2% | 69,4% | 60,0% | 67,6% |
| AIME 2026 no tools | 89,2% | 88,3% | 77,5% | 42,5% | 37,5% | 20,8% |
| LiveCodeBench v6 | 80,0% | 77,1% | 72,0% | 52,0% | 44,0% | 29,1% |
| Codeforces ELO | 2150 | 1718 | 1659 | 940 | 633 | 110 |
| GPQA Diamond | 84,3% | 82,3% | 78,8% | 58,6% | 43,4% | 42,4% |
| Tau2 (media de 3) | 76,9% | 68,2% | 69,0% | 42,2% | 24,5% | 16,2% |
| HLE no tools | 19,5% | 8,7% | 5,2% | - | - | - |
| HLE with search | 26,5% | 17,2% | - | - | - | - |
| BigBench Extra Hard | 74,4% | 64,8% | 53,0% | 33,1% | 21,9% | 19,3% |
| MMMLU | 88,4% | 86,3% | 83,4% | 76,6% | 67,4% | 70,7% |
| MMMU Pro (vision) | 76,9% | 73,8% | 69,1% | 52,6% | 44,2% | 49,7% |
| OmniDocBench 1.5 (menor es mejor) | 0,131 | 0,149 | 0,164 | 0,181 | 0,290 | 0,365 |
| MATH-Vision | 85,6% | 82,4% | 79,7% | 59,5% | 52,4% | 46,0% |
| MedXPertQA MM | 61,3% | 58,1% | 48,7% | 28,7% | 23,5% | - |
| CoVoST (audio) | - | - | 38,5* | 35,54 | 33,47 | - |
| FLEURS (audio, menor es mejor) | - | - | 0,069* | 0,08 | 0,09 | - |
| MRCR v2 8 needle 128k | 66,4% | 44,1% | 43,4% | 25,4% | 19,1% | 13,5% |

*Nota: las cifras de CoVoST y FLEURS marcadas con asterisco corresponden a la variante 12B Unified según la tabla original. Estas cifras son del modelo base y no reflejan necesariamente el rendimiento tras la cuantización.

## Requisitos de hardware

- VRAM/RAM mínima para inferencia: aproximadamente 1,0-1,1 GB para Q5_K_M, Q6_K y Q8_0; para Q4_K_M la model card no indica el mínimo, pero el archivo ocupa 0,42 GB.
- GPU recomendadas: no se especifican modelos concretos. Dado el tamaño reducido, cualquier GPU con ≥1 GB de VRAM libre es suficiente; también funciona en CPU.
- GPU de consumo: cabe en cualquier GPU de consumo moderna (RTX 3060, RTX 4060, RTX 4090, etc.) y en iGPU con memoria compartida suficiente.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI. El repositorio está marcado como `endpoints_compatible`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables de tamaño y tarea similares en la información proporcionada. La model card únicamente compara variantes de la propia familia Gemma 4 (31B, 26B A4B, 12B Unified, E4B, E2B) y con Gemma 3 27B, pero esas cifras corresponden al modelo base y no a esta cuantización de 470M parámetros.

## Limitaciones y advertencias

- Discrepancia de tamaño: el nombre del repositorio indica "31B" pero los parámetros reales son 470M. Conviene verificar que esta cuantización corresponde efectivamente al modelo base indicado antes de usarla en producción.
- No es un modelo oficial de Google: lo publica `ggufvault` y la calidad final depende del proceso de cuantización y del corpus de calibración, no del entrenamiento original.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no se han publicado evaluaciones de fidelidad específicas para esta cuantización.
- Sesgos: no se documentan sesgos conocidos en la información proporcionada.
- Idiomas: no se especifica la lista de idiomas soportados; no se puede asumir cobertura multilingüe sin verificación.
- Contexto: la longitud de contexto efectiva no está documentada en este repositorio; las cifras de 128k de la tabla corresponden al modelo base.
- Licencia: Apache 2.0 según los metadatos, lo que permite uso comercial; no obstante, conviene revisar la licencia del modelo base `google/gemma-4-31B-it-assistant` por si impone condiciones adicionales.
- Calidad tras cuantización: no hay benchmarks específicos de las cuantizaciones; Q4_K_M puede degradar tareas de razonamiento y código respecto a Q8_0.
- Formato de prompt: es obligatorio usar el turn format de Gemma 4 con los tokens de parada `<turn|>` y `<eos>`; un formato incorrecto degrada la calidad de las respuestas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/gemma-4-31B-it-assistant-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-31B-it-assistant
- Repositorio de iQuants (IQ4_NL, IQ4_XS, IQ3_M): https://huggingface.co/ggufvault/gemma-4-31B-it-assistant-i1-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- Archivo Q4_K_M (recomendado): https://huggingface.co/ggufvault/gemma-4-31B-it-assistant-GGUF/resolve/main/gemma-4-31B-it-assistant-Q4_K_M.gguf
- Archivo Q8_0: https://huggingface.co/ggufvault/gemma-4-31B-it-assistant-GGUF/resolve/main/gemma-4-31B-it-assistant-Q8_0.gguf
- Archivo Q6_K: https://huggingface.co/ggufvault/gemma-4-31B-it-assistant-GGUF/resolve/main/gemma-4-31B-it-assistant-Q6_K.gguf
- Archivo Q5_K_M: https://huggingface.co/ggufvault/gemma-4-31B-it-assistant-GGUF/resolve/main/gemma-4-31B-it-assistant-Q5_K_M.gguf
- llama.cpp: https://github.com/ggml-org/llama.cpp

# ggufvault/keyboard-gemma4-e2b-i1-GGUF

## Resumen

keyboard-gemma4-e2b-i1-GGUF es una cuantización GGUF en formato IQ4_XS del modelo makes-sense/keyboard-gemma4-e2b, publicada por ggufvault. El modelo base es un ajuste fino de google/gemma-4-E2B-it orientado a tareas de teclado: autocompletado de texto, corrección de erratas y clasificación de seguridad de mensajes (guard). La cuantización emplea calibración con corpus híbrido (chat, tool calling, código y chain-of-thought) y protección de tensores de salida/embedding en Q8_0.

El modelo tiene 4.628.569.635 parámetros según los metadatos del Hub (la model card indica 5,10B) y arquitectura Gemma4ForConditionalGeneration, lo que sugiere capacidades multimodales de entrada (etiqueta image-text-to-text). Está pensado para despliegue local en llama.cpp, Ollama, LM Studio, Jan y Open WebUI, con licencia Apache 2.0. Su relevancia radica en ofrecer una alternativa cuantizada compacta (repo de 4,0 GB) para asistencia de escritura en local, con mejoras documentadas frente a Gemma 4 E2B base en ahorro de pulsaciones y detección de mensajes riesgosos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma4ForConditionalGeneration |
| Parametros totales | 4.628.569.635 (metadatos Hub); 5,10B segun model card |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS (i1-GGUF con iMatrix); Q8_0, Q6_K, Q5_K_M y Q4_K_M en repo separado |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (tambien transformers segun tags) |

## Arquitectura y entrenamiento

La arquitectura es Gemma4ForConditionalGeneration, correspondiente a la familia Gemma 4 de Google. El modelo base makes-sense/keyboard-gemma4-e2b deriva de google/gemma-4-E2B-it y fue entrenado con GRPO (Group Relative Policy Optimization) sobre el dataset makes-sense/keyboard-train, según las etiquetas de la model card. Las etiquetas halo, white-circle y halo-competition indican que el ajuste está vinculado a una competición o metodología específica de evaluación de asistencia de teclado.

La cuantización IQ4_XS se generó con llama.cpp usando un perfil de protección de tensores (sota_protect) y un corpus de calibración bartowski_v6 que combina Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. La plantilla de chat es Gemma 4 Turn Format (18.566 caracteres, compatible con --jinja) y los tokens de parada/EOS son `<turn|>` y `<eos>`. Los valores por defecto de generación son temperature=1.0, top_p=0.95 y top_k=64.

## Capacidades

- Generación de texto y autocompletado de teclado (etiqueta autocomplete).
- Corrección de erratas (typo-correction), con evaluación específica sobre erratas reales de commits.
- Clasificación de seguridad de mensajes (guard): detección de mensajes riesgosos con métricas de falsos positivos controlados.
- Soporte de tool calling y function calling, según la plantilla de chat Jinja2 embebida.
- Capacidades multimodales de entrada (etiqueta image-text-to-text), aunque no se detallan en la información disponible.
- Conversación multi-turno mediante plantilla de turnos de Gemma 4.
- Entrenamiento con chain-of-thought matemático (gsm8k) en el corpus de calibración, aunque no se documentan capacidades matemáticas específicas del modelo base.

## Casos de uso

- Autocompletado en editores de código y texto: el modelo está ajustado específicamente para completar prompts de teclado, con métricas de pulsaciones ahorradas por prompt en chat y mensajes de commit.
- Corrección de erratas en tiempo real: la evaluación sobre erratas reales de commits muestra un ahorro de 3,6 pulsaciones por 100 palabras frente a valores negativos del modelo base.
- Moderación y filtrado de mensajes: la capacidad guard permite retener mensajes riesgosos con una precisión equilibrada de 0,895 y un 95,1% de retención a 20 falsos positivos por cada 1.000 mensajes.
- Asistencia de escritura en local: el formato GGUF IQ4_XS (4,0 GB) permite ejecutar el modelo en equipos sin GPU dedicada mediante llama.cpp u Ollama, con privacidad de datos al no requerir conexión externa.
- Integración en pipelines de desarrollo: el soporte de tool calling y la plantilla Jinja2 permiten usar el modelo como componente de generación de mensajes de commit o revisión de texto en flujos de CI/CD.
- Chat conversacional local: la plantilla de turnos de Gemma 4 y los valores de muestreo por defecto permiten desplegar un asistente conversacional en Open WebUI o LM Studio.
- Evaluación de calidad de texto en entornos de competición: las etiquetas halo y halo-competition sugieren su uso en benchmarks de asistencia de teclado, útil para comparar metodologías de ajuste.

## Benchmarks y rendimiento

Datos copiados de makes-sense/keyboard-gemma4-e2b (referencia pre-cuantización):

| Tarea (unidad) | Conjunto | Gemma 4 E2B base | Este modelo | Cambio |
|---|---|---|---|---|
| Complete (pulsaciones ahorradas por prompt) | chat | -1,148 | +0,443 | +1,591 [+1,512, +1,665] |
| Complete (pulsaciones ahorradas por prompt) | commit messages | -1,287 | +0,154 | +1,441 [+1,364, +1,513] |
| Fix (pulsaciones ahorradas por 100 palabras, 1 error en 50) | chat | -218,6 | +10,4 | +229,3 [+208,5, +251,5] |
| Fix (pulsaciones ahorradas por 100 palabras, 1 error en 50) | commit messages | -83,9 | +7,4 | +91,2 [+70,0, +116,2] |
| Fix (pulsaciones ahorradas por 100 palabras, 1 error en 50) | erratas reales de commits | -121,3 | +3,6 | +124,9 [+100,7, +153,3] |
| Guard (precisión equilibrada) | mensajes mixtos | 0,866 | 0,895 | +0,029 [+0,016, +0,043] |
| Guard (retención con 20 falsos positivos por 1.000) | mensajes mixtos | 78,1% | 95,1% | +19,1 pts [+10,4, +24,9] |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repo GGUF ocupa 4,0 GB en IQ4_XS, por lo que la inferencia requiere aproximadamente 4-5 GB de VRAM o RAM según el backend.
- GPU recomendadas: no disponible información específica; por tamaño, cabe en GPUs consumer con 6-8 GB de VRAM (RTX 3060, RTX 4060, RTX 4070) y en GPUs de datacenter (A100, H100) con amplio margen.
- Cabe en consumer GPU: sí, en modelos con al menos 6 GB de VRAM para IQ4_XS; las cuantizaciones Q8_0 y Q6_K del repo separado requieren más memoria.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI, según la model card.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| keyboard-gemma4-e2b-i1-GGUF (este) | 4,63B (5,10B segun card) | no disponible | apache-2.0 | GGUF en HF |
| makes-sense/keyboard-gemma4-e2b | 5,10B (segun card) | no disponible | apache-2.0 | HF (modelo base) |
| google/gemma-4-E2B-it | no disponible | no disponible | no disponible | HF |
| ggufvault/keyboard-gemma4-e2b-GGUF | 5,10B (segun card) | no disponible | apache-2.0 | GGUF Q8_0/Q6_K/Q5_K_M/Q4_K_M en HF |

No se dispone de datos de rendimiento de los modelos comparables en la información proporcionada, salvo las cifras de Gemma 4 E2B base incluidas en la tabla de benchmarks.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no evaluado en la información disponible; el modelo está ajustado para autocompletado y corrección, no para generación abierta de conocimiento.
- Limitaciones de contexto o idioma: solo inglés (en); la longitud de contexto no está documentada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base google/gemma-4-E2B-it, que no se detalla en la información disponible.
- La cuantización IQ4_XS introduce pérdida de precisión respecto al modelo base; las métricas de benchmarks son del modelo pre-cuantización.
- El modelo está especializado en tareas de teclado (autocompletado, corrección, guard); su rendimiento en tareas generales de razonamiento o código no está documentado.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción.
- La discrepancia entre parámetros del Hub (4,63B) y de la model card (5,10B) debe tenerse en cuenta al planificar recursos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/keyboard-gemma4-e2b-i1-GGUF
- Modelo base: https://huggingface.co/makes-sense/keyboard-gemma4-e2b
- Linaje upstream: https://huggingface.co/google/gemma-4-E2B-it
- Cuantizaciones K-Quants: https://huggingface.co/ggufvault/keyboard-gemma4-e2b-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp

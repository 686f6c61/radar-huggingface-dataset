# ggufvault/Phi-4-mini-reasoning-GGUF

## Resumen

Phi-4-mini-reasoning-GGUF es la versión cuantizada en formato GGUF del modelo microsoft/Phi-4-mini-reasoning, publicada por el usuario ggufvault. Se trata de un modelo de lenguaje de 3.836.021.856 parámetros (aproximadamente 3,84B) orientado a generación de texto con capacidades destacadas de razonamiento matemático y generación de código, derivado de la familia Phi-4 de Microsoft.

El repositorio ofrece conversiones estáticas K-Quant realizadas con llama.cpp en cuatro niveles de cuantización (Q8_0, Q6_K, Q5_K_M y Q4_K_M), pensadas para despliegue local en herramientas como llama.cpp, Ollama, LM Studio, Jan y Open WebUI. El modelo soporta una ventana de contexto de 131.072 tokens y se distribuye bajo licencia MIT.

Su relevancia radica en que permite ejecutar un modelo de razonamiento de casi 4B parámetros en hardware de consumo, manteniendo un equilibrio entre calidad y huella de memoria (desde ~3,2 GB de VRAM/RAM para Q4_K_M hasta ~5,0 GB para Q8_0), lo que facilita su integración en flujos de trabajo locales sin depender de infraestructura en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Phi3ForCausalLM (transformer decoder-only) |
| Parametros totales | 3.836.021.856 (~3,84B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quant estáticas) |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (también disponible el modelo base en safetensors vía microsoft/Phi-4-mini-reasoning) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Phi3ForCausalLM, un transformer decoder-only de 3,84B parámetros con ventana de contexto de 131.072 tokens. La versión aquí descrita es una conversión cuantizada del checkpoint original microsoft/Phi-4-mini-reasoning, realizada mediante llama.cpp con cuantizaciones estáticas K-Quant.

La calibración de las cuantizaciones se realizó con el corpus "bartowski_v6" (GGUFVault v6 Hybrid), compuesto por una mezcla estratificada multidominio que combina Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. Esta composición busca preservar la calidad en conversación multi-turno, llamada a funciones/herramientas, razonamiento matemático encadenado y fragmentos de código. No se dispone de información sobre el proceso de entrenamiento original del modelo base (número de tokens, composición del dataset, RLHF/DPO) en la información proporcionada.

## Capacidades

- Generación de texto conversacional con plantilla de chat Phi (roles system, user, assistant).
- Razonamiento matemático, evidenciado por la inclusión de gsm8k en el corpus de calibración y la etiqueta "math".
- Generación de código, con instrucciones de Python incluidas en la calibración y la etiqueta "code".
- Soporte de plantilla de chat con bloque de herramientas (`<|tool|>...<|/tool|>`), lo que indica capacidad de tool calling / function calling.
- Modo conversacional multi-turno con tokens de parada `<|end|>` y `<|endoftext|>`.
- Capacidad de razonamiento encadenado (chain-of-thought), según la composición del corpus de calibración.
- Capacidades multilingües limitadas al inglés (etiqueta de idioma "en").
- Compatibilidad con endpoints y despliegue local mediante llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

## Casos de uso

- Razonamiento matemático asistido: el modelo puede resolver problemas paso a paso gracias a su entrenamiento orientado a chain-of-thought y su contexto de 131.072 tokens, útil para tutores educativos o verificación de cálculos.
- Generación de código en entornos locales: puede integrarse en editores o pipelines de desarrollo para autocompletar y explicar fragmentos de Python y otros lenguajes, ejecutándose en una GPU de consumo con Q4_K_M.
- Asistente conversacional de escritorio: mediante Ollama o LM Studio, el modelo ofrece chat multi-turno con plantilla Phi y tool calling, adecuado para asistentes personales sin conexión.
- Automatización con llamada a herramientas: el soporte de bloques `<|tool|>` permite construir agentes que invocan funciones externas (APIs, calculadoras, consultas) en flujos de razonamiento multi-paso.
- Procesamiento de documentos largos: la ventana de 131.072 tokens permite resumir o responder preguntas sobre documentos extensos en local, siempre que el hardware soporte el contexto completo.
- Prototipado de agentes de razonamiento: investigadores pueden evaluar comportamientos de chain-of-thought y tool calling en un modelo pequeño (3,84B) antes de escalar a modelos mayores.
- Despliegue en entornos con recursos limitados: con Q4_K_M (~3,2 GB de VRAM/RAM) puede ejecutarse en portátiles y estaciones de trabajo sin GPU dedicada de gama alta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM mínima estimada según cuantización: Q8_0 ~5,0 GB; Q6_K ~4,0 GB; Q5_K_M ~3,7 GB; Q4_K_M ~3,2 GB.
- GPU recomendadas: no se especifican modelos concretos en la información; por el tamaño, cabe en GPUs de consumo como RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090, así como en A100/H100 para despliegues de mayor escala.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 4-5 GB de VRAM libre (por ejemplo, RTX 3050 8 GB, RTX 3060, RTX 4060) usando Q4_K_M o Q5_K_M.
- Opciones de despliegue: llama.cpp (`llama serve -hf ggufvault/Phi-4-mini-reasoning-GGUF:Q4_K_M -ngl 99 -fa auto --jinja`), Ollama, LM Studio, Jan, Open WebUI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Phi-4-mini-reasoning-GGUF (este) | 3,84B | 131.072 | MIT | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | Cuantización de microsoft/Phi-4-mini-reasoning, orientado a razonamiento y código |
| microsoft/Phi-4-mini-reasoning | 3,84B | 131.072 | MIT | safetensors | Modelo base original; requiere mayor VRAM (BF16) |
| Phi-4-mini-reasoning-i1-GGUF (ggufvault) | 3,84B | 131.072 | MIT | GGUF (IQ4_NL, IQ4_XS, IQ3_M, etc.) | Variante con iQuants ponderadas, disponible en otro repositorio del mismo autor |
| Otros modelos de ~4B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al ser un modelo entrenado principalmente en inglés, puede presentar sesgos culturales y lingüísticos propios de ese dominio.
- Riesgo de alucinación: como todo modelo de lenguaje, puede generar contenido plausible pero incorrecto, especialmente en razonamiento matemático o código sin verificación.
- Limitaciones de contexto o idioma: el soporte multilingüe se limita al inglés (etiqueta "en"); el rendimiento en castellano u otros idiomas no está garantizado. El contexto máximo de 131.072 tokens puede degradar la calidad en usos muy extensos y exige hardware suficiente.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial, con la obligación de incluir el aviso de copyright y la licencia.
- Caveats para producción: las cuantizaciones K-Quant introducen pérdida de precisión respecto al modelo BF16 original; Q4_K_M es la opción más ligera y puede afectar a tareas de razonamiento sensible. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria publicada. La plantilla de chat debe aplicarse correctamente (formato Phi con `--jinja` en llama.cpp) para obtener resultados coherentes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Phi-4-mini-reasoning-GGUF
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-reasoning
- Variante iQuants del mismo autor: https://huggingface.co/ggufvault/Phi-4-mini-reasoning-i1-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp

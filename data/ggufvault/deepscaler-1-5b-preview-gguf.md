# ggufvault/DeepScaleR-1.5B-Preview-GGUF

## Resumen

DeepScaleR-1.5B-Preview es un modelo de lenguaje especializado en razonamiento matemático, desarrollado por Agentica en colaboración con el equipo AI-MO, y derivado mediante entrenamiento con refuerzo a partir de DeepSeek-R1-Distill-Qwen-1.5B. La ficha que nos ocupa corresponde a la redistribución en formato GGUF realizada por el usuario ggufvault, que empaqueta los pesos originales en cuantizaciones estáticas Q8_0, Q6_K, Q5_K_M y Q4_K_M listas para su uso con llama.cpp, Ollama, LM Studio, Jan y Open WebUI. El modelo base cuenta con 1,78 mil millones de parámetros y una arquitectura transformer Qwen2ForCausalLM con una ventana de contexto declarada de 131.072 tokens.

El problema que resuelve es la obtención de razonamiento matemático de alto nivel en un modelo de menos de 2.000 millones de parámetros, un tamaño que puede ejecutarse en GPU de consumo. Según las cifras publicadas por el autor original, el modelo alcanza un 43,1 % en AIME 2024 y un 87,8 % en MATH 500, superando a modelos de 7.000 millones de parámetros como Qwen-2.5-7B-Instruct o Eurus-2-7B-PRIME. Su relevancia actual radica en que demuestra que el entrenamiento con refuerzo de largo horizonte sobre un modelo pequeño puede reducir drásticamente el coste de despliegue de sistemas de resolución de problemas matemáticos.

Los datos que siguen corresponden a la información disponible en la ficha de Hugging Face y en la model card del repositorio GGUF; cuando un dato no consta, se indica explícitamente como no disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Qwen2ForCausalLM (Qwen2ForCausalLM según la model card; hoja de dependencias de transformers) |
| Parámetros totales | 1.777.088.000 (1,78 B) según metadatos del Hub |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantización | Q8_0, Q6_K, Q5_K_M, Q4_K_M (edición estática); variantes iQuant IQ4_NL, IQ4_XS, IQ3_M disponibles en repositorio separado |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (cuantizado); modelo original en safetensors según el repo base |
| Abreviatura de etiquetado / pipeline | text-generation |
| Plantilla de chat | ChatML / Qwen (compatible con modo thinking y con --jinja) |
| Token EOS / stop | `<|im_end|>`, `<|im_start|>` |
| Sampling por defecto | temperature=0.6, top_p=0.95 |
| Modelo base | agentica-org/DeepScaleR-1.5B-Preview (linaje: deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B) |
| Tamaño del repositorio | 6,2 GB |
| Creado / actualizado | 2026-12-22 / 2026-12-29 |
| Descargas | 4.106 |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de la familia Qwen2 (Qwen2ForCausalLM), con 1,78 mil millones de parámetros y sin mecanismos MoE. La ventana de contexto se declara en 131.072 tokens, lo que supone una ventana muy amplia para su tamaño. El autor del modelo base parte de DeepSeek-R1-Distill-Qwen-1.5B y aplica un entrenamiento con refuerzo de horizonte largo para mejorar la resolución de problemas matemáticos; la model card recoge los conjuntos de datos referenciados en los metadatos: AI-MO/NuminaMath-CoT, KbsdJames/Omni-MATH, RUC-AIBOX/STILL-3-Preview-RL-Data y hendrycks/competition_math.

No se especifican en la información disponible el número exacto de tokens de entrenamiento, la composición detallada del dataset ni si se aplicó RLHF o DPO, aunque la naturaleza de los entrenamientos de refuerzo de R1-Distill y la descripción de DeepScaleR apuntan a un flujo de refuerzo sobre el modelo destilado. La cuantización estática se realizó con llama.cpp y la calibración se realizó sobre un corpus mixto denominado `bartowski_v6` que combina Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca, con el objetivo de mantener el rendimiento en chat multi-turno, tool calling, razonamiento matemático y código.

## Capacidades

- Generación de texto en inglés y razonamiento matemático estrecho y extenso (resolución de problemas de competición, demostraciones, álgebra, geometría, cálculo).
- Modo de razonamiento extendido con etiquetas think, heredado de la plantilla de DeepSeek-R1-Distill-Qwen, que permite exponer o no la cadena de pensamiento.
- Soporte de tool calling / function calling mediante la plantilla ChatML y la sección `<tools>` de la plantilla Jinja.
- Capacidad de agentes de múltiples pasos orientados a matemáticas y uso de herramientas de cálculo.
- Generación de código y resolución de problemas algorítmicos (se ha calibrado con un corpus de código).
- Conversación multi-turno con contexto de 131.072 tokens.
- Capacidades multilingües limitadas al inglés según los metadatos.
- No se ha declarado visión, audio ni otras modalidades.

## Casos de uso

- Resolución automática de exámenes y problemas de competición matemática: con un 43,1 % en AIME 2024 y un 87,8 % en MATH 500 el modelo es adecuado para generar soluciones paso a paso en plataformas educativas y herramientas de evaluación, y su cuantización Q4_K_M permite ejecutarlo en GPU de consumo para procesar lotes de enunciados.
- Tutoría matemática interactiva: el modelo admite conversación multi-turno y etiquetas think, por lo que puede mostrar el razonamiento al estudiante y corregir errores en la resolución, dentro de los 131.072 tokens de contexto disponibles.
- Integración como herramienta de cálculo dentro de pipelines de CI/CD: gracias al soporte de function calling puede recibir herramientas externas (calculadora simbólica, motor de álgebra) y usarlas para verificar resultados antes de emitir la respuesta.
- Asistente de aprendizaje automático para investigación: el razonamiento matemático y el soporte de código son útiles para explicar derivaciones, comprobar identidades y generar fragmentos de código de análisis.
- Generación de soluciones de problemas de matemáticas en entornos sin conexión: las cuantizaciones GGUF permiten desplegar el modelo en portátiles o estaciones de trabajo con Ollama, LM Studio o llama.cpp, sin depender de servicios en la nube, lo que encaja con requisitos de privacidad o soberanía de datos.
- Componente de una arquitectura híbrida de razonamiento: con 1,78 B de parámetros puede usarse como "modelo de matemáticas" que resuelve y valida pasos generados por un modelo mayor, reduciendo coste y latencia en tareas de verificación dentro de pipelines de agentes.
- Benchmarking y experimentación de cuantizaciones: el repositorio de GGUFVAULT, con sus distintas series y su corpus de calibración documentado, sirve para estudiar la degradación de precisión al cuantizar modelos pequeños de razonamiento en Q8_0 → Q4_K_M.
- Creación de aplicaciones educativas empaquetadas: las cuantizaciones Q4_K_M y Q5_K_M caben en memorias gráficas de consumo, permitiendo distribuir una app local de resolución de problemas sin servidor.

## Benchmarks y rendimiento

Los datos publicados del modelo base (antes de la cuantización) son los siguientes:

| Modelo | AIME 2024 | MATH 500 | AMC 2023 | Minerva Math | OlympiadBench | Media |
|---|---|---|---|---|---|---|
| Qwen-2.5-7B-Instruct | 13,3 | 79,8 | 50,6 | 34,6 | 40,7 | 43,8 |
| rStar-Math-7B | 26,7 | 78,4 | 47,5 | - | 47,1 | - |
| Eurus-2-7B-PRIME | 26,7 | 79,2 | 57,8 | 38,6 | 42,1 | 48,9 |
| Qwen2.5-7B-SimpleRL | 26,7 | 82,4 | 62,5 | 39,7 | 43,3 | 50,9 |
| DeepSeek-R1-Distill-Qwen-1.5B | 28,8 | 82,8 | 62,9 | 26,5 | 43,3 | 48,9 |
| Still-1.5B | 32,5 | 84,4 | 66,7 | 29,0 | 45,4 | 51,6 |
| DeepScaleR-1.5B-Preview | 43,1 | 87,8 | 73,6 | 30,2 | 50,0 | 57,0 |
| O1-Preview | 40,0 | 81,4 | - | - | - | - |

No se han publicado resultados de benchmarks propios de las cuantizaciones GGUF en la información disponible; las cifras anteriores corresponden al modelo base sin cuantizar y se ofrecen como referencia. Tampoco consta en la información proporcionada el tamaño en disco de cada cuantización individual, aunque el tamaño total del repositorio es de 6,2 GB para el conjunto de archivos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma directa en la ficha. Con 1,78 B de parámetros, una cuantización Q4_K_M ocupa del orden de 1,0–1,1 GB y Q8_0 del orden de 1,8–1,9 GB de pesos, a lo que hay que sumar memoria para el contexto (que a 131.072 tokens puede ser muy significativa). Estas cifras son estimaciones derivadas del tamaño del modelo y no de la ficha publicada.
- GPU recomendadas: no se indican en la información disponible. Por tamaño, el modelo encaja en GPU de consumo como RTX 3060 12 GB, RTX 4070 12 GB, RTX 4090 24 GB, RTX 3090 24 GB, y en GPU de datacenter como A100 40/80 GB o H100 80 GB; el contexto largo puede ser el factor limitante.
- Consumidor: sí cabe en GPU de consumo, siempre que se use una cuantización Q4_K_M o Q5_K_M y se limite la ventana de contexto a valores moderados.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI, según la model card; el autor indica compatibilidad con endpoints y con `--jinja` para la plantilla de chat.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (media de los benchmarks matemáticos/razonamiento publicados) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepScaleR-1.5B-Preview (esta ficha) | 1,78 B | 131.072 tokens | 57,0 de media (AIME 2024: 43,1; MATH 500: 87,8) | MIT | Hugging Face, GGUF en ggufvault; repositorio i1-GGUF separado |
| DeepSeek-R1-Distill-Qwen-1.5B | 1,5 B | no disponible | 48,9 de media (AIME 2024: 28,8; MATH 500: 82,8) | MIT (según la ficha del modelo base) | Hugging Face (deepseek-ai) |
| Still-1.5B | ~1,5 B | no disponible | 51,6 de media (AIME 2024: 32,5; MATH 500: 84,4) | no disponible | Hugging Face |
| Qwen-2.5-7B-Instruct | 7 B | no disponible | 43,8 de media (AIME 2024: 13,3; MATH 500: 79,8) | no disponible | Hugging Face |
| Eurus-2-7B-PRIME | 7 B | no disponible | 48,9 de media (AIME 2024: 26,7; MATH 500: 79,2) | no disponible | Hugging Face |
| Qwen2.5-7B-SimpleRL | 7 B | no disponible | 50,9 de media (AIME 2024: 26,7; MATH 500: 82,4) | no disponible | Hugging Face |

Todos los datos de rendimiento de los modelos comparados proceden de la tabla publicada en la model card del autor original y se refieren a los modelos sin cuantizar.

## Limitaciones y advertencias

- Sesgos conocidos: no se han documentado sesgos concretos en la información disponible; al ser un modelo entrenado casi exclusivamente con datos matemáticos, su comportamiento fuera de ese dominio está poco caracterizado.
- Riesgo de alucinación: no consta un estudio específico; el marco de razonamiento con etiquetas think puede producir cadenas de razonamiento largas que, si no se verifican contra herramientas de cálculo externas, pueden contener errores.
- Limitaciones de contexto o idioma: el modelo declara únicamente inglés como idioma soportado; el uso en castellano u otros idiomas no está garantizado. La ventana de 131.072 tokens puede exigir una cantidad de VRAM considerable si se usa completa.
- Restricciones de licencia: la licencia es MIT, permisiva y apta para uso comercial, pero el usuario debe cumplir las condiciones del modelo base de DeepSeek y de los datasets referenciados; en la información disponible no se detallan todas esas condiciones.
- Caveats de producción: las cuantizaciones Q4_K_M y Q5_K_M pueden degradar la precisión en tareas de razonamiento matemático respecto al modelo en precisión completa; no hay benchmarks publicados de las versiones cuantizadas en la información disponible. La plantilla de chat incluida tiene una longitud de 2.090 caracteres y requiere `--jinja` en llama.cpp; la plantilla de la sección de tool calls contiene una estructura Jinja que no aparece completa en la información disponible, por lo que conviene validarla en el entorno de destino antes de usarla en producción. Finalmente, el repositorio refleja 0 "likes" y 4.106 descargas, por lo que la cuantización es reciente y su uso en producción está poco contrastado.

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/ggufvault/DeepScaleR-1.5B-Preview-GGUF
- Modelo base (autor original): https://huggingface.co/agentica-org/DeepScaleR-1.5B-Preview
- Modelo de referencia ascendente: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Repositorio de cuantizaciones iQuant (IQ4_NL, IQ4_XS, IQ3_M): https://huggingface.co/ggufvault/DeepScaleR-1.5B-Preview-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Datasets referenciados: AI-MO/NuminaMath-CoT; KbsdJames/Omni-MATH; RUC-AIBOX/STILL-3-Preview-RL-Data; hendrycks/competition_math
- No se han encontrado en la búsqueda web, dentro de la información proporcionada, enlaces a papers, blogs o demos adicionales.

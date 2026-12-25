# ggufvault/Qwen3-14B-uncensored-abliterated-GGUF

## Resumen

Qwen3-14B-uncensored-abliterated-GGUF es un repositorio de pesos cuantizados en formato GGUF del modelo yyyy614/Qwen3-14B-uncensored-abliterated, una variante "abliterated" (con las capas de rechazo suprimidas mediante edición de pesos) del modelo Qwen3 de 14.768.307.200 parámetros. Lo publica la cuenta ggufvault, especializada en conversiones a GGUF compatibles con llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

El modelo resuelve un caso de uso muy concreto: ejecutar localmente un asistente conversacional de gran tamaño con tool calling y modo de razonamiento (etiquetas think) sin las restricciones de contenido del modelo original. Al estar cuantizado en K-Quants estáticos (Q8_0, Q6_K, Q5_K_M, Q4_K_M), puede desplegarse en hardware de consumo y en entornos sin conexión, manteniendo una ventana de contexto de 40.960 tokens.

Es relevante ahora porque combina tres tendencias: la popularidad de Qwen3 como familia abierta de referencia, la demanda de modelos sin censura para investigación y análisis de contenido sensible, y la madurez del ecosistema llama.cpp para servir modelos cuantizados con plantilla ChatML y soporte de herramientas. Los datos de idiomas del repositorio figuran como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer causal, clase Qwen3) |
| Parametros totales | 14.768.307.200 (14,77 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 40.960 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estaticos); versiones iMatrix iQuants (IQ4_NL, IQ4_XS, IQ3_M) en repositorio separado |
| Idiomas soportados | No disponible |
| Licencia | other |
| Formato de pesos | GGUF (tambien con library_name transformers) |

## Arquitectura y entrenamiento

La arquitectura declarada es Qwen3ForCausalLM, un transformer causal denso de 14,77 mil millones de parámetros derivado de la familia Qwen3. El modelo base es yyyy614/Qwen3-14B-uncensored-abliterated, una variante obtenida mediante "abliteration": una técnica de edición de pesos que elimina las direcciones de activación asociadas al rechazo, con el objetivo de desactivar las barreras de seguridad sin reentrenar el modelo desde cero. El repositorio actual es solo una cuantización: no hay información en la información proporcionada sobre el entrenamiento de Qwen3 original ni sobre el proceso de abliteration (datos, número de tokens, RLHF/DPO o composición del dataset), por lo que estos datos figuran como no disponibles.

Lo que sí está documentado es el proceso de cuantización con llama.cpp mediante K-Quants estáticos y un corpus de calibración propio, "GGUFVault v6 Hybrid", que mezcla Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca, con una configuración de --chunks 40 y --chunk 512 (unos 20.480 tokens de calibración). Esta mezcla estratificada busca repartir el error de cuantización entre conversación multi-turno, tool calling, matemáticas y código. La plantilla de chat es ChatML de Qwen con etiquetas think, lista para --jinja, con tokens de parada <|im_start|> y <|im_end|>, y valores de muestreo por defecto temperature 0.6, top_p 0.95 y top_k 20.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla ChatML y modo de razonamiento activable mediante etiquetas think.
- Razonamiento en cadena y matemáticas: el corpus de calibración incluye GSM8K, y la plantilla gestiona campos de reasoning_content separados del contenido final.
- Generación y explicación de código: la calibración incorpora instrucciones Python.
- Tool calling / function calling con llamadas estructuradas en XML dentro de etiquetas tool_call y formato JSON con nombre de función y argumentos.
- Agentes y razonamiento multi-paso: la plantilla Jinja contempla respuestas con etiquetas tool_response clonadas y encadenadas a través de varios turnos.
- Contexto largo de hasta 40.960 tokens, adecuado para documentos extensos o conversaciones largas.
- Capacidades multilingües no documentadas en la información disponible (no disponible).
- Comportamiento "uncensored": las filtracciones de rechazo del modelo base han sido suprimidas por abliteration, lo que permite abordar contenido sensible sin restricciones incorporadas.

## Casos de uso

- Atención al cliente automatizada: el modelo gestiona diálogos multi-turno con una ventana de 40.960 tokens para conservar historial, política de producto y contexto de ticket. El soporte nativo de tool calling permite consultar bases de datos o APIs de pedidos mediante function calling.
- Agentes de automatización con herramientas: la plantilla ChatML con bloques <tools> y etiquetas tool_call permite construir agentes que encadenan varias llamadas (búsqueda, cálculo, ejecución de código) antes de responder.
- Asistente de código local: para autocompletado, explicación y refactorización de scripts Python en un IDE con LM Studio o continuación de Ollama, sin envío de código a terceros.
- Análisis de documentos largos y resúmenes: la ventana de 40.960 tokens permite ingerir contratos, informes o expedientes completos junto con instrucciones y obtener resúmenes estructurados.
- Investigación sobre seguridad y alineación: estudio del efecto de la abliteration sobre el comportamiento, evaluación de la frontera entre utilidad y filtro de seguridad, y generación de datos de prueba para clasificadores de contenido.
- Generación de contenido editorial sin restricciones de rechazo: redacción de ficción o guiones con temáticas sensibles que un modelo alineado rechazaría por defecto, en entornos de desarrollo controlados.
- РАЗver offline en edición de texto y documentos: ejecución en portátil con LM Studio o Jan para reescritura, corrección y generación de correos sin conexión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye evaluaciones (MMLU, HumanEval, GSM8K u otras) del modelo cuantizado ni del modelo base abliterado, y por tanto no se pueden comparar sus métricas con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia, según cuantización y cálculo orientativo a partir de 14,77 B de parámetros: Q8_0 en torno a 16 GB de peso, Q6_K unos 12-13 GB, Q5_K_M unos 10-11 GB y Q4_K_M unos 9-10 GB; a ello hay que añadir la caché KV para hasta 40.960 tokens, que crece con el contexto.
- GPU recomendadas: para Q8_0 y contexto largo, A100 40 GB, H100 80 GB o dos RTX 4090; para Q6_K, una RTX 4090 (24 GB) o A10G 24 GB; para Q5_K_M y Q4_K_M, una RTX 4090, 3090 o 4080 Laptop de 16 GB.
- Cabe en GPU de consumo: sí, con Q4_K_M o Q5_K_M en tarjetas de 12-16 GB si se limita el contexto; con contexto completo de 40 K se recomienda 24 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI, además de servidores compatibles con GGUF; la plantilla ChatML incrustada requiere usar la opción --jinja en llama.cpp para tool calling correcto.
- Latencia y throughput estimados: no disponibles en la información proporcionada. El repositorio ocupa 78,5 GB porque contiene todos los niveles K-Quant.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-14B-uncensored-abliterated-GGUF | 14,77 B | 40.960 | No disponible | other | GGUF en HF, llama.cpp/Ollama/LM Studio |
| yyyy614/Qwen3-14B-uncensored-abliterated (base) | 14,77 B | No disponible | No disponible | other | Pesos sin cuantizar en HF |
| ggufvault/Qwen3-14B-uncensored-abliterated-i1-GGUF | 14,77 B | 40.960 | No disponible | other | iMatrix iQuants (IQ4_NL, IQ4_XS, IQ3_M) |
| Qwen3 14B original | 14,77 B | No disponible en la información | No disponible en la información | Qwen (no documentada aquí) | No disponible en la información |

La información disponible no permite comparar números de rendimiento entre estas variantes; la diferencia documentada entre ellas es el formato de cuantización y la presencia o no de abliteration.

## Limitaciones y advertencias

- Sesgos: no hay información sobre sesgos del modelo original ni del proceso de abliteration; un modelo sin capas de rechazo puede reproducir y amplificar estereotipos sin ofrecer matices de seguridad.
- Riesgo de alucinación: elevado, como en cualquier modelo generativo sin verificación externa; los datos de benchmarks no disponibles impiden cuantificarlo.
- Limitaciones de idioma: la información de idiomas no está disponible, por lo que no se puede garantizar calidad en castellano más allá de la documentación de Qwen3.
- Licencia "other": no se especifica el texto completo de la licencia en el repositorio; habrá que revisar los términos heredados de Qwen3 y del modelo base antes de un uso comercial y del efecto de la abliteration sobre los términos de uso.
- Advertencia de seguridad: al tratarse de una variante "uncensored", no se recomienda desplegarla en aplicaciones expuestas a usuarios finales sin filtros adicionales ni supervisión humana. La supresión de rechazos facilita contenido sensible y puede incurrir en riesgos legales o de política de plataforma.
- Dependencia de template: el tool calling solo funciona si el servidor aplica la plantilla Jinja embebida (--jinja en llama.cpp); ignorarla provoca salidas de herramientas mal formadas.
- Calibración acotada: la cuantización se calibró con unos 20.480 tokens de mezcla chat/código/CoT, por lo que el error puede ser mayor en dominios no representados.
- Cuantización estática: Q4_K_M y niveles inferiores pueden introducir degradación perceptible en razonamiento y código; los niveles iQuant del repositorio i1-GGUF están pensados para un balance alternativo.

## Enlaces

- [ggufvault/Qwen3-14B-uncensored-abliterated-GGUF](https://huggingface.co/ggufvault/Qwen3-14B-uncensored-abliterated-GGUF)
- [yyyy614/Qwen3-14B-uncensored-abliterated](https://huggingface.co/yyyy614/Qwen3-14B-uncensored-abliterated)
- [ggufvault/Qwen3-14B-uncensored-abliterated-i1-GGUF](https://huggingface.co/ggufvault/Qwen3-14B-uncensored-abliterated-i1-GGUF)
- [Perfil ggufvault](https://huggingface.co/ggufvault)
- [llama.cpp](https://github.com/ggml-org/llama.cpp)
- [Asset del logo ggufvault](https://huggingface.co/datasets/ggufvault/brand-assets/resolve/main/ggufvault_logo.png)

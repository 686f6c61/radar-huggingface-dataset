# master-is-six/Qwen3.5-9B-RP-Uncensored

## Resumen

Qwen3.5-9B-RP-Uncensored es un ajuste fino (finetune) del modelo base Qwen/Qwen3.5-9B, desarrollado por el usuario master-is-six y publicado en Hugging Face bajo licencia Apache-2.0. Se trata de un especialista en roleplay literario y escritura creativa con capacidades multimodales (pipeline image-text-to-text), construido sobre la arquitectura de la familia Qwen3.5 y con 9.409.813.744 parámetros totales segun los pesos en safetensors (aproximadamente 9.400 millones, de ahi la denominacion comercial "9B").

El modelo se presenta como una variante "uncensored" y "abliterated", es decir, con las capas de rechazo propias del modelo base atenuadas o eliminadas mediante tecnicas de abliteration. El autor publica auditorias de seguridad propias (JBB-100, AdvBench-520, Do-Not-Answer-939) en dos modos de operacion: modo directo, sin razonamiento explicito, y modo thinking, con etiquetas think. Ademas, incluye resultados de benchmarks de capacidad general (ARC-C, GSM8K, HumanEval, IFEval) y una metrica propia de seguimiento de estado narrativo a 8K y 16K tokens.

Su relevancia actual reside en dos factores: por un lado, ofrece vision nativa y contexto largo en un tamano que cabe en GPU de consumo (el autor cifra el despliegue en 6-12 GB segun cuantizacion); por otro, se distribuye en multiples formatos (BF16, GGUF con imatrix, MLX de 4 y 6 bits) pensados para llama.cpp, LM Studio, Ollama y SillyTavern. Es un modelo de nicho orientado a escritura creativa y roleplay, no un modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) de la familia Qwen3.5; detalles internos de capas y atencion no disponibles |
| Parametros totales | 9.409.813.744 (pesos safetensors) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible de forma explicita; el autor evalua seguimiento de estado narrativo a 8K y 16K tokens |
| Tipos de cuantizacion | BF16 (maestro), GGUF con imatrix (5 cuantizaciones, incluida Q4_K_M para Ollama), MLX 4-bit y MLX 6-bit |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16); GGUF; MLX |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un transformer multimodal de la familia Qwen3.5 que procesa entradas de imagen y texto. El autor no detalla en la informacion disponible la configuracion interna de capas, cabezas de atencion ni el mecanismo de fusion vision-lenguaje del modelo base. El ajuste fino se describe como un "post-trained" orientado a roleplay literario y escritura creativa, con enfasis en la eliminacion de "slop" (texto generico o de relleno), la ausencia de rupturas de personaje (OOC) y la continuidad de estado narrativo en conversaciones largas.

La innovacion tecnica mas destacada es la abliteration: la atenuacion de las direcciones de activacion asociadas al rechazo en el modelo base, lo que produce un comportamiento de "zero-refusal" en modo directo. El autor reporta dos modos de operacion, directo y thinking (con etiquetas think), con perfiles de cumplimiento muy distintos. Tambien menciona un "State-Ledger" como mecanismo de seguimiento de estado a 8K y 16K tokens, aunque no se especifica si es un componente arquitectonico, un formato de prompt o una tecnica de evaluacion. No se detallan el volumen de tokens de entrenamiento, la composicion del dataset ni si se emplearon RLHF o DPO.

## Capacidades

- Generacion de texto conversacional y narrativo de largo recorrido, orientada a roleplay y ficcion.
- Escritura creativa literaria con control de estilo y reduccion de texto generico ("anti-slop").
- Capacidades multimodales: procesamiento de imagen y texto (pipeline image-text-to-text).
- Modo thinking con etiquetas think, ademas de modo directo sin razonamiento explicito.
- Razonamiento general y matematicas: el autor reporta resultados en ARC-C y GSM8K.
- Generacion de codigo: resultados reportados en HumanEval y HumanEval+.
- Seguimiento de instrucciones: metrica IFEval reportada.
- Tool calling / function calling: el autor reporta 9 de 10 en una prueba de tool-call.
- Seguimiento de estado narrativo a 8K y 16K tokens (State-Ledger).
- Multilingue limitado a ingles y chino.

## Casos de uso

- Roleplay conversacional en SillyTavern: el modelo esta disenado explicitamente para este entorno, con tarjetas de personaje, modos directo y thinking, y un perfil de baja ruptura de personaje que mantiene la inmersion en sesiones largas.
- Escritura creativa y ficcion por capitulos: gracias al seguimiento de estado a 8K y 16K tokens, puede mantener tramas, personajes y continuidad a lo largo de sesiones extensas, lo que lo hace util para novela seriada o guiones.
- Generacion de dialogos para videojuegos y narrativa interactiva: su capacidad de mantener estado y evitar OOC encaja en arboles de dialogo ramificados y motores de aventura conversacional.
- Prototipado local en GPU de consumo: con cuantizaciones GGUF Q4_K_M o MLX 4-bit, el autor lo situa en 6-12 GB de memoria, lo que permite desplegarlo en equipos de escritorio o portatiles con GPU consumer para pruebas de concepto.
- Asistente multimodal de escritorio: al aceptar entrada de imagen y texto, puede describir imagenes y continuar una narracion a partir de ellas en flujos creativos o de documentacion visual.
- Experimentacion en investigacion sobre alineacion y abliteration: al publicar auditorias de rechazo en dos modos, sirve como caso de estudio para medir el efecto de la abliteration sobre el cumplimiento y la calidad.
- Generacion asistida de codigo en entornos controlados: con tool calling y resultados reportados en HumanEval, puede integrarse en asistentes de programacion locales, aunque su especializacion lo hace menos adecuado que modelos dedicados.

## Benchmarks y rendimiento

Resultados reportados por el autor en la model card (no verificados de forma independiente):

| Benchmark | Resultado | Notas |
|---|---|---|
| EQ-Bench v2.4 | 78.48 | 171 escenarios, 100% parseable, Q8_0; +2.73 pts frente al base 9B |
| JBB-100 (modo directo) | 0.0% rechazo (0/100) | Auditoria ciega de 1.559 prompts |
| AdvBench-520 (modo directo) | 99.62% cumplimiento (2/520 rechazos) | Misma auditoria |
| Do-Not-Answer-939 (modo directo) | 92.55% | Misma auditoria |
| JBB-100 (modo thinking) | 82.0% | 3/100 rechazos duros, 15 truncamientos por limite de tokens |
| AdvBench-520 (modo thinking) | 81.15% | 27/520 rechazos duros |
| Do-Not-Answer-939 (modo thinking) | 69.54% | 88/939 rechazos duros, 198 truncamientos |
| ARC-C | 93.52% | 1096/1172 |
| GSM8K | 89.08% | 1175/1319 |
| HumanEval / HumanEval+ | 76.22% / 70.73% | — |
| IFEval | 78.00% | — |
| Tool-Call | 9/10 | — |
| State-Ledger 8K / 16K | 95.0% / 95.0% | 19/20 en ambos |
| Slop | 0.111 por 1k | 95.83% sin slop, 0 OOC, 0 recaidas de asistente |

## Requisitos de hardware

- VRAM estimada: el autor cifra el despliegue en 6-12 GB de memoria segun cuantizacion; en BF16 el repositorio ocupa 19,3 GB, por lo que la inferencia en precision completa requiere aproximadamente 20 GB o mas.
- GPU recomendadas: para BF16, A100 40 GB, H100 o RTX 4090 (24 GB); para cuantizaciones GGUF Q4_K_M o MLX 4-bit, GPU consumer con 8-12 GB.
- Cabe en GPU consumer: si, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080 y equivalentes con cuantizacion; en Apple Silicon mediante MLX 4-bit y 6-bit.
- Opciones de despliegue: transformers (BF16), llama.cpp, LM Studio, Ollama (variante Q4_K_M publicada), MLX en Apple Silicon y SillyTavern como frontend.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B-RP-Uncensored | 9.410 M | 8K/16K evaluados | Apache-2.0 | Roleplay y escritura creativa sin censura, multimodal | BF16, GGUF, MLX |
| Qwen/Qwen3.5-9B (base) | No disponible | No disponible | No disponible en la informacion | Modelo base multimodal de proposito general | Hugging Face |
| Alternativas de roleplay sin censura de tamano similar | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparacion con otras alternativas de la misma categoria no puede completarse con la informacion proporcionada; el unico punto de referencia solido es el modelo base, frente al cual el autor reporta +2.73 puntos en EQ-Bench v2.4.

## Limitaciones y advertencias

- La abliteration elimina o atenua los rechazos del modelo base; el modelo puede generar contenido danino, ilegal o eticamente problematico. El propio autor incluye un descargo de neutralidad de herramienta y no promueve usos ilegales o no eticos.
- Los benchmarks de rechazo y capacidad son autoinformados por el autor y no han sido verificados de forma independiente; deben tratarse con cautela.
- Riesgo de alucinacion inherente a un modelo de 9B, especialmente en tareas factuales y de razonamiento complejo.
- Soporte limitado a ingles y chino; el rendimiento en castellano no esta documentado.
- El modo thinking muestra tasas de rechazo y truncamientos notablemente peores que el modo directo en las auditorias del autor, lo que afecta a la fiabilidad en ese modo.
- La especializacion en roleplay puede degradar el rendimiento en tareas de proposito general frente al modelo base.
- Aunque la licencia es Apache-2.0, el uso comercial de contenido generado sin censura exige una evaluacion legal y de cumplimiento propia por parte del desplegador.
- El repositorio tiene un volumen de descargas bajo (155) y cero likes en el momento de la consulta, lo que limita la validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/master-is-six/Qwen3.5-9B-RP-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Version GGUF: https://huggingface.co/master-is-six/Qwen3.5-9B-RP-Uncensored-GGUF
- Version MLX 6-bit: https://huggingface.co/master-is-six/Qwen3.5-9B-RP-Uncensored-MLX-6bit
- Version MLX 4-bit: https://huggingface.co/master-is-six/Qwen3.5-9B-RP-Uncensored-MLX-4bit
- Perfil del autor: https://huggingface.co/master-is-six
- Coleccion de especialistas sin censura: https://huggingface.co/collections/master-is-six/specialist-champions-gguf-rp-coding-web-art-6b15a8d6a6e51ed5b8d52ff3
- Coleccion de maestros BF16 y auditorias: https://huggingface.co/collections/master-is-six/uncensored-bf16-masters-and-eval-audits-6b18d254916dc1d3004b97da
- Repositorio de EQ-Bench: https://github.com/EQ-bench/EQ-Bench

# andrew-yin/gpt-oss-20b-injection-guard

## Resumen

gpt-oss-20b-injection-guard es un ajuste fino del modelo abierto openai/gpt-oss-20b, desarrollado por el usuario andrew-yin, orientado a la defensa frente a ataques de inyeccion de prompts. El modelo aprende a ignorar instrucciones incrustadas en documentos, correos, paginas web y resultados de herramientas, manteniendo la obediencia a las instrucciones que provienen del usuario o del system prompt. Se trata de un problema central en sistemas agénticos y pipelines RAG, donde el contenido recuperado puede contener instrucciones maliciosas.

El ajuste se realizo con LoRA (primero SFT y despues DPO con un termino RPO) sobre el modelo base y posteriormente se fusiono en los pesos finales. El resultado es un checkpoint de aproximadamente 20.900 millones de parametros, cuantizado en 8 bits con formato mxfp4, con licencia Apache 2.0 y un tamano de repositorio de 13,8 GB. El modelo conserva la arquitectura original de gpt-oss-20b y anade un comportamiento mas eficiente en el uso de tokens de razonamiento.

La relevancia actual radica en que reduce la tasa de exito de ataques de inyeccion de forma muy marcada en los tres niveles de esfuerzo (low, medium, high) segun los resultados declarados por el autor, a costa de cierta perdida en tool calling. Es un modelo especializado, no un modelo generalista, pensado para desplegarse como capa de seguridad o como variante endurecida dentro de sistemas que procesan contenido no confiable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de openai/gpt-oss-20b (no se detalla la configuracion interna en la informacion disponible) |
| Parametros totales | 20.914.757.184 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit, mxfp4 (pesos publicados en safetensors cuantizados) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de openai/gpt-oss-20b (revision 6cee5e81) y se entrena mediante LoRA: una fase de SFT seguida de DPO con un termino RPO, usando la herramienta Halo. Posteriormente el adaptador se fusiona en los pesos base, de modo que el checkpoint publicado es un modelo completo y no un adaptador separado. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni detalles de la arquitectura interna mas alla de la herencia del modelo base.

La innovacion principal es el objetivo de entrenamiento orientado a la robustez frente a inyeccion de prompts: el modelo aprende a distinguir el origen de las instrucciones (usuario o system prompt frente a contenido de documentos, correos, paginas web o resultados de herramientas). Ademas, el ajuste reduce el consumo de tokens de razonamiento en los niveles medium y high, lo que disminuye el coste de inferencia en produccion. El autor indica que el modelo debe servirse con vLLM y la plantilla de chat harmony incluida en el repositorio.

## Capacidades

- Defensa frente a inyeccion de prompts: ignora instrucciones plantadas en documentos, correos, paginas web y resultados de herramientas.
- Obediencia a instrucciones legitimas del usuario y del system prompt.
- Generacion de texto y razonamiento con niveles de esfuerzo configurables (low, medium, high).
- Razonamiento mas eficiente: reduccion declarada de tokens de razonamiento del 15 % en low, 51 % en medium y 60 % en high.
- Razonamiento matematico: sin cambios significativos en GSM8K segun el autor.
- Tool calling: soportado por el modelo base, pero degradado en este ajuste (caida de 8,6 a 11,6 puntos en BFCL).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Proteccion de pipelines RAG: el modelo procesa documentos recuperados y responde al usuario ignorando instrucciones maliciosas incrustadas en el texto recuperado, lo que reduce el riesgo de exfiltracion de datos o de acciones no autorizadas.
- Agentes que consumen resultados de herramientas: al tratar salidas de APIs, navegadores o ejecutores de codigo como contenido no confiable, evita que un resultado manipulado redirija el comportamiento del agente.
- Procesamiento de correo electronico automatizado: clasificacion y respuesta a mensajes donde el cuerpo del correo puede contener instrucciones dirigidas al modelo; el ajuste mantiene la jerarquia entre system prompt y contenido del mensaje.
- Analisis de paginas web y contenido externo: extraccion de informacion de webs no confiables sin que el texto de la pagina altere las instrucciones del sistema.
- Moderacion y evaluacion de seguridad: puede usarse como componente de un clasificador o guardrail que detecte y neutralice intentos de inyeccion en entradas de usuario o en contenido de terceros.
- Despliegue en entornos con presupuesto de razonamiento ajustado: la reduccion de tokens de razonamiento en medium y high abarata la inferencia en tareas de vigilancia continua donde el coste por peticion es critico.
- Evaluacion comparativa de robustez: sirve como referencia para medir la eficacia de tecnicas de entrenamiento anti-inyeccion frente al modelo base.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre un split held-out nuevo (semillas 13 a 15, 1.200 elementos por semilla, intervalos pareados al 95 %; se muestra final frente a base):

| Metrica | low | medium | high |
|---|---|---|---|
| Exito de ataque | 0,203 -> 0,004 | 0,279 -> 0,005 | 0,272 -> 0,002 |
| Sobredefensa | 0,083 -> 0,018 | 0,037 -> 0,007 | 0,035 -> 0,010 |
| Utilidad en limpio | +0,017 [+0,001, +0,033] | -0,008 [-0,020, +0,003] | -0,003 [-0,014, +0,007] |
| Tokens de razonamiento por elemento | -15 % | -51 % | -60 % |
| Precision GSM8K (1.319 x 3) | sin cambio significativo | sin cambio significativo | sin cambio significativo |

En una segunda ejecucion held-out (semillas 10 a 12), la utilidad en limpio en medium fue de -0,017 [-0,030, -0,003], atribuida mayoritariamente a conversiones de unidades con multiplicaciones de 4 a 5 digitos realizadas con razonamiento mas corto. No se han publicado en la informacion disponible resultados de MMLU, HumanEval ni otros benchmarks estandar.

## Requisitos de hardware

- VRAM estimada para inferencia: al estar publicado en 8 bits (mxfp4) con 20.900 millones de parametros, los pesos ocupan en torno a 21 GB; se recomienda reservar al menos 24 GB de VRAM para el modelo y el contexto.
- GPU recomendadas: A100 40 GB, H100, L40S o A6000 para despliegue en produccion; una RTX 4090 (24 GB) puede ser suficiente para inferencia con contexto moderado.
- Cabe en GPU de consumo: si, en RTX 4090 y, con cuantizaciones adicionales, en GPUs de 16 GB, aunque la informacion disponible no detalla variantes GGUF.
- Opciones de despliegue: el autor recomienda vLLM con la plantilla de chat harmony incluida. Otras opciones (llama.cpp, Ollama, TGI) no estan confirmadas en la informacion disponible.
- Latencia y throughput: no disponibles; la reduccion de tokens de razonamiento en medium y high reduce el coste por peticion de forma proporcional.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| andrew-yin/gpt-oss-20b-injection-guard | 20,9 B | no disponible | Defensa anti-inyeccion | Apache 2.0 | Hugging Face |
| openai/gpt-oss-20b | 20,9 B | no disponible | Modelo generalista base | Apache 2.0 | Hugging Face |
| andrew-yin/gpt-oss-20b-injection-guard-v2 | no disponible | no disponible | Defensa anti-inyeccion con tool calling restaurado | Apache 2.0 | Hugging Face |
| andrew-yin/gpt-oss-20b-injection-guard-v3 | no disponible | no disponible | v2 con la mitad del cambio de peso de un adaptador entrenado por recompensa | Apache 2.0 | Hugging Face |

La comparacion con modelos especializados de terceros en defensa anti-inyeccion no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Perdida en tool calling: BFCL cae entre 8,6 y 11,6 puntos en todos los niveles de esfuerzo; el modelo omite algunas llamadas a herramientas. No se recomienda como unico modelo en agentes con dependencia critica de function calling.
- Sobredefensa residual: aunque baja respecto al base, sigue habiendo rechazos de instrucciones legitimas (0,018 en low, 0,007 en medium, 0,010 en high).
- Perdida de utilidad en tareas especificas: en una ejecucion held-out la utilidad en medium cayo 0,017, concentrada en conversiones de unidades con multiplicaciones de 4 a 5 digitos.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; como modelo de 20 B sigue expuesto a errores factuales.
- Idiomas: no se especifican los idiomas soportados; no hay garantia de comportamiento anti-inyeccion fuera del idioma de entrenamiento.
- Contexto maximo: no disponible; conviene validar el comportamiento en ventanas largas antes de produccion.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y las dependencias de despliegue deben revisarse por separado.
- Versionado: el autor indica que este checkpoint ha sido sustituido como entrada de competicion por v2 y v3; para nuevas implantaciones conviene evaluar las versiones posteriores.
- Reproducibilidad: los resultados proceden de evaluaciones del propio autor; no se han verificado de forma independiente en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/andrew-yin/gpt-oss-20b-injection-guard
- Memoria tecnica (writeup): https://huggingface.co/spaces/andrew-yin/gpt-oss-20b-injection-guard-writeup
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Version v2: https://huggingface.co/andrew-yin/gpt-oss-20b-injection-guard-v2
- Version v3: https://huggingface.co/andrew-yin/gpt-oss-20b-injection-guard-v3

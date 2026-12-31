# investguy/LFM3-1.7B-Q4_K_M-DFlash2-Short-Thinking-GGUF

## Resumen

LFM3-1.7B-Q4_K_M-DFlash2-Short-Thinking-GGUF es un paquete listo para ejecutar en llama.cpp que combina los pesos cuantizados de LiquidAI/LFM3-1.7B (un modelo de lenguaje de 1.700 millones de parametros de Liquid AI), su modelo borrador DFlash2 para decodificacion especulativa y una plantilla de chat modificada que reduce el numero de tokens de razonamiento del modelo. El repositorio lo mantiene el usuario investguy y no es oficial de Liquid AI: los pesos y el borrador son identicos a los originales (mismo SHA-256), y solo la plantilla de chat `chat_template.jinja` ha sido alterada, con una instruccion corta adaptada de Qwen-Sharp-Chat-Templates.

El modelo base LFM3-1.7B es un modelo de generacion de texto conversacional con modo de razonamiento (etiquetas think) y ventana de contexto configurable hasta 65.536 tokens segun el comando de ejemplo. Su relevancia practica esta en el rendimiento de inferencia: con el borrador DFlash2 y la cuantizacion Q4_K_M, el autor reporta entre 400 y 700 tokens por segundo en una unica RTX 3090, ocupando unos 3,4 GB de VRAM.

La contribucion principal del paquete es la plantilla de "pensamiento corto" (short thinking), que reduce un 23 % los tokens medios por respuesta (de 18.038 a 13.823) y los cortes por limite de longitud (de 14 a 1 de 200 respuestas), sin mejora apreciable de precision: la diferencia es de -2,0 puntos, con error estandar de 2,1, es decir, dentro del ruido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base de Liquid AI; el repositorio solo distribuye pesos GGUF) |
| Parametros totales | 1.700 millones (LFM3-1.7B); metadatos del Hub: 338.797.824 |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 65.536 tokens segun `-c 65536` del comando de ejemplo |
| Tipos de cuantizacion | Q4_K_M (modelo y borrador); el autor referencia tambien Q8_0 en sus pruebas |
| Idiomas soportados | No disponible |
| Licencia | LFM Open License v1.0 (identificador `lfm1.0`, licencia "other"); la redaccion adaptada de la plantilla es Apache 2.0 |
| Formato de pesos | GGUF (safetensors no disponible en este repositorio) |

## Arquitectura y entrenamiento

La model card de este repositorio no describe la arquitectura interna ni el proceso de entrenamiento del modelo base; remite a LiquidAI/LFM3-1.7B y a su informe tecnico (arXiv:2612.00514). Lo que si documenta es el componente de decodificacion especulativa: un borrador DFlash2 cuantizado en Q4_K_M, que se carga en llama.cpp con `-md` y el tipo `--spec-type draft-dflash2`, con hasta 7 tokens borrador por paso (`--spec-draft-n-max 7`) y muestreo probabilistico. El borrador se coloca integramente en GPU con `--spec-draft-ngl 99`.

La unica modificacion propia es la plantilla de chat. Con el razonamiento activado, anade al final del prompt de sistema una instruccion que pide respuestas directas tras un razonamiento breve, encabezadas por la respuesta, sin repetir la pregunta ni relleno, conservando los pasos y datos esenciales y verificando los ejemplos en el caso de codigo. La plantilla se aplica por defecto; para recuperar el prompt oficial basta enviar `"chat_template_kwargs": {"terse": false}`. El autor advierte que los pesos no han sido modificados.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla de chat compatible con Jinja (`--jinja`).
- Razonamiento con modo thinking activable (`--reasoning on`) mediante etiquetas think.
- Programacion: la evaluacion incluye preguntas de codigo estilo LiveCodeBench.
- Matematicas: evaluado con AIME 2025.
- Seguimiento de instrucciones y llamadas a herramientas (tool calls), evaluados con conjuntos propios del autor.
- Decodificacion especulativa con modelo borrador DFlash2, compatible con llama-server y `--spec-type draft-dflash2`.
- Compatible con endpoints (`endpoints_compatible` en los tags del Hub).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Inferencia local de alta velocidad en una sola GPU de consumo: desplegar `llama-server` con el modelo y el borrador DFlash2 ocupa unos 3,4 GB de VRAM y alcanza 400-700 tokens/s en una RTX 3090, lo que permite servir interacciones en tiempo real desde una workstation.
- Asistentes conversacionales con contexto largo: la configuracion de ejemplo usa 65.536 tokens de ventana, adecuada para agentes que acumulan historial, documentos o resultados de herramientas en la misma sesion.
- Generacion de codigo asistida con control de coste: la plantilla de pensamiento corto reduce un 23 % los tokens generados, lo que abarata y acelera tareas de autocompletado, explicacion de codigo y revision en flujos de desarrollo.
- Evaluacion de configuraciones de decodificacion especulativa: el repositorio sirve como banco de pruebas reproducible de DFlash2 frente a generacion normal en llama.cpp (script y parametros incluidos).
- Chat de bajo consumo para aplicaciones con presupuesto de tokens estricto: la plantilla terse evita respuestas cortadas por limite de longitud (1 de 200 frente a 14 de 200) manteniendo la precision.
- Prototipado de agentes con tool calling en local antes de pasar a un modelo mayor: el modelo muestra 37/40 en llamadas a herramientas y 37/40 en seguimiento de instrucciones en el conjunto propio del autor.
- Uso en entornos con GPU de gama media: la cuantizacion Q4_K_M y los 3,4 GB de VRAM lo hacen viable en tarjetas con 8 GB o mas.

## Benchmarks y rendimiento

Resultados reportados por el autor con los archivos de este repositorio (100 preguntas, dos ejecuciones cada una, limite de 60.000 tokens):

| Metrica | Prompt oficial | Pensamiento corto |
|---|---:|---:|
| Aciertos totales | 152/200 | 148/200 |
| Codigo (LiveCodeBench) | 51/80 | 49/80 |
| Matematicas (AIME 2025) | 27/40 | 25/40 |
| Seguimiento de instrucciones (conjunto propio) | 37/40 | 37/40 |
| Llamadas a herramientas (conjunto propio) | 37/40 | 37/40 |
| Tokens medios por respuesta | 18.038 | 13.823 (-23 %) |
| Respuestas cortadas por limite | 14 | 1 |

Resultados con el modelo Q8_0, sobre mas preguntas y en su mayoria sin el borrador:

| Metrica | Prompt oficial | Pensamiento corto |
|---|---:|---:|
| Aciertos totales | 509/682 | 502/682 |
| Codigo | 227/342 | 229/342 |
| Matematicas | 135/180 | 122/180 |
| Seguimiento de instrucciones | 76/80 | 78/80 |
| Llamadas a herramientas | 71/80 | 73/80 |

La diferencia global de -2,0 puntos tiene error estandar de 2,1, por lo que el autor la considera ruido. Advierte que parte de las preguntas se usaron para elegir la redaccion de la plantilla, por lo que estos datos deben tratarse como orientativos y no como benchmark independiente. No se han publicado resultados comparativos frente a otros modelos en la informacion disponible.

Rendimiento de inferencia: 400-700 tokens/s en una RTX 3090 con una sola peticion simultanea y el comando de ejemplo (cinco prompts cortos), gastando unos 3,4 GB de memoria GPU.

## Requisitos de hardware

- VRAM estimada: unos 3,4 GB en GPU con modelo Q4_K_M mas borrador DFlash2 Q4_K_M, segun la medicion del autor en RTX 3090.
- Tamano del repositorio: 1,3 GB (tres archivos: modelo GGUF, borrador GGUF y plantilla Jinja).
- GPU recomendadas: RTX 3090 probada por el autor; por la huella de VRAM cabe en cualquier GPU con 8 GB o mas (RTX 3060 Ti, RTX 4060, RTX 4070, RTX 4080, RTX 4090) y en GPUs de datacenter (A100, H100) sin problema.
- Cabe en GPU de consumo: si, con holgura en cuantizacion Q4_K_M.
- Opciones de despliegue: llama.cpp (llama-server) con soporte de `--spec-type draft-dflash2`; probado con llama.cpp 1.2.0-dev (commit `5090ef288`). El autor indica que la version 0.9.0 no soporta este tipo de especulacion segun Liquid AI. No se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: 400-700 tokens/s por peticion en RTX 3090 con `--parallel 1` y el borrador activo.
- Caveats de configuracion de rendimiento: mantener `--repeat-penalty 1.0` (el GGUF por defecto pone 1,1, lo que segun el autor reduce la velocidad de unos 500 a unos 220 tokens/s) y mantener `--parallel 1` con el borrador, ya que el servidor fallo con 8 slots en la build probada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (dato del repositorio) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este paquete (LFM3-1.7B Q4_K_M + DFlash2 + plantilla corta) | 1,7 B | Hasta 65.536 tokens (config. de ejemplo) | 148/200 en el conjunto propio; 400-700 tok/s en RTX 3090 | LFM Open License v1.0 (uso comercial limitado a organizaciones con <10 M USD de ingresos anuales) | Hugging Face, GGUF |
| LiquidAI/LFM3-1.7B (oficial) | 1,7 B | No disponible en esta ficha | No disponible | LFM Open License v1.0 | Hugging Face |
| LiquidAI/LFM3-1.7B-DFlash2 (borrador oficial) | No disponible | No disponible | No disponible | LFM Open License v1.0 | Hugging Face |
| Otros modelos del mismo tamano | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks comparativos de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- La plantilla de pensamiento corto no mejora la precision y reduce el acierto en matematicas en todas las ejecuciones reportadas (25/40 frente a 27/40 en AIME 2025 con Q4_K_M; 122/180 frente a 135/180 con Q8_0). El autor recomienda desactivarla para matematicas.
- Los datos de evaluacion no son independientes: parte de las preguntas se usaron para redactar la plantilla, como reconoce el autor.
- Licencia LFM Open License v1.0: el uso comercial se limita a organizaciones con menos de 10 millones de dolares de ingresos anuales; hay que revisar el texto completo de la licencia.
- Repositorio no oficial: no esta afiliado ni respaldado por Liquid AI; la fiabilidad de la plantilla modificada recae en el autor.
- Hay que pasar `--chat-template-file chat_template.jinja` de forma explicita; si no, el GGUF usa la plantilla oficial y se pierde el comportamiento de pensamiento corto.
- Con el borrador activo, no usar `--parallel` mayor que 1: el autor reporta un cierre inesperado del servidor con 8 slots en la build probada.
- Requiere una build de llama.cpp que soporte `--spec-type draft-dflash2`; la 0.9.0 no lo soporta segun Liquid AI.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validacion externa de la comunidad.
- Sesgos conocidos y comportamiento en idiomas distintos del ingles: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; el modelo razona con etiquetas think y puede requerir desactivacion para tareas sensibles a la exactitud.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/investguy/LFM3-1.7B-Q4_K_M-DFlash2-Short-Thinking-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Borrador base: https://huggingface.co/LiquidAI/LFM3-1.7B-DFlash2
- Cuantizacion oficial del modelo: https://huggingface.co/LiquidAI/LFM3-1.7B-GGUF
- Cuantizacion oficial del borrador: https://huggingface.co/LiquidAI/LFM3-1.7B-DFlash2-GGUF
- Plantilla origen de la redaccion corta: https://huggingface.co/peculiar-ragdoll/Qwen-Sharp-Chat-Templates
- Plantilla base de la anterior: https://huggingface.co/froggeric/Qwen-Fixed-Chat-Templates
- Informe tecnico: arXiv:2612.00514 (LFM3 Technical Report, Liquid AI, 2026)
- Licencia: archivo LICENSE del repositorio (LFM Open License v1.0)
- Licencia de la plantilla adaptada: archivo LICENSE-APACHE-2.0 del repositorio (Apache License 2.0)

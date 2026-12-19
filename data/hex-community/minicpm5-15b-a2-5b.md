# hex-community/minicpm5-15b-a2.5b

## Resumen

MiniCPM5-15B-A2.5B es un modelo de lenguaje de tipo mixture of experts (MoE) desarrollado por OpenBMB, con 15.000 millones de parametros totales y 2.500 millones activos por token. Esta ficha corresponde a la conversion realizada por hex-community al formato HNF v10 para el motor de inferencia local Hector (C++/CUDA), no al modelo original en safetensors.

El modelo consta de 28 capas con atencion con compuerta (gated attention): la primera capa es densa y las 27 restantes contienen 160 expertos cada una, con 16 activos mas un experto compartido por token. Es un modelo solo de texto (el original no incluye vision), con modo de razonamiento hibrido (thinking) y soporte de tool calling mediante sintaxis XML propia.

La relevancia de esta publicacion radica en que ofrece pesos cuantizados en tres variantes (HQ44, HQ44-dense8 y hq31e) que permiten ejecutar un MoE de 15B en GPUs de consumo de 8 a 12 GB de VRAM, con velocidades de decodificacion de 164 a 208 tokens/s en tarjetas como RTX 4070 Ti o RTX 2080 Ti, segun datos del propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con gated attention; 28 capas (1 densa + 27 MoE) |
| Parametros totales | 15B |
| Parametros activos | 2,5B por token |
| Longitud de contexto | No disponible en la informacion proporcionada (la model card menciona ventanas de 5k, 20k y 32k en pruebas de VRAM, pero no especifica el maximo oficial) |
| Tipos de cuantizacion | HQ44, HQ52, HQ8, HQ31_G16 (3,75 bits); router bias en FP32 |
| Idiomas soportados | No disponible (la model card no lista idiomas; las pruebas de calidad se hicieron con textos en espanol) |
| Licencia | Apache 2.0 |
| Formato de pesos | HNF v10 (contenedor propietario del motor Hector); no se distribuyen safetensors ni GGUF en este repositorio |

## Arquitectura y entrenamiento

La arquitectura es un transformer de tipo mixture of experts con 28 capas y atencion con compuerta. La primera capa es densa; las 27 restantes incorporan 160 expertos por capa, de los cuales 16 se activan por token junto con un experto compartido. El modelo base es openbmb/MiniCPM5-15B-A2.5B, publicado por OpenBMB bajo Apache 2.0.

La conversion a HNF v10 renombra y reempaqueta los tensores: las matrices por experto se unen en un unico tensor por capa y se cuantizan con importancia por columna calculada a partir de 8.192 tokens de calibracion (model cards, codigo Python y documentacion), medida de forma independiente para cada experto. El router bias permanece en FP32. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo original.

Una innovacion destacable del formato es la cuantizacion diferenciada por componente: la atencion, sensible a la cuantizacion segun el autor, se mantiene en HQ52 en la variante recomendada, mientras que los expertos usan HQ44. La variante hq31e reduce los expertos a 3,75 bits para que el modelo completo quepa en 8 GB de VRAM.

## Capacidades

- Generacion de texto en modo solo texto (el modelo original no tiene vision).
- Razonamiento hibrido: modo sin thinking y modo con thinking con presupuesto de tokens configurable (en pruebas, presupuesto de 4.096 tokens con una media de ~1.550).
- Generacion de codigo: evaluado en HumanEval con resultados del 92,7 % al 96,3 % en pass@1 segun modo.
- Tool calling / function calling con sintaxis XML propia: `<function name="..."><param name="...">...</param></function>`, con resultados en `<tool_response>`. El runtime lo anuncia como `ready.tools.syntax = "minicpm_xml"`.
- Capacidades de agente: la model card reporta tareas encadenadas de herramientas, recuperacion de fallos y peticiones de confirmacion antes de acciones destructivas (matar un proceso), evaluadas en un banco propio de 19 tareas contra un servidor MCP de monitorizacion del sistema.
- Multilingue: no se detalla la lista de idiomas; las pruebas de fidelidad se realizaron con textos en espanol (tecnicos y narrativos).
- Tokenizador y plantilla de chat incluidos en el archivo; plantilla ChatML comenzando por `<s>`. El tokenizador agrupa numeros en grupos de hasta tres digitos, como el original.

## Casos de uso

- Asistencia de codigo en local: con 92,7 % en HumanEval sin thinking y 96,3 % con thinking, el modelo es adecuado para autocompletado y generacion de funciones Python en entornos sin conexion, ejecutandose en una RTX 4070 Ti a ~208 tokens/s.
- Agentes con tool calling sobre servidores MCP: el modelo elige herramientas, las encadena y se recupera de fallos, lo que permite construir agentes de automatizacion local (monitorizacion de sistema, gestion de procesos) con confirmacion previa en acciones destructivas.
- Razonamiento con presupuesto controlado: el modo thinking con presupuesto de 4.096 tokens permite equilibrar latencia y precision en tareas de matematicas o logica, activandolo solo cuando se necesita.
- Despliegue en GPUs de consumo de 8 GB: la variante hq31e (7,35 GB) cabe completa en VRAM en tarjetas de 8 GB, con 187-190 tokens/s en RTX 2080 Ti, lo que habilita inferencia local de un MoE de 15B en hardware asequible.
- Procesamiento de texto tecnico y documentacion: las pruebas de fidelidad muestran mayor acuerdo en texto tecnico (91,0 % en hq44) que en narrativo (89,3 %), por lo que es preferible para resumenes y extraccion sobre documentacion tecnica.
- Generacion de codigo en pipelines de integracion: al soportar tool calling y ejecutarse en un runtime C++/CUDA sin dependencias de Python, puede integrarse en herramientas de CI/CD locales para revision o generacion de codigo.
- Chat multi-turno con contexto amplio: el engine permite ventanas fijas de 20k y 32k tokens (con 154 y 145 expertos por capa en VRAM respectivamente en una 2080 Ti), adecuado para conversaciones largas con historial extenso.

## Benchmarks y rendimiento

Fidelidad al modelo original (coincidencia del token mas probable y KL, teacher-forced, en dos textos en espanol de 654 y 1.086 posiciones):

| Archivo | Tecnico: acuerdo / KL | Narrativo: acuerdo / KL |
|---|---|---|
| hq44 | 91,0 % / 0,058 | 89,3 % / 0,071 |
| hq44-dense8 | 92,7 % / 0,032 | 91,8 % / 0,039 |
| hq31e | 85,2 % / 0,119 | 83,1 % / 0,149 |

HumanEval (164 problemas Python, pass@1, greedy, via `helios_runtime`):

| Modo | hq44 | hq31e |
|---|---|---|
| Sin thinking | 92,7 % (152/164) | 93,9 % (154/164) |
| Con thinking (presupuesto 4.096, media ~1.550) | 96,3 % (158/164) | 95,7 % (157/164) |

Tool calling: en un banco propio de 19 tareas contra un servidor MCP de monitorizacion del sistema, ambas variantes resuelven 16.

Velocidad de decodificacion (256 tokens, todo en VRAM, `helios_runtime`):

| Archivo | RTX 4070 Ti (12 GB) | RTX 2080 Ti (11 GB) |
|---|---|---|
| hq44 | 208 tokens/s | 192 tokens/s |
| hq44-dense8 | 179 tokens/s | 172 tokens/s |
| hq31e | — | 187-190 tokens/s |

Lectura de prompt de 682 tokens: 0,17 s en RTX 4070 Ti. Con 8 GB simulados en 4070 Ti y hq44 (122 de 160 expertos por capa en VRAM): 133-146 tokens/s; con 6 GB (79 expertos): 70-73 tokens/s. Con hq31e y 8 GB simulados en 2080 Ti: 187-190 tokens/s con ventana automatica (~5k tokens), 172 tokens/s con ventana fija de 20k y 164-168 tokens/s con 32k; con 6 GB, 141-147 tokens/s.

## Requisitos de hardware

- VRAM estimada: hq44 ocupa 9,05 GB, hq44-dense8 9,58 GB y hq31e 7,35 GB. Con hq31e el modelo completo cabe en 8 GB de VRAM.
- GPUs recomendadas: RTX 4070 Ti (12 GB) y RTX 2080 Ti (11 GB) para las tres variantes; la model card indica compatibilidad con toda la serie RTX (Turing a Blackwell).
- Cabe en GPU de consumo: si, en tarjetas de 8 GB con hq31e; en tarjetas de 6 GB el engine mantiene los expertos mas usados en VRAM y lee el resto de RAM (141-147 tokens/s con hq31e, 70-73 tokens/s con hq44 en 6 GB simulados).
- Opciones de despliegue: motor Hector (`helios_runtime`, C++/CUDA); no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: 208 tokens/s en RTX 4070 Ti con hq44; 0,17 s para un prompt de 682 tokens. No se han probado tarjetas reales de 8 GB y 6 GB ni Windows.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. El unico punto de referencia es el modelo base original (openbmb/MiniCPM5-15B-A2.5B) en transformers con computo FP32, frente al cual se miden los porcentajes de acuerdo y KL de la tabla de fidelidad.

## Limitaciones y advertencias

- La metrica de calidad reportada mide fidelidad al modelo original, no calidad de respuesta en general.
- La atencion es sensible a la cuantizacion: por eso se mantiene en HQ52 (hq44) o HQ8 (hq44-dense8). Los expertos de 3 bits de hq31e cuestan unos seis puntos de acuerdo, mas en texto narrativo que tecnico.
- La variante hq31e requiere expertos MoE en `hq31_g16`, disponibles en Hector-engine-v1.1 `main` desde el commit `b7b8ffa` (2026-12-12), pero no en ninguna release del engine; hasta que salga una, Hex no puede cargarla.
- Los archivos se reemplazaron el 2026-12-10 para corregir un tokenizador que dividia numeros digito a digito; los archivos actuales requieren un engine con `pre_tokenizer_type` 3 (`main` desde el commit `d9c70df`).
- No se han probado tarjetas reales de 8 GB y 6 GB ni Windows.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni ajustes de muestreo recomendados en esta ficha; la model card original debe consultarse para uso previsto y limitaciones.
- Licencia Apache 2.0: permite uso comercial con atribucion, pero el formato HNF v10 y el engine Hector son especificos de este ecosistema.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hex-community/minicpm5-15b-a2.5b
- Modelo base original: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Motor Hector: https://github.com/andres-agv/Hector-engine-v1.1
- Dataset HumanEval: https://huggingface.co/datasets/openai/openai_humaneval

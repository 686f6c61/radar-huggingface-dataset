# kingjones777/Muse-Glimmer-30B-ROCmFPX-Q8_0-AGENT-GGUF

## Resumen

Muse-Glimmer-30B-ROCmFPX-Q8_0-AGENT-GGUF es una cuantizacion de 8 bits del modelo multimodal Muse-Glimmer-30B (desarrollado por meta-models), publicada por el usuario kingjones777 y optimizada especificamente para APUs AMD Strix Halo (Ryzen AI Max+ 395 / Radeon 8060S, gfx1151). Se trata de un GGUF de 27,23 GiB con un formato de tensor propietario (ROCmFP4/ROCmFPX) que solo funciona en forks concretos de llama.cpp, no en el arbol upstream.

El modelo base es un modelo conversacional multimodal (entrada imagen-texto a salida texto) con 27.854.794.240 parametros, contexto declarado de 131.072 tokens y soporte de tool calling, vision y razonamiento con etiquetas think. La relevancia de esta ficha radica en que es una de las pocas cuantizaciones de alta precision disponibles para inferencia local en hardware AMD con memoria unificada, un nicho en el que las opciones suelen limitarse a cuantizaciones de 4 bits o inferencia parcialmente en CPU.

Es importante advertir que la arquitectura `muse-glimmer` no existe en llama.cpp upstream: requiere aplicar un parche completo (grafo de texto, proyector visual y parser de chat) ademas de compilar los tipos ROCmFP4. Sin ese runtime, el archivo no carga.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `muse-glimmer` (transformer multimodal con proyector visual; no disponible el detalle interno exacto) |
| Parametros totales | 27.854.794.240 (~27,85 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 131.072 tokens (cargados en las pruebas del autor) |
| Tipos de cuantizacion | `Q8_0_ROCMFPX_AGENT` (ggml ftype 115); BPW efectivo medido 8,39; capas FFN y atencion en ROCmFPX 8-bit, embedding/salida en Q8_0, norms y escalas en FP32 |
| Idiomas soportados | ingles (etiqueta `en` en el Hub) |
| Licencia | `other` (no se detalla el texto de la licencia en la informacion disponible) |
| Formato de pesos | GGUF (llama.cpp / ROCmFPX); proyector visual aparte `mmproj-muse-glimmer-30B-BF16.gguf` en BF16 (3,85 GB) |

Otros datos tecnicos relevantes:

| Dato | Valor |
|---|---|
| Tamano del modelo cuantizado | 27,23 GiB (29.235.965.312 bytes) |
| Tamano del repo | 33,1 GB |
| Fuente de cuantizacion | GGUF BF16 de 55.725.514.112 bytes |
| Cabezal especulativo | DFlash (no MTP) |
| Pipeline Hub | image-text-to-text |
| Descargas / likes | 1821 / 0 |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna de Muse-Glimmer-30B mas alla de que es un modelo `image-text-to-text` con grafo de texto, proyector visual y parser de chat propios, lo que confirma un diseno multimodal con torre de vision acoplada a un modelo de lenguaje. El autor de la cuantizacion indica que la arquitectura `muse-glimmer` no esta soportada por llama.cpp upstream y que requiere un parche de 20 archivos (81.968 bytes) que implementa las tres piezas: grafo de texto, proyector visual y parser de chat.

No hay datos disponibles sobre numero de tokens de entrenamiento, composicion del dataset, uso de RLHF/DPO ni innovaciones de entrenamiento del modelo base. La unica informacion procedente de la cuantizacion es de tipo de runtime: soporte de decodificacion especulativa mediante un cabezal DFlash, cuantizacion en tipos ROCmFP4 (formatos de precision personalizados para CDNA/RDNA de AMD) y un modo de razonamiento desactivable por peticion mediante `chat_template_kwargs.enable_thinking`.

## Capacidades

- Generacion de texto conversacional multi-turno, con 131.072 tokens de contexto cargados en las pruebas.
- Capacidad multimodal de entrada imagen-texto (vision): el autor reporta que la colocacion de una imagen de 256x256 pasa con `-fa off`, aunque la build de Super Roc 0.20.2 usada en la tabla de rendimiento marca la vision como "unsupported by this build".
- Tool calling / function calling: las pruebas reportan 4/8 invocaciones correctas en llamadas obligatorias y 0/8 en modo automatico.
- Modo de razonamiento (etiquetas think) activable por peticion (`enable_thinking`), desactivado por defecto en el comando de ejemplo.
- Decodificacion especulativa con cabezal DFlash: el autor reporta 11,31 tok/s en prosa frente a 7,22 tok/s sin borrador.
- Parser de chat funcional sin fuga de tokens de control en el campo `content`.
- Capacidades en ingles: no se declaran otros idiomas en los metadatos.

## Casos de uso

- Agente local de codigo en un Ryzen AI Max+ 395: el modelo genera codigo a 7,4 tok/s en la configuracion medida, con soporte de tool calling en modo obligatorio. Sirve para asistentes de edicion en local sin enviar codigo a la nube.
- Atencion al cliente con contexto largo: con 131.072 tokens y ejecucion local en memoria unificada, permite mantener conversaciones multi-turno con historial extenso y documentos de referencia sin depender de API externas.
- Analisis de imagenes en entornos privados: la combinacion de pipeline image-text-to-text y pesos locales (con el `mmproj` BF16) es adecuada para describir capturas, extraer datos de formularios o clasificar imagenes en entornos sin salida a internet.
- Razonamiento multi-paso con modo think: el soporte de etiquetas think activables por peticion permite usar el modelo en tareas de planificacion o resolucion de problemas con una traza de razonamiento explicita solo cuando se necesita.
- Despliegue en estaciones de trabajo AMD: es una opcion practica para equipos con RDNA 3, RDNA 3.5 o RDNA 4 y memoria unificada, mediante las builds de preview de Super Roc o el fork ROCmFPX de llama.cpp.
- Pipelines de ejecucion con llama-server o Lemonade: el modelo se puede servir con la API compatible de llama-server (`serve ... --served-model-name muse-glimmer-30B-agent`) o descargarse con `lemonade pull`, integrándose en aplicaciones que hablan la API de OpenAI.
- Prototipado de agentes con decodificacion especulativa: con el cabezal DFlash activado se obtiene un aumento de rendimiento del orden del 56 % en prosa (11,31 vs 7,22 tok/s), util en tareas generativas largas como redaccion o resumenes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos cuantitativos son mediciones de runtime del autor de la cuantizacion en un Ryzen AI Max+ 395 (128 GB, Radeon 8060S, gfx1151) con Super Roc 0.20.2:

| Metrica | Valor |
|---|---|
| Tiempo de carga | 37 s |
| Prompt processing p1k | 254,8 tok/s |
| Prompt processing p8k | 271,8 tok/s |
| Generacion p1k | 6,76 tok/s |
| Generacion p8k | 5,74 tok/s |
| Generacion de codigo | 7,4 tok/s (media de 2 prompts) |
| Decode sin borrador | 7,22 tok/s (mediana de 3: 7,22 / 7,21 / 7,26) |
| Decode con DFlash (prosa) | 11,31 tok/s |
| Tool calls (obligatorio / automatico) | 4/8 / 0/8 |
| Cache de prompt, turno 2 | 4864 de 4896 tokens |
| Correctitud | 3/3 (391 / Tokyo / 366) |
| Vision 256x256 | pasa, requiere `-fa off` |

## Requisitos de hardware

- Modelo cuantizado de 27,23 GiB mas proyector visual BF16 de 3,85 GB; en total unos 31 GB de pesos.
- Hardware verificado: AMD Ryzen AI Max+ 395 (Strix Halo), 128 GB de memoria unificada, GPU Radeon 8060S (gfx1151).
- Variante con menos memoria GPU que el modelo: el autor indica que algunas capas pueden residir en memoria de sistema, con menor velocidad.
- Builds de preview para RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201), sin velocidades publicadas.
- No se indica compatibilidad con GPUs NVIDIA ni con Apple Silicon: el formato ROCmFP4 es especifico de ROCm/AMD.
- Opciones de despliegue: fork ROCmFPX (`kingjones30/ROCmFPX`) compilado con `-DGGML_HIP=ON -DGPU_TARGETS=gfx1151`, Super Roc 0.20.2, Lemonade y `llama-server`. llama.cpp upstream no carga el archivo.
- Latencia y throughput: 6,76 tok/s de generacion y 254,8 tok/s de prompt processing en la configuracion medida; sin datos para otras GPU.

## Comparativa con modelos similares

No hay datos comparativos publicados en la informacion disponible sobre modelos de tamano o categoria equivalente. La tabla recoge unicamente la informacion verificable de esta ficha y marca como no disponible el resto.

| Aspecto | Muse-Glimmer-30B ROCmFPX Q8_0 AGENT | Alternativas comparables |
|---|---|---|
| Parametros | 27,85 B | no disponible |
| Contexto | 131.072 tokens | no disponible |
| Licencia | other | no disponible |
| Formato | GGUF con tipos ROCmFP4 | no disponible |
| Hardware objetivo | AMD gfx1151 (Strix Halo) | no disponible |
| Rendimiento publicado | 6,76 tok/s gen. / 254,8 tok/s prompt en Strix Halo | no disponible |

## Limitaciones y advertencias

- No es ejecutable en llama.cpp upstream: requiere el fork ROCmFPX con los tipos ROCmFP4 y el parche de la arquitectura `muse-glimmer`; sin ellos el archivo no carga.
- La licencia es `other` y no se detalla su texto en la informacion disponible: es imprescindible revisar los terminos del modelo base antes de cualquier uso comercial.
- Compatibilidad efectiva probada solo en gfx1151 (Ryzen AI Max+ 395); el resto de GPUs AMD son builds de preview sin velocidades publicadas.
- La vision aparece como no soportada en la build de Super Roc 0.20.2 usada en las mediciones, y cuando funciona exige `-fa off`; el soporte multimodal es por tanto fragil.
- El tool calling automatico obtuvo 0/8 en las pruebas; las llamadas obligatorias obtuvieron 4/8, lo que indica una fiabilidad limitada en orquestacion de agentes sin intervencion.
- Idiomas: solo ingles declarado. No se garantiza comportamiento en castellano.
- Riesgo de alucinacion: no hay evaluaciones publicadas de fidelidad, por lo que debe considerarse no verificado en tareas factuales.
- La cuantizacion es de la comunidad (autor kingjones777), no oficial de meta-models; los metadatos del Hub pueden mostrar un tamano distinto al real porque Hugging Face no reconoce los tipos ROCmFP4.
- Los benchmarks publicados son mediciones de runtime, no de calidad del modelo; no hay datos de MMLU, HumanEval ni GSM8K.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kingjones777/Muse-Glimmer-30B-ROCmFPX-Q8_0-AGENT-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Fork ROCmFPX con soporte de `muse-glimmer`: https://github.com/kingjones30/ROCmFPX
- ROCmFPX original: https://github.com/charlie12345/ROCmFPX
- Super Roc (motor de inferencia para Strix Halo): https://github.com/kingjones30/superroc
- Guia de Lemonade: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- Release AMD Preview 1: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Issue de reportes en otras GPUs AMD: https://github.com/kingjones30/superroc/issues/4
- Toolboxes de Strix Halo de kyuz0: https://github.com/kyuz0

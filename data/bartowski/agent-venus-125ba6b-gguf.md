# bartowski/Agent-Venus-125BA6B-GGUF

## Resumen

Agent-Venus-125BA6B es un modelo multimodal de tipo mezcla de expertos (MoE) desarrollado por inclusionAI, afinado a partir de Qwen3.8-Flash-Next para tareas de uso de herramientas, gestion de archivos, navegacion web y uso de escritorio (computer use). Incluye un modo de razonamiento explicito y esta disenado para completar tareas dentro del alcance de la peticion del usuario manteniendo un comportamiento seguro. El checkpoint original tiene aproximadamente 180.000 millones de parametros, de los cuales 125.000 millones corresponden a parametros activos segun la nomenclatura del identificador.

La ficha que nos ocupa es la cuantizacion GGUF realizada por bartowski con llama.cpp (release b13560) e imatrix, orientada a despliegue local y en entornos con infraestructura propia. Soporta entrada de texto e imagen (mediante fichero mmproj) y decodificacion especulativa con MTP. El repositorio ocupa 2966,5 GB e incluye un rango amplio de cuantizaciones, desde bf16 (359,25 GB) hasta IQ4_NL (107,43 GB).

El modelo es relevante porque combina razonamiento, tool calling, control de GUI y seguridad en un unico checkpoint MoE de gran escala, con licencia qwen-community-1.0 y soporte para ingles y chino. Su tamano lo situa fuera del rango de consumo doméstico y lo orienta a servidores con multiples GPU de alta capacidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), multimodal image-text-to-text |
| Parametros totales | 179.551.050.368 (metadatos del Hub); 180B segun la model card |
| Parametros activos | 125B (segun el identificador 125BA6B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16, Q8_0, Q6_K, Q6_K_S, Q5_K_M, Q5_K_S, Q4_K_L, Q4_K_M, Q4_K_S, Q4_1, IQ4_NL, Q4_0 |
| Idiomas soportados | en, zh |
| Licencia | qwen-community-1.0 (denominada "other" en los metadatos) |
| Formato de pesos | GGUF (cuantizado con llama.cpp b13560 e imatrix) |

## Arquitectura y entrenamiento

Agent-Venus-125BA6B es un modelo MoE multimodal afinado desde Qwen3.8-Flash-Next. La model card no detalla la composicion exacta de expertos, el numero de tokens de entrenamiento ni si se emplearon tecnicas de RLHF o DPO; esos datos figuran como no disponibles. Se indica que el modelo ha sido ajustado para uso de herramientas, manejo de archivos, tareas de navegador y uso de escritorio, con un modo de razonamiento activable mediante la plantilla de prompt.

Entre las innovaciones tecnicas documentadas destacan la decodificacion especulativa mediante MTP (multi-token prediction) y el uso de imatrix para la cuantizacion. El modelo emplea una plantilla de prompt estilo ChatML con etiquetas `im_start`/`im_end` y etiquetas think para el bloque de razonamiento. El formato de llamada a herramientas usa etiquetas XML `tool_call`, `function` y `parameter`, con una seccion de sistema que define las funciones disponibles y las reglas de invocacion.

## Capacidades

- Generacion de texto y razonamiento explicable mediante etiquetas think con niveles de esfuerzo configurables (por ejemplo, xhigh en la plantilla mostrada).
- Uso de herramientas y function calling con un formato XML especifico.
- Comportamiento de agente con razonamiento en varios pasos.
- Computer use y control de GUIs de escritorio.
- Tareas de navegador y gestion de archivos.
- Capacidades multimodales de imagen a texto, siempre que se cargue el fichero mmproj correspondiente.
- Comportamiento de seguridad integrado segun la model card.
- Soporte multilingue limitado a ingles y chino.

## Casos de uso

- Automatizacion de escritorio: el modelo puede interpretar capturas de pantalla y emitir acciones sobre la GUI, lo que permite orquestar flujos repetitivos en entornos controlados donde no exista API.
- Agente de navegacion web: combinando la entrada de imagen con el tool calling, puede rellenar formularios, extraer datos de paginas y encadenar pasos en tareas de investigacion o comprobacion de precios.
- Atencion al cliente con acceso a herramientas: la invocacion estructurada de funciones permite consultar sistemas internos (pedidos, stock, facturacion) manteniendo respuestas acotadas al alcance de la peticion.
- Gestion de archivos automatizada: el ajuste especifico en manejo de archivos lo hace adecuado para tareas de organizacion, renombrado y clasificacion documental en pipelines internos.
- Razonamiento asistido con trazabilidad: el modo de razonamiento con etiquetas think permite auditar el proceso de decision en tareas sensibles antes de ejecutar acciones.
- Prototipado de agentes con requisitos de seguridad: el comportamiento de seguridad integrado resulta util en entornos donde las acciones del agente deben permanecer dentro del alcance solicitado.
- Analisis de documentos con imagenes: extraccion de informacion de capturas, diagramas o formularios en flujos administrativos en ingles o chino.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion: bf16 requiere unos 359 GB, Q8_0 unos 192 GB, Q6_K unos 175 GB, Q5_K_M unos 139 GB y Q4_K_M unos 123 GB, sin contar el overhead de contexto ni el fichero mmproj.
- GPU recomendadas: conjuntos de varias GPU de centro de datos (A100 80 GB, H100 80 GB) para todas las cuantizaciones, dado que incluso la variante mas pequena supera los 100 GB.
- No cabe en GPU de consumo: ni siquiera en configuraciones de varias RTX 4090 de 24 GB se alcanza el minimo de 107 GB de IQ4_NL sin recurrir a memoria del sistema.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), servidores compatibles con endpoints GGUF y ejecucion con offload parcial a CPU/RAM para cuantizaciones bajas.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos suficientes en la informacion proporcionada para comparar con modelos de la misma categoria y tamano (por ejemplo, otros agentes MoE multimodales de 100B o superiores). La comparativa con alternativas queda como no disponible.

## Limitaciones y advertencias

- Idiomas limitados a ingles y chino; no hay soporte documentado de castellano.
- Riesgo de alucinacion en tareas de agente cuando la observacion de la GUI o de las herramientas es ambigua o incompleta.
- La model card no detalla la longitud de contexto soportada, lo que obliga a validarla empiricamente antes de usos con ventanas grandes.
- La licencia qwen-community-1.0 impone restricciones de uso comunitario; es necesario revisar el archivo LICENSE antes de cualquier despliegue comercial.
- El tamano completo (minimo 107 GB en IQ4_NL) impide despliegues en infraestructura de consumo o de una sola GPU de gama alta, lo que condiciona costes operativos.
- La cuantizacion a 4 bits puede degradar el rendimiento del modo de razonamiento y del tool calling; se recomienda validar con tareas reales antes de produccion.
- El comportamiento de seguridad integrado no sustituye a una capa de validacion externa; las acciones sobre escritorio o navegador deben ejecutarse en entornos aislados y con permisos acotados.
- El modelo base se describe como afinado a partir de Qwen3.8-Flash-Next; la model card de la cuantizacion es generada automaticamente en parte y carece de detalles de entrenamiento y evaluacion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/bartowski/Agent-Venus-125BA6B-GGUF
- Modelo base: https://huggingface.co/inclusionAI/Agent-Venus-125BA6B
- Cuantizacion recomendada (Q4_K_M): https://huggingface.co/bartowski/Agent-Venus-125BA6B-GGUF/tree/main/Agent-Venus-125BA6B-Q4_K_M
- llama.cpp: https://github.com/ggml-org/llama.cpp/
- Release de llama.cpp b13560: https://github.com/ggml-org/llama.cpp/releases/tag/b13560

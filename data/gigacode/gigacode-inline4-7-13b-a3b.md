# GigaCode/GigaCode-Inline4.7-13B-A3B

## Resumen

GigaCode-Inline4.7-13B-A3B es un modelo de autocompletado de codigo desarrollado por GigaCode, disenado especificamente para sugerencias inline y relleno de codigo multilinea (fill-in-the-middle). Emplea una arquitectura decoder-only de tipo Mixture-of-Experts (MoE) con aproximadamente 13.500 millones de parametros totales y 3.000 millones de parametros activos por token, atencion Grouped-Query (GQA) y una ventana de contexto de 32.768 tokens.

El modelo se entrena sobre unos 4 billones de tokens de codigo y documentacion, con fecha de corte de conocimiento reportada el 1 de octubre de 2025. Soporta los formatos FIM PSM (Prefix-Suffix-Middle) y SPM (Suffix-Prefix-Middle), e incluye un tokenizador optimizado para codigo con un vocabulario de 65.000 tokens. Es relevante porque cubre un nicho concreto, el autocompletado en editores e IDE, con un modelo MoE disperso que reduce el coste de inferencia frente a un denso de 13.500 millones de parametros.

No es un modelo de chat ni de seguimiento de instrucciones: espera codigo fuente y contexto circundante, no mensajes conversacionales. Su licencia MIT facilita la integracion en herramientas comerciales y pipelines de desarrollo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only MoE (diseno DeepSeek-style routed/shared-expert) con GQA |
| Parametros totales | ~13.525.429.248 (13,5B) |
| Parametros activos | ~3B por token (top-3 de 24 expertos enrutados + 1 experto compartido) |
| Longitud de contexto | 32.768 tokens (compartidos entre entrada y completado generado) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (los pesos se distribuyen en safetensors; cuantizacion no documentada) |
| Idiomas soportados | No disponible (modelo orientado a codigo; no se declaran idiomas naturales) |
| Licencia | MIT |
| Formato de pesos | safetensors (con codigo custom `DeepseekForCausalLM` incluido en el repo) |

Datos adicionales de arquitectura: 28 capas transformer, hidden size 3.072, 24 cabezas de consulta y 8 de clave/valor con dimension de cabeza 128, RoPE con `rope_theta = 100000`, vocabulario de 65.000 tokens cargado mediante `Qwen2Tokenizer`, embeddings de entrada y salida no atados. Las 2 primeras capas son densas (intermediate size 8.192) y las 26 restantes son MoE (intermediate size por experto 2.048). Tamano del repo en el Hub: 54,1 GB.

## Arquitectura y entrenamiento

El modelo sigue un diseno MoE de tipo DeepSeek con expertos enrutados y compartidos, pero con GQA en lugar de Multi-head Latent Attention (MLA). Cada capa MoE selecciona 3 de 24 expertos enrutados por token y anade 1 experto compartido siempre activo. El checkpoint usa una implementacion personalizada `DeepseekForCausalLM` incluida en el propio repositorio, por lo que requiere `trust_remote_code=True`. La model card aclara que esta descripcion arquitectonica no implica que el checkpoint sea un fine-tune de un modelo DeepSeek publico.

El entrenamiento se realizo sobre aproximadamente 4 billones de tokens de codigo y documentacion, con corte de conocimiento el 1 de octubre de 2025. Incluye entrenamiento FIM estructurado y optimizacion de preferencias orientada a completado de codigo para reducir errores de sintaxis, no para convertir el modelo en asistente conversacional. La configuracion registra Transformers 4.55.2 como punto de partida de compatibilidad. No se detallan en la informacion disponible el uso de RLHF/DPO generico ni tecnicas como decodificacion especulativa.

## Capacidades

- Autocompletado de codigo inline y generacion de codigo multilinea mediante fill-in-the-middle.
- Soporte de FIM en dos ordenes: PSM (`<FIM_PRE>{prefix}<FIM_SUF>{suffix}<FIM_MID>`) y SPM (`<FIM_SUF>{suffix}<FIM_PRE>{prefix}<FIM_MID>`).
- Contexto adicional de otros ficheros del repositorio mediante bloques `<FILE_NAME>{path}` y separador `<ENDOFTEXT>`.
- Completado clasico de izquierda a derecha sin marcadores FIM, precedido de la ruta del fichero.
- Refinamiento consciente de sintaxis gracias al entrenamiento FIM estructurado y a la optimizacion de preferencias para completado.
- Tokenizador especifico de codigo con 65.000 tokens.
- No soporta chat ni seguimiento de instrucciones; no requiere plantilla de chat.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Autocompletado en IDE: el modelo recibe el prefijo y el sufijo del fichero actual y genera solo el fragmento intermedio, lo que permite sugerencias inline de una o varias lineas mientras el desarrollador escribe.
- Edicion asistida con SPM: al mantener el sufijo en el prefijo reutilizable del prompt, el editor puede reutilizar la cache KV mientras el usuario extiende el codigo antes del cursor, reduciendo el coste de recomputo en completados interactivos.
- Relleno de funciones a partir de firma y contexto: dado un `def` o una firma de funcion y el codigo posterior, el modelo completa el cuerpo respetando la indentacion y el estilo del fichero.
- Contexto entre ficheros: insertando snippets de ficheros relacionados (por ejemplo `src/helpers.py`) antes del bloque FIM del fichero objetivo, el modelo puede completar llamadas a funciones definidas en otros modulos del repositorio.
- Generacion de tests o codigo repetitivo: completado de izquierda a derecha para plantillas, boilerplate y estructuras repetitivas en ficheros nuevos.
- Integracion en pipelines de revision de codigo: uso del completado FIM para proponer parches o rellenos en regiones marcadas por herramientas de analisis estatico, con parada controlada mediante los tokens de frontera.
- Herramientas de migracion de codigo: rellenar secciones faltantes tras transformaciones automaticas (por ejemplo, cambios de API) usando el sufijo como ancla sintactica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 27 GB solo para pesos, antes de cache KV y activaciones. Los pesos de todos los expertos deben residir en GPU o memoria host; tener 3B activos no implica huella de un denso de 3B.
- GPU recomendadas: A100 40/80 GB, H100 80 GB o GPUs con al menos 32 GB de VRAM para BF16 con margen para cache KV y contexto largo.
- GPU de consumo: no cabe en GPUs de 24 GB en BF16; seria necesario cuantizar (no se documentan formatos de cuantizacion soportados en la informacion disponible).
- Opciones de despliegue: Hugging Face Transformers 4.55.2 con `trust_remote_code=True` y `accelerate`; el repo incluye codigo custom, por lo que conviene fijar `revision` a un commit revisado. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Nota de contexto: los 32.768 tokens se comparten entre entrada y completado generado; hay que reservar espacio para el middle generado al construir el prompt.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni datos de rendimiento frente a alternativas de autocompletado de codigo.

## Limitaciones y advertencias

- No es un modelo de chat ni de instrucciones: usarlo con mensajes conversacionales o plantillas de chat produce resultados fuera de su dominio.
- Riesgo de alucinacion en APIs inexistentes o funciones no definidas en el contexto; el modelo completa segun patrones aprendidos y puede inventar identificadores.
- El contexto de 32.768 tokens es compartido entre prefijo, sufijo, contexto adicional y middle generado; prompts largos reducen el espacio disponible para la completacion.
- Requiere `trust_remote_code=True` y codigo custom `DeepseekForCausalLM`; conviene auditar el codigo y fijar una revision concreta antes de desplegar.
- Compatibilidad declarada con Transformers 4.55.2; versiones posteriores pueden romper la carga del modelo.
- La generacion FIM debe detenerse explicitamente con la lista completa de tokens de frontera (`<ENDOFTEXT>` id 0, `<BEGINTEXT>` id 1, `<FILE_NAME>` id 2, `<FIM_MID>` id 3, `<FIM_PRE>` id 4, `<FIM_SUF>` id 5); solo `<ENDOFTEXT>` es EOS por defecto.
- La convencion SPM es especifica de este modelo (`<FIM_SUF>suffix<FIM_PRE>prefix<FIM_MID>`); no debe sustituirse por la de otras familias.
- No se documentan idiomas naturales soportados ni sesgos conocidos.
- Licencia MIT: permite uso comercial, pero sin garantias; el autor no ofrece soporte ni SLAs.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, lo que indica una validacion comunitaria practicamente nula.

## Enlaces

- Hugging Face: https://huggingface.co/GigaCode/GigaCode-Inline4.7-13B-A3B
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.

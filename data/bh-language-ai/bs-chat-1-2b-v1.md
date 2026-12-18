# BH-Language-AI/bs-chat-1.2b-v1

## Resumen

`bs-chat-1.2b-v1` es un modelo de lenguaje conversacional de 1.234 millones de parametros entrenado desde cero por BH-Language-AI para bosnio, croata y serbio (BCS). Se construyo sobre un preentrenamiento propio de aproximadamente 30.000 millones de tokens BCS (HPLT 3.0, MaCoCu, ParlaMint) con tokenizador y arquitectura propios, y se ajusto con dos fases de SFT sobre datos extractivos derivados de Wikipedia en bosnio.

El modelo persigue un objetivo acotado y explicito: comprobar si un modelo de 1,2B entrenado con ~30B de tokens BCS puede mantener una conversacion util en bosnio sin inventar hechos. Para ello, todas las respuestas factuales del conjunto de SFT son subcadenas literales de articulos de Wikipedia en bosnio, con una invariante de construccion que rechaza cualquier ejemplo cuya respuesta no aparezca en la fuente.

Es relevante como caso de estudio de entrenamiento desde cero para una lengua de recursos medios, con coste muy bajo (1,48 GPU-hora en 4x AMD MI250X) y con una disciplina de evaluacion inusualmente honesta. La propia model card advierte de que ha sido superado por `bs-chat-1.2b-v2`, que anade QA con fundamento y publica el conjunto de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `BsLlmForCausalLM`, estilo Llama: 17 capas, hidden 2304, 18 cabezas x 128, SwiGLU, RMSNorm, RoPE theta=10000, embeddings atados |
| Parametros totales | 1.233.992.448 (1,2B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | bfloat16 (HF), Q8_0 y Q4_K_M (GGUF) |
| Idiomas soportados | bs (bosnio), hr (croata), sr (serbio) |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | safetensors, GGUF |
| Vocabulario | 65.536 (ByteLevel BPE entrenado sobre texto BCS) |
| Plantilla de chat | ninguna; texto plano con el formato `Korisnik:` / `Asistent:` |
| Modelo base | BH-Language-AI/bs-base-1.2b-t20b |
| Tamano del repositorio | 4,6 GB |

## Arquitectura y entrenamiento

La arquitectura es un transformer causal denso de estilo Llama implementado en codigo propio (`modeling_bs.py`, requiere `trust_remote_code=True`): 17 capas, dimension oculta de 2304, 18 cabezas de atencion de 128 dimensiones, activacion SwiGLU, normalizacion RMSNorm, embeddings rotatorios con theta=10000 y pesos de embedding atados. El tokenizador es un ByteLevel BPE de 65.536 entradas entrenado especificamente sobre texto BCS.

El preentrenamiento del modelo base cubre unos 30.000 millones de tokens procedentes de HPLT 3.0, MaCoCu y ParlaMint, todos con licencias CC0 o CC BY 4.0. Sobre esa base se aplicaron dos etapas de SFT: la etapa "chat v3" con 30.577 ejemplos, 1800 pasos, learning rate 8e-5, 32 minutos de reloj y `val_loss` de 0,9004; y la etapa "chat v4" con 59.348 ejemplos, 700 pasos, learning rate 3e-5, 12,5 minutos y `val_loss` de 0,3266. El entrenamiento se ejecuto en 4 AMD MI250X GCD (LUMI) con DDP y bf16, a 31.000 tokens por segundo, con un coste total de 1,48 GPU-hora. El codigo de entrenamiento es `sft_chat.py`, con pre-tokenizacion, enmascarado de la perdida sobre la parte `Korisnik:` y checkpoints por paso.

El diseno del conjunto de SFT es deliberadamente extractivo: cada respuesta factual es una subcadena literal de un articulo de Wikipedia en bosnio (72.902 articulos extraidos de `bswiki-latest-pages-articles`, 67.371 usados), sin modelo profesor ni hechos sinteticos. No hay plantilla de chat ni tokens especiales: el prompt se concatena como texto plano `Korisnik: <pregunta>\nAsistent: <respuesta></s>`.

## Capacidades

- Generacion de texto conversacional en bosnio, croata y serbio, con turnos cortos y respuestas concisas.
- Resumen extractivo: copia literal de frases del texto de entrada, con fidelidad alta en modo copia.
- Listas de hechos: genera vinetas si se le pide de forma explicita ("svaku u novi red").
- Rechazo de preguntas sin respaldo: responde con una negativa cuando el dato no esta en sus fuentes (por ejemplo, cifras de facturacion o numeros de registro).
- Emision de llamadas a herramientas en texto: produce JSON valido dentro de etiquetas `tool_call`, aunque nada lo ejecuta.
- Restauracion de diacriticos bosnios (c, ć, ž, š, đ).
- Identidad y autodescripcion: conoce su nombre, numero de parametros y limitaciones.
- No dispone de vision, audio, modo de razonamiento extendido, recuperacion ni acceso a internet.

## Casos de uso

- Asistente conversacional en bosnio para dominios acotados: el modelo mantiene dialogos breves con el formato `Korisnik:` / `Asistent:` y rechaza preguntas fuera de su cobertura, lo que lo hace adecuado para prototipos de atencion al cliente en BCS donde la abstenccion es preferible a la invencion.
- Resumen extractivo de documentos cortos: con 1024 tokens de contexto, puede condensar noticias o parrafos administrativos copiando las frases mas relevantes, util para pipelines de indexacion donde se prioriza la fidelidad literal sobre la paráfrasis.
- Generacion de vinetas a partir de texto: extrayendo hechos de un articulo o ficha en listas, siempre que la instruccion indique explicitamente el formato de lista.
- Clasificacion y normalizacion de texto BCS: tareas de reescritura superficial como restaurar diacriticos o reformatear mensajes de cliente, donde el modelo no necesita conocimiento externo.
- Prototipado de agentes con tool calling en texto: el modelo emite JSON valido en etiquetas `tool_call` que un orquestador externo puede parsear y ejecutar, util para validar disenos de esquemas de herramientas en lenguas del sur de Europa.
- Investigacion sobre entrenamiento desde cero en lenguas de recursos medios: sirve como referencia reproducible de coste (1,48 GPU-hora de SFT), tokenizador propio y disciplina de datos extractivos para experimentos academicos.
- Base para fine-tuning posterior en dominio: al ser un modelo pequeno con licencia CC BY-SA 4.0, puede adaptarse a tareas especificas de BCS con recursos modestos en una sola GPU consumer.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar en la informacion disponible. La model card incluye una prueba de humo manual de 17 casos con decodificacion greedy (`temperature=0`, sin penalizaciones de repeticion) sobre el checkpoint final:

| Grupo | Resultado |
|---|---|
| IDENT (quien eres, cuantos parametros, que puedes hacer) | 4/4 |
| GREET (saludo, agradecimiento) | 2/2 |
| FACT (PDV, Sarajevo) | 2/2 |
| BIZ (mensaje de cliente, disculpa por retraso) | 2/2 |
| REFUSE (facturacion desconocida, numero de registro, precio no verificable) | 3/3 |
| COPY (resumen literal de una frase, 3 vinetas de hechos) | 2/2 |
| DIACR (restaurar c/ć/ž/š/đ) | 1/1 |
| TOOL (emitir JSON de `tool_call`) | 1/1 |
| Total | 17/17 |

El propio autor advierte de que esta tabla es una prueba de humo escrita a mano y no un benchmark: en una evaluacion retenida de 452 elementos, la misma familia de modelos obtuvo entre 47 % y 60 % de macro-puntuacion. La version v2 anade QA con fundamento (92,9 %) y publica el conjunto de evaluacion y los scripts.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 2,5 GB en bfloat16 (1,23B parametros mas cache KV para 1024 tokens), aproximadamente 1,3 GB en Q8_0 y unos 0,8-1 GB en Q4_K_M.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para bfloat16; el modelo se entreno en AMD MI250X, pero la inferencia es viable en hardware mucho menor.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o similares; en Q4_K_M puede ejecutarse incluso en CPU con llama.cpp.
- Opciones de despliegue: transformers con `trust_remote_code=True`, llama.cpp y Ollama mediante los ficheros GGUF (Q8_0 y Q4_K_M), y servidores compatibles con endpoints de Hugging Face.
- Latencia y throughput estimados: no disponible para inferencia; el autor solo reporta 31.000 tokens por segundo durante el entrenamiento en 4 MI250X.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Rendimiento publicado |
|---|---|---|---|---|---|
| bs-chat-1.2b-v1 | 1,2B | 1024 | bs, hr, sr | CC BY-SA 4.0 | 17/17 en prueba de humo propia; 47-60 % macro en evaluacion retenida de 452 items |
| bs-chat-1.2b-v2 | 1,2B | no disponible | bs, hr, sr | CC BY-SA 4.0 | 92,9 % en QA con fundamento; sustituye a v1 |
| bs-base-1.2b-t20b | 1,2B | no disponible | bs, hr, sr | no disponible | `val_loss` base de 2,2363; es el modelo base de v1 |

No se dispone de datos publicados de modelos comparables de otros autores en la misma categoria (1-2B, BCS) en la informacion proporcionada.

## Limitaciones y advertencias

- Los resumenes son extractivos: el modelo copia frases literales y, si se le pide reescribir, corrompe palabras; la fidelidad de copia es el techo conocido a 1,2B.
- Las listas requieren instruccion explicita; sin ella devuelve una sola frase.
- Las llamadas a herramientas son solo texto: emite JSON valido en etiquetas `tool_call`, pero nada lo ejecuta.
- Sin internet ni recuperacion: los hechos provienen unicamente del subconjunto de Wikipedia visto en entrenamiento; para el resto deberia rechazar, y en general lo hace.
- El contexto de 1024 tokens trunca documentos largos.
- Los numeros deben tratarse como poco fiables: el modelo imita la forma de estadisticas que ha visto.
- La prueba de 17 casos es una prueba de humo manual y no un benchmark; en una evaluacion retenida de 452 elementos la familia obtuvo 47-60 % macro.
- La licencia CC BY-SA 4.0 impone atribucion y compartir bajo la misma licencia las obras derivadas; revisar compatibilidad antes de uso comercial propietario.
- Requiere `trust_remote_code=True` por arquitectura personalizada, lo que implica ejecutar codigo del repositorio.
- El modelo esta marcado como superado por `bs-chat-1.2b-v2`; para nuevos desarrollos se recomienda evaluar la version v2.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible, aunque el entrenamiento con datos de Wikipedia y corpus parlamentarios BCS puede reflejar los sesgos de esas fuentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BH-Language-AI/bs-chat-1.2b-v1
- Version v2 (sucesora): https://huggingface.co/BH-Language-AI/bs-chat-1.2b-v2
- Modelo base: https://huggingface.co/BH-Language-AI/bs-base-1.2b-t20b
- ClaimBench (proyecto relacionado sobre disciplina de evidencia): https://github.com/renatoschust-dot/claimbench

# kingjones777/LFM2-8B-A1B-ROCmFPX-GGUF

## Resumen

LFM2-8B-A1B-ROCmFPX-GGUF es un conjunto de cuantizaciones GGUF del modelo LiquidAI/LFM2-8B-A1B, un transformer de tipo mezcla de expertos (MoE) desarrollado por Liquid AI. El repositorio lo publica el usuario kingjones777 y su interes principal no esta en los pesos originales, sino en los formatos de cuantizacion empleados: ROCmFP4 y ROCmFPX, variantes de GGUF disenadas especificamente para GPUs integradas AMD gfx1151 (Ryzen AI MAX+ 395, arquitectura Strix Halo). El modelo base tiene 8.339.930.560 parametros totales y alrededor de 1.000 millones activos por token, con 24 capas, dimension oculta de 2048 y 32 expertos.

La relevancia de esta publicacion es practica: permite ejecutar un modelo MoE de 8B en hardware de consumo AMD con memoria unificada, algo que con llama.cpp estandar y cuantizaciones convencionales resulta menos eficiente en ese silicio concreto. El autor reporta velocidades de decodificacion de entre 102 y 146 tokens por segundo segun la cuantizacion, medidas sobre un Ryzen AI MAX+ 395 con 128 GB de memoria.

Conviene subrayar que estos ficheros no cargan en llama.cpp de serie: los tipos ROCmFP4 y ROCmFPX solo existen en el fork charlie12345/ROCmFPX, y el motor de inferencia recomendado es Super Roc, del propio autor. La licencia heredada es lfm1.0, con restricciones que deben revisarse antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (LFM2), 24 capas, hidden 2048, 32 expertos |
| Parametros totales | 8.339.930.560 |
| Parametros activos | ~1B por token |
| Longitud de contexto | 128.000 tokens (cargado en la medicion de Super Roc); contexto nativo del modelo base no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_0_ROCMFP4_COHERENT (ftype 102), Q6_0_ROCMFPX_AGENT (ftype 114), Q8_0_ROCMFPX (ftype 111), Q8_0_ROCMFPX_AGENT (ftype 115) |
| Idiomas soportados | Ingles (en) |
| Licencia | lfm1.0 (other) |
| Formato de pesos | GGUF (variantes ROCmFP4 / ROCmFPX) |
| Tamanos de fichero | 4,41 GiB / 7,14 GiB / 8,02 GiB / 8,13 GiB |
| Bits por peso (bpw) | 4,54 / 7,35 / 8,26 / 8,37 |
| Fuente de cuantizacion | BF16 GGUF de unsloth/LFM2-8B-A1B-GGUF |
| Decodificacion especulativa | No (sin tensores MTP / EAGLE / nextn) |
| Hardware objetivo | AMD gfx1151 (Ryzen AI MAX+ 395 / Strix Halo) |
| Tamano del repo | 29,7 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 24 capas, dimension oculta de 2048 y 32 expertos, del que se activan aproximadamente 1.000 millones de parametros por token sobre un total de 8.340 millones. Esta relacion de activacion permite un rendimiento de decodificacion propio de un modelo de 1B con una calidad asociada a un modelo de 8B. La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO; esos datos corresponden a la model card original de Liquid AI, que no se ha incluido en la busqueda.

La aportacion tecnica de este repositorio es la cuantizacion. Los pesos se generan a partir de un GGUF en BF16, es decir, de una fuente sin perdida y no de una recuantizacion de una build de menor precision. Los formatos ROCmFP4 y ROCmFPX solo estan implementados en el fork charlie12345/ROCmFPX de llama.cpp; con llama.cpp estandar el cargador devuelve `invalid ggml type`. Las variantes etiquetadas como AGENT (6 y 8 bits) mantienen mas tensores en mayor precision para favorecer la coherencia en el enrutado de tool calls; no existe variante AGENT en 4 bits porque esa receta no esta definida en la familia 100-106. El embedding esta atado, de modo que los ficheros no incluyen un `output.weight` separado: la proteccion de la cabeza se aplica mediante `--token-embedding-type`, con `token_embd` en Q6_K para la build de 4 bits y en Q8_0 para las de 6 y 8 bits.

## Capacidades

- Generacion de texto conversacional en ingles, con soporte de plantilla de chat y modo de razonamiento activable por peticion mediante `chat_template_kwargs.enable_thinking` (etiquetas think).
- Razonamiento aritmetico y factual basico: el autor verifica 17x23 = 391, capital de Japon = Tokio y dias de 2024 = 366 en las cuatro cuantizaciones.
- Tool calling / function calling: las builds AGENT estan disenadas para enrutado de llamadas a herramientas; en la medicion de Super Roc se obtienen 7/8 aciertos tanto en modo required como en modo auto.
- Uso como agente multi-paso: el contexto cargado de 128.000 tokens y la cache de prompt (4.833 de 4.853 tokens reutilizados en el segundo turno) facilitan conversaciones largas y flujos encadenados.
- Generacion de codigo: se reportan 165,9 tok/s de media en dos prompts de codigo.
- Capacidades multimodales, de vision o de audio: no disponibles en la informacion proporcionada.
- Cobertura multilingue: limitada al ingles segun la etiqueta de idioma del repositorio.

## Casos de uso

- Asistente local en un Ryzen AI MAX+ 395: con la cuantizacion Q4_0_ROCMFP4_COHERENT (4,41 GiB) el modelo cabe holgadamente en los 128 GB de memoria unificada y deja espacio para el sistema y otros procesos, con 146 tok/s de decodificacion.
- Automatizacion de agentes con tool calling: la build Q6_0_ROCMFPX_AGENT (7,14 GiB) mantiene mas tensores en alta precision y esta pensada para enrutar llamadas a funciones con coherencia, lo que encaja en orquestadores que consultan APIs o bases de datos.
- Asistencia de codigo en estacion de trabajo: los 165,9 tok/s en generacion de codigo permiten autocompletado y explicacion de fragmentos en un IDE local sin depender de la nube.
- Procesamiento de documentos largos: con 128.000 tokens de contexto cargado y cache de prompt eficiente, es viable resumir o extraer informacion de expedientes extensos en una sola sesion.
- Chat de atencion al cliente autoalojado: el modo conversacional con contexto largo y la velocidad de prompt (3.750 tok/s con 1K de entrada) permiten conversaciones multi-turno con baja latencia percibida.
- Laboratorio de cuantizacion en AMD: util para evaluar el impacto de ROCmFP4 frente a ROCmFPX en calidad y velocidad sobre gfx1151, comparando las cuatro builds con el mismo prompt.
- Despliegue integrado con Lemonade: el autor documenta la integracion mediante `lemonade pull` y `lemonade chat`, lo que facilita probar el modelo en un entorno de escritorio sin configurar llama.cpp a mano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor mide velocidad de inferencia y correccion basica, no calidad frente al BF16.

| Metrica | Q4_0_ROCMFP4_COHERENT | Q6_0_ROCMFPX_AGENT | Q8_0_ROCMFPX | Q8_0_ROCMFPX_AGENT |
|---|---|---|---|---|
| Tamano | 4,41 GiB | 7,14 GiB | 8,02 GiB | 8,13 GiB |
| bpw | 4,54 | 7,35 | 8,26 | 8,37 |
| Decodificacion (tok/s, mediana de 3) | 146,61 | 104,09 | 102,97 | 104,31 |
| Correccion (3 pruebas) | 3/3 | 3/3 | 3/3 | 3/3 |

Medido en Ryzen AI MAX+ 395 (gfx1151, ROCm) con `-ngl 999 -c 4096 -fa on -fit off`, mediana de 3 ejecuciones descartando el calentamiento, maquina en reposo.

Metricas adicionales con Super Roc 0.20.1 sobre la build de 4 bits:

| Metrica | Valor |
|---|---|
| Tiempo de carga | 1 s |
| Prompt tok/s (p1k) | 3.750,0 |
| Prompt tok/s (p8k) | 2.886,6 |
| Generacion tok/s (p1k) | 160,35 |
| Generacion tok/s (p8k) | 134,17 |
| Generacion de codigo tok/s | 165,9 (media de 2 prompts) |
| Tool calls (required / auto) | 7/8 / 7/8 |
| Cache de prompt turno 2 | 4.833 / 4.853 tokens |
| Contexto cargado | 128.000 tokens |
| Drafter | desactivado |

No se realizaron pruebas de perplejidad, comparacion de calidad contra BF16, pruebas de contexto largo ni evaluacion formal de tool calling.

## Requisitos de hardware

- VRAM o memoria unificada: entre 4,41 GiB y 8,13 GiB para los pesos, mas overhead de contexto KV; con 128.000 tokens de contexto el consumo adicional es significativo y conviene reservar al menos 16-24 GB en total.
- GPU objetivo: AMD gfx1151 (Ryzen AI MAX+ 395 / Strix Halo). No hay datos de funcionamiento en A100, H100 ni RTX 4090 con estos formatos.
- GPU de consumo: si, en APUs Strix Halo con memoria unificada de 128 GB. En GPUs discretas convencionales los tipos ROCmFP4/ROCmFPX no estan soportados por llama.cpp estandar.
- Despliegue: Super Roc (motor del autor), fork charlie12345/ROCmFPX de llama.cpp, e integracion con Lemonade mediante `lemonade config set llamacpp.rocm_bin` y `lemonade pull`. vLLM y TGI no estan contemplados en la informacion disponible.
- Latencia y throughput: 160,35 tok/s de generacion con 1K de prompt y 134,17 tok/s con 8K; 3.750 tok/s de procesamiento de prompt a 1K. Carga del modelo en 1 s.
- Almacenamiento: el repo completo ocupa 29,7 GB, aunque basta con descargar el fichero de la cuantizacion elegida.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|---|
| LFM2-8B-A1B-ROCmFPX (este) | 8,34B | ~1B | 128K cargado | GGUF ROCmFP4/FPX | lfm1.0 | Optimizado para gfx1151; 103-147 tok/s |
| LiquidAI/LFM2-8B-A1B (original) | 8,34B | ~1B | no disponible | safetensors / BF16 | lfm1.0 | Pesos de referencia, sin cuantizar |
| unsloth/LFM2-8B-A1B-GGUF | 8,34B | ~1B | no disponible | GGUF estandar | lfm1.0 | Fuente BF16 de estas cuantizaciones; compatible con llama.cpp estandar |

No se dispone de datos de benchmarks que permitan comparar calidad frente a otros modelos de la misma categoria. La comparacion disponible es de formato, licencia y velocidad en el hardware objetivo.

## Limitaciones y advertencias

- Los ficheros no cargan en llama.cpp estandar: requieren el fork charlie12345/ROCmFPX o Super Roc. Los comandos de "Use this model" autogenerados por Hugging Face no son validos.
- Sin decodificacion especulativa: no hay tensores MTP, EAGLE ni nextn, por lo que no cabe esperar aceleraciones de ese tipo.
- No se ha medido perplejidad ni comparado la calidad contra el BF16 de origen; el degradado por cuantizacion en la build de 4 bits es desconocido.
- No se han realizado pruebas de contexto largo pese a cargarse 128.000 tokens; el comportamiento mas alla de la ventana evaluada no esta verificado.
- No se ha evaluado formalmente el tool calling: el 7/8 reportado proviene de una unica medicion y las builds AGENT estan nombradas para esa funcion, no certificadas.
- Idioma limitado al ingles; el rendimiento en castellano no esta documentado.
- Licencia lfm1.0 heredada de Liquid AI, con posibles restricciones de uso comercial que deben consultarse antes de desplegar en produccion.
- Riesgo de alucinacion inherente a un modelo de este tamano, agravado por la falta de evaluaciones de calidad publicadas.
- Sesgos: no documentados en la informacion disponible.
- Ecosistema muy especifico: depende de un fork y de un motor mantenidos por la comunidad, con riesgo de soporte y de compatibilidad futura.
- El repositorio tiene 170 descargas y 0 likes, lo que indica una validacion externa muy limitada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/LFM2-8B-A1B-ROCmFPX-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM2-8B-A1B
- Fuente BF16 de las cuantizaciones: https://huggingface.co/unsloth/LFM2-8B-A1B-GGUF
- Fork de llama.cpp con soporte ROCmFPX: https://github.com/charlie12345/ROCmFPX
- Motor Super Roc: https://github.com/kingjones30/superroc
- Documentacion de integracion con Lemonade: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md

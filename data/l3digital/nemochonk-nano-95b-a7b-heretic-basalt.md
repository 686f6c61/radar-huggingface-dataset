# L3Digital/NemoChonk-Nano-95B-A7B-Heretic-Basalt

## Resumen

NemoChonk-Nano-95B-A7B-Heretic-Basalt es un pack nativo MXFP4 para el motor de inferencia Basalt, generado por L3Digital a partir del checkpoint consolidado `synthetic0x/NemoChonk-Nano-95B-A7B-Heretic`. Ese checkpoint es a su vez una edicion "uncensored" (abliterada, sin rechazos) del modelo Mistral 5 Nano Preview de Mistral AI, un transformer de mezcla de expertos (MoE) de 95B parametros totales y unos 7B activos por token, con entrada de texto e imagen.

El pack empaqueta en un unico archivo de 55,15 GiB (59.214.119.852 bytes) los expertos enrutados en MXFP4, el resto de tensores en MXFP8/BF16/F32, la torre de vision y el drafter MTP de Mistral. El modelo razona siempre antes de responder, con niveles de esfuerzo `low`, `high` y `max`, y declara una ventana de contexto de 1.048.576 tokens.

Su relevancia actual radica en que combina contexto de un millon de tokens, capacidades multimodales y tool calling en un unico archivo de 55,15 GiB, con validaciones publicadas por el conversor (GSM8K, HumanEval, GPQA Diamond, MMMU, tool-eval-bench) y mediciones de memoria y velocidad sobre una RTX PRO 6000 Blackwell. Es una conversion independiente, no avalada por Mistral AI ni por synthetic0x.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE) con atencion dispersa, mixers DeltaProduct, torre de vision y drafter MTP; 28 capas MoE y bloque MTP (29 capas de 512 expertos = 14.848 expertos) |
| Parametros totales | 95B |
| Parametros activos | ~7B por token |
| Longitud de contexto | 1.048.576 tokens (entrada mas larga probada: 1.028.461 tokens) |
| Tipos de cuantizacion | MXFP4 en expertos enrutados; MXFP8 en 159 tensores (atencion dispersa e indexador, expertos compartidos, MLPs densos, proyeccion de entrada MTP, proyecciones del mixer DeltaProduct, cabeza de salida); BF16 y F32 en el resto. Sin variante de 8 bits |
| Idiomas soportados | No disponible |
| Licencia | `mistral-5-ecosystem-open-weight-license` (etiqueta Hub: `other`) |
| Formato de pesos | Pack Basalt nativo (formato version 2, 8 secciones); 1 archivo de 55,15 GiB. Requiere Basalt 0.9.0 o posterior (recomendado 0.10.0) |

## Arquitectura y entrenamiento

El modelo base es Mistral 5 Nano Preview, un MoE de 95B parametros con ~7B activos por token. La arquitectura incluye 28 capas MoE cuyos expertos enrutados suman 14.848 expertos (512 por capa, incluido el bloque MTP), con 3.342.336 bytes por experto en MXFP4 (49.627.004.928 bytes en total). Ademas de los expertos enrutados, el checkpoint contiene 159 tensores cuantizados a MXFP8 (atencion dispersa y consultas del indexador, expertos compartidos, MLPs densos, proyeccion de entrada del MTP, proyecciones del mixer DeltaProduct y cabeza de salida) y 253 tensores adicionales en BF16/F32.

La edicion `Heretic` de synthetic0x es una modificacion abliterada (sin rechazos) del checkpoint original, con la torre de vision y el drafter MTP preservados. El pack se genero con el conversor oficial de Basalt en la etiqueta `v0.9.0`, sin modificar, a partir del checkpoint consolidado en safetensors; la verificacion `--verify` del conversor paso. No se dispone de datos sobre numero de tokens de entrenamiento, composicion del dataset ni metodos de alineacion (RLHF/DPO) en la informacion proporcionada.

## Capacidades

- Generacion de texto con razonamiento siempre activo y niveles de esfuerzo `low`, `high` y `max`.
- Entrada multimodal de texto e imagen (pipeline `image-text-to-text`) con torre de vision integrada.
- Tool calling y function calling: media de 94,7 sobre 100 en tool-eval-bench en tres ejecuciones con el muestreo de Mistral (el modelo original obtiene 97,3); la puerta de seguridad de la herramienta fallo en las tres ejecuciones.
- Razonamiento multi-paso y uso en agentes, con decodificacion especulativa mediante el drafter MTP activada por defecto.
- Contexto largo de hasta 1.048.576 tokens, validado con recuperacion de needles a 1.028.461 tokens (2 de 2 encontrados).
- Servicio concurrente: hasta 16 peticiones simultaneas probadas.
- Edicion uncensored/abliterated: 0 rechazos en 100 consultas evaluadas por un juez modelo.

## Casos de uso

- Analisis de repositorios y documentacion extensa: con 1.048.576 tokens de contexto, puede ingerir bases de codigo completas o manuales tecnicos en una sola peticion y responder preguntas cruzando secciones.
- Agentes de automatizacion con herramientas: su rendimiento de 94,7/100 en tool-eval-bench permite orquestar llamadas a APIs en pipelines multi-paso, siempre con controles de seguridad externos ya que la puerta de seguridad fallo en todas las pruebas.
- Generacion y revision de codigo en produccion: la precision de 98,2% en HumanEval lo hace apto para asistencia de codigo y revision automatizada en CI/CD.
- Razonamiento matematico y cientifico: el 97,5% en las primeras 200 preguntas de GSM8K y el 90,4% en GPQA Diamond (179 de 198) lo hacen util para tutoria tecnica y resolucion de problemas de posgrado.
- Analisis de documentos con imagenes: el 84,8% en MMMU (718 de 847) permite extraer informacion de graficos, capturas y tablas combinados con texto largo.
- Atencion al cliente automatizada multi-turno: la ventana de un millon de tokens permite mantener el historial completo de una conversacion sin truncado, con hasta 16 peticiones concurrentes.
- Investigacion sobre modelos sin rechazos: para estudios de sesgos y comportamiento de modelos abliterados en entornos controlados.

## Benchmarks y rendimiento

Resultados declarados por el conversor; ejecuciones individuales salvo tool calling (tres ejecuciones):

| Benchmark | Resultado | Notas |
|---|---|---|
| GSM8K (primeros 200 problemas de test) | 97,5% | Una ejecucion |
| HumanEval | 98,2% | Una ejecucion |
| GPQA Diamond | 90,4% (179 de 198) | Una ejecucion; desglose por nivel de esfuerzo disponible en la model card |
| MMMU | 84,8% (718 de 847) | Una ejecucion |
| tool-eval-bench | Media 94,7/100 | Tres ejecuciones; original 97,3; puerta de seguridad fallo en las tres |
| Rechazos (juez modelo) | 0 de 100 | Realizado por el juez |
| Recuperacion en contexto completo | 2 de 2 needles | Entrada de 1.028.461 tokens |

La model card incluye ademas mediciones de velocidad (llama-benchy 0.4.0), con Basalt 0.10.0 y sin el, no reproducidas aqui por no detallarse cifras concretas en la informacion proporcionada.

## Requisitos de hardware

- VRAM medida: 52,1 GiB tras carga sin cache sobre una RTX PRO 6000 Blackwell (96 GB); pico de 65,2 GiB al leer una peticion de 1.028.461 tokens; 46,3 GiB de RAM de host para los expertos.
- GPU recomendadas: RTX PRO 6000 Blackwell (96 GB), unico hardware testeado por el conversor. No hay pruebas publicadas en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: no disponible (tarjetas menores no probadas; solo emulado en la misma tarjeta con Basalt 0.10.0).
- Opciones de despliegue: exclusivamente el motor Basalt (0.9.0 minimo, 0.10.0 recomendado); no hay pesos GGUF, safetensors ni otras variantes publicadas en este repo.
- Latencia y throughput: no disponible en cifras concretas; la model card referencia resultados de llama-benchy y de un benchmark propio de Basalt.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Heretic-Basalt | 95B totales / ~7B activos | 1.048.576 | mistral-5-ecosystem-open-weight-license | Pack Basalt MXFP4, 55,15 GiB |
| NemoChonk-Nano-95B-A7B-Heretic (original de synthetic0x) | 95B totales / ~7B activos | No disponible | No disponible | Safetensors consolidados en el Hub |
| jesdga/Mistral-5-Nano-Basalt (modelo stock) | 95B totales / ~7B activos | No disponible | Mistral 5 | Pack Basalt del autor del motor |
| Mistral 5 Nano Preview | 95B totales / ~7B activos | No disponible | Mistral 5 | Modelo original de Mistral AI |

Rendimiento comparado: el modelo original obtiene 97,3 en tool-eval-bench frente a 94,7 de esta edicion; no hay otras cifras comparativas publicadas en la informacion disponible.

## Limitaciones y advertencias

- Al ser una edicion abliterated, puede producir contenido que el modelo original rechazaria; no es apta para despliegues sin filtros de seguridad propios.
- La puerta de seguridad de tool-eval-bench fallo en las tres ejecuciones; en produccion con herramientas reales deben existir validaciones externas de acciones.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- Los benchmarks son ejecuciones individuales (salvo tool calling), por lo que su robustez estadistica es limitada.
- Requiere el motor Basalt 0.9.0 o superior y no tiene variantes GGUF ni safetensors en este repositorio; solo una GPU (RTX PRO 6000 Blackwell) ha sido probada.
- Semanas de latencia y comportamiento en GPU de consumo no estan validados.
- La licencia `mistral-5-ecosystem-open-weight-license` impone condiciones propias; revisar el archivo LICENSE antes de uso comercial. La conversion no esta avalada por Mistral AI, synthetic0x ni el autor de Basalt.
- Idiomas soportados no detallados; el comportamiento multilingue no esta validado en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/L3Digital/NemoChonk-Nano-95B-A7B-Heretic-Basalt
- Modelo base (Heretic de synthetic0x): https://huggingface.co/synthetic0x/NemoChonk-Nano-95B-A7B-Heretic
- Pack stock de jesdga: https://huggingface.co/jesdga/Mistral-5-Nano-Basalt
- Motor Basalt: https://github.com/jesdga95/basalt
- Coleccion de packs de L3Digital: https://huggingface.co/collections/L3Digital/l3digital-basalt-model-packs-6b26c418c84a04a63bc61e29
- Perfil del conversor: https://huggingface.co/L3Digital

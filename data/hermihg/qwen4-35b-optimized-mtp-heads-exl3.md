# HermiHg/Qwen4-35B-optimized-mtp-heads-exl3

## Resumen

Qwen4-35B-optimized-mtp-heads-exl3 es un sidecar de pesos para el cabezal MTP (multi-token prediction) del modelo Qwen4-35B-A3B, publicado por el usuario HermiHg. No es un modelo independiente: contiene unicamente los tensores `mtp.*` (proyecciones de entrada, un bloque de atencion con indexer de atencion dispersa, el experto compartido y los 256 expertos enrutados) cuantizados en EXL3 con precision mixta por grupo, y esta pensado para sustituir al cabezal MTP integrado en el modelo base cuando se ejecuta decodificacion especulativa con exllamav3.

El modelo base, Qwen4-35B-A3B, es un MoE de Qwen con 256 expertos (8 enrutados + 1 compartido por token). El sidecar se apoya en esa arquitectura: el cabezal MTP propone tokens, el modelo objetivo los verifica y la decodificacion se mantiene sin perdida (la salida aceptada es identica a la del objetivo). Lo que cambia es la velocidad y el consumo de VRAM del drafter.

La relevancia actual es doble: por un lado, es una publicacion provisional de un modelo muy reciente (creado el 7 de diciembre de 2026) con una sola receta validada, deliberadamente mas grande de lo necesario; por otro, documenta una mejora medible en cargas de edicion de codigo (longitud media de borrador de ~2-3 a ~4-5 tokens por paso de verificacion, con 70-85 % de aceptacion). El repositorio ocupa 0,4 GB y se distribuye bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabezal MTP (multi-token prediction) para modelo MoE; cuantizacion EXL3 con precision mixta por grupo |
| Parametros totales | no disponible (el sidecar pesa 387,28 MiB, 3,84 bpw efectivos; el modelo base no se detalla en la informacion) |
| Parametros activos | no disponible (el base usa 8 expertos enrutados + 1 compartido por token sobre 256 expertos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 por grupo: 8 bits en `input_fc`, `attn`, `indexer` y `shared`; 2,5 bits en `egateup`; 5 bits en `edown`; `aux` en automatico |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (ficheros `mtp-*.safetensors`) |

## Arquitectura y entrenamiento

El sidecar replica la estructura del cabezal MTP del modelo base: proyecciones de entrada `fc_embedding` y `fc_hidden`, un bloque de atencion que incluye el `indexer` de atencion dispersa, el experto compartido siempre activo y los 256 expertos enrutados con FFN fusionada `gate`+`up` (`egateup`) y `down` (`edown`). Las normas, las hiperconexiones y las compuertas del router se mantienen a precision completa; solo se cuantizan los grupos indicados. El grueso del presupuesto de tamano recae en la FFN de expertos enrutados, mientras que los grupos pequenos y criticos para la calidad se mantienen a 8 bits.

No se dispone de informacion sobre el proceso de entrenamiento del cabezal MTP original (numero de tokens, composicion del dataset, RLHF/DPO). La aportacion tecnica de este repositorio es la receta de cuantizacion EXL3 con asignacion de bits por grupo y el mecanismo de sidecar: exllamav3 carga los safetensors del directorio en orden alfabetico y los tensores de un fichero posterior sombrean a los anteriores, de modo que `mtp-*.safetensors` se situa despues de `model-*.safetensors` del base y reemplaza el cabezal integrado. El autor senala que los tensores `mtp.*` originales del base quedan como peso muerto y pueden eliminarse para recuperar espacio.

## Capacidades

- Decodificacion especulativa sin perdida: el cabezal propone tokens y el modelo objetivo los verifica; la salida aceptada es identica a la del objetivo.
- Borrador multi-token con aceptacion del 70-85 % en cargas de edicion de codigo y longitud media de borrador de ~4-5 tokens por paso de verificacion.
- Reduccion de VRAM del drafter gracias a la cuantizacion de baja precision (3,84 bpw efectivos).
- Compatibilidad con Qwen4-35B-A3B y cualquier derivado construido sobre esa base, al compartir la definicion arquitectonica del cabezal.
- Integracion con exllamav3 mediante `--mtp` o configuracion de MTP drafting en tabbyAPI.
- No es un modelo de generacion autonoma: no realiza tool calling, razonamiento ni generacion de texto por si mismo.

## Casos de uso

- Servidores de inferencia con decodificacion especulativa: copiar el fichero `mtp-*.safetensors` al directorio del modelo base y lanzar exllamav3 con `--mtp` para acelerar la generacion sin alterar la salida.
- Edicion de codigo asistida: el autor mide la mejora precisamente en cargas de edicion de codigo, donde el borrador alcanza ~4-5 tokens por paso con 70-85 % de aceptacion, lo que reduce el numero de pasos de verificacion.
- Despliegue en VRAM ajustada: al ocupar 387,28 MiB y sombrear el cabezal original, permite liberar el espacio de los tensores `mtp.*` del base y reasignarlo a cache KV u otros componentes.
- Sustitucion de cabezales MTP integrados en pipelines existentes: cualquier instalacion de Qwen4-35B-A3B en exllamav3 puede adoptar el sidecar sin cambiar el modelo objetivo.
- Experimentacion con cuantizacion de baja precision en componentes de decodificacion especulativa: la receta por grupo (8 / 2,5 / 5 bits) sirve como referencia para estudiar el equilibrio entre tamano y aceptacion.
- Servicio en tabbyAPI: configurar MTP drafting en tabbyAPI para exponer el modelo base con el drafter optimizado a traves de su API compatible con OpenAI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks completos en la informacion disponible. El autor solo reporta una observacion en una unica carga de trabajo (edicion de codigo):

| Metrica | Valor reportado |
|---|---|
| Longitud media de borrador (antes) | ~2-3 tokens por paso de verificacion |
| Longitud media de borrador (con este cabezal) | ~4-5 tokens por paso de verificacion |
| Tasa de aceptacion | 70-85 % |
| Tamano del checkpoint | 387,28 MiB (3,84 bpw efectivos) |

El propio autor advierte que se trata de una observacion de una sola carga de trabajo y que las curvas de aceptacion frente a tamano y la suite de benchmarks llegaran con las recetas optimizadas.

## Requisitos de hardware

- VRAM adicional para el drafter: 387,28 MiB para el checkpoint actual; puede reducirse con las recetas mas ajustadas anunciadas.
- GPU: no se especifican modelos concretos; el requisito viene determinado por el modelo base Qwen4-35B-A3B, no por el sidecar.
- GPU de consumo: el sidecar en si es ligero, pero la viabilidad en GPU de consumo depende del modelo base y de su cuantizacion.
- Despliegue: exllamav3 (con `--mtp`) y tabbyAPI (MTP drafting). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la mejora esperada es un mayor numero de tokens aceptados por paso de verificacion, pero no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Precision | Licencia | Estado |
|---|---|---|---|---|---|
| Qwen4-35B-optimized-mtp-heads-exl3 | Sidecar de cabezal MTP cuantizado (EXL3) | 387,28 MiB (3,84 bpw) | Mixta por grupo | Apache-2.0 | Provisional, 1 receta validada |
| Qwen3.8-Flash-Next-Optimized-MTP-Heads-exl3 | Sidecar de cabezal MTP cuantizado (EXL3) | no disponible | no disponible | no disponible | Metodologia hermana citada por el autor |
| Cabezal MTP integrado en Qwen4-35B-A3B | Cabezal MTP original del base | no disponible | Precision completa | Apache-2.0 (base) | Integrado en el modelo base |

No se dispone de datos de rendimiento comparables entre estas opciones en la informacion proporcionada.

## Limitaciones y advertencias

- Publicacion provisional: solo una receta validada y deliberadamente mas grande de lo necesario; el autor anuncia recetas mas ajustadas.
- No es un modelo autonomo: sin el modelo base no genera texto ni ejecuta ninguna tarea.
- Rendimiento medido en una unica carga de trabajo (edicion de codigo); no hay suite de benchmarks ni curvas de aceptacion frente a tamano.
- Dependencia de exllamav3 y de su orden de carga alfabetico; el prefijo `mtp-` es imprescindible para que el sidecar sombree al cabezal del base.
- Sin datos de sesgos, alucinacion o cobertura idiomatica propios; estas caracteristicas heredan del modelo base.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B antes de desplegar en produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validacion independiente por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/HermiHg/Qwen4-35B-optimized-mtp-heads-exl3
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Sidecar hermano (metodologia): https://huggingface.co/HermiHg/Qwen3.8-Flash-Next-Optimized-MTP-Heads-exl3

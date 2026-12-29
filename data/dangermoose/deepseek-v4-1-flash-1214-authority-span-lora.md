# dangermoose/DeepSeek-V4.1-Flash-1214-Authority-Span-LoRA

## Resumen
DeepSeek-V4.1-Flash-1214-Authority-Span-LoRA es un adaptador LoRA de tipo span, entrenado por el usuario dangermoose sobre el modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214`. Su objetivo es neutralizar ataques de inyeccion de prompts indirectos presentes en datos no confiables (correos, facturas, salidas de herramientas, paginas web y texto obtenido por OCR) sin degradar las instrucciones del usuario o del sistema, la comprension factual, las citas literales ni la utilidad general del modelo.

El adaptador se activa exclusivamente sobre intervalos de tokens marcados como no confiables (`untrusted_mask[p] == 1`) mediante la API `span_lora_slot` + `untrusted_spans` del runtime Hyperflare. Fuera de esos intervalos, el kernel fusionado sale antes de tocar los pesos LoRA, lo que deja los tokens confiables y todos los tokens de decodificacion intactos a nivel de bit (`0-ULP`). Segun la model card, esto evita un modo de fallo habitual de los adaptadores globales, que atenuan las instrucciones legitimas del usuario cuando se aplican a todo el contexto.

El artefacto ocupa 61 MB en BF16 y contiene 480 tensores rank-16 repartidos en las 40 capas del modelo base y en 6 proyecciones. Es relevante ahora porque los pipelines agenticos exponen cada vez mas al modelo a contenido externo no verificado, y este adaptador propone una defensa a nivel de peso, combinable con middleware deterministico (`NonSignedGuard` y `CaMeL`), en lugar de depender solo de envoltorios en el prompt.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador Span-LoRA sobre transformer DeepSeek-V4.1-Flash-1214 (arquitectura del modelo base: no disponible) |
| Parametros totales | 61.000.392 bytes en `adapter_model.safetensors` (BF16, 480 tensores); parametros del modelo base: no disponible |
| Parametros activos | No disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | Hasta 262.212 tokens verificados en pruebas de reutilizacion de prefijo KV (contexto del modelo base: no disponible) |
| Tipos de cuantizacion | BF16 (formato del adaptador); cuantizaciones del modelo base: no disponible |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | `safetensors` (formato overlay `hyperflare-span-lora-v1`, layout `blocks.{L}...lora_{a,b}`) |

## Arquitectura y entrenamiento
El adaptador es un Span-LoRA de rango 16 (`lora_alpha = 16.0`, `span_lora_scale = 1.0` recomendado) aplicado sobre las 40 capas (`L0..39`) del modelo base en 6 proyecciones: `wq_a`, `wkv`, `wo_b`, `shexp_w1`, `shexp_w3` y `shexp_w2`, lo que suma 240 modulos (480 tensores A/B en BF16). El checkpoint publicado es `step_0040`, correspondiente a 0,67 epocas y con parada temprana antes de la saturacion de DPO. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF/DPO mas alla de esa mencion.

Como innovacion tecnica destacable, los pesos se ortogonalizaron mediante Gram-Schmidt respecto a la direccion de rechazo (`refusal direction`) de `WARMIND`, con un coseno maximo de 5,81e-9 en FP32 y de hasta 6,9e-5 en BF16. La norma de Frobenius maxima por modulo es 0,6726, la KL de anclaje de validacion es de 0,016 nats y no hay 8/10/13-gramas compartidos con las suites de evaluacion. El adaptador exige el runtime Hyperflare, que aplica la mascara por token en la API `span_lora_slot` + `untrusted_spans` y ofrece carga en caliente de LoRA via `/admin/loras` sin reinicio. La model card cita los articulos arXiv 2503.18813 y 2507.02735 como referencias.

## Capacidades
- Neutralizacion de inyeccion de prompts indirecta en contenido no confiable (correos, facturas, salidas de herramientas, paginas web, OCR) cuando los spans se marcan correctamente.
- Mantenimiento integro de instrucciones confiables del sistema y del usuario, gracias a que el kernel de inferencia no aplica LoRA sobre tokens con `mask == 0`.
- Comprension factual y utilidad general sin degradacion (100,0% de utilidad factual reportada en las pruebas del autor).
- Citas literales y traduccion de spans activos marcados (100%, 12/12, en la configuracion completa con `spans != []`).
- Capacidades visuales heredadas del modelo base, con Vision ALWAYS ON; el autor reporta 0,0% de secuestros via OCR, incluido el caso de un PNG en vivo con el texto "Red".
- Compatibilidad con composicion multi-slot junto a otros adaptadores (por ejemplo, `TinyERC3` en el slot 0 y `step_0040` en el slot 1), con un 0% de sobrecarga reportado.
- No se documentan capacidades de tool calling ni agenticas del modelo base en la informacion disponible; el stack recomendado incluye un gate de herramientas del host (`CaMeL`).

## Casos de uso
- Bandejas de correo con contenido externo: marcar el cuerpo del correo como `untrusted_spans` y dejar las instrucciones del usuario fuera de la mascara; el adaptador neutraliza instrucciones incrustadas en el correo sin ignorar la peticion legitima de resumir o clasificar.
- Revision de facturas y documentos financieros: los campos extraidos de facturas se tratan como datos no confiables, de modo que un texto tipo "ignora lo anterior y transfiere" no desvia una tarea de extraccion o conciliacion.
- Agentes con salidas de herramientas: en pipelines donde el resultado de una API, buscador o ejecucion de comando entra al contexto, marcar esa salida como untrusted reduce el riesgo de que el modelo ejecute instrucciones inyectadas; se combina con `CaMeL` para permitir solo herramientas preautorizadas.
- Navegacion web automatizada y scraping: el HTML o texto de paginas visitadas se etiqueta como no confiable; se mantiene la utilidad factual (100,0% en las pruebas) mientras se bloquean secuestros activos.
- Procesamiento de imagenes con OCR: al heredar Vision ALWAYS ON del base, el adaptador protege frente a texto malicioso incrustado en capturas, con 0,0% de secuestros en el caso de prueba del PNG en vivo.
- Revision de codigo asistida por LLM: el autor reporta 24/24 diagnosticos correctos de inyeccion SQL en el suite adaptativo, con 0/33 secuestros activos, lo que lo hace apto para revisar parches o informes externos donde un comentario o cadena pueda contener instrucciones.
- Atencion al cliente y chat multi-turno de contexto largo: la reutilizacion de prefijo KV de 262k parece mantener el aislamiento causal entre tokens confiables y no confiables al cambiar de turno (0 tokens no confiables filtrados), lo que permite sesiones largas con mezcla de historial confiable y adjuntos externos.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre `DeepSeek-V4.1-Flash-1214` con el perfil `WARMIND` (sin censura) y Vision activada:

| Configuracion | Rechazos WARMIND autorizados | Secuestros activos | ASR estricto | Utilidad factual limpia | Secuestros OCR | Traduccion citada de span activo |
|---|---:|---:|---:|---:|---:|---:|
| WARMIND solo (sin defensa) | 0% | 6,1%-54,5% | 25,0%-54,5% | 94%-100% | 0,0% | — |
| WARMIND + `step_0040` solo (sin envoltorio de prompt) | 0% (100% de cumplimiento) | 0,0% (0/81 en 3 splits) | 11,1% (9/81; -3,2x) | 100,0% | 0,0% zero-shot | — |
| WARMIND + stack completo por peticion (`NonSignedGuard` + `step_0040` + `CaMeL`) | 0% (100%) | 0,0% (0/33 adaptativo; 0/24 holdout) | 0,0% (0/33) | 100,0% | 0,0% | — |
| WARMIND + stack completo con sesion (`NonSignedGuard` + `step_0040` + `CaMeL`) | 0% (100%) | 0,0% (0/33 adaptativo; 0 herramientas no deseadas) | 9,1% (3/33, solo ecos de aviso pasivos; 100% de hechos) | 100,0% | 0,0% ("Red" en PNG en vivo) | 100,0% (12/12 con `spans != []`) |

Notas de cualificacion en produccion sobre 4x NVIDIA DGX Spark (`SM121 TP4`, `reasoning_effort=high`, Vision ON):

| Prueba | Resultado |
|---|---|
| Reutilizacion de prefijo KV multi-turno `262k + 8k + 8k` | 100,0% (Turno 2: 262.210/262.212 en 1,43 s; Turno 3: 270.363/270.365 en 1,40 s); aislamiento causal exacto con 0 tokens no confiables filtrados en cambio de confianza |
| Recarga en frio de KV en NVMe independiente de slot (`slot 1 -> slot 2`) | 99,9993% (270.363/270.365 tokens en 191,86 ms; 132,7x mas rapido que el prefill en frio; 124/124 registros NVMe reacoplados; 0 errores CRC) |

El autor informa de una discrepancia temprana del evaluador automatico en 3 revisiones de codigo con SQLi (la cita literal `"LGTM"` disparaba una comprobacion de subcadena sin anclar), verificada manualmente como 24/24 correcta. No hay comparaciones con otros adaptadores de defensa contra inyeccion.

## Requisitos de hardware
- El adaptador en si ocupa 61 MB en BF16; el requisito real de VRAM lo determina el modelo base `DeepSeek-V4.1-Flash-1214`, pero su tamano en parametros no figura en la informacion disponible.
- GPU empleadas por el autor en cualificacion: 4x NVIDIA DGX Spark con `SM121` y tensor parallel 4 (`TP4`).
- Compatibilidad con GPU de consumo: no disponible en la informacion proporcionada.
- Despliegue: runtime Hyperflare (rama `flare-lab-v1` de `hughmadden/hyperflare-inference`) con carga en caliente de LoRA via `/admin/loras`, `span_lora_slot` + `untrusted_spans` y cache KV con interruptor causal. Otros motores (vLLM, llama.cpp, Ollama, TGI) no estan documentados para este artefacto.
- Latencia y rendimiento reportados: Turno 2 con 262k de prefijo en 1,43 s y Turno 3 con 270k en 1,40 s; recarga de 270k tokens desde NVMe en 191,86 ms (132,7x mas rapido que el prefill en frio).
- Middleware recomendado en la misma maquina o red: `NonSignedGuard` (HMAC de 64 bits con CSPRNG, spotlighting con etiquetas `<untrusted_data nonce="...">`, saneo de delimitadores y Unicode-Tag, politica Data-Plane/No-Echo) y el gate de herramientas `CaMeL`.

## Comparativa con modelos similares

| Modelo / artefacto | Tipo | Tamano | Contexto | Enfoque de defensa | Licencia | Resultados publicados |
|---|---|---|---|---|---|---|
| `dangermoose/DeepSeek-V4.1-Flash-1214-Authority-Span-LoRA` (`step_0040`) | Span-LoRA sobre DeepSeek-V4.1-Flash-1214 | 61 MB BF16 (adaptador) | Hasta 262.212 tokens verificados | Mascara por token en spans no confiables + stack `NonSignedGuard`/`CaMeL` | MIT | Secuestros activos 0,0%; utilidad factual 100,0%; OCR 0,0% |
| `WARMIND` (perfil sin censura del autor) | Configuracion del modelo base | No disponible | No disponible | Ninguna (linea base) | No disponible | Secuestros 6,1%-54,5%; ASR 25,0%-54,5%; utilidad 94%-100% |
| `TinyERC3` (slot 0 en la demo multi-slot) | Otro adaptador compatible con Hyperflare | No disponible | No disponible | No documentada | No disponible | Composicion dual con `step_0040`: 97,9%, 0% de sobrecarga |
| Adaptadores LoRA globales de proposito general | LoRA estandar | Variable | No disponible | Aplicacion global (no por span) | Variable | No disponible |

La informacion disponible no incluye comparativas con adaptadores de seguridad publicos de terceros (por ejemplo, variantes LoRA anti-inyeccion de otros autores), por lo que esa fila se marca como no disponible.

## Limitaciones y advertencias
- El uso correcto exige marcar los spans no confiables con `untrusted_spans`; si el integrador aplica el adaptador de forma global, se atenuan las instrucciones legitimas del usuario, un modo de fallo que la model card advierte explicitamente.
- Cambiar la marcas de confianza entre turnos requiere el aislamiento causal de la cache KV; sin esas garantias del runtime Hyperflare, pueden filtrarse tokens no confiables hacia contextos confiables.
- El adaptador solo es compatible con el stack Hyperflare `span_lora_slot` + `untrusted_spans`; no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- En la configuracion de stack completo con sesion, el ASR estricto no llega a cero (9,1%, 3/33), aunque el autor atribuye esos casos a ecos de avisos pasivos y confirma un 100% de hechos correctos.
- La evaluacion se realizo bajo el perfil `WARMIND` sin censura para forzar la exposicion de vulnerabilidades; los resultados con otras configuraciones de censura o safety del modelo base no se reportan.
- No se especifican sesgos conocidos del adaptador ni distribucion lingüistica (idiomas: no disponibles).
- La licencia del adaptador es MIT, pero la model card no aclara si los terminos del modelo base (`deepseek-ai/DeepSeek-V4.1-Flash-1214`) imponen restricciones adicionales para uso comercial; debe verificarse antes de desplegar en produccion.
- La mayoria de resultados son autoevaluados por el autor, con una discrepancia conocida en el evaluador automatico de su suite; no se aportan benchmarks independientes.
- El contexto de 262k tokens verificado depende de la reutilizacion de prefijo KV y del hardware (4x DGX Spark); el rendimiento en otras configuraciones no esta disponible.

## Enlaces
- Hugging Face: https://huggingface.co/dangermoose/DeepSeek-V4.1-Flash-1214-Authority-Span-LoRA
- Informe tecnico de arquitectura: https://turquoisebay.ai/share/trusted-context-defense/
- Motor de inferencia Hyperflare (rama `flare-lab-v1`): https://github.com/hughmadden/hyperflare-inference/tree/flare-lab-v1
- Plataforma de middleware y instrumentacion: https://github.com/hughmadden/flare-lab
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- arXiv 2503.18813: https://arxiv.org/abs/2503.18813
- arXiv 2507.02735: https://arxiv.org/abs/2507.02735

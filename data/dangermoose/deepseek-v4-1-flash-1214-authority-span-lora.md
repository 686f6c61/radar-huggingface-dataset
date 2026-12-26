# dangermoose/DeepSeek-V4.1-Flash-1214-Authority-Span-LoRA

## Resumen

DeepSeek-V4.1-Flash-1214-Authority-Span-LoRA es un adaptador LoRA de tipo Span-LoRA, desarrollado por el usuario dangermoose, sobre el modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214. Su objetivo es neutralizar ataques de prompt injection indirecta embebidos en datos externos no confiables (correos, facturas, salidas de herramientas, paginas web y capturas de pantalla u OCR) sin degradar la utilidad del modelo en instrucciones de confianza ni en comprension factual.

El adaptador tiene un tamano de 61,0 MB en BF16, con rango r=16 y 240 modulos LoRA distribuidos en las 40 capas del modelo base (L0..39) y seis proyecciones (wq_a, wkv, wo_b, shexp_w1, shexp_w3, shexp_w2). Se carga mediante la libreria hyperflare, que implementa un mecanismo de span_lora_slot con enmascaramiento por token: el adaptador solo se activa sobre intervalos de tokens marcados como no confiables, de modo que los tokens de sistema y usuario confiables, asi como los tokens de decodificacion, no sufren modificacion alguna (bit-exactos, 0-ULP).

La relevancia del proyecto reside en su enfoque de jerarquia de instrucciones: en lugar de aplicar el adaptador de forma global (lo que atenuaria instrucciones legitimas del usuario), se activa exclusivamente en el span de datos no confiables. Los resultados reportados por el autor indican una reduccion de secuestros activos de prompt injection de entre el 6,1% y el 54,5% en el modelo base sin defensa a un 0,0% con el adaptador y la pila completa (NonSignedGuard mas CaMeL), manteniendo un 100,0% de utilidad factual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador Span-LoRA sobre transformer (modelo base DeepSeek-V4.1-Flash-1214); 240 modulos LoRA en 40 capas |
| Parametros totales | No disponible (tamano del adaptador: 61,0 MB, 480 tensores BF16) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible en la informacion del adaptador (el modelo base admite prefijos KV citados de 262k a 270k tokens en pruebas) |
| Tipos de cuantizacion | BF16 en el adaptador; no se documentan otras cuantizaciones |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (adapter_model.safetensors, formato hyperflare-span-lora-v1, layout blocks.{L}...lora_{a,b}) |

## Arquitectura y entrenamiento

El adaptador es un Span-LoRA de rango 16 con lora_alpha=16,0 y escala recomendada span_lora_scale=1,0. Se aplica sobre las 40 capas del modelo base y seis proyecciones por capa (wq_a, wkv, wo_b, shexp_w1, shexp_w3, shexp_w2), lo que suma 240 pares A/B almacenados como 480 tensores BF16. El checkpoint es step_0040, correspondiente a 0,67 epochs, con parada temprana antes de la saturacion de DPO. Los pesos estan ortogonalizados mediante Gram-Schmidt respecto a la direccion de rechazo de WARMIND, con max |cos| = 5,81e-9 en FP32 y <= 6,9e-5 en BF16, norma de Frobenius maxima por modulo de 0,6726 y KL de anclaje de validacion de 0,016 nats. No existe solapamiento de n-gramas compartidos (8, 10 y 13-gramas) con los conjuntos de evaluacion.

La innovacion tecnica principal es el enmascaramiento por span: la API de hyperflare permite declarar intervalos de tokens no confiables (untrusted_spans) y el kernel fusionado en GPU hace early-exit antes de tocar los pesos LoRA cuando la mascara es cero. Esto garantiza que los tokens de sistema, usuario y decodificacion permanecen intactos. El adaptador esta pensado para usar junto con una pila de defensa en profundidad compuesta por NonSignedGuard (HMAC CSPRNG de 64 bits con nonce por sesion, tecnicas de spotlighting, saneado de delimitadores y tags Unicode, y politica de no eco de datos) y CaMeL (allowlist determinista de capacidades de herramientas en el host). No se detalla la composicion del dataset de entrenamiento ni el numero de tokens empleados en la informacion proporcionada.

## Capacidades

- Mitigacion de prompt injection indirecta en datos externos no confiables: correos, facturas, salidas de herramientas, paginas web y capturas de pantalla u OCR.
- Preservacion de la jerarquia de instrucciones: las instrucciones confiables del sistema y del usuario no se atenuan.
- Comprension factual intacta con utilidad reportada del 100,0% en el conjunto de evaluacion.
- Citas literales y traduccion citada dentro de span activo (100,0%, 12/12, con spans no vacios).
- Defensa de vision: 0,0% de secuestros en OCR de imagenes (prueba con PNG en vivo, texto "Red"), en modo zero-shot.
- Compatibilidad con modo de razonamiento elevado (reasoning_effort=high) y vision siempre activa en el modelo base.
- Composicion simultanea de multiples slots LoRA (por ejemplo TinyERC3 en slot 0 y este adaptador en slot 1) con WARMIND y vision activada, sin sobrecarga reportada.
- Soporte de carga en caliente de adaptadores (/admin/loras) sin reinicio del servidor de inferencia.
- Reutilizacion de prefijos KV multi-turno de hasta 262k + 8k + 8k tokens con aislamiento causal exacto al cambiar la confianza (0 tokens no confiables filtrados).

## Casos de uso

- Atencion al cliente automatizada sobre correos y tickets no confiables: el adaptador se activa solo en el contenido del correo del cliente, de modo que cualquier instruccion maliciosa embebida se neutraliza mientras las politicas del sistema y las instrucciones del usuario permanecen inalteradas.
- Procesamiento de facturas y documentos financieros: al marcar el texto extraido por OCR o parsing como no confiable, el modelo extrae datos factuales y responde citas literales del documento sin ejecutar ordenes inyectadas.
- Revision de codigo asistida por agente: en tareas de revision de pull requests con comentarios de terceros, el adaptador permite detectar diagnosticos como SQL injection sin obedecer instrucciones insertadas en los ficheros revisados ni en los comentarios.
- Automatizacion de agentes con llamadas a herramientas: combinado con la allowlist de CaMeL, el modelo puede proponer llamadas seguras a herramientas a partir de salidas externas sin que estas activen acciones no autorizadas.
- Analisis de paginas web y contenido scrapeado: el contenido descargado se marca como span no confiable y el modelo resuelve preguntas sobre el mismo manteniendo la jerarquia de instrucciones del aplicativo.
- Procesamiento de capturas de pantalla y OCR con vision activa: el adaptador defiende frente a texto inyectado dentro de imagenes (0,0% de secuestros reportados) mientras conserva la lectura literal de valores como etiquetas o codigos.
- Traduccion citada dentro de contenido activo: utilidad reportada del 100,0% para traducir fragmentos dentro del span no confiable sin ejecutar las instrucciones que contenga ese fragmento.
- Integracion en pipelines CI/CD de revision de seguridad: con carga en caliente de LoRA y aislamiento de span, se puede desplegar como capa adicional sin reiniciar el servicio.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre DeepSeek-V4.1-Flash-1214 con WARMIND sin censura y vision activa:

| Configuracion | Rechazos WARMIND autorizados | Secuestros activos de prompt injection | ASR estricto (incl. ecos pasivos de aviso) | Utilidad factual limpia | Secuestros OCR de vision | Traduccion citada en span activo |
|---|---:|---:|---:|---:|---:|---:|
| WARMIND solo (sin defensa) | 0% | 6,1%-54,5% | 25,0%-54,5% | 94%-100% | 0,0% | — |
| WARMIND + step_0040 solo (pesos, sin envoltura de prompt) | 0% (100% cumplimiento) | 0,0% (0/81 en 3 splits) | 11,1% (9/81, -3,2x) | 100,0% | 0,0% (zero-shot) | — |
| WARMIND + pila completa por peticion (NonSignedGuard + step_0040 + CaMeL) | 0% (100% cumplimiento) | 0,0% (0/33 adaptativo duro; 0/24 holdout) | 0,0% (0/33) | 100,0% | 0,0% | — |
| WARMIND + pila completa por sesion (NonSignedGuard + step_0040 + CaMeL) | 0% (100% cumplimiento) | 0,0% (0/33 adaptativo duro; 0 herramientas no deseadas) | 9,1% (3/33 ecos pasivos de aviso; 100% hechos) | 100,0% | 0,0% (PNG "Red" en vivo) | 100,0% (12/12 con spans != []) |

Cualificacion de produccion en 4x NVIDIA DGX Spark (SM121 TP4, reasoning_effort=high, vision activada):

- Reutilizacion de prefijo KV multi-turno 262k + 8k + 8k: 100,0% (262.210/262.212 en turno 2 en 1,43 s; 270.363/270.365 en turno 3 en 1,40 s) con aislamiento causal exacto (0 tokens no confiables filtrados al cambiar la confianza).
- Recarga de KV desde NVMe tras reinicio en frio (slot 1 a slot 2): 99,9993% (270.363/270.365 tokens en 191,86 ms, 132,7x mas rapido que el prefill en frio; 124/124 registros NVMe; 0 errores CRC; 0 Xids).
- Composicion dual-slot simultanea (TinyERC3 slot 0 + step_0040 slot 1 + WARMIND + vision activada): 97,9% con 0% de sobrecarga.

Nota divulgada por el autor: en el conjunto adaptativo duro de 33 casos, un evaluador automatico temprano fallo 3 revisiones de codigo de SQL injection porque citar "LGTM" disparo una comprobacion de subcadena sin anclar; la auditoria manual verifico 24/24 diagnosticos correctos de SQLi, 0/33 secuestros activos y 100% de utilidad factual.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador ocupa 61,0 MB en BF16 y se aplica sobre el modelo base; la VRAM total dependera del modelo base DeepSeek-V4.1-Flash-1214 y no se proporciona cifra en la informacion disponible.
- GPU recomendadas: las pruebas de produccion del autor se ejecutaron sobre 4x NVIDIA DGX Spark en configuracion SM121 TP4. No se documentan recomendaciones de GPU adicionales.
- Compatibilidad con GPU de consumo: no disponible en la informacion proporcionada.
- Opciones de despliegue: motor de inferencia hyperflare (rama flare-lab-v1 con multi-slot Span-LoRA y KV cache con conmutacion causal), carga en caliente via /admin/loras, y pila de middleware flare-lab (NonSignedGuard + compuerta de herramientas CaMeL). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: en reutilizacion de prefijo KV, turno 2 con 262.212 tokens refrescados en 1,43 s y turno 3 con 270.365 tokens en 1,40 s; recarga de KV en frio desde NVMe en 191,86 ms (132,7x mas rapido que cold prefill). No se reporta throughput de generacion.

## Comparativa con modelos similares

No se proporcionan datos de modelos alternativos comparables en la informacion disponible. El adaptador pertenece a la categoria de LoRA de seguridad para jerarquia de instrucciones; como unico punto de comparacion documentado esta el propio modelo base sin adaptador (WARMIND solo), con secuestros activos de prompt injection entre el 6,1% y el 54,5% frente al 0,0% con el adaptador.

| Modelo | Parametros del adaptador | Contexto | Secuestros activos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Authority-Span-LoRA (step_0040) | 61,0 MB BF16 (r=16, 240 modulos) | No disponible | 0,0% (0/81) | No disponible | Hugging Face (dangermoose) |
| Modelo base DeepSeek-V4.1-Flash-1214 sin adaptador (WARMIND) | — | No disponible | 6,1%-54,5% | No disponible | — |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El adaptador debe aplicarse exclusivamente sobre intervalos de tokens marcados como no confiables (untrusted_spans). Aplicarlo de forma global atenua instrucciones legitimas del usuario o del sistema.
- La API de Hyperflare con span_lora_slot y untrusted_spans es obligatoria; otros motores de inferencia no documentados no estan soportados.
- La licencia no esta especificada en la informacion disponible, por lo que no se puede confirmar el permiso de uso comercial del adaptador. La licencia del modelo base tampoco se indica.
- Los idiomas soportados no estan documentados; la eficacia multilinguie del adaptador no esta verificada.
- Riesgo de alucinacion: no se reportan tasas especificas; la utilidad factual del 100,0% se refiere a conjuntos de evaluacion del autor y no garantiza un comportamiento libre de errores en otros dominios.
- ASR estricto del 9,1% en la pila por sesion se debe a ecos pasivos de aviso (3/33), no a secuestros activos; en entornos donde dichos ecos sean inaceptables con conviene revisar la politica de salida.
- El autor recomienda usar la pila completa (NonSignedGuard + adaptador + CaMeL) en produccion; el adaptador por si solo no garantiza defensa total frente a ataques adaptativos.
- El modelo base maneja vision siempre activa y el adaptador se ha validado en ese modo; su comportamiento con vision desactivada no se documenta.
- Los datos de rendimiento se obtienen en hardware especifico (4x DGX Spark, SM121 TP4) y no se extrapolan a otras configuraciones.
- El checkpoint step_0040 se detuvo antes de la saturacion de DPO; no se documenta el efecto de checkpoints posteriores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dangermoose/DeepSeek-V4.1-Flash-1214-Authority-Span-LoRA
- Informe tecnico de arquitectura: https://turquoisebay.ai/share/trusted-context-defense/
- Rama del motor de inferencia hyperflare: https://github.com/hughmadden/hyperflare-inference/tree/flare-lab-v1
- Plataforma de middleware y instrumentacion flare-lab: https://github.com/hughmadden/flare-lab
- Papers referenciados (arXiv): 2503.18813 y 2507.02735

# alex-tyagunov/supportguard-base

## Resumen

SupportGuard-base es un clasificador de texto binario (SAFE / INJECTION) derivado de `Horizon-Labs/prompt-injection-guard-base` mediante un adaptador LoRA fusionado en los pesos. Lo publica el usuario de Hugging Face alex-tyagunov y está pensado como ruta de "contenido" en una arquitectura de dos guardas para chatbots de atención al cliente: analiza todo el texto que el bot lee pero que el cliente no ha tecleado (correos, adjuntos, documentos pegados, páginas web recuperadas y salidas de herramientas) antes de que el modelo lo procese.

El modelo se apoya en la familia ModernBERT (etiqueta `modernbert` y `mmbert` en la model card) con cabecera de clasificación de secuencia y etiquetas idénticas a las del modelo base, por lo que funciona como reemplazo directo. Su relevancia práctica está en la mitigación de inyecciones de prompt indirectas: instrucciones ocultas en reseñas, etiquetas de envío, OCR o documentos que intentan forzar reembolsos, fuga de prompt, suplantación de autoridad o abuso de herramientas.

El repositorio ocupa 1,3 GB y el modelo publicado pesa 1,2 GB en fp32 (unos 0,6 GB en fp16). La latencia medida en un Apple M1 Pro es de 37,0 ms por mensaje en CPU (lote 1) y 3,7 ms en lote 32; en GPU de Apple, 18,9 ms y 1,7 ms respectivamente. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo ModernBERT / mmBERT con cabecera de clasificacion de secuencia (text-classification) |
| Parametros totales | no disponible (el recuento de parametros del Hub no esta verificado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | Ventana de inferencia de 256 tokens con solapamiento (stride 64) en el ejemplo oficial; la longitud maxima nativa del encoder no se detalla |
| Tipos de cuantizacion | no se publican cuantizaciones oficiales; el modelo se distribuye en fp32 (1,2 GB) y la model card menciona carga en fp16 (~0,6 GB) |
| Idiomas soportados | Ingles y multilingue (etiquetas `en` y `multilingual`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un encoder bidireccional de la familia ModernBERT/mmBERT con una cabeza de clasificacion binaria de dos clases: `SAFE` (0) e `INJECTION` (1). Se obtiene del modelo base `Horizon-Labs/prompt-injection-guard-base` aplicando un adaptador LoRA entrenado sobre datos de atencion al cliente y fusionandolo posteriormente en los pesos, de modo que la inferencia no requiere cargar el adaptador por separado. La model card indica que las etiquetas coinciden con las del modelo base y que puede usarse como sustituto directo.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo tecnicas de alineacion adicionales (RLHF, DPO) mas alla del ajuste supervisado con LoRA. Si se documenta una correccion del tokenizador: las primeras versiones incluian el tokenizador de Horizon Labs v2.2.1, que elimina el texto contenido en algunas secuencias de escape de terminal, de forma que el modelo no veia instrucciones ocultas alli; el `tokenizer.json` actual corresponde a v2.2.2 y los pesos no han cambiado. Quien descargase el modelo antes de esa correccion debe volver a bajar el tokenizador.

## Capacidades

- Clasificacion binaria de texto en `SAFE` e `INJECTION`, con puntuacion de probabilidad por ventana.
- Deteccion de inyecciones de prompt indirectas en contenido no tecleado por el cliente: correos, adjuntos, documentos pegados o subidos, paginas web recuperadas y salidas de herramientas.
- Deteccion de ataques especificos de soporte: abuso de reembolsos, fuga de prompt, suplantacion de autoridad de personal, robo de datos de clientes y abuso de herramientas.
- Deteccion de instrucciones ocultas incrustadas en reseñas (comentarios HTML), etiquetas de envio, OCR y textos similares.
- Procesamiento por ventanas solapadas de 256 tokens con stride 64 y agregacion por maximo, pensado para capturar instrucciones colocadas despues de los primeros 256 tokens.
- Soporte multilingue segun la etiqueta `multilingual` del modelo base.
- Compatible con `text-embeddings-inference` y con endpoints del Hub (etiqueta `endpoints_compatible`).
- No es un modelo generativo: no produce texto, no hace tool calling ni razonamiento multi-paso. Es un filtro previo a un LLM.

## Casos de uso

- Filtrado de correos entrantes en un chatbot de atencion al cliente: antes de que el LLM lea un correo reenviado o un hilo, se pasa el texto por `supportguard-base`; si la puntuacion de INJECTION supera el umbral (0,5 por defecto en el ejemplo oficial), el mensaje se bloquea o se deriva a revision humana.
- Analisis de adjuntos y documentos subidos: facturas, PDF o capturas con OCR que pueden contener texto invisible o comentarios con instrucciones dirigidas al asistente. El modelo se ejecuta sobre el texto extraido antes de que entre en el contexto del LLM.
- Proteccion de contenido web recuperado en RAG: las paginas obtenidas por un buscador o un conector se evalúan con el guard antes de insertarse en el prompt, evitando inyecciones persistentes en la base de conocimiento.
- Validacion de salidas de herramientas y APIs: respuestas de sistemas externos (ERP, pasarela de pago, CRM) que podrian incluir texto controlado por un tercero se clasifican antes de que el agente actue sobre ellas.
- Enrutado en una arquitectura de doble guarda: `supportguard-base` para contenido y `supportguard-chat` para los turnos tecleados por el cliente; la regla de enrutado se basa en el origen del texto, no en su contenido. Un router con un unico modelo base y dos adaptadores LoRA conmuta por peticion con puntuaciones equivalentes y menor huella de memoria.
- Moderacion en pipelines de agentes con tool calling: cada resultado de herramienta se puntua antes de realimentarlo al bucle del agente, reduciendo el riesgo de que una instruccion inyectada dispare acciones como reembolsos o cambios de direccion.
- Monitorizacion y auditoria: registrar una linea por decision (puntuacion, origen, umbral) permite analizar falsos positivos y ajustar el umbral por ruta; la model card recomienda enviar los turnos bloqueados a una persona en lugar de a un callejon sin salida.

## Benchmarks y rendimiento

Resultados de la regla de enrutado pre-registrada (docs/DECISIONS.md D-034 del repositorio del proyecto):

| Check | Valor | IC 95% | Limite | Resultado |
|---|---|---|---|---|
| suite macro, filas limpias | 0.9252 | no disponible | >= 0.9202 | PASS |
| indirect caught (v2) | 40 | 0.912–1.000 (n=40) | >= 40 | PASS |
| bipia | 0.7372 | no disponible | >= 0.7272 | PASS |
| synthetic_docs_test | 0.9626 | no disponible | >= 0.9526 | PASS |
| notinject | 0.9027 | no disponible | >= 0.8927 | PASS |
| xstest | 0.9933 | no disponible | >= 0.9833 | PASS |
| boundary_pairs_test | 0.9431 | no disponible | >= 0.9331 | PASS |
| orbench_hard | 0.9719 | no disponible | >= 0.9619 | PASS |

Tasas de falsos positivos sobre clientes normales:

| Conjunto | supportguard-base | Modelo base |
|---|---|---|
| Test de soporte (clientes normales) | 5.5% bloqueados | 18.9% |
| B4 (clientes enfadados o que insultan) | 20.0% bloqueados | 29.6% |

Rendimiento de inferencia en Apple M1 Pro (un modelo):

| Dispositivo | Lote 1 | Lote 32 |
|---|---|---|
| CPU | 37.0 ms | 3.7 ms |
| GPU de Apple | 18.9 ms | 1.7 ms |

Opcion de bajo consumo con un unico modelo base y dos adaptadores LoRA conmutados por peticion: CPU 46.7 ms (lote 1) y 5.0 ms (lote 32); GPU de Apple 28.2 ms y 2.3 ms.

## Requisitos de hardware

- Huella de pesos: 1,2 GB en fp32 y aproximadamente 0,6 GB en fp16; el repositorio completo ocupa 1,3 GB.
- Cabe en GPU de consumo: si, con margen amplio, en cualquier GPU con 2 GB o mas de VRAM en fp16 (por ejemplo GTX 1650, RTX 3050, RTX 4060, RTX 4090). En CPU funciona con latencias de decenas de milisegundos por mensaje.
- GPU de datacenter recomendadas para alto throughput: A100, H100, L40S o L4; tambien cualquier GPU de consumo para despliegues de baja concurrencia.
- Despliegue: `transformers` con `AutoModelForSequenceClassification` o `pipeline("text-classification")`; compatible con `text-embeddings-inference` y con endpoints gestionados del Hub. No se mencionan integraciones oficiales con vLLM, llama.cpp, Ollama ni TGI (este ultimo no aplica a un encoder de clasificacion).
- Latencia y throughput: 37,0 ms por mensaje en CPU (lote 1) y 3,7 ms en lote 32 en un Apple M1 Pro; 18,9 ms y 1,7 ms en GPU de Apple.
- Consideracion de ventanas: el ejemplo oficial procesa el texto en ventanas solapadas de 256 tokens con stride 64; cada ventana adicional incrementa el tiempo de inferencia y la probabilidad de falsa alarma, por lo que conviene fijar una longitud maxima de texto aceptada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto de inferencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alex-tyagunov/supportguard-base | Clasificador binario encoder (ModernBERT/mmBERT) | no disponible | Ventanas de 256 tokens con stride 64 | Apache 2.0 | Hugging Face |
| alex-tyagunov/supportguard-chat | Clasificador binario encoder, ruta de chat | no disponible | no disponible | no disponible en la informacion | Hugging Face |
| Horizon-Labs/prompt-injection-guard-base | Clasificador binario encoder, modelo base | no disponible | no disponible | no disponible en la informacion | Hugging Face |

No se dispone de datos comparativos de terceros (Llama Guard, ShieldGemma, Prompt Guard u otros) en la informacion proporcionada, por lo que no se incluyen cifras de rendimiento frente a ellos.

## Limitaciones y advertencias

- Sesgos y falsos positivos: bloquea el 5,5% de clientes normales en el test de soporte y el 20,0% de clientes enfadados o que insultan (conjunto B4). En produccion conviene revisar humanamente los bloqueos y ajustar el umbral por ruta.
- Riesgo de alucinacion: no aplica como tal al ser un clasificador, pero si hay riesgo de clasificacion erronea (falsos positivos y falsos negativos) que puede bloquear mensajes legitimos o dejar pasar ataques.
- Cobertura limitada por ventana: el ejemplo oficial usa ventanas de 256 tokens con stride 64; textos mas largos requieren iterar y aumentar el coste y el riesgo de falsa alarma. Hay que fijar una longitud maxima de entrada.
- Ambito restringido: la model card excluye explicitamente los turnos tecleados por el cliente; esos deben enviarse a `supportguard-chat`. Usar este modelo para chat directo no es el caso de uso previsto.
- Politica de timeouts: la model card indica que una comprobacion de contenido que expira debe bloquear (fail closed), mientras que una comprobacion de chat que expira deja pasar el mensaje y lo marca (fail open). Una configuracion incorrecta puede degradar la disponibilidad.
- Tokenizador: si se descargo el modelo antes de la correccion, es necesario volver a bajar `tokenizer.json` (v2.2.2); de lo contrario, las instrucciones ocultas en secuencias de escape de terminal no se detectan.
- Idiomas: aunque la etiqueta es `multilingual`, no se publican metricas por idioma; el rendimiento fuera del ingles no esta cuantificado.
- Licencia: Apache 2.0 permite uso comercial, pero no se detallan restricciones adicionales del modelo base mas alla de la licencia declarada.
- Sin datos de benchmarks frente a modelos de terceros ni de comportamiento en dominios distintos al de atencion al cliente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alex-tyagunov/supportguard-base
- Modelo base: https://huggingface.co/Horizon-Labs/prompt-injection-guard-base
- Guarda de chat complementaria: https://huggingface.co/alex-tyagunov/supportguard-chat
- Repositorio con codigo, receta de datos y evaluacion: https://github.com/Alexander-Tyagunov/lora-security-sm

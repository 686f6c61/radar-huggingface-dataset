# janantos/translategemma-12b-it-loom

## Resumen

translategemma-12b-it-loom es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) para el checkpoint GGUF `translategemma-12b-it.Q4_K_M.gguf`, derivado del modelo de traduccion multimodal TranslateGemma 12B IT de Google. No se trata de un entrenamiento nuevo ni de un fine-tuning: el autor, janantos, empaqueta el GGUF sin modificar (publicado originalmente por mradermacher) para que pueda servirse con el runtime Loom sobre GPUs AMD, concretamente en un Ryzen AI Max+ 395 "Strix Halo" (gfx1151).

El modelo base resuelve traduccion de texto e imagen-a-texto entre pares de idiomas, con una plantilla de chat que exige contenido estructurado (`source_lang_code`, `target_lang_code`, `text` o `image`). El paquete anade un servidor compatible con la API OpenAI `/v1/chat/completions`, soporte de entrada de imagen y una configuracion de memoria fija (`--pool_backing=fixed`) pensada para hardware de memoria unificada.

Su relevancia es acotada pero concreta: demuestra la viabilidad de servir modelos de 12B en cuantizacion Q4_K_M sobre GPUs integradas AMD con el stack ROCm, con cifras de roofline documentadas (31,3 tok/s de decode en prompt corto y hasta 1999 tok/s de prefill en documentos de 1k tokens sobre el techo teorico del hardware). La licencia MIT y el soporte de vision lo hacen util para pipelines de traduccion que combinan texto e imagenes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); detalles internos del modelo base no disponibles en la informacion proporcionada |
| Parametros totales | 12B (segun nombre del modelo) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | hasta 32k tokens (se miden escenarios de decode a 2k y 32k, y prefill de hasta 32k documentos) |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible en la informacion proporcionada; el ejemplo de la model card usa ingles a checo |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado como paquete Loom con programas `.loom` y `model.json`) |

## Arquitectura y entrenamiento

El paquete no incluye informacion sobre la arquitectura interna del modelo base (numero de capas, dimensiones, mecanismo de atencion o composicion del dataset de entrenamiento). Lo que si se documenta es el formato de despliegue: un checkpoint GGUF Q4_K_M sin modificar, empaquetado mediante el flujo `loom-skills` para el runtime Loom. El paquete se genero en un AMD Ryzen AI Max+ 395 "Strix Halo" y esta optimizado para ese hardware.

La innovacion tecnica relevante no esta en el modelo sino en el runtime: Loom sirve el modelo con espera activa de completaciones de GPU (`completion_spin_ns=4294967295`) y un pool de memoria fijo (`--pool_backing=fixed`), lo que permite medir rendimiento contra el techo roofline del hardware (228 GB/s de ancho de banda y 44 TFLOP/s sostenidos a 85 W). No se documenta decodificacion especulativa: el GGUF no incluye cabeza MTP y no hay drafter publicado para este modelo exacto, por lo que esa funcion figura como no aplicable.

## Capacidades

- Traduccion de texto entre pares de idiomas mediante plantilla estructurada con codigos de idioma origen y destino.
- Traduccion de texto contenido en imagenes (image-text-to-text), con instruccion de ignorar simbolos, pictogramas y flechas.
- Entrada de imagen via `image_url` con base64 en la API compatible con OpenAI.
- Generacion de texto condicionada por prompt de sistema (rol de traductor profesional).
- API HTTP estilo OpenAI en `/v1/chat/completions`.
- Soporte de multiples peticiones concurrentes (se miden 4 streams en paralelo).
- Tool calling: no disponible (marcado como no aplicable en la model card).
- Modo razonamiento o thinking: no disponible (no aplicable).
- Razonamiento multi-paso o comportamiento agentico: no disponible.

## Casos de uso

- Traduccion de documentacion tecnica: el modelo procesa documentos de hasta 32k tokens con prefill sostenido (1803 tok/s en documentos de 32k), adecuado para traducir manuales o especificaciones largas en una sola pasada.
- Localizacion de interfaces con capturas de pantalla: al aceptar entrada de imagen, puede extraer y traducir el texto visible en mockups o capturas sin OCR previo, ignorando iconos y elementos graficos.
- Traduccion de correspondencia de atencion al cliente: la plantilla estructurada permite fijar par de idiomas y mantener el tono mediante el prompt de sistema, con salida limpia sin explicaciones adicionales.
- Pipelines de traduccion por lotes en hardware AMD integrado: el paquete Loom con pool de memoria fija permite desplegar el modelo en estaciones Strix Halo sin GPU dedicada, con throughput agregado de 119 tok/s en 4 streams.
- Traduccion de subtitulos o texto en imagenes de productos: la instruccion de la plantilla limita la salida al texto traducido, lo que simplifica el post-procesado automatico.
- Prototipado de servicios de traduccion con API OpenAI: al exponer `/v1/chat/completions`, se integra con clientes existentes sin adaptadores, util para validar flujos antes de migrar a infraestructura mayor.
- Evaluacion comparativa de runtimes: sirve como banco de pruebas para medir Loom frente a llama.cpp ROCm con el mismo GGUF y los mismos prompts.

## Benchmarks y rendimiento

Los datos publicados son de rendimiento del runtime (no de calidad del modelo), medidos en AMD DevLab Dispatch Strix Halo. La tabla original deja las columnas de llama.cpp y Loom sin valores numericos (marcadas como no medidas); solo se aportan cifras de roofline y porcentajes.

| Metrica | Roofline (techo hardware) | Loom | llama.cpp |
|---|---|---|---|
| Decode tok/s, prompt corto | 31,3 | no medido | no medido |
| Decode tok/s, contexto 2k | 29,4 | no medido | no medido |
| Decode tok/s, contexto 32k | 23,4 | no medido | no medido |
| Prefill tok/s, documento 1k | 1999,1 | no medido | no medido |
| Prefill tok/s, documento 2k | 1963,8 | no medido | no medido |
| Prefill tok/s, documento 8k | 1928,5 | no medido | no medido |
| Prefill tok/s, documento 16k | 1885,0 | no medido | no medido |
| Prefill tok/s, documento 32k | 1803,6 | no medido | no medido |
| 4 streams, decode agregado | 119,1 | no medido | no medido |
| Decodificacion especulativa | n/a | n/a | n/a |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, BLEU, etc.) en la informacion disponible.

## Requisitos de hardware

- Hardware de referencia: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con memoria unificada y ancho de banda de 228 GB/s; TFLOP/s sostenidos de 44 a 85 W.
- VRAM estimada: no disponible de forma explicita; un GGUF Q4_K_M de 12B ocupa aproximadamente 7-8 GB, pero la cifra exacta no se documenta en la informacion proporcionada.
- GPU recomendadas: el paquete esta generado y medido para Strix Halo; no se documenta compatibilidad con A100, H100 ni RTX 4090.
- GPU de consumo: el modelo en Q4_K_M cabe en GPUs de consumo con 8-12 GB de VRAM, aunque el paquete Loom esta orientado a AMD integrada; no se confirma soporte en otras GPUs.
- Despliegue: runtime Loom (`hrx-loom[hf]==0.3.0`) con `loom-fetch` y `loom-serve`, flag `--device=amdgpu://?completion_spin_ns=4294967295` y `--pool_backing=fixed`. No se documenta despliegue con vLLM, TGI u Ollama en este paquete.
- Latencia y throughput: techos roofline de 31,3 tok/s de decode en prompt corto (29,4 a 2k y 23,4 a 32k) y hasta 1999 tok/s de prefill en 1k; los valores medidos reales de Loom y llama.cpp no se recogen en la tabla publicada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| translategemma-12b-it-loom | 12B | hasta 32k (medido) | GGUF Q4_K_M en paquete Loom | MIT | Paquete de despliegue para AMD Strix Halo; sin benchmarks de calidad publicados |
| mradermacher/translategemma-12b-it-GGUF | 12B | no disponible | GGUF | MIT (heredada) | Checkpoint base del que deriva este paquete; mismo modelo sin empaquetar |
| TranslateGemma 12B IT (Google, original) | 12B | no disponible | no disponible | no disponible | Modelo base de traduccion multimodal; detalles no incluidos en la informacion proporcionada |

No se dispone de datos de benchmarks de calidad para establecer una comparacion de rendimiento con alternativas de la misma categoria.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos, pero al ser un modelo de traduccion entrenado por Google, puede heredar sesgos de sus datos de entrenamiento.
- Riesgo de alucinacion en traducciones: la instruccion de producir solo la traduccion reduce explicaciones, pero no elimina errores de fidelidad en textos ambiguos o imagenes de baja calidad.
- La plantilla de chat exige contenido estructurado que la API OpenAI no transporta de forma nativa; el autor recomienda enviar el turno ya renderizado como texto plano, lo que complica la integracion automatica.
- Idiomas soportados no documentados: no se puede confirmar la cobertura mas alla del ejemplo ingles-checo.
- El paquete esta orientado y medido en un unico hardware (AMD Strix Halo); el rendimiento en otras GPUs o backends no esta verificado.
- La tabla de rendimiento publicada no incluye valores medidos de Loom ni de llama.cpp, solo techos roofline, por lo que no se puede validar la ventaja real del runtime.
- La licencia MIT permite uso comercial, pero conviene verificar la licencia del modelo base original de Google antes de desplegar en produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un paquete reciente y sin validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/janantos/translategemma-12b-it-loom
- Modelo base GGUF: https://huggingface.co/mradermacher/translategemma-12b-it-GGUF
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Flujo loom-skills: https://github.com/loom-fun/loom-skills
- Ecosistema Loom: https://loom-fun.github.io/loom-dev/

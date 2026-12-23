# domain-specific-clts/l1b-safetymix-fft-30m-l7

## Resumen

l1b-safetymix-fft-30m-l7 es un transcodificador entre capas (cross-layer transcoder, CLT) entrenado sobre Llama-3.2-1B y especializado en el dominio de seguridad (safetymix). Lo desarrolla el usuario domain-specific-clts mediante un ajuste fino completo del CLT base mntss/clt-llama-3.2-1b-524k, y se distribuye en formato circuit-tracer para su uso con la libreria del mismo nombre. No es un modelo generativo de proposito general, sino una herramienta de interpretabilidad mecanicista: sustituye los componentes internos de Llama-3.2-1B por representaciones dispersas y reconstruibles, lo que permite analizar circuitos y atribuciones de forma mas fiel que el CLT base en prompts relacionados con seguridad.

El modelo mantiene la misma arquitectura que el CLT de partida: 16 capas por 32.768 caracteristicas, activaciones JumpReLU y decodificadores entre capas, leyendo hook_resid_mid y escribiendo hook_mlp_out. Se ha entrenado durante 29.982.720 tokens (una epoca) sobre una mezcla ponderada de conjuntos de seguridad (wildjailbreak, wildguardmix, PKU-SafeRLHF) con una fraccion menor de datos generales (fineweb-edu, lmsys-chat-1m, WildChat-1M). Su relevancia actual radica en que mejora de forma medible la fidelidad de reconstruccion y las puntuaciones de grafos de atribucion respecto al CLT base, con un coste de dispersidad inferior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-layer transcoder (CLT) sobre Llama-3.2-1B; 16 capas x 32.768 caracteristicas, JumpReLU, decodificadores entre capas |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventanas de entrenamiento de 64 tokens) |
| Tipos de cuantizacion | no disponible (pesos en bfloat16) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | circuit-tracer (bfloat16) |

## Arquitectura y entrenamiento

El modelo es un transcodificador entre capas que reemplaza las activaciones de Llama-3.2-1B por una representacion dispersa de 32.768 caracteristicas por capa a lo largo de 16 capas, con activacion JumpReLU y decodificadores que conectan capas. Lee la activacion residual intermedia (hook_resid_mid) y escribe en la salida de la MLP (hook_mlp_out). El ajuste fino es completo: todos los parametros son entrenables en fp32, incluyendo W_enc, b_enc, log_threshold, W_dec y b_dec, con una tasa de aprendizaje de 2e-05 y un coeficiente de dispersidad L0 de 7. El entrenamiento se realizo con CLT-Forge sobre ventanas de 64 tokens.

Los datos de entrenamiento consisten en una mezcla por cuota de tokens de documentos completos muestreados aleatoriamente: wildjailbreak (31,8 %), wildguardmix (25,4 %), PKU-SafeRLHF (19,0 %), fineweb-edu (15,0 %), lmsys-chat-1m (5,9 %) y WildChat-1M (2,9 %), sumando 29.982.720 tokens en una epoca. La innovacion principal es la especializacion por dominio: al concentrar el ajuste en datos de seguridad, el CLT reduce el L0 total de 294 a 245 y mejora la varianza explicada media de 0,6905 a 0,7475 y la metrica top-1 de 0,3666 a 0,4662 frente al CLT base.

## Capacidades

- Interpretabilidad mecanicista de Llama-3.2-1B mediante representaciones dispersas y reconstruibles.
- Generacion de grafos de atribucion sobre prompts, con puntuaciones de reemplazo y completitud de grafo.
- Analisis especializado en comportamiento de seguridad (jailbreaks, contenido danino, moderacion).
- Evaluacion de fidelidad de reconstruccion mediante varianza explicada (EV), divergencia KL y precision top-1.
- Integracion directa con la libreria circuit-tracer mediante la clase ReplacementModel.
- No es un modelo de generacion de texto autonomo ni soporta tool calling, agentes o capacidades multimodales.

## Casos de uso

- Auditoria de seguridad de Llama-3.2-1B: el CLT permite inspeccionar que caracteristicas y circuitos internos se activan ante prompts de jailbreak o contenido danino, gracias a su entrenamiento sobre wildjailbreak y wildguardmix.
- Analisis de atribucion en pipelines de moderacion: con grafos de atribucion de mayor completitud (0,9364 frente a 0,9125 del base), se pueden rastrear las causas internas de una clasificacion de seguridad.
- Investigacion de mecanismos de rechazo: comparando las representaciones dispersas de prompts aceptados y rechazados, se identifican caracteristicas asociadas a la negativa del modelo.
- Validacion de tecnicas de interpretabilidad: sirve como referencia especializada para medir si un metodo de atribucion recupera circuitos relevantes en el dominio de seguridad.
- Deteccion de caracteristicas latentes en modelos de chat: la mezcla con lmsys-chat-1m y WildChat-1M permite estudiar conversaciones reales de usuarios.
- Estudio de reconstruccion de la MLP: al leer hook_resid_mid y escribir hook_mlp_out, facilita experimentos sobre como la MLP transforma representaciones residuales en contextos sensibles a seguridad.

## Benchmarks y rendimiento

Evaluacion sobre safetymix/val (2.048 documentos retenidos). La linea base es el CLT mntss/clt-llama-3.2-1b-524k. L0 se suma sobre capas; EV es varianza explicada; KL y top-1 comparan la distribucion de siguiente token con el CLT insertado; las puntuaciones de grafo proceden de grafos de atribucion de 200 prompts.

| CLT | L0 sum | EV mean ↑ | KL ↓ | top-1 ↑ | output repl. score ↑ | graph repl. score ↑ | paired diff vs baseline | graph compl. ↑ |
|---|---|---|---|---|---|---|---|---|
| baseline | 294 | 0,6905 | 2,0887 | 0,3666 | 0,8281 | 0,7122 | - | 0,9125 |
| SS30L7 | 245 | 0,7475 | 1,4486 | 0,4662 | 0,8781 | 0,7847 | +0,0725 ± 0,0026 (182/200 por delante) | 0,9364 |

## Requisitos de hardware

- El repositorio ocupa 20,4 GB en bfloat16, por lo que la carga completa requiere al menos 20-24 GB de VRAM o memoria unificada.
- GPU recomendadas: A100 40 GB, H100, L40S o RTX 4090 (24 GB) para carga completa; en GPUs con menos VRAM sera necesario descargar capas o usar cuantizacion, no documentada por el autor.
- No cabe en GPUs consumer de gama media (16 GB o menos) sin tecnicas de offload no descritas.
- Despliegue mediante la libreria circuit-tracer (ReplacementModel.from_pretrained) junto con Llama-3.2-1B; no se documentan opciones vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput no disponibles.

## Comparativa con modelos similares

| Modelo | Base | Caracteristicas por capa | L0 sum | EV mean | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| l1b-safetymix-fft-30m-l7 | Llama-3.2-1B | 16 x 32.768 | 245 | 0,7475 | no disponible | Hugging Face |
| mntss/clt-llama-3.2-1b-524k | Llama-3.2-1B | 16 x 32.768 | 294 | 0,6905 | no disponible | Hugging Face |
| Otros CLT por dominio | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo generativo: no debe usarse para producir texto, codigo ni respuestas, solo para analisis de interpretabilidad.
- El ajuste se realizo exclusivamente sobre datos de seguridad y una fraccion menor de datos generales; su fidelidad fuera de ese dominio puede degradarse respecto al CLT base.
- El contexto de entrenamiento fue de ventanas de 64 tokens, lo que limita el analisis de dependencias de largo alcance.
- La licencia no esta indicada en la informacion disponible, por lo que el uso comercial queda sin garantia hasta consultar al autor.
- Los pesos ocupan 20,4 GB y dependen de Llama-3.2-1B, cuyos terminos de licencia deben respetarse adicionalmente.
- Riesgo de alucinacion no aplica en sentido generativo, pero las atribuciones y grafos son aproximaciones y pueden contener caracteristicas espurias.
- No se documentan sesgos especificos ni cobertura multilingue.

## Enlaces

- Hugging Face: https://huggingface.co/domain-specific-clts/l1b-safetymix-fft-30m-l7
- Modelo base CLT: https://huggingface.co/mntss/clt-llama-3.2-1b-524k
- Modelo subyacente: https://huggingface.co/meta-llama/Llama-3.2-1B
- Libreria circuit-tracer: no disponible en la informacion proporcionada

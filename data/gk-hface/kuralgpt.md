# gk-hface/KuralGPT

## Resumen

KuralGPT es un ajuste fino (fine-tune) experimental del modelo SmolLM2-135M-Instruct desarrollado por el usuario gk-hface. Su objetivo es generar citas de sabiduria breves en ingles, redactadas de forma original, seguidas de una explicacion, tomando como inspiracion tematica los capitulos del Thirukkural (una coleccion clasica de maximas eticas en tamil). El modelo no reproduce versos autenticos del Thirukkural, sino que produce frases nuevas etiquetadas como citas de sabiduria.

El checkpoint actual (v2, revision `smollm2-135m-instruct-v2`) parte de la arquitectura Llama causal decoder de SmolLM2-135M-Instruct, con 134,5 millones de parametros, 30 capas, anchura 576 y un tokenizador nativo de 49.152 tokens. Se trata de un modelo muy pequeno, pensado para ejecutarse en hardware modesto (incluso CPU o GPUs de consumo) y para servir como demostracion tecnica de ajuste fino sobre un corpus tematico muy reducido (400 pares cita/explicacion escritos manualmente).

Su relevancia es limitada pero ilustrativa: muestra el flujo completo de ajuste fino supervisado con SmolLM2, incluyendo cuantizacion a GGUF f16 y despliegue con llama.cpp. El propio autor advierte que el modelo es experimental y que no se ha verificado mediante revision humana ciega que la generacion sea fiable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama causal decoder (base SmolLM2-135M-Instruct): 30 capas, anchura 576, 9 cabezas de consulta, 3 cabezas KV, RoPE, SwiGLU (anchura 1.536) |
| Parametros totales | 134.515.008 (134,5 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible explicitamente; el entrenamiento uso filas de hasta 512 tokens. El tokenizador nativo tiene 49.152 tokens de vocabulario |
| Tipos de cuantizacion | GGUF f16 (publicado); pesos safetensors en fp32. No se documentan otras cuantizaciones |
| Idiomas soportados | Ingles (segun la model card; el campo `language` del Hub indica `en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (fp32) y GGUF (f16) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de SmolLM2-135M-Instruct: un transformer causal tipo Llama con 30 capas, dimension oculta 576, atencion con 9 cabezas de consulta y 3 cabezas KV (GQA), RoPE y MLP SwiGLU de anchura 1.536. El tokenizador nativo tiene 49.152 tokens. El ajuste fino se realizo con pesos completos en fp32 sobre Apple MPS, un maximo de 3 epocas, tamano de lote 4, acumulacion de gradiente 2, tasa de aprendizaje 3e-5 y filas de entrenamiento limitadas a 512 tokens. El mejor checkpoint de validacion fue la epoca 2.

Los datos de entrenamiento consisten en 400 pares originales de cita y explicacion escritos por separado, repartidos en 133 temas eticos. La particion retenida por capitulos tiene 340 pares de entrenamiento, 30 de validacion y 30 de test fuera de tema. Las 1.330 traducciones tradicionales del Thirukkural se usaron solo para definir particiones tematicas y como referencias de control de copia; su texto no se uso para actualizaciones de gradiente en esta version. La supervision emplea la plantilla de chat nativa del modelo, con perdida de entropia cruzada solo sobre la respuesta del asistente (los tokens de sistema, usuario y relleno estan enmascarados).

## Capacidades

- Generacion de texto en ingles con formato conversacional (chat template nativo de SmolLM2).
- Generacion de citas de sabiduria breves seguidas de una explicacion, orientadas a temas eticos inspirados en el Thirukkural.
- Conversacion de un solo turno o multi-turno basica mediante la plantilla de chat.
- No se documenta soporte de tool calling, function calling ni agentes multi-paso.
- No se documenta modo de razonamiento (thinking), vision ni audio.
- Capacidad multilingue: solo ingles segun la model card; no hay evidencia de soporte en otros idiomas.
- El tokenizador incluye un mensaje de sistema por defecto que aporta el formato de cita cuando la interfaz envia solo un mensaje de usuario; un mensaje de sistema explicito tiene prioridad.

## Casos de uso

- Generacion de citas de sabiduria para prototipos de aplicaciones de bienestar o reflexion: el modelo produce una frase breve y una explicacion a partir de un tema solicitado (por ejemplo, "kindness"), con un formato consistente gracias a la plantilla de chat y a los 400 pares de entrenamiento.
- Demostracion tecnica de ajuste fino de SmolLM2: sirve como ejemplo reproducible de fine-tuning supervisado con perdida enmascarada sobre la respuesta del asistente, util para quien quiera replicar el flujo con un corpus tematico pequeno.
- Pruebas de despliegue ligero con llama.cpp: al publicarse en GGUF f16 y con instrucciones de `llama serve`, es adecuado para validar pipelines de inferencia local en CPU o GPU de gama baja.
- Evaluacion de riesgos de alucinacion y copia en modelos pequenos: el autor documenta comprobaciones mecanicas de formato y de copia de referencias (90/90 en formato, 62 citas distintas, 34 menciones literales de tema en 60 casos tematicos), lo que lo convierte en un caso de estudio sobre limites de modelos de 135 M.
- Generacion de contenido educativo de baja criticidad: puede usarse para borradores de maximas eticas en ingles siempre que se etiqueten como generadas y no como traducciones atribuidas del Thirukkural.
- Experimentacion academica con modelos de juguete: util para comparar el efecto de corpus muy pequenos (400 pares) en modelos de 135 M frente a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo aporta metricas internas del ajuste:

| Metrica | Valor |
|---|---|
| NLL de validacion (mejor checkpoint, epoca 2) | 2.308 |
| NLL de test fuera de tema | 2.372 |
| Precision de tokens de respuesta (test fuera de tema) | 57,24 % |
| Revision fija de 90 casos: pases mecanicos de formato/copia | 90/90 |
| Citas distintas en la revision de 90 casos | 62 |
| Menciones literales de tema en 60 casos tematicos | 34 |

El autor advierte que las NLL no son comparables directamente con versiones anteriores que usaron tokenizadores distintos, y que estas cifras no miden significado ni originalidad.

## Requisitos de hardware

- VRAM estimada para inferencia: con 134,5 M de parametros, en fp32 ocupa aproximadamente 0,54 GB solo de pesos; en f16 GGUF, alrededor de 0,27 GB. Con overhead de contexto y runtime, cabe holgadamente en menos de 1 GB.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente; tambien funciona en CPU. No requiere A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo moderna (incluso integradas) y en CPU.
- Opciones de despliegue: llama.cpp (`llama serve` con el GGUF f16, segun la model card), Transformers con `AutoModelForCausalLM` en fp32, y text-generation-inference segun los tags del Hub (`text-generation-inference`, `endpoints_compatible`).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Dado el tamano, se espera baja latencia en CPU y muy baja en GPU, pero no hay cifras publicadas.
- Parametros de generacion sugeridos por el autor: `temperature=0.45`, `top_k=20`, `top_p=0.85`, `max_new_tokens=160`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KuralGPT (este modelo) | 134,5 M | No disponible (entrenamiento a 512 tokens) | NLL validacion 2.308; 57,24 % precision de tokens en test | Apache-2.0 | Hugging Face (safetensors + GGUF f16) |
| SmolLM2-135M-Instruct (modelo base) | 135 M | 8.192 tokens (segun documentacion del base, no en la informacion proporcionada) | No disponible en esta ficha | Apache-2.0 | Hugging Face |
| SmolLM2-360M-Instruct | 360 M | No disponible en esta ficha | No disponible en esta ficha | Apache-2.0 | Hugging Face |
| GPT-2 (release anterior del autor, revision `gpt2-from-scratch-v1`) | No disponible | No disponible | No disponible | No disponible en esta ficha | Hugging Face (misma repo) |

La comparativa se limita a modelos de la misma familia y tamano; no hay datos de benchmarks publicos para KuralGPT que permitan comparar con alternativas de la misma tarea (generacion de citas de sabiduria), por lo que la comparacion de rendimiento no esta disponible.

## Limitaciones y advertencias

- Modelo experimental: el autor indica que algunos pares cita/explicacion siguen siendo torpes o estan mal alineados, y que la revision humana ciega no ha establecido una generacion fiable.
- Riesgo de alucinacion y copia: el modelo puede repetir frases comunes, fallar el tema solicitado o explicar una idea distinta a la de su cita.
- No presentar las citas generadas como traducciones atribuidas del Thirukkural; son frases nuevas, no versos autenticos.
- El objetivo del proyecto de 80 % de coherencia y alineacion no ha sido verificado; la hoja de calidad humana esta sin puntuar.
- Limitacion de idioma: solo ingles documentado; no hay evidencia de capacidades multilingues.
- Limitacion de contexto: el entrenamiento uso filas de hasta 512 tokens; no se documenta la longitud de contexto efectiva del modelo ajustado.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el caracter experimental y la falta de certificacion de calidad desaconsejan su uso en produccion sin evaluacion propia.
- No se implica ningun despliegue externo ni certificacion de calidad humana por parte de esta release.
- Las comprobaciones de formato y copia de referencias del codigo del proyecto son independientes de la salida cruda de la interfaz de llama.cpp.

## Enlaces

- Hugging Face: https://huggingface.co/gk-hface/KuralGPT
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
- Codigo del proyecto: https://github.com/ganesh-karthick/MiniGPTForKural
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Guia de la CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/guides/cli

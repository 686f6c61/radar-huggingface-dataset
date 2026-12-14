# ggufvault/gemma-4-E2B-it-i1-GGUF

## Resumen

Esta ficha describe `ggufvault/gemma-4-E2B-it-i1-GGUF`, una coleccion de cuantizaciones GGUF del modelo `google/gemma-4-E2B-it`, publicada por el usuario ggufvault. No se trata de un modelo entrenado desde cero, sino de una distribucion de pesos comprimidos del modelo instructivo original de Google, orientada al despliegue local mediante llama.cpp, Ollama, LM Studio, Jan y Open WebUI. La familia Gemma 4 es la linea de modelos abiertos de Google, y la variante E2B apunta a un perfil de eficiencia con capacidad multimodal.

El repositorio ofrece tres cuantizaciones no lineales de la familia IQ (IQ4_NL, IQ4_XS e IQ3_M) generadas con llama.cpp y calibradas con imatrix, con proteccion de tensores de salida y embedding en Q8_0. El modelo base se etiqueta como `Gemma4ForConditionalGeneration` y `any-to-any`, lo que indica soporte de entrada y salida multimodal (texto e imagen). El tamano declarado en la model card es de 5,12B parametros, mientras que los metadatos del Hub registran 4.647.450.147 parametros de pesos completos.

Su relevancia radica en que permite ejecutar un modelo multimodal de la familia Gemma 4 en hardware de consumo: la cuantizacion recomendada (IQ4_XS) ocupa 3,98 GB y requiere unos 4,9 GB de RAM/VRAM. La licencia Apache 2.0 facilita el uso comercial sin las restricciones adicionales de otras licencias de modelos abiertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma4ForConditionalGeneration (transformer multimodal, any-to-any) |
| Parametros totales | 5,12B segun model card; 4.647.450.147 segun metadatos del Hub |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (los ejemplos de ejecucion usan `-c 8192`) |
| Tipos de cuantizacion | IQ4_NL (~4,50 bpw), IQ4_XS (~4,25 bpw), IQ3_M (~3,66 bpw); K-quants estandar en repo separado |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (destinado a llama.cpp, Ollama, LM Studio) |

## Arquitectura y entrenamiento

El modelo base es `google/gemma-4-E2B-it`, un modelo instructivo de la familia Gemma 4 con arquitectura `Gemma4ForConditionalGeneration`. Esta clase corresponde a un transformer condicional que procesa y genera multiples modalidades (texto e imagen), coherente con las etiquetas `image-text-to-text` y `any-to-any` del repositorio. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO en el modelo original; la model card del repositorio cuantizado no los detalla.

La innovacion tecnica de esta publicacion es el proceso de cuantizacion: se emplean cuantizaciones no lineales IQ calibradas con imatrix (perfil `sota_protect`, corpus de referencia `bartowski_v6`) y se protegen los tensores de salida y embedding en Q8_0 para preservar la fidelidad. Segun el autor, IQ4_NL supera a Q4_K_S con tamano similar, e IQ3_M supera a Q3_K_M gracias a la calibracion por importancia. El formato de prompt es el estandar de Gemma (`<start_of_turn>user` / `<start_of_turn>model`), con soporte de tool calling mediante el bloque `developer` y etiquetas de herramienta.

## Capacidades

- Generacion de texto conversacional e instructivo, con formato de prompt nativo de Gemma.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`, `any-to-any`), segun las etiquetas del modelo base.
- Tool calling / function calling nativo: el prompt format documenta declaraciones de herramientas en el turno `developer` y `llama-server --jinja` habilita el tool calling nativo.
- Razonamiento multi-turno y conversacional, segun la etiqueta `conversational`.
- Despliegue compatible con endpoints OpenAI (`endpoints_compatible`).
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking: no disponible.

## Casos de uso

- Asistente local en portatil: con IQ4_XS (3,98 GB) el modelo cabe en GPUs de consumo de 6-8 GB y permite un chatbot privado sin conexion, adecuado para entornos con requisitos de confidencialidad.
- Atencion al cliente automatizada: el soporte de tool calling permite conectar el modelo a APIs de consulta de pedidos o estado de cuenta dentro de un flujo conversacional multi-turno.
- Procesamiento de documentos con imagen: al aceptar entrada image-text-to-text, puede extraer informacion de capturas, formularios escaneados o diagramas en un pipeline local.
- Prototipado rapido con Ollama: el comando `ollama run hf.co/ggufvault/gemma-4-E2B-it-i1-GGUF:IQ4_XS` permite levantar un endpoint compatible con OpenAI en minutos para pruebas de producto.
- Agente de automatizacion con llama-swap: la configuracion YAML documentada permite enrutar peticiones a `llama-server` con `--jinja` para agentes que invocan herramientas.
- Despliegue en entornos con VRAM limitada: IQ3_M (3,80 GB, ~4,6 GB de RAM/VRAM) permite ejecutar el modelo en equipos de gama baja o en CPU con suficiente RAM.
- Integracion en Open WebUI o LM Studio: interfaz de chat local para equipos de investigacion que necesitan evaluar el modelo sin infraestructura cloud.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona la etiqueta `eval-results`, pero no incluye tablas numericas de MMLU, HumanEval, GSM8K ni comparativas cuantitativas entre cuantizaciones.

## Requisitos de hardware

- VRAM/RAM estimada: IQ4_NL ~4,9 GB, IQ4_XS ~4,9 GB, IQ3_M ~4,6 GB (segun la tabla del autor).
- GPU recomendadas: no especificadas por el autor; por tamano, cualquier GPU con 6 GB o mas de VRAM puede alojar IQ4_XS con offload completo (`-ngl 99`).
- Cabe en GPU de consumo: si, en modelos con 6-8 GB de VRAM (por ejemplo, RTX 3060, RTX 4060, RTX 2070) y en GPUs de gama alta con margen amplio.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), Ollama, LM Studio, Jan, KoboldCpp y Open WebUI mediante conexion OpenAI-compatible.
- Latencia y throughput: no disponibles; dependen del hardware y del numero de capas offloaded.
- El contexto de ejemplo en los comandos es de 8192 tokens; el contexto maximo del modelo base no se documenta en esta ficha.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| gemma-4-E2B-it (i1-GGUF, este repo) | 5,12B (card) / 4,65B (Hub) | no disponible | apache-2.0 | GGUF (IQ4_NL, IQ4_XS, IQ3_M) | Multimodal any-to-any, tool calling, cuantizacion imatrix |
| gemma-4-E2B-it-GGUF (K-quants) | mismo modelo base | no disponible | apache-2.0 | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | Mismo autor, cuantizaciones estandar sin imatrix |
| google/gemma-4-E2B-it (original) | 5,12B (card) | no disponible | apache-2.0 | safetensors | Pesos completos, requiere transformers y mas VRAM |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada; la comparativa se limita a parametros, formato y licencia.

## Limitaciones y advertencias

- La cuantizacion IQ3_M (~3,66 bpw) degrada la fidelidad respecto a 4 bits; para produccion se recomienda IQ4_XS o IQ4_NL.
- No se documentan sesgos conocidos, tasas de alucinacion ni evaluaciones de seguridad del modelo base en esta ficha.
- El contexto maximo no esta documentado; los ejemplos usan 8192 tokens, por lo que no se debe asumir una ventana mayor sin verificar el modelo base.
- Los idiomas soportados no estan declarados; el rendimiento fuera del ingles y lenguas principales de Gemma no esta garantizado.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar los terminos del modelo base de Google por si imponen condiciones adicionales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es una publicacion reciente sin validacion comunitaria.
- El autor declara 5,12B parametros mientras el Hub registra 4,65B; esta discrepancia debe tenerse en cuenta al dimensionar hardware.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/gemma-4-E2B-it-i1-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Linea upstream: https://huggingface.co/google/gemma-4-E2B
- Repositorio de K-quants del mismo autor: https://huggingface.co/ggufvault/gemma-4-E2B-it-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Descarga directa IQ4_XS: https://huggingface.co/ggufvault/gemma-4-E2B-it-i1-GGUF/resolve/main/gemma-4-E2B-it.i1-IQ4_XS.gguf

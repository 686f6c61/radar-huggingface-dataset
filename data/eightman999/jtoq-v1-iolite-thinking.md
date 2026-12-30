# eightman999/Jtoq-V1-Iolite-Thinking

## Resumen
Jtoq-V1-Iolite-Thinking es un modelo de vision-lenguaje (VLM) con razonamiento conmutable, desarrollado por el usuario eightman999 a partir de su propio modelo Jtoq-V1-Iolite-Instruct, que a su vez deriva de Qwen3.5-9B-Base adaptado a japones. Cuenta con aproximadamente 8.424 millones de parametros y una ventana de contexto de 128k tokens, segun se indica en la model card. Su rasgo distintivo es la capacidad de activar o desactivar un modo de razonamiento extendido (`enable_thinking=True/False`) mediante etiquetas think, combinado con capacidades multimodales de imagen-texto.

El problema que aborda es doble: por un lado, ofrecer un modelo abierto con razonamiento explicito y controlable para el publico japones; por otro, extender la cadena Instruct con un entrenamiento especifico de Thinking SFT y DPO exacto sobre log-probabilidades de referencia. Es relevante ahora porque muestra una receta reproducible (SFT en 288 pasos + DPO en 100 pasos con 3.200 pares) para dotar de razonamiento conmutable a checkpoints base ya existentes, sin reentrenar desde cero.

La licencia Apache 2.0 y el soporte de japones e ingles lo orientan a investigacion y despliegues en produccion, aunque el numero de descargas y likes es cero en el momento de la ficha, lo que indica un lanzamiento muy reciente y sin validacion comunitaria independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3.5, `Qwen3_5ForConditionalGeneration`) con vision-lenguaje |
| Parametros totales | 8.424.152.304 (~8,42B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 128k tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; se usa bfloat16 en el ejemplo de la model card) |
| Idiomas soportados | Japones (ja), Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo es un transformer multimodal de la familia Qwen3.5, cargado con la clase `Qwen3_5ForConditionalGeneration`, con unos 8,42B de parametros y contexto de 128k tokens. Hereda la base japonesa-adaptada de `eightman999/Jtoq-V1-Iolite-Instruct`, inspirada en `Qwen/Qwen3.5-9B-Base`. Incluye componentes visuales (modulo de vision) para la entrada de imagenes, ademas de audio/video que se mencionan en la preservacion de filas de tokens durante el DPO.

El entrenamiento se dividio en dos fases. La **Fase A (Thinking SFT)** ejecuto 1 epoca, 37,78M de tokens empaquetados, 288 pasos y `lr=1e-5`, con replay de VLM. Los datos incluyen `llm-jp/cc-math-sft` (modo `reasoning_medium`, 4.500 ejemplos) y 11 configuraciones curadas de `llm-jp/llm-jp-4.2-thinking-sft-data` (magpie, multiturn, jaster, extraction, nemotron math/stem/agentic, codigo sintetico JP-EN, self-oss instruct e instruction following), con 22.620 conversaciones; los bloques Harmony `analysis`+`final` se mapearon a etiquetas think y se elimino la identidad de LLM-jp-4. Se anadio replay en modo directo con datos de escritura creativa japonesa (1.500), honorificos japoneses (345) y el conjunto VLM `alfredplpl/Japanese-photos` (736 imagenes). La NLL de evaluacion en Thinking SFT paso de 1,2225 (PPL 3,40) a 0,9789 (PPL 2,66).

La **Fase B (DPO exacto de Thinking)** uso 3.200 pares, 100 pasos, `beta=0,05`, `lr=1,5e-6` y `nll_anchor=0,05`, sobre `llm-jp/llm-jp-4.2-8b-thinking-dpo-data` en 11 subconjuntos (JA/Matematicas/STEM/Codigo/Chat/IF). Las filas de tokens de vision y audio se preservaron bit-exactas y las etiquetas think se dejaron entrenables.

## Capacidades
- Generacion de texto y razonamiento con modo thinking conmutable (`enable_thinking=True/False`); en modo directo usa etiquetas think vacias.
- Vision-lenguaje: procesamiento de imagenes (`image-text-to-text`, pipeline VLM).
- Razonamiento matematico y STEM, con datos especificos de matematicas y ciencia.
- Generacion y edicion de codigo, incluyendo codigo sintetico japones-ingles.
- Conversacion multi-turno y follow-up de instrucciones.
- Capacidades agenticas dentro del dataset de entrenamiento (subconjunto agentic JA).
- Multilingue en japones e ingles.
- Preservacion de flujos de tokens de vision y audio durante el DPO.
- No se documenta tool calling/function calling explicito, ni soporte de audio como capacidad de usuario (solo se menciona en preservacion de tokens del entrenamiento).

## Casos de uso
- **Tutoria de matematicas y ciencias en japones**: activando el modo thinking, el modelo expone el razonamiento paso a paso sobre problemas de aritmetica, STEM y ejercicios escolares; el contexto de 128k permite mantener ejercicios y soluciones previas de una sesion larga.
- **Asistente de escritura creativa**: con modo directo (thinking desactivado) genera prosa y textos en japones sin sobrecoste de razonamiento, apoyado en el replay de datos de escritura creativa japonesa.
- **Atencion al cliente con imagen**: el pipeline image-text-to-text permite recibir capturas o fotos (por ejemplo, un ticket o una factura) y responder en japones o ingles, manteniendo el historial conversacional en la ventana de contexto.
- **Filtrado y extraccion de informacion documental**: extraer campos y resumir documentos escaneados o fotografias en japon範囲, con contexto amplio para documentos extensos.
- **Generacion de codigo JP-EN**: asistencia a desarrolladores japoneses, comentarios y documentacion bilingues y generacion de codigo en pipelines de revision.
- **Investigacion en razonamiento conmutable**: comparar en experimentos la salida con y sin thinking para medir coste/beneficio de la cadena de razonamiento en un VLM de 8,4B.
- **Procesamiento de colecciones fotograficas**: catalogacion y descripcion en japones de imagenes (similar al conjunto Japanese-photos usado en el entrenamiento).

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la NLL de evaluacion del propio autor durante el Thinking SFT (1,2225 -> 0,9789, PPL 3,40 -> 2,66) sobre su conjunto de held-out, sin comparativa externa.

## Requisitos de hardware
- **VRAM estimada**: en bfloat16, los ~8,42B de pesos requieren aproximadamente 17 GB, coherente con un repositorio de 16,9 GB. Con cuantizacion de 8 bits rondaria los 9-10 GB; en 4 bits, unos 5-6 GB (estimaciones teoricas, no confirmadas por el autor).
- **GPU recomendadas**: una RTX 4090 (24 GB) para bfloat16 completo o cuantizado, y GPUs de datacenter como A100/H100 para latencia y throughput mayores. En consumer GPU de 16 GB o superiores con cuantizacion cabe; en 8-12 GB solo en 4 bits y con contexto reducido.
- **Opciones de despliegue**: `transformers` con `Qwen3_5ForConditionalGeneration` (el ejemplo oficial usa `dtype=bfloat16`, `device_map="auto"`); vLLM, llama.cpp, Ollama y TGI no estan documentados para este checkpoint en la informacion disponible.
- **Latencia y throughput**: no disponible (descargas y usos nulos, sin mediciones del autor).
- **Parametros de generacion del ejemplo**: `max_new_tokens=512`, `temperature=0.6`, `top_p=0.95`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Razonamiento conmutable | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Jtoq-V1-Iolite-Thinking | ~8,42B | 128k | Si (`enable_thinking`) | Imagen-texto | Apache 2.0 | Hugging Face, 0 descargas |
| Jtoq-V1-Iolite-Instruct | No disponible | 128k (heredado) | No documentado | No documentado | No disponible | Modelo base citado |
| Qwen/Qwen3.5-9B-Base | ~9B (referencia) | 128k (referencia) | No documentado | No documentado | No disponible | Hugging Face (modelo base) |

No se dispone de datos de benchmark ni de terceros comparables equivalentes con modo thinking conmutable y vision en japones dentro de la informacion proporcionada.

## Limitaciones y advertencias
- Repositorio con 0 descargas y 0 likes en el momento de la ficha: no hay validacion comunitaria ni pruebas independientes de calidad o seguridad.
- No se han reportado sesgos de entrenamiento mas alla del uso de datos de llm-jp y nemotron; el sesgo concreto en japones no esta evaluado.
- Riesgo de alucinacion tipico de modelos 8B, agravado al activar thinking con cadenas largas sin verificacion; no hay datos de fidelidad.
- El alcance linguistico declarado es solo japones e ingles; el castellano no esta soportado oficialmente.
- No hay soporte documentado de tool calling ni de formato de funcion para agentes, aunque el dataset de entrenamiento incluya datos agenticos.
- La cuantizacion no esta documentada: no existen pesos GGUF publicados, por lo que el despliegue en equipos de bajos recursos requiere conversion manual.
- La licencia Apache 2.0 permite uso comercial, siempre que se respeten atribuciones y avisos; conviene revisar las condiciones de los datos base (llm-jp, nemotron) si se redistribuye el modelo.
- El contexto de 128k no garantiza calidad en ventanas maximas; no hay datos de rendimiento por longitud.
- La model card menciona audio en el entrenamiento, pero no se ofrece una capacidad de audio documentada al usuario.

## Enlaces
- Hugging Face: https://huggingface.co/eightman999/Jtoq-V1-Iolite-Thinking
- Modelo base: https://huggingface.co/eightman999/Jtoq-V1-Iolite-Instruct
- Base citada en la model card: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- No se encontraron papers, blogs, repositorios ni demos adicionales en la informacion disponible.

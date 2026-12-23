# Lucasgitguy-co/wiki-model-tiny-GGUF

## Resumen

wiki-model-tiny-GGUF es la version cuantizada en formato GGUF del modelo Lucasgitguy-co/wiki-model-tiny, un modelo de lenguaje de 12,5 millones de parametros entrenado desde cero por el usuario Lucasgitguy-co. Su proposito es responder a preguntas factuales y corregir afirmaciones erróneas sobre temas de Wikipedia, apoyandose en un fragmento de contexto opcional que se le pasa en el propio prompt. El modelo esta disenado para ejecutarse en llama.cpp como un modelo `llama` estandar y su ventana de contexto es de solo 384 tokens.

La relevancia de esta publicacion es practica: ofrece una via sencilla de ejecutar un modelo muy pequeno (25 MB en F16, 14 MB en Q8_0) en hardware muy modesto, con salidas verificadas como identicas al modelo original en PyTorch bajo decodificacion greedy. El repo incluye unicamente dos ficheros: F16 y Q8_0, sin cuantizaciones K-quant porque la anchura del modelo (320) no es multiplo de 256.

El modelo esta orientado a un caso de uso acotado: generacion de texto en ingles con etiquetas de prompt especificas (`<fact>`, `<q>`, `<fix>`, `<ctx>`) y sin capacidad de conversacion multi-turno. La licencia es Apache-2.0, y los datos derivados de Wikipedia son CC BY-SA 4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo `llama` en llama.cpp; RoPE con layout interleaved) |
| Parametros totales | 12.539.200 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 384 tokens |
| Tipos de cuantizacion | F16 y Q8_0 (sin K-quants; anchura 320 no multiplo de 256) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors del modelo base no incluido en este repo) |
| Tokenizer | BPE byte-level almacenado como `gpt2` con pre-tokenizer `gpt-2` |
| Tamano de ficheros | F16: 0,025 GB; Q8_0: 0,014 GB |
| Tamano del repo | 0,0 GB (redondeado en metadatos del Hub) |
| Modelo base | Lucasgitguy-co/wiki-model-tiny |
| Libreria | gguf / llama.cpp |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de 12,5 millones de parametros entrenado desde cero (no es un fine-tune de un modelo existente). Usa RoPE con el layout interleaved que ya espera llama.cpp, y un tokenizer BPE byte-level. La anchura del modelo es 320, lo que impide generar cuantizaciones K-quant (que requieren multiples de 256) y limita las opciones a F16 y Q8_0 en este repo.

Los datasets declarados en la model card son Lucasgitguy-co/wiki-model-facts, wikimedia/structured-wikipedia, wikimedia/wikipedia y Bulutthecat/FactfulDataset, todos orientados a contenido factual y enciclopedico en ingles. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo fases de RLHF o DPO. El proceso de conversion a GGUF se hizo con un script propio (`convert_tiny.py`) que usa gguf-py, separa los pesos fusionados `qkv` y `gate_up` y conserva RoPE tal cual. La model card indica que se verifico la coincidencia de ids de token con el tokenizer original en los tres formatos de prompt y que la salida greedy (F32 y F16) es identica al modelo PyTorch en 4 prompts; Q8_0 solo se comprobo en un prompt.

## Capacidades

- Generacion de texto en ingles con formato de prompt especifico: `<fact> topic </fact>`, `<q> question </q>`, `<fix> claim </fix>` y un `<ctx> text </ctx>` opcional delante.
- Respuesta a preguntas factuales cuando se le proporciona contexto relevante en `<ctx>`.
- Correccion de afirmaciones erroneas mediante la etiqueta `<fix>`.
- Generacion de hechos sobre un tema mediante la etiqueta `<fact>`.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No soporta vision, audio ni modo de razonamiento extendido (etiquetas think).
- Capacidad multilingue: solo ingles.
- No incluye el indice BM25 `--grounded` del paquete Python original; el contexto debe aportarse manualmente.

## Casos de uso

- Responder preguntas factuales sobre articulos de Wikipedia: se pasa el texto del articulo en `<ctx>` y la pregunta en `<q>`, y el modelo genera una respuesta corta y anclada al contexto. Es adecuado porque el entrenamiento se hizo sobre datasets de Wikipedia y FactfulDataset, y el contexto de 384 tokens encaja con fragmentos breves.
- Correccion de afirmaciones erroneas en pipelines de datos: se introduce la afirmacion en `<fix>` junto con el contexto de referencia en `<ctx>` para obtener una version corregida. Util en tareas de limpieza o validacion de contenido enciclopedico.
- Generacion de fichas breves de hechos: con `<fact> tema </fact>` se obtienen hechos concisos sobre un tema, util para prototipos de resumenes o glosarios.
- Pruebas de integracion de llama.cpp con modelos minimos: por su tamano (14-25 MB) sirve para validar pipelines de conversion GGUF, tokenizers `gpt2` y ejecucion en `llama-completion` sin consumir recursos.
- Educacion y demostraciones de LLM: permite mostrar en un portatil o incluso en un entorno embebido como funciona un transformer entrenado desde cero, con prompts estructurados y decodificacion greedy reproducible.
- Evaluacion de tecnicas de grounding ligero: al requerir contexto explicito y no incluir recuperador, es un banco de pruebas para medir cuanto depende la salida del contexto aportado frente a la memoria parametrica del modelo.
- Prototipado offline de asistentes factuales en ingles: al caber en CPU y en cualquier GPU consumer, se puede desplegar en entornos sin red para consultas acotadas con contexto precalculado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta verificaciones de equivalencia: coincidencia de ids de token con el tokenizer original en los tres formatos de prompt, y salida greedy identica al modelo PyTorch en 4 prompts (F32 y F16), con Q8_0 comprobado en un prompt.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 100 MB en F16 (25 MB de pesos) y menos de 50 MB en Q8_0 (14 MB de pesos), incluyendo overhead de llama.cpp.
- GPU recomendadas: cualquier GPU consumer, integrada o incluso CPU; no requiere A100, H100 ni RTX 4090.
- Cabe en cualquier GPU consumer y en CPU; el cuello de botella es el contexto de 384 tokens, no la memoria.
- Opciones de despliegue: llama.cpp (`llama-completion`), y por extension cualquier runtime compatible con GGUF tipo `llama`. No se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput estimados: no disponibles; por el tamano del modelo se espera muy baja latencia en CPU, pero no hay cifras publicadas.
- Comando de ejemplo de la model card: `llama-completion -m wiki-model-tiny-F16.gguf -no-cnv --temp 0 -n 80 -c 384 -p "<ctx> ... </ctx> <q> ... </q>"`.

## Comparativa con modelos similares

No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (modelos GGUF de ~12,5M de parametros entrenados desde cero para QA factual sobre Wikipedia). La model card no incluye comparativas con otros modelos.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| wiki-model-tiny-GGUF | 12,5M | 384 | Apache-2.0 | GGUF en Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Alucinacion alta sin contexto: la propia model card advierte que, sin `<ctx>`, el modelo "mostly makes things up".
- Contexto muy corto (384 tokens), lo que limita el tamano del fragmento de referencia que se puede aportar.
- Solo ingles; no hay soporte multilingue.
- No es conversacional: no hay modo chat ni multi-turno (`-no-cnv` en el ejemplo).
- No incluye el indice BM25 `--grounded` del paquete Python original; el contexto debe suministrarse manualmente.
- No hay K-quants; las unicas opciones son F16 y Q8_0, con Q8_0 verificado solo en un prompt.
- Licencia Apache-2.0 para el modelo, pero los datos derivados de Wikipedia son CC BY-SA 4.0, lo que puede imponer obligaciones de atribucion y share-alike sobre datos derivados.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al entrenarse sobre Wikipedia y FactfulDataset en ingles, es esperable sesgo hacia contenido enciclopedico occidental, pero no hay analisis publicado.
- Uso en produccion: adecuado solo para tareas acotadas con contexto aportado y verificacion posterior; no para generacion abierta fiable.
- Verificacion limitada: la equivalencia con PyTorch se comprobo en 4 prompts, no en un conjunto amplio.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Lucasgitguy-co/wiki-model-tiny-GGUF
- Modelo base: https://huggingface.co/Lucasgitguy-co/wiki-model-tiny
- Dataset wiki-model-facts: https://huggingface.co/datasets/Lucasgitguy-co/wiki-model-facts
- Dataset structured-wikipedia: https://huggingface.co/datasets/wikimedia/structured-wikipedia
- Dataset wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
- Dataset FactfulDataset: https://huggingface.co/datasets/Bulutthecat/FactfulDataset
- Herramienta de calibracion: https://github.com/Gitguy268/lvw-calibrate

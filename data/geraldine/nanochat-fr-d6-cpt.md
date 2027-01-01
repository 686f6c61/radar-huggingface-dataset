# Geraldine/nanochat-fr-d6-cpt

## Resumen

nanochat-fr-d6-cpt es un modelo de lenguaje en frances de 73,5 millones de parametros, desarrollado por Geraldine y entrenado desde cero con nanochat, el framework de Andrej Karpathy. Se trata de un modelo base (no instruido) especializado mediante preentrenamiento continuo (CPT) sobre las fichas practicas de service-public.fr, con rejuego de datos generales de FineWeb-2 para mitigar el olvido catastrofico.

El modelo emplea una arquitectura GPT modificada de 6 capas, 6 cabezas de consulta y 6 cabezas clave/valor, con dimension de vector de 384, vocabulario BPE de 32.768 tokens y una ventana de contexto de 1.024 tokens. Su proposito es pedagogico: acompana a un cuaderno de Jupyter que documenta cada etapa del entrenamiento, y el autor advierte explicitamente que no esta pensado para uso real ni sus respuestas son informacion fiable.

Es relevante como ejemplo reproducible y de bajo coste de un flujo completo de preentrenamiento y especializacion de un LLM en un dominio concreto (administracion publica francesa), publicado en formato PyTorch con safetensors y codigo propio de inferencia, bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT de nanochat (transformer modificado): 6 capas, 6 cabezas de consulta, 6 cabezas clave/valor, dimension de vector 384 |
| Parametros totales | 73.531.646 (~73,5 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens (patron de ventanas de atencion `L`) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, presumiblemente bf16; el script admite `--dtype bf16`) |
| Idiomas soportados | frances (`fr`) |
| Licencia | Apache-2.0 (modelo y codigo); nanochat bajo MIT |
| Formato de pesos | safetensors (`model.safetensors`), con tokenizer tiktoken (`tokenizer.tiktoken`, `tokenizer_config.json`) y codigo de modelo en `run_nanochat.py` |

## Arquitectura y entrenamiento

La arquitectura no corresponde a ninguna clase estandar de `transformers`. Parte de un GPT de 6 capas con dimension de vector 384 y 6 cabezas de consulta y clave/valor, pero incorpora ingredientes recientes de nanochat: *value embeddings* (un segundo embedding inyectado en la atencion), una mezcla con el token anterior (*smear*), ventanas de atencion de tamano distinto segun la capa y *softcap* sobre los logits. El vocabulario es un BPE de 32.768 tokens entrenado por nanochat sobre frances.

El entrenamiento es de preentrenamiento continuo (CPT) a partir de un checkpoint base de nanochat en el paso 492, especializado sobre el dataset `AgentPublic/service-public` (Licencia Ouverte Etalab 2.0) con rejuego de `HuggingFaceFW/fineweb-2` (ODC-By) para limitar el olvido. La perdida de validacion reportada es de 0,547 bits por byte. No se indica el numero de tokens de entrenamiento, composicion exacta del dataset ni si se aplico RLHF o DPO (el modelo es base, sin fase de instruccion). La publicacion se verifico comparando logits con el codigo original de nanochat (diferencia maxima 0,0e+00).

## Capacidades

- Generacion de texto por continuacion (modelo base: completa un texto, no responde a preguntas).
- Especializacion en el estilo y contenido de las fichas practicas de service-public.fr (tramites, documentos, procedimientos).
- Generacion autoregresiva con ventana de contexto de 1.024 tokens.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no.
- Capacidades multilingues: solo frances.
- Capacidad especial: el script de inferencia contempla modos `--prompt` (continuacion), `--chat` (para modelos SFT) y `--passage` (contexto para modelos RAG); este checkpoint es de CPT y corresponde al modo `--prompt`.
- No tiene modo *thinking*, vision ni audio.

## Casos de uso

- Demostracion docente de preentrenamiento continuo: reproducir el cuaderno `01-nanochat-cpt-service-public.ipynb` para ensenar como se especializa un modelo base con un dataset de dominio y rejuego de datos generales.
- Estudio del olvido catastrofico: comparar el comportamiento del checkpoint base frente a este checkpoint CPT para medir cuanto se preserva el frances general tras el ajuste en un dominio estrecho.
- Generacion de borradores de texto administrativo en frances: completar frases sobre tramites (por ejemplo, "Pour obtenir une carte d'identite") como punto de partida, siempre con revision humana.
- Validacion de infraestructura de inferencia: probar rapidamente pipelines de generacion en PyTorch, safetensors y tiktoken con un modelo de 73 M de parametros y 0,2 GB de repositorio.
- Investigacion de arquitecturas estilo nanochat: inspeccionar el codigo `run_nanochat.py` para estudiar *value embeddings*, *smear*, ventanas de atencion por capa y *softcap*.
- Prototipado de evaluacion linguistica en frances: usar el modelo como linea base de bajo coste en pruebas de perplejidad o bits por byte sobre corpus administrativos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato cuantitativo reportado es la perdida de validacion de 0,547 bits por byte en el checkpoint del paso 492.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, en torno a 0,2-0,5 GB en bf16 (73,5 M de parametros), y menos aun en cuantizacion de 8 o 4 bits, aunque no se publican pesos cuantizados.
- GPU recomendadas: cualquier GPU con al menos ~1 GB de VRAM; funciona en CPU.
- Cabe en cualquier GPU de consumo (RTX 3060, RTX 4090, portatiles con GPU integrada) y en CPU.
- Opciones de despliegue: script propio `run_nanochat.py` con `uv` (dependencias PyTorch, safetensors, tiktoken) o llamada desde Python con `huggingface_hub`; no es compatible con `transformers`, por lo que vLLM, llama.cpp, Ollama o TGI no estan soportados de forma directa.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nanochat-fr-d6-cpt | 73,5 M | 1.024 tokens | Frances | Apache-2.0 | Hugging Face, formato PyTorch/safetensors con codigo propio |
| nanochat base (Karpathy) | ~50-100 M segun configuracion | 1.024 tokens | Ingles principalmente | MIT | GitHub y Hugging Face |
| Modelos GPT-2 pequenos | ~124 M | 1.024 tokens | Ingles | MIT / Apache-2.0 | `transformers` |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo pedagogico: el autor indica explicitamente que no esta hecho para uso real y que sus respuestas no son informacion fiable.
- Riesgo alto de alucinacion: el modelo es pequeno y ha aprendido poco; se equivoca, inventa hechos y se repite.
- Los contenidos de Service-Public pueden incluir importes, plazos o condiciones falsos; cualquier dato debe verificarse en service-public.fr.
- Ventana de contexto muy corta (1.024 tokens), limitada para conversaciones o documentos largos.
- Solo frances; no soporta otros idiomas.
- Es un modelo base (CPT), no instruido: no responde a preguntas ni sigue instrucciones; solo continua texto.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribucion; nanochat es MIT; los datos originales tienen sus propias licencias (Etalab 2.0 y ODC-By).
- Sin soporte en `transformers`: requiere el codigo propio `run_nanochat.py` para cargar los pesos.

## Enlaces

- Hugging Face: https://huggingface.co/Geraldine/nanochat-fr-d6-cpt
- Repro de entrenamiento (notebook): https://github.com/gegedenice/AI-models-training/blob/main/decoder-finetuning/01-nanochat-cpt-service-public.ipynb
- Script de publicacion: https://github.com/gegedenice/AI-models-training/blob/main/hub/publish_pytorch.py
- Repositorio AI-models-training: https://github.com/gegedenice/AI-models-training
- nanochat (Karpathy): https://github.com/karpathy/nanochat
- Dataset Service-Public: https://huggingface.co/datasets/AgentPublic/service-public
- Dataset FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Servicio publico frances: https://www.service-public.fr
- Documentacion de uv: https://docs.astral.sh/uv/

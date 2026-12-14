# Genaiflow/Tanukio-coder-light

## Resumen

Tanukio-coder-light es un ajuste fino (fine-tune) del modelo Qwen2.5-Coder-7B-Instruct, publicado por el usuario Genaiflow bajo la etiqueta "Tanukio Studio". Se trata de un modelo derivado de la familia Qwen2.5-Coder de Alibaba, orientada a generacion y comprension de codigo, y hereda por tanto la arquitectura transformer decoder-only densa de 7 mil millones de parametros del modelo base. El ajuste se presenta como un "modulo oficial" de Tanukio Studio, lo que sugiere un uso interno o de ecosistema cerrado dentro de ese proyecto.

La relevancia de este modelo es limitada en el momento de su publicacion: cuenta con cero descargas y cero likes, la model card es practicamente inexistente (una sola linea descriptiva) y no se documentan datos de entrenamiento, benchmarks ni capacidades adicionales sobre el modelo base. Su interes practico reside en que, al estar basado en Qwen2.5-Coder-7B-Instruct, conserva las caracteristicas tecnicas conocidas de ese modelo (ventana de contexto de 32 768 tokens, soporte de tool calling, licencia Apache 2.0), aunque no hay evidencia publicada de que el ajuste mejore ninguna capacidad concreta.

Para cualquier evaluacion seria, se recomienda tratar este modelo como un derivado no documentado de Qwen2.5-Coder-7B-Instruct y verificar empiricamente su comportamiento antes de usarlo en produccion. La ausencia de informacion sobre el dataset de ajuste, el proceso de entrenamiento y las evaluaciones impide atribuirle mejoras respecto al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (heredada de Qwen2.5-Coder-7B-Instruct) |
| Parametros totales | 7 000 millones (aproximado, segun modelo base) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 32 768 tokens (segun modelo base; no confirmado en la model card) |
| Tipos de cuantizacion | no disponible en la model card; el modelo base admite GPTQ, AWQ, GGUF y cuantizacion de 8 y 4 bits |
| Idiomas soportados | no disponible en la model card; el modelo base soporta principalmente ingles y chino, con capacidades multilingues limitadas |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (probablemente safetensors, como el modelo base) |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base Qwen2.5-Coder-7B-Instruct: un transformer decoder-only denso con 7 mil millones de parametros, atencion con RoPE, normalizacion RMSNorm y activacion SwiGLU. El modelo base fue entrenado por Alibaba con un corpus masivo orientado a codigo (se reportan 5,5 billones de tokens en la familia Qwen2.5-Coder, aunque la cifra exacta para la variante de 7B no se detalla en la informacion disponible) e incluye fases de instruccion y alineacion. Soporta una ventana de contexto de 32 768 tokens y generacion de hasta 8 192 tokens.

Sobre el ajuste especifico de Tanukio-coder-light no hay informacion: se desconoce el dataset utilizado, el numero de pasos de entrenamiento, si se empleo RLHF, DPO o simplemente SFT, y que objetivo persigue el ajuste. La model card no aporta ningun detalle tecnico mas alla de la declaracion de que es un "modulo oficial Tanukio Studio". No se puede confirmar si el ajuste altera el tokenizador, el chat template o las capacidades del modelo base.

## Capacidades

- Generacion de codigo en multiples lenguajes de programacion (heredada del modelo base Qwen2.5-Coder).
- Razonamiento sobre codigo, explicacion de fragmentos y depuracion.
- Generacion de texto general y respuesta a instrucciones.
- Soporte de tool calling y function calling (segun el modelo base; no verificado en este ajuste).
- Capacidades de agente y razonamiento multi-paso (segun el modelo base; no verificado).
- Capacidades multilingues limitadas, principalmente ingles y chino (segun el modelo base).
- No se documentan capacidades especiales adicionales (vision, audio, modo thinking) en la informacion disponible.

## Casos de uso

- Asistente de codigo en IDE: el modelo puede autocompletar y explicar fragmentos de codigo en editores como VS Code o Neovim mediante integraciones tipo Continue o similares, aprovechando su entrenamiento especifico en codigo.
- Generacion de tests unitarios: dado un modulo de codigo, el modelo puede producir casos de prueba en frameworks como pytest o Jest, una tarea para la que el modelo base Qwen2.5-Coder esta especificamente entrenado.
- Revision de codigo automatizada: integrado en un pipeline de CI, puede generar comentarios sobre pull requests detectando posibles errores o malas practicas, aunque requiere validacion humana por el riesgo de alucinacion.
- Documentacion tecnica: generacion de docstrings y documentacion de API a partir del codigo fuente, tarea adecuada por su contexto de 32 768 tokens que permite procesar archivos completos.
- Migracion de codigo entre lenguajes: traduccion de fragmentos de un lenguaje a otro (por ejemplo, Python a TypeScript) con explicacion de los cambios, aprovechando su conocimiento multilingue de programacion.
- Chatbot de soporte tecnico para desarrolladores: atencion de consultas sobre APIs y frameworks en conversaciones multi-turno, apoyandose en la ventana de contexto extendida del modelo base.
- Prototipado rapido de scripts: generacion de scripts de automatizacion o utilidades de linea de comandos para tareas puntuales, con la advertencia de que el ajuste no documentado puede degradar el rendimiento respecto al base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye ninguna evaluacion del ajuste, y no hay evidencia de que se hayan realizado comparaciones con el modelo base Qwen2.5-Coder-7B-Instruct ni con alternativas.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 14-16 GB, lo que requiere GPU con al menos 16 GB (RTX 4090, A10G, L4 con cuantizacion parcial).
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 8-9 GB; cabe en RTX 3080/4070 y superiores.
- VRAM estimada en cuantizacion de 4 bits (GGUF Q4_K_M): aproximadamente 4,5-5,5 GB; cabe en GPUs consumer de gama media como RTX 3060 de 12 GB o incluso en 8 GB con contexto reducido.
- GPU recomendadas para produccion: A100 40 GB, H100, L40S o A10G para despliegues con concurrencia; RTX 4090 para uso individual.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers. Al ser un derivado de Qwen2.5, es compatible con las herramientas que soportan esa familia.
- Latencia y throughput: no disponibles; dependen del hardware y del backend. Como referencia orientativa del modelo base de 7B en una A100, se suelen alcanzar decenas de tokens por segundo por peticion, pero no hay mediciones publicadas para este ajuste.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Tanukio-coder-light | 7B (aprox.) | 32 768 (segun base) | Apache 2.0 | Hugging Face, sin documentacion | Ajuste no documentado |
| Qwen2.5-Coder-7B-Instruct | 7B | 32 768 | Apache 2.0 | Hugging Face, ampliamente usado | Modelo base, con benchmarks publicados |
| DeepSeek-Coder-V2-Lite-Instruct | 16B MoE (2,4B activos) | 128 000 | DeepSeek License (uso comercial permitido con condiciones) | Hugging Face | Alternativa MoE con mayor contexto |
| CodeLlama-7B-Instruct | 7B | 16 384 | Llama 2 License (restricciones comerciales) | Hugging Face | Alternativa de Meta, mas antigua |

La comparacion directa con el modelo base es la mas relevante: Tanukio-coder-light no aporta, segun la informacion disponible, ninguna ventaja documentada sobre Qwen2.5-Coder-7B-Instruct, y si anade incertidumbre por el ajuste no documentado.

## Limitaciones y advertencias

- Ausencia total de documentacion sobre el dataset de ajuste, el proceso de entrenamiento y las evaluaciones, lo que impide conocer que comportamientos se han modificado respecto al modelo base.
- Riesgo de degradacion respecto al modelo base: un ajuste sin evaluacion puede empeorar capacidades como el tool calling o el razonamiento sobre codigo.
- Riesgo de alucinacion inherente a los modelos de lenguaje, especialmente en la generacion de APIs o funciones inexistentes.
- Sesgos conocidos del modelo base Qwen2.5, que no han sido evaluados ni mitigados en este ajuste.
- Idiomas soportados no confirmados; el modelo base tiene un rendimiento notablemente inferior en castellano que en ingles o chino.
- Licencia Apache 2.0, que permite uso comercial, pero al tratarse de un derivado sin documentacion se recomienda verificar la procedencia de los datos de ajuste antes de un despliegue comercial.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso en la comunidad ni de validacion externa.
- No se debe asumir que el modelo conserva exactamente el chat template o el tokenizador del modelo base sin verificarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Genaiflow/Tanukio-coder-light
- Modelo base Qwen2.5-Coder-7B-Instruct: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- Repositorio Qwen2.5-Coder en GitHub: https://github.com/QwenLM/Qwen2.5-Coder
- Paper tecnico de Qwen2.5-Coder: https://arxiv.org/abs/2409.12186

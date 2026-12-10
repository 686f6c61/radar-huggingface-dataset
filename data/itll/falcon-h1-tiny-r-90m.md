# ITLL/Falcon-H1-Tiny-R-90M

## Resumen

Falcon-H1-Tiny-R-90M es un modelo de lenguaje causal decoder-only de 90 millones de parametros desarrollado por el Falcon-LLM Team del Technology Innovation Institute (TII) de Abu Dabi. Forma parte de la familia Falcon-H1-Tiny, una serie de modelos extremadamente pequenos orientados a dispositivos de borde (edge) y entornos con recursos muy limitados. El modelo combina una arquitectura hibrida de Transformers y Mamba, lo que le permite mantener eficiencia computacional con un numero de parametros reducido.

El repositorio publicado bajo el identificador ITLL/Falcon-H1-Tiny-R-90M es una redistribucion del modelo original tiiuae/Falcon-H1-Tiny-R-90M, con 91.131.072 parametros reales verificados en los pesos safetensors. Su relevancia radica en ofrecer capacidades conversacionales en un tamano que cabe holgadamente en cualquier GPU de consumo, CPU o incluso dispositivos moviles, compitiendo en la categoria de modelos sub-100M.

La arquitectura hibrida Transformer + Mamba es la innovacion principal: reduce el coste de atencion cuadratica en contextos largos manteniendo la calidad de un transformer clasico. El modelo esta entrenado principalmente en ingles y se distribuye bajo la licencia Falcon-LLM, que impone ciertas condiciones para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Transformer + Mamba, causal decoder-only |
| Parametros totales | 91.131.072 (aproximadamente 90M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF (Q8_0 disponible en la coleccion oficial); otros no disponibles |
| Idiomas soportados | Ingles |
| Licencia | Falcon-LLM License (other) |
| Formato de pesos | safetensors (transformers); GGUF (llama.cpp/ollama); MLX |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura hibrida que intercala capas de atencion Transformer con capas Mamba (modelo de espacio de estados). Esta combinacion busca reducir el coste computacional y de memoria asociado a la atencion tradicional, especialmente en secuencias largas, manteniendo la capacidad expresiva de un transformer. Al ser decoder-only y causal, es adecuado para generacion de texto autoregresiva y tareas conversacionales.

Los detalles concretos del entrenamiento (numero de tokens, composicion del dataset, uso de RLHF/DPO) no estan disponibles en la informacion proporcionada; la model card remite al blogpost tecnico de Falcon-H1-Tiny para el protocolo completo. El modelo esta etiquetado como conversacional y orientado a edge, lo que sugiere un ajuste posterior para dialogo, aunque no se especifica el metodo exacto.

## Capacidades

- Generacion de texto autoregresiva en ingles.
- Uso conversacional multi-turno (etiqueta conversational).
- Razonamiento basico y respuesta a instrucciones a escala de 90M parametros.
- Despliegue en entornos de borde y recursos muy limitados.
- Compatibilidad con tool calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Asistentes conversacionales en dispositivos de borde: el modelo cabe en CPU o GPU integrada y puede gestionar dialogos simples sin conexion, gracias a su tamano de 90M parametros.
- Clasificacion y enrutamiento de texto en pipelines: puede emplearse como primer filtro para categorizar consultas o correos antes de derivar a modelos mayores, reduciendo coste.
- Generacion de respuestas plantilla en atencion al cliente: adecuado para respuestas acotadas y frecuentes donde no se requiere razonamiento profundo.
- Prototipado rapido de aplicaciones LLM: su bajo requisito de hardware permite iterar en local con transformers, llama.cpp u Ollama.
- Educacion y demos: util para ensenar conceptos de LLM en entornos academicos con hardware modesto.
- Preprocesamiento de datos: generacion de resumenes cortos o etiquetado automatico de pequenos lotes de texto en ingles.
- Aplicaciones moviles y embebidas: su huella de memoria reducida (repo de 0,2 GB) facilita integracion en apps con MLX o llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al blogpost tecnico de Falcon-H1-Tiny para la evaluacion detallada, pero no se incluyen cifras concretas (MMLU, HumanEval, GSM8K u otras) en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada: en bfloat16, aproximadamente 0,18 GB solo para pesos; con overhead de inferencia, menos de 1 GB. En cuantizacion Q8_0, en torno a 0,1 GB.
- GPU recomendadas: cualquier GPU moderna; funciona en RTX 4090, A100, H100 sin problema, pero tambien en GPUs integradas y CPU.
- Cabe en cualquier GPU de consumo, incluidas GTX 1060, RTX 3060 y similares, e incluso en CPU.
- Opciones de despliegue: transformers, vLLM (>=0.9.0), sglang, llama.cpp, Ollama y MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada; por su tamano, se espera throughput alto y latencia baja en hardware moderno, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Falcon-H1-Tiny-R-90M | 90M | No disponible | Falcon-LLM License | Hugging Face (ITLL y tiiuae) |
| SmolLM2-135M | 135M | No disponible | Apache 2.0 | Hugging Face |
| Qwen2.5-0.5B | 500M | No disponible | Apache 2.0 | Hugging Face |

La comparativa con SmolLM2-135M y Qwen2.5-0.5B es orientativa por categoria de tamano; no se dispone de datos de rendimiento comparativos en la informacion proporcionada. Falcon-H1-Tiny-R-90M destaca por su arquitectura hibrida Mamba y su licencia mas restrictiva frente a alternativas Apache 2.0.

## Limitaciones y advertencias

- Modelo de 90M parametros: capacidad de razonamiento y conocimiento factual muy limitada en comparacion con modelos de mayor tamano; riesgo elevado de alucinacion en tareas complejas.
- Entrenado principalmente en ingles; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- Longitud de contexto no documentada en la informacion disponible; conviene verificar antes de usarlo con entradas largas.
- Licencia Falcon-LLM: impone condiciones para uso comercial; es necesario revisar los terminos en el enlace oficial antes de desplegar en produccion.
- Repositorio redistribuido por ITLL con 0 descargas y 0 likes; se recomienda contrastar con el repositorio oficial tiiuae/Falcon-H1-Tiny-R-90M.
- No se documentan capacidades de tool calling ni de agentes; no asumir su disponibilidad.
- Sesgos conocidos: no documentados en la informacion proporcionada; cabe esperar sesgos derivados de los datos de entrenamiento no especificados.

## Enlaces

- Repositorio Hugging Face (redistribucion): https://huggingface.co/ITLL/Falcon-H1-Tiny-R-90M
- Repositorio oficial: https://huggingface.co/tiiuae/Falcon-H1-Tiny-R-90M
- Blogpost tecnico Falcon-H1-Tiny: https://huggingface.co/spaces/tiiuae/tiny-h1-blogpost
- Terminos de licencia Falcon-LLM: https://falconllm.tii.ae/falcon-terms-and-conditions.html
- Servidor Discord del equipo Falcon-LLM: https://discord.gg/trwMYP9PYm
- TII (Technology Innovation Institute): https://www.tii.ae

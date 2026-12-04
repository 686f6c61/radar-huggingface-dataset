# huaq99/mtrl-qwen25-3b-en-is-dapo-kl60

## Resumen

mtrl-qwen25-3b-en-is-dapo-kl60 es un adaptador LoRA de traduccion ingles-islandes construido sobre Qwen/Qwen2.5-3B-Instruct. Lo publica el usuario huaq99 en Hugging Face y se presenta como un control historico de un entrenamiento DAPO (Decoupled Alignment Preference Optimization o variante de optimizacion por preferencias) con regularizacion KL fijada en 60 pasos. El autor indica explicitamente que el estado exacto del optimizador en el paso 60 no se conservo, por lo que la release contiene unicamente los pesos de inferencia del adaptador, no un checkpoint reproducible del entrenamiento.

El modelo resuelve un caso muy concreto: traduccion de ingles a islandes mediante un adaptador ligero que se carga sobre el modelo base con PEFT. No es un modelo independiente ni un sistema generalista; es un artefacto de investigacion que depende de la revision exacta del modelo base (aa8e72537993ba99e69dfaafa59ed015b17504d1) para funcionar como se espera. Su relevancia es limitada y experimental: sirve como referencia para estudiar el efecto de la regularizacion KL en DAPO aplicado a traduccion, no como solucion de produccion.

Con 3.000 millones de parametros en el modelo base, contexto nativo de 32.768 tokens en Qwen2.5, licencia qwen-research y un repositorio de solo 0,5 GB (el adaptador), la ficha debe leerse con cautela: no hay benchmarks publicados, no hay dataset documentado y las descargas son minimas (14 en el momento de la consulta).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen2.5-3B-Instruct |
| Parametros totales | 3.000 millones en el modelo base; el adaptador LoRA anade un subconjunto no especificado |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (heredada de Qwen2.5-3B-Instruct) |
| Tipos de cuantizacion | no disponible en la model card; el adaptador se distribuye en safetensors y se puede combinar con el base en fp16, bf16 o cuantizaciones GGUF/AWQ del base |
| Idiomas soportados | ingles (en) e islandes (is) |
| Licencia | qwen-research (license: other, license_name: qwen-research) |
| Formato de pesos | safetensors (adaptador PEFT); el base en safetensors |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-3B-Instruct, un transformer decoder-only con atencion por ventanas deslizantes combinada con atencion completa, RoPE, normalizacion RMSNorm y sesgos de atencion QKV. El modelo base fue entrenado por Alibaba Qwen con un corpus multilingue de aproximadamente 18 billones de tokens y posteriormente ajustado con instrucciones y preferencias. Sobre esa base, este adaptador anade matrices de bajo rango entrenadas especificamente para la direccion ingles a islandes.

El entrenamiento declarado es DAPO con regularizacion KL, etiquetado como "KL60" y descrito como un control historico en el paso 60. El autor advierte que no se conservo el estado exacto del optimizador en ese paso, por lo que la release no permite reproducir el entrenamiento ni auditar la trayectoria de optimizacion. No se documentan el numero de tokens de entrenamiento, la composicion del dataset, el ratio de datos paralelos, la temperatura de muestreo ni los hiperparametros del DAPO (salvo el coeficiente KL implicito en el nombre). Tampoco se indica si hubo fases previas de SFT o si el adaptador se entreno directamente sobre el modelo instruct.

## Capacidades

- Traduccion directa ingles a islandes, el unico pipeline declarado (translation).
- Generacion de texto y seguimiento de instrucciones heredados del base Qwen2.5-3B-Instruct, aunque no se garantiza que el adaptador preserve esas capacidades.
- Razonamiento basico y matematicas simples, limitados por el tamano de 3B del base.
- Generacion de codigo, tambien heredada del base y no validada tras el ajuste.
- Soporte de tool calling y function calling: no disponible de forma explicita en la model card; el base lo soporta, pero el adaptador no lo declara.
- Capacidades de agente y razonamiento multi-paso: no documentadas para este adaptador.
- Capacidades multilingues: limitadas a en e is segun los metadatos; no se declara cobertura de otros idiomas.
- No se declara modo thinking, vision ni audio.

## Casos de uso

- Traduccion de documentacion tecnica del ingles al islandes: el adaptador se carga sobre Qwen2.5-3B-Instruct con la revision fijada y se usa para traducir parrafos de manuales o articulos, con revision humana posterior dado que no hay evaluacion publicada.
- Localizacion de interfaces y cadenas cortas: al ser un adaptador de 0,5 GB sobre un base de 3B, se puede desplegar en una unica GPU consumer para traducir textos de UI o mensajes de error en lotes pequenos.
- Investigacion sobre DAPO y regularizacion KL: sirve como punto de comparacion frente a otros adaptadores del mismo autor o de la misma familia para estudiar el efecto del coeficiente KL en calidad de traduccion.
- Generacion de subtitulos o transcripciones traducidas: con contexto de 32.768 tokens del base, se pueden procesar bloques largos de dialogo en ingles y generar la version islandesa en una sola pasada, siempre con control de calidad manual.
- Prototipado de pipelines de traduccion con PEFT: util para validar la integracion de adaptadores LoRA en sistemas de inferencia (vLLM con soporte de adaptadores, TGI o transformers) antes de invertir en un modelo mayor.
- Creacion de datasets paralelos en islandes: el adaptador puede generar candidatos de traduccion que luego se filtran y corrigen para construir corpus en un idioma con pocos recursos, aunque la falta de benchmarks obliga a validar cada lote.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia del base en fp16/bf16: aproximadamente 6-7 GB para los 3.000 millones de parametros, mas el adaptador LoRA (inferior a 1 GB adicional).
- VRAM estimada con cuantizacion de 8 bits: en torno a 3,5-4 GB.
- VRAM estimada con cuantizacion de 4 bits (GGUF/AWQ del base, con el adaptador fusionado o cargado aparte): en torno a 2-2,5 GB.
- GPU recomendadas: A100 40/80 GB, H100 o L40S para despliegues con concurrencia; RTX 4090, RTX 4080, RTX 3090 y RTX 4070 Ti para uso individual.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 8 GB o mas (RTX 3060 Ti, RTX 4060, RTX 3070, etc.) usando cuantizacion de 4 u 8 bits.
- Opciones de despliegue: transformers + PEFT (metodo indicado por el autor), vLLM con soporte de adaptadores LoRA, TGI, llama.cpp/Ollama si se fusiona el adaptador y se convierte a GGUF.
- Latencia y throughput estimados: no disponibles; al ser un base de 3B, en una RTX 4090 se puede esperar un throughput del orden de decenas de tokens por segundo, pero no hay mediciones publicadas para este adaptador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mtrl-qwen25-3b-en-is-dapo-kl60 | 3B (base) + LoRA | 32.768 | Traduccion en-is con DAPO/KL | qwen-research | Hugging Face, 14 descargas |
| Qwen/Qwen2.5-3B-Instruct | 3B | 32.768 | Instrucciones generales multilingue | qwen-research | Hugging Face, ampliamente usado |
| Adaptadores LoRA en-is sobre modelos mayores (p. ej. sobre Qwen2.5-7B o Llama-3.1-8B) | 7-8B (base) | 32.768-128.000 | Traduccion en-is | variable | variable, no verificado para este caso |
| Modelos de traduccion dedicados tipo Helsinki-NLP opus-mt-en-is | 70-300M | 512-1.024 | Traduccion neuronal especializada | Apache-2.0 / MIT segun modelo | Hugging Face, muy extendido |

La comparativa directa es dificil porque no hay benchmarks del adaptador. Frente a opus-mt-en-is, este modelo ofrece mucho mas contexto y capacidad generativa, pero carece de evaluacion publica. Frente al base sin ajustar, el adaptador deberia mejorar la direccion en-is, aunque no hay datos que lo cuantifiquen.

## Limitaciones y advertencias

- No hay benchmarks ni evaluacion humana publicada: la calidad de traduccion es desconocida y no se puede comparar con alternativas.
- El autor reconoce que no se conservo el estado exacto del optimizador en el paso 60, por lo que la release no es reproducible ni auditable.
- Solo se distribuyen pesos de inferencia; no hay codigo de entrenamiento, dataset ni hiperparametros documentados.
- El adaptador depende de una revision concreta del base (aa8e72537993ba99e69dfaafa59ed015b17504d1); usar otra revision puede degradar o romper el comportamiento esperado.
- Licencia qwen-research: restricciones para uso comercial; conviene revisar los terminos del modelo base antes de desplegarlo en produccion.
- Cobertura limitada a en e is; no se declara soporte de otros idiomas y el islandes es un idioma de bajos recursos, con mayor riesgo de alucinacion y de calcos del ingles.
- Riesgo de alucinacion y de omitir o inventar contenido en textos largos, especialmente con entradas que superen la distribucion de entrenamiento (no documentada).
- Sin garantias de preservar las capacidades instruct, de codigo o de tool calling del base tras el ajuste.
- Numero de descargas muy bajo (14) y ausencia de likes: no hay validacion comunitaria que respalde su uso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/huaq99/mtrl-qwen25-3b-en-is-dapo-kl60
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Licencia del base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE
- Repositorio de PEFT: https://github.com/huggingface/peft
- Repositorio de transformers: https://github.com/huggingface/transformers
- Paper de DAPO: no disponible en la informacion proporcionada
- Demo o blog del autor: no disponible en la informacion proporcionada

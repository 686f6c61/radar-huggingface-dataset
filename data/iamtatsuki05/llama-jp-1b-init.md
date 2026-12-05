# iamtatsuki05/Llama-JP-1B-init

## Resumen

Llama-JP-1B-init es un checkpoint de Llama con inicialización aleatoria publicado por el desarrollador independiente iamtatsuki05 (Tatsuki Okada) dentro del proyecto MIREI. No es un modelo entrenado ni utilizable para inferencia real: se trata de un punto de partida para preentrenamiento que reutiliza la configuración y el tokenizador de sbintuitions/sarashina2.2-1b, un modelo japonés de la familia Sarashina. Su propósito es servir como base reproducible en experimentos de investigación sobre arquitecturas encoder/decoder aplicadas a embeddings de frases en japonés.

El checkpoint cuenta con 1.407.538.944 parámetros según los pesos en safetensors (la model card indica 1.224M en la tabla de la serie, una discrepancia que conviene tener en cuenta). La arquitectura es un transformer decoder-only estilo Llama con dimensión de embedding de 1792, codificación posicional RoPE, ventana máxima de 8192 tokens y un tokenizador SentencePiece con vocabulario de 102.400 entradas, heredado de Sarashina 2.2.

Su relevancia es acotada y estrictamente investigadora: permite a otros grupos arrancar preentrenamientos en japonés con una configuración ya definida y comparable con la variante ModernBERT-JP-1B-init del mismo autor, facilitando análisis controlados entre arquitecturas. Para cualquier uso práctico de generación de texto en japonés, este checkpoint no es adecuado porque sus pesos no han sido entrenados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama (transformer decoder-only) |
| Parametros totales | 1.407.538.944 (safetensors); la model card indica 1.224M en la tabla de la serie |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens |
| Tipos de cuantizacion | no disponible (no se publican pesos cuantizados; al ser un checkpoint sin entrenar, la cuantizacion carece de interes practico) |
| Idiomas soportados | japones (ja) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Dimension de embedding | 1792 |
| Tokenizador | SentencePiece, vocabulario de 102.400 |
| Codificacion posicional | RoPE |
| Libreria | transformers (>= 4.51.0), accelerate (>= 1.6.0), sentencepiece (>= 0.2.0), flash-attn (>= 2.7.3) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only con el stack estandar de Llama: atencion multi-cabeza con RoPE, capas feed-forward con activacion SwiGLU y normalizacion RMSNorm, siguiendo la configuracion de sbintuitions/sarashina2.2-1b. La dimension de embedding es 1792 y la longitud maxima de secuencia es de 8192 tokens. El tokenizador es SentencePiece con un vocabulario de 102.400 entradas, disenado para japones.

El punto critico es que no ha habido entrenamiento: los pesos son de inicializacion aleatoria. No hay datos de preentrenamiento, no hay fases de RLHF ni DPO, y no se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal. El checkpoint existe unicamente como estado inicial reproducible para experimentos de preentrenamiento, en el marco del proyecto MIREI, cuyos articulos asociados analizan el rendimiento de arquitecturas encoder frente a decoder en embeddings de frases en japones (NLP2026 y arXiv:2611.41554).

## Capacidades

- Generacion de texto: no disponible. Al no estar entrenado, la salida es ruido estadistico sin valor linguistico.
- Razonamiento, codigo y matematicas: no disponible por la misma razon.
- Tool calling / function calling: no soportado.
- Agentes y razonamiento multi-paso: no soportado.
- Capacidades multilingues: el tokenizador esta orientado a japones; no hay evidencia de capacidades efectivas en ningun idioma.
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Uso como base de preentrenamiento: es su unica funcion real, con configuracion y tokenizador compatibles con la familia Sarashina 2.2.

## Casos de uso

- Preentrenamiento desde cero en japones: el checkpoint sirve como inicializacion reproducible para experimentos controlados, ya que fija configuracion y tokenizador y permite comparar curvas de perdida entre ejecuciones.
- Investigacion comparativa encoder vs. decoder: junto a ModernBERT-JP-1B-init del mismo autor, permite entrenar ambas arquitecturas bajo condiciones identicas y analizar diferencias en embeddings de frases, que es el objeto de los articulos citados.
- Reproducibilidad de articulos academicos: facilita replicar los resultados de NLP2026 y arXiv:2611.41554 partiendo del mismo estado inicial y del mismo tokenizador.
- Desarrollo de tokenizadores y pipelines de datos en japones: el vocabulario SentencePiece de 102.400 entradas puede evaluarse de forma aislada en tareas de segmentacion y cobertura lexica antes de invertir en preentrenamiento.
- Pruebas de infraestructura de entrenamiento: al ser un modelo de 1.400M parametros con contexto de 8192, es util para validar configuraciones de FlashAttention 2, parallelism y checkpoints en clusters pequenos antes de escalar.
- Benchmarking de frameworks: sirve para medir throughput y uso de memoria de transformers, accelerate y flash-attn con una arquitectura Llama concreta, sin depender de pesos entrenados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al tratarse de un checkpoint sin entrenar, cualquier metrica de calidad (MMLU, HumanEval, GSM8K, JGLUE u otras) seria irrelevante y no se reporta.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: en torno a 2,8 GB solo para pesos, mas activaciones y cache KV; con contexto de 8192 y batch pequeno, el consumo practico se situa aproximadamente entre 4 y 6 GB.
- VRAM estimada en float32: alrededor de 5,6 GB para pesos.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para pruebas en bfloat16; A100, H100 o L40S para entrenamiento y ejecuciones con batch grande.
- GPU de consumo: cabe en RTX 3060 de 12 GB, RTX 4060 Ti de 16 GB, RTX 4070, RTX 4080 y RTX 4090. En GPUs de 8 GB puede requerir cuantizacion o batch reducido.
- Opciones de despliegue: transformers con accelerate y flash-attn 2 (segun la model card); vLLM, llama.cpp, Ollama o TGI son tecnicamente posibles pero sin sentido practico al no haber pesos entrenados.
- Latencia y throughput: no disponible. No se publican mediciones y, al ser un modelo sin entrenar, no resultan representativas de ningun caso de uso.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Estado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| iamtatsuki05/Llama-JP-1B-init | 1.407M (safetensors) | 8192 | Inicializacion aleatoria, sin entrenar | MIT | Hugging Face |
| iamtatsuki05/ModernBERT-JP-1B-init | 1304M (1120M sin embeddings) | no disponible | Inicializacion aleatoria, sin entrenar | MIT (segun el autor) | Hugging Face |
| sbintuitions/sarashina2.2-1b | ~1B | no disponible en la informacion proporcionada | Entrenado para generacion de texto en japones | no disponible en la informacion proporcionada | Hugging Face |

La comparacion relevante es con Sarashina 2.2 1B, del que se heredan configuracion y tokenizador: aquel es un modelo entrenado y utilizable, mientras que este es solo su estado inicial. Frente a ModernBERT-JP-1B-init, la diferencia es de arquitectura (decoder frente a encoder), lo que constituye precisamente el eje del estudio del proyecto MIREI.

## Limitaciones y advertencias

- No es un modelo funcional: los pesos son aleatorios y la generacion de texto no produce resultados coherentes. No debe desplegarse en produccion ni presentarse como modelo de lenguaje.
- Discrepancia en el recuento de parametros: safetensors reporta 1.407.538.944 y la model card indica 1.224M en la tabla de la serie. Conviene verificar la configuracion antes de usarlo como base.
- Sesgos: no evaluables, al no existir entrenamiento. Cualquier sesgo aparecera durante el preentrenamiento que realice el usuario, no en este checkpoint.
- Alucinacion: no aplica en el sentido habitual, pero cualquier salida es esencialmente ruido; no debe interpretarse como conocimiento.
- Idioma: el tokenizador esta especializado en japones; el rendimiento en otros idiomas dependera del corpus de preentrenamiento que se utilice.
- Licencia MIT: permite uso comercial y modificacion, pero el usuario asume toda la responsabilidad sobre los pesos resultantes tras el entrenamiento y sobre el cumplimiento de las licencias de los datos que emplee.
- Dependencias estrictas: requiere transformers >= 4.51.0, accelerate >= 1.6.0, sentencepiece >= 0.2.0 y flash-attn >= 2.7.3; versiones anteriores pueden fallar al cargar la configuracion.
- Caveat de produccion: no hay garantias de calidad, seguridad ni soporte; el modelo se publica exclusivamente como material de investigacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iamtatsuki05/Llama-JP-1B-init
- Coleccion MIREI: https://huggingface.co/collections/iamtatsuki05/mirei
- Repositorio GitHub: https://github.com/iamtatsuki05/MIREI
- Modelo base de configuracion y tokenizador: https://huggingface.co/sbintuitions/sarashina2.2-1b
- Coleccion del tokenizador Sarashina 2.2: https://huggingface.co/collections/sbintuitions/sarashina22
- Variante encoder del mismo autor: https://huggingface.co/iamtatsuki05/ModernBERT-JP-1B-init
- Articulo arXiv: https://arxiv.org/abs/2611.41554
- Licencia MIT: https://opensource.org/license/mit/

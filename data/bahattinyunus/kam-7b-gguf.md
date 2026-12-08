# bahattinyunus/kam-7b-gguf

## Resumen

KAM-7B (Ulu Kam) es un modelo de generación de texto publicado en Hugging Face por el desarrollador independiente Bahattin Yunus Çetin bajo el identificador `bahattinyunus/kam-7b-gguf`. Según la model card, se presenta como el componente lingüístico de un sistema denominado "KAM Sovereign OS v4.0", un motor cognitivo local orientado a agentes autónomos y defensa que integra capas de telemetría eBPF, auto-reparación JIT en C++20 y un bucle ReAct + CodeAct de seis pasos. El modelo base declarado es Qwen 2.5 7B, con un total real de 7.615.616.512 parámetros según los pesos en safetensors, empaquetado en formato GGUF (4,7 GB) para su uso con Ollama.

El modelo se distribuye con licencia Apache 2.0, soporta turco e inglés, y se promociona con un contexto de 16K tokens y una retórica de "auto-inferencia activa" inspirada en el principio de energía libre de Karl Friston. Es relevante en el ecosistema open source porque ejemplifica una tendencia creciente: publicaciones de modelos derivados (fine-tunes o adaptaciones de Qwen 2.5) acompañadas de stacks de agentes y herramientas propias, distribuidas como GGUF listas para ejecución local en Ollama.

No obstante, conviene señalar desde el principio que la model card mezcla especificaciones verificables (tamaño, licencia, idiomas, formato) con afirmaciones extraordinarias y no contrastadas (benchmark del "100.0%", latencias en microsegundos, capacidades de guerra electrónica). Esta ficha recoge los datos disponibles y marca explícitamente como no disponibles aquellos que no se pueden confirmar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen 2.5 7B, según la model card) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | 16K tokens (declarado en la model card) |
| Tipos de cuantizacion | GGUF (cuantización concreta no especificada) |
| Idiomas soportados | Turco (tr), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 4,7 GB); pesos safetensors referenciados en los metadatos |

## Arquitectura y entrenamiento

La model card identifica el modelo como un derivado de Qwen 2.5 7B, lo que implica una arquitectura transformer decoder-only con atención por ventanas deslizantes y atención completa en capas alternas, propia de la familia Qwen 2.5. El repositorio distribuido es una conversión a GGUF de 4,68 GB, pensada para inferencia local con Ollama. El autor etiqueta el modelo con conceptos como "liquid neural networks", "BitNet b1.58", "active inference" y "free-energy principle", pero no se documenta en la información disponible qué modificaciones arquitectónicas concretas se han aplicado sobre el modelo base, ni si existe un proceso de fine-tuning, destilación o RLHF/DPO verificable.

Tampoco se especifican el número de tokens de entrenamiento, la composición del dataset, ni detalles sobre la tokenizadora o el vocabulario turco. Las menciones a "auto-reparación JIT" y "telemetría eBPF" corresponden a componentes del sistema KAM Sovereign OS descrito en la model card, no al modelo de lenguaje en sí; no hay evidencia en la información proporcionada de que estas capacidades estén integradas en los pesos del modelo.

## Capacidades

- Generación de texto conversacional en turco e inglés, según los idiomas declarados.
- Razonamiento multi-turno y mantenimiento de contexto hasta 16K tokens (declarado).
- Soporte de agentes y multi-step reasoning a través del bucle ReAct + CodeAct descrito en la model card (implementado en el stack KAM, no necesariamente en los pesos).
- Tool calling / function calling: la model card menciona más de 40 herramientas Win32/PowerShell/Python/Web/Ficheros, pero su disponibilidad depende del orquestador externo, no del modelo.
- Análisis visual multimodal: mencionado en la model card, aunque no se detalla la arquitectura de visión ni se aportan pesos multimodales en este repositorio.
- Perfiles de persona dinámicos (`sovereign`, `engineer`, `secops`, `minimal`) definidos en el sistema KAM.
- Memoria episódica a largo plazo y motor de conocimiento BM25/TF-IDF: funcionalidades del sistema, no del modelo.

## Casos de uso

- Asistente conversacional en turco para atención al cliente: el modelo puede gestionar diálogos multi-turno con 16K tokens de contexto, adecuado para consultas que requieren recordar información previa de la conversación.
- Generación de texto y resúmenes en turco: para redacción de contenido, resúmenes de documentos o adaptación de textos entre turco e inglés.
- Prototipado de agentes locales con Ollama: el formato GGUF y el comando `ollama run hf.co/bahattinyunus/kam-7b-gguf` permiten desplegar un agente básico en local sin depender de la nube.
- Experimentación con el stack KAM Sovereign OS: investigadores interesados en arquitecturas de agentes autónomos pueden usar el modelo como núcleo lingüístico del sistema descrito en la model card.
- Inferencia en entornos aislados (air-gapped): el tamaño de 4,68 GB y el formato GGUF permiten ejecución en máquinas sin conexión, útil para escenarios de privacidad estricta.
- Traducción turco-inglés en pipelines locales: aunque no se declara explícitamente como modelo de traducción, el soporte bilingüe permite usarlo en tareas de traducción asistida.
- Educación e investigación sobre fine-tuning de Qwen 2.5: como derivado documentado, sirve de ejemplo de adaptación y empaquetado GGUF de un modelo base conocido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks verificables en la información disponible. La model card menciona un "100.0% Benchmark" y "87/87 tests passing", pero no se especifica qué benchmark, qué conjunto de evaluación ni qué metodología se ha empleado, por lo que estos datos no pueden considerarse resultados comparables.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5-6 GB para la cuantización GGUF de 4,68 GB, dependiendo de la ventana de contexto utilizada.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB o superiores para ejecución cómoda; A100/H100 no son necesarias para este tamaño.
- Cabe en GPU de consumo: sí, en tarjetas con al menos 8 GB de VRAM (RTX 3070, RTX 4060, RX 7600) para cuantizaciones Q4; para contexto completo de 16K se recomienda 12 GB o más.
- Opciones de despliegue: Ollama (soporte oficial vía `ollama run hf.co/bahattinyunus/kam-7b-gguf`), llama.cpp, y potencialmente vLLM o TGI si se dispone de los pesos safetensors (no confirmado en el repo).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| KAM-7B (Ulu Kam) | 7,6B | 16K (declarado) | Apache 2.0 | GGUF | Hugging Face, Ollama |
| Qwen 2.5 7B (base) | 7,6B | 128K | Apache 2.0 (variantes) | safetensors, GGUF | Hugging Face, Ollama |
| Llama 3.1 8B | 8B | 128K | Llama 3.1 Community | safetensors, GGUF | Hugging Face, Ollama |
| Mistral 7B v0.3 | 7,2B | 32K | Apache 2.0 | safetensors, GGUF | Hugging Face, Ollama |

La comparativa se limita a parámetros, contexto y licencia, ya que no hay datos de rendimiento verificables para KAM-7B. El contexto declarado de 16K es inferior al de Qwen 2.5 7B original (128K) y al de Llama 3.1 8B (128K), lo que sugiere una posible reducción en la ventana de contexto durante el proceso de adaptación o empaquetado.

## Limitaciones y advertencias

- La model card contiene afirmaciones no verificables (benchmark del 100%, latencias de 12 μs, capacidades de guerra electrónica) que no deben tomarse como especificaciones técnicas del modelo de lenguaje.
- No se documenta el proceso de entrenamiento ni el dataset, por lo que se desconocen los sesgos potenciales del modelo.
- Riesgo de alucinación inherente a los modelos de 7B, especialmente en dominios especializados y en turco.
- El contexto declarado de 16K es menor que el del modelo base Qwen 2.5 7B (128K), lo que puede limitar tareas que requieran ventanas largas.
- El soporte de idiomas se limita a turco e inglés; el rendimiento en castellano no está garantizado.
- Aunque la licencia es Apache 2.0 (permisiva para uso comercial), la ausencia de documentación sobre el fine-tuning impide verificar el cumplimiento de las licencias del modelo base y de los datos de entrenamiento.
- El modelo se distribuye principalmente como GGUF; la disponibilidad de pesos safetensors para despliegue con vLLM o TGI no está confirmada.
- Las capacidades de agente, visión y tool calling dependen del stack KAM Sovereign OS, no del modelo en sí; no deben asumirse al integrar el GGUF en otros orquestadores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bahattinyunus/kam-7b-gguf
- Repositorio GitHub del proyecto KAM: https://github.com/bahattinyunus/kam
- Perfil del autor en GitHub: https://github.com/bahattinyunus
- Modelo base declarado (Qwen 2.5 7B): https://huggingface.co/Qwen/Qwen2.5-7B
- Repositorios relacionados del mismo autor:
  - https://huggingface.co/bahattinyunus/kam-apex-8b-gguf
  - https://huggingface.co/bahattinyunus/kam-r1-gguf
  - https://huggingface.co/bahattinyunus/kam-coder-7b-gguf
  - https://huggingface.co/bahattinyunus/kam-1.5b-edge-gguf
  - https://huggingface.co/bahattinyunus/kam-edge-moe-b158

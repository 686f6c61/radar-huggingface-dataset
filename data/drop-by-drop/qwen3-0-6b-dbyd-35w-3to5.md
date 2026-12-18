# Drop-by-Drop/Qwen3-0.6B-DbyD-35W-3to5

## Resumen

Qwen3-0.6B-DbyD-35W-3to5 es un checkpoint cuantizado del modelo Qwen3-0.6B de Alibaba Qwen, publicado por el autor independiente Drop-by-Drop. Su particularidad es que implementa la técnica Drop-by-Drop (DbyD), una cuantizacion aditiva con codebooks que permite ejecutar un unico conjunto de pesos a 3, 4 o 5 bits por peso sin recuantizar: las precisiones menores son prefijos de las mayores, de modo que el cambio de bitwidth se hace en caliente mediante `set_bits()`.

El modelo base Qwen3-0.6B es un transformer decoder-only denso de 0,6 mil millones de parametros, orientado a generacion de texto y conversacion. El checkpoint DbyD pesa aproximadamente 0,6 GB en el repositorio y conserva la licencia Apache 2.0 del modelo original. Acompana al articulo "Multi-Bitwidth Quantization for LLMs Using Additive Codebooks", aceptado en ICLR 2027 (arXiv:2606.12876), por lo que su interes principal es metodologico: demuestra que un mismo checkpoint puede servir para distintos presupuestos de memoria y computo con degradacion controlada.

Es relevante ahora porque la cuantizacion multi-bitwidth reduce el coste de mantener varias versiones del mismo modelo para distintos entornos (edge, GPU consumer, servidor) y abre la puerta a politicas dinamicas de precision en inferencia. No obstante, el checkpoint tiene 0 descargas y 0 likes en el momento de la consulta, y el propio autor advierte de que los resultados provienen de una unica ejecucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Qwen3-0.6B) con cuantizacion aditiva DbyD |
| Parametros totales | 433.537.024 (metadatos del Hub) |
| Parametros activos | no disponible (modelo denso) |
| Longitud de contexto | 4096 tokens (contexto de evaluacion; el modelo base Qwen3 soporta contextos mayores, no confirmado en esta ficha) |
| Tipos de cuantizacion | 3, 4 y 5 bits por peso (un unico checkpoint conmutables); 5 codebooks aditivos, codigos de 8 bits, grupos de 8 pesos |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers, con modulo `dbyd_hf`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-0.6B, un transformer decoder-only denso con atencion causal estandar. Sobre esos pesos se aplica la cuantizacion DbyD: cinco codebooks aditivos con codigos de 8 bits y agrupacion de 8 pesos, combinados con una rotacion Block-Hadamard (bloque de 256, signos aleatorios) que reduce los valores atipicos antes de cuantizar. La calibracion se realiza por capas usando el conjunto de entrenamiento de WikiText-2 (1024 secuencias de 4096 tokens), sin fine-tuning end-to-end.

La innovacion clave es la estructura de prefijos: la representacion a 3 bits es un prefijo de la de 4 bits, y esta a su vez de la de 5 bits. Esto permite cargar el checkpoint una sola vez y conmutar la precision en tiempo de ejecucion con `model.set_bits(3|4|5)`, sin recargar pesos ni recuantizar. El coste medido es de 3,06, 4,07 y 5,09 bits por peso efectivos para las configuraciones de 3, 4 y 5 bits respectivamente.

## Capacidades

- Generacion de texto autoregresiva y conversacion multi-turno (pipeline `text-generation`, tag `conversational`).
- Razonamiento y matematicas basicas heredadas de Qwen3-0.6B; no se documentan evaluaciones especificas en este checkpoint.
- Generacion de codigo: capacidad heredada del modelo base, no verificada en la model card.
- Soporte de etiquetas think: el modelo base Qwen3 las utiliza; la model card de este checkpoint no las menciona explicitamente.
- Conmutacion dinamica de precision en inferencia (3, 4 o 5 bits) sin recarga.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling / function calling y modo agente: no documentados en este checkpoint.
- Vision y audio: no disponibles.

## Casos de uso

- Despliegue en dispositivos con memoria muy limitada: con 3 bits por peso el modelo ocupa aproximadamente 0,16 GB de pesos, lo que permite ejecutarlo en Raspberry Pi, moviles o CPUs sin GPU dedicada para tareas de generacion de texto corta.
- Servidores con presupuesto de VRAM variable: un mismo checkpoint puede servirse a 5 bits en horas de baja carga y bajar a 3 o 4 bits bajo presion de memoria mediante `set_bits()`, sin mantener tres artefactos distintos en el registro de modelos.
- Investigacion en cuantizacion: el checkpoint sirve como referencia reproducible para comparar la curva perplexidad-bitwidth de DbyD frente a GPTQ, AWQ o cuantizacion binaria, gracias a los numeros publicados en WikiText-2 y C4.
- Prototipado rapido de asistentes conversacionales: al caber en cualquier GPU consumer y en CPU, permite iterar sobre prompts y flujos conversacionales antes de escalar a modelos mayores.
- Evaluacion de politicas de precision dinamica: entornos de investigacion que ajustan la precision segun la latencia objetivo o el consumo energetico pueden usar este checkpoint para medir el compromiso calidad-coste sin recuantizar.
- Educacion y demos: el modelo es lo bastante pequeno para ejecutarse en portatiles y servir de ejemplo practico de cuantizacion aditiva con codebooks en cursos o talleres.
- Pipelines de generacion de texto en entornos air-gapped: el repositorio de 0,6 GB se descarga una vez y cubre tres configuraciones de precision, simplificando la gestion de artefactos en despliegues aislados.

## Benchmarks y rendimiento

Perplexidad medida por el autor con contexto de 4096 tokens (menor es mejor):

| Precision | Bits/peso medidos | WikiText-2 | C4 |
|---|---|---|---|
| FP16 (base) | 16 | 19,17 | 23,83 |
| 5 bits | 5,09 | 19,80 | 24,51 |
| 4 bits | 4,07 | 23,24 | 27,94 |
| 3 bits | 3,06 | 45,64 | 50,52 |

El autor indica que estos numeros provienen de una unica ejecucion y remite al articulo para la varianza entre ejecuciones, metricas adicionales y comparaciones con metodos del estado del arte. No se publican resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para pesos: aproximadamente 0,16 GB a 3 bits, 0,22 GB a 4 bits y 0,27 GB a 5 bits, calculado a partir de 433,5 millones de parametros y los bits/peso medidos.
- VRAM total en inferencia: sumar activaciones y cache KV; con contexto de 4096 tokens y un modelo de 0,6B el consumo adicional es de unos cientos de MB, por lo que cabe comodamente en menos de 1 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM (GTX 1650, RTX 3050, RTX 4090, A100, H100); el modelo no aprovecha el exceso de VRAM de GPUs de datacenter.
- GPU consumer: si, cabe en cualquier GPU consumer moderna e incluso en iGPU con memoria unificada.
- CPU: viable en inferencia por CPU gracias al tamano reducido, aunque la model card solo documenta uso con `device="cuda"`.
- Opciones de despliegue: transformers con el modulo `dbyd_hf` incluido en el repositorio (unico metodo documentado); el tag `text-generation-inference` y `endpoints_compatible` sugiere compatibilidad con TGI y endpoints gestionados, no verificada. No hay GGUF ni soporte documentado de llama.cpp u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3-0.6B-DbyD-35W-3to5 | 433,5 M | 4096 (evaluacion) | 3/4/5 bits conmutables | Apache 2.0 | Checkpoint cuantizado multi-bitwidth; 0 descargas en el Hub |
| Qwen/Qwen3-0.6B | 0,6 B | no disponible en esta ficha | FP16/BF16 | Apache 2.0 | Modelo base sin cuantizar; referencia de calidad |
| Qwen3-0.6B en GGUF (p. ej. Q4_K_M) | 0,6 B | depende del runtime | 4 bits fijos | Apache 2.0 | Precision unica; requiere un archivo por nivel de cuantizacion |

La ventaja diferencial de DbyD frente a cuantizaciones GGUF o GPTQ/AWQ es la conmutabilidad de precision en un unico artefacto. La desventaja es la ausencia de soporte en runtimes populares (llama.cpp, Ollama, vLLM) en la informacion disponible. No se dispone de comparativas de perplexidad con GPTQ o AWQ en la model card.

## Limitaciones y advertencias

- Degradacion severa a 3 bits: la perplexidad en WikiText-2 pasa de 19,80 (5 bits) a 45,64 (3 bits), mas del doble, por lo que 3 bits solo es recomendable en escenarios muy tolerantes a errores.
- Resultados de una unica ejecucion: el autor no reporta varianza ni intervalos de confianza; la reproducibilidad no esta garantizada.
- Calibracion limitada a WikiText-2 por capas, sin fine-tuning end-to-end: puede haber degradacion desigual en dominios alejados del corpus de calibracion (codigo, matematicas, idiomas no ingleses).
- Riesgo de alucinacion: inherente a un modelo de 0,6B; no hay evaluaciones de factualidad en la informacion disponible.
- Idiomas soportados no documentados: no se puede asumir buen rendimiento en castellano sin evaluacion previa.
- Requiere codigo personalizado (`dbyd_hf`) incluido en el repositorio: no es un checkpoint estandar de transformers y depende de `transformers>=4.51`; la integracion con vLLM, TGI o llama.cpp no esta confirmada.
- Licencia Apache 2.0 permisiva para uso comercial, pero el modelo base Qwen3-0.6B y la cuantizacion deben verificarse contra la licencia original (coincide, Apache 2.0).
- Adopcion nula: 0 descargas y 0 likes en el Hub; no hay evidencia de uso en produccion ni soporte de la comunidad.
- El checkpoint fue creado en diciembre de 2026 y el articulo asociado esta aceptado en ICLR 2027; conviene comprobar si existen versiones posteriores o erratas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Drop-by-Drop/Qwen3-0.6B-DbyD-35W-3to5
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Articulo (arXiv): https://arxiv.org/abs/2606.12876
- Referencia ICLR 2027: Multi-Bitwidth Quantization for LLMs Using Additive Codebooks (Babaoglu, Chen, Khisti)

# DevHunterAI/Cakir-1B-A150M-Base

## Resumen

Cakir-1B-A150M-Base es un modelo de lenguaje causal en turco desarrollado por DevHunterAI bajo el paraguas denominado CakirByteLM. Se trata de un checkpoint base preentrenado, no ajustado a instrucciones, pensado como artefacto de investigación para arquitecturas sin tokenizador. Su rasgo más distintivo es que opera directamente sobre bytes UTF-8, sin vocabulario ni tokenizador intermedio, lo que elimina el sesgo de segmentación subpalabra y hace que caracteres turcos como ç, ğ, ı, ö, ş o ü cuesten exactamente los bytes que ocupan en UTF-8.

La arquitectura combina un codificador local de bytes con atención de ventana deslizante, un backbone híbrido de 10 capas que alterna mezcladores de espacio de estados tipo Mamba con capas de atención GQA, una capa FFN de mezcla de expertos dispersa con 16 expertos y routing top-1, y un bloque compartido de refinamiento latente aplicado de forma iterativa. El resultado es un modelo de aproximadamente 1,13 mil millones de parámetros totales pero solo unos 153 millones activos por token, de modo que el coste de inferencia se aproxima al de un modelo de 150M.

El contexto es de 3072 bytes, estructurados como 512 parches de 6 bytes. Se entrenó sobre unos 3 mil millones de tokens (aproximadamente 12 GB de bytes en bruto) del subconjunto `pretrain` del corpus turco `hasankursun/turkish-corpus-100b`, en una única GPU NVIDIA B300 durante unas 8 horas. La licencia es MIT. Es relevante ahora como banco de pruebas abierto para investigación en modelos byte-level, híbridos SSM/atención y MoE disperso en una lengua con morfología aglutinante como el turco.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Byte Latent Transformer + híbrido Mamba2/GQA + MoE disperso + bucle latente tipo Ponder |
| Parametros totales | ~1,13 mil millones |
| Parametros activos | ~153 millones (MoE disperso, top-1 de 16 expertos) |
| Longitud de contexto | 3072 bytes (512 parches x 6 bytes) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Turco (tr) |
| Licencia | MIT |
| Formato de pesos | `.pt` (checkpoint PyTorch con diccionario `config` y `model`); sin integración en `transformers` |

## Arquitectura y entrenamiento

El flujo de cómputo parte de bytes UTF-8 en bruto, que pasan por un ByteEmbed y un codificador local de bytes implementado como transformer causal con atención de ventana deslizante verdadera de coste O(n·w). Después se agrupan cada 6 bytes en un vector latente (patch pooling). El backbone híbrido de 10 capas intercala mezcladores de espacio de estados selectivo tipo Mamba, para procesamiento de secuencia en tiempo lineal, con capas de atención de consultas agrupadas (GQA) orientadas a recuperación basada en contenido. La FFN es una mezcla de expertos dispersa con 16 expertos, routing top-1 y mecanismos de jitter y balanceo de carga. Un bloque compartido de refinamiento latente se aplica de forma iterativa sobre los latentes de parche, en una variante ligera de computación adaptativa estilo PonderNet. La decodificación de bytes dentro de cada parche es autorregresiva y con teacher forcing sobre microsecuencias, no en paralelo, lo que según el autor mejora notablemente la calidad de generación a nivel de byte.

El entrenamiento usó una NVIDIA B300 de 288 GB en Modal con una sola GPU, a un rendimiento sostenido de unos 410-500 kB/s, durante aproximadamente 8 horas para la pasada completa de 12 GB. Se empleó autocast en bf16, matmul TF32 y AdamW fusionado, con pico de learning rate de 3e-4, 300 pasos de warmup y decaimiento coseno hasta el 10 %. La pérdida final se situó en el rango de 0,61-0,75 nats/byte (aproximadamente 0,9-1,1 bits/byte). La tasa de descarte de expertos convergió a cerca del 0 %, sin colapso de expertos. El pipeline es totalmente reanudable e incluye un subsistema de aprendizaje continuo que filtra conversaciones, las mezcla con datos de replay al 50 % y las absorbe con actualizaciones nocturnas de learning rate bajo para mitigar el olvido catastrófico.

## Capacidades

- Generación de texto en turco por continuación de secuencia, a nivel de byte y sin tokenizador.
- Procesamiento libre de artefactos de subpalabra, con coste en bytes fiel a la codificación UTF-8 de los caracteres turcos.
- Manejo de documentos separados mediante un byte EOS dedicado (257).
- Muestreo configurable con temperatura, top-k, bloqueo de n-gramas repetidos a nivel de byte y best-of-N con re-scoring teacher-forced.
- Backend de inferencia con selección automática: kernels CUDA de `mamba_ssm`, Triton de `flash-linear-attention` o implementación pura en PyTorch.
- Punto de partida para fine-tuning en instrucciones, adaptación de dominio y experimentación arquitectónica.
- No soporta tool calling ni function calling.
- No soporta razonamiento agéntico multi-paso.
- No es multilingüe: está entrenado únicamente en turco.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Investigación en arquitecturas byte-level y sin tokenizador: sirve como implementación de referencia funcional para estudiar el impacto de eliminar el vocabulario en una lengua morfológicamente rica como el turco, comparando pérdida en nats/byte frente a modelos con tokenizador.
- Estudio de híbridos SSM/atención: la intercalación de capas Mamba y GQA en 10 capas permite analizar empíricamente qué tareas se benefician de recuperación por contenido frente a procesamiento lineal, con un coste de cómputo contenido.
- Investigación en MoE disperso a pequeña escala: con 16 expertos y routing top-1, es un banco de pruebas para estudiar balanceo de carga, colapso de expertos y relación entre capacidad total y activa en un modelo que cabe en una GPU de consumo.
- Continuación de texto en turco para experimentos de generación: útil para medir fluidez y coherencia a escala de 150M parámetros activos, con la opción de best-of-N y bloqueo de n-gramas para mejorar la salida.
- Fine-tuning de dominio: al ser un checkpoint base bajo licencia MIT, puede ajustarse para dominios específicos como texto jurídico, periodístico o técnico en turco, partiendo de representaciones a nivel de byte que evitan problemas de vocabulario fuera de dominio.
- Reproducción de experimentos de computación adaptativa: el bloque de refinamiento latente iterativo permite estudiar variantes de PonderNet y su efecto en la calidad frente al coste computacional.
- Desarrollo de pipelines de decodificación a nivel de byte: el decodificador autorregresivo intra-parche y las utilidades de re-scoring sirven para prototipar estrategias de decodificación alternativas a las basadas en tokens.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta la pérdida final de preentrenamiento, en el rango de 0,61-0,75 nats/byte (aproximadamente 0,9-1,1 bits/byte), y una tasa de descarte de expertos cercana al 0 %.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 4,5 GB y los parámetros totales son ~1,13B, por lo que en bf16 el checkpoint ronda los 2,3 GB; con overhead de activaciones y caché de estados, una GPU de 8 GB debería ser suficiente, aunque el dato exacto no está disponible.
- GPU recomendadas: el autor reporta inferencia interactiva en una RTX 4050 Laptop con backend naive a ~0,3 s/parche; para producción se recomiendan GPU con soporte de `mamba_ssm` (A100, H100, B300) para aprovechar los kernels CUDA.
- Cabe en GPU de consumo: sí, con la implementación pura en PyTorch; en Windows o entornos sin `mamba_ssm` debe activarse `CAKIR_FORCE_NAIVE=1`.
- Opciones de despliegue: no hay integración con vLLM, llama.cpp, Ollama ni TGI; el despliegue requiere cargar `Cakir.py` con PyTorch y el checkpoint `.pt`.
- Latencia y throughput: ~0,3 s/parche en RTX 4050 Laptop con backend naive; el throughput de entrenamiento fue de ~410-500 kB/s en B300, pero no se reporta throughput de inferencia en GPU de datacenter.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tokenizador | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cakir-1B-A150M-Base | ~1,13B totales / ~153M activos | 3072 bytes | No (byte-level) | MIT | Hugging Face, checkpoint `.pt` |
| Alternativas byte-level comparables | no disponible | no disponible | no disponible | no disponible | no disponible |
| Alternativas MoE turcas de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos directamente comparables en la documentación proporcionada. La combinación de byte-level, híbrido SSM/GQA, MoE disperso y bucle latente es poco común, y no se han facilitado referencias a modelos de la misma categoría con datos verificables.

## Limitaciones y advertencias

- Modelo base: no sigue instrucciones; continúa texto y no responde preguntas en formato de chat. Para conversación existe la variante `Cakir-1B-A150M-Instruct`.
- Deriva de coherencia: según el autor, con ~150M parámetros activos las generaciones pierden coherencia temática tras cierto punto; el texto de la model card se corta en ese punto y no se especifica el umbral exacto.
- Riesgo de alucinación: no se reportan evaluaciones de factualidad; a esta escala y sin ajuste, la generación de hechos inventados es esperable.
- Limitación de idioma: entrenado solo en turco; no se garantiza comportamiento correcto en otros idiomas.
- Contexto corto: 3072 bytes equivalen a un número reducido de caracteres en turco, lo que limita tareas que requieran ventanas largas.
- Sin integración estándar: no funciona con `transformers`, vLLM ni otras herramientas habituales; requiere cargar la definición `Cakir.py` y el checkpoint manualmente.
- Dependencia de backend: sin `mamba_ssm` o `flash-linear-attention` se recurre a un backend naive más lento; en Windows es necesario forzar la implementación pura.
- Licencia MIT: permite uso comercial, pero al ser un artefacto de investigación sin evaluación de seguridad ni sesgos, no se recomienda su despliegue en producción sin auditoría previa.
- Sin datos de cuantización: no se documentan versiones GGUF, AWQ ni GPTQ, lo que dificulta el despliegue en entornos con restricciones de memoria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DevHunterAI/Cakir-1B-A150M-Base
- Dataset de entrenamiento: https://huggingface.co/datasets/hasankursun/turkish-corpus-100b
- Variante instruida mencionada: `Cakir-1B-A150M-Instruct` (colección Cakir v1.0)
- Repositorio de definición del modelo: archivo `Cakir.py` incluido en el repositorio de Hugging Face
- Paper, blog o demo: no disponible

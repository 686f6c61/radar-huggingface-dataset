# karwin7664/gemma-4-26B-A4B-it-uncensored-FITQ-3.25bpw

## Resumen

`karwin7664/gemma-4-26B-A4B-it-uncensored-FITQ-3.25bpw` es un checkpoint cuantizado del modelo `TrevorJS/gemma-4-26B-A4B-it-uncensored`, una variante sin censura de la familia Gemma 4 en su configuracion 26B con 4B de parametros activos (arquitectura MoE segun la nomenclatura A4B). El autor de la cuantizacion es el usuario de Hugging Face karwin7664, que lo ha convertido al formato propietario FITQ 1.0 (Fewest-Instruction Trellis Quantization) mediante su pipeline EPYC2 FITQ Model Factory.

El objetivo del checkpoint es hacer desplegable un modelo de ~26.500 millones de parametros en un presupuesto de VRAM de 12 GiB, a una tasa efectiva de 3,25 bits por peso y con una ventana de contexto objetivo de 64k tokens. Para ello se emplea un esquema de cuantizacion con KV cache en `q8` y un plan de offload hibrido GPU+CPU/RAM, ya que los pesos completos mas la cache KV no caben simultaneamente en una unica GPU de 12 GiB.

La relevancia del modelo es doble: por un lado, demuestra la viabilidad de ejecutar un MoE de gran tamano en hardware de consumo mediante cuantizacion agresiva; por otro, el caracter "uncensored" del modelo base lo orienta a casos de uso donde los filtros de seguridad estandar resultan demasiado restrictivos, con las advertencias legales y eticas que ello implica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo MoE (nomenclatura Gemma 4 A4B) |
| Parametros totales | 26.540 millones (~26,54B) |
| Parametros activos | ~4B (segun nomenclatura A4B del modelo base) |
| Longitud de contexto | 65.536 tokens (64k, contexto objetivo de la cuantizacion) |
| Tipos de cuantizacion | FITQ 1.0 a 3,25 bpw; KV cache en `q8` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | `.fitq` (FITQ 1.0); tamano del repo 12,1 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) de la familia Gemma 4, con 26.540 millones de parametros totales y aproximadamente 4.000 millones activos por token. La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo original; tampoco se especifican innovaciones de atencion mas alla de lo implicito en la arquitectura Gemma 4.

La contribucion tecnica de este checkpoint es la cuantizacion FITQ 1.0 (Fewest-Instruction Trellis Quantization), un formato determinista y hardware-neutro que produce el mismo archivo `.fitq` ejecutable sobre CUDA (`sm_70`, `sm_80`, `sm_86`, `sm_89`, `sm_90`, `sm_100`, `sm_120`) y Apple Metal sin reconversion por arquitectura. La asignacion de cuantizacion se determina unicamente por el presupuesto de VRAM (12 GiB), el contexto (64k) y el dtype de KV (`q8`). El proceso de conversion se realizo en un nodo EPYC2 con 3x Tesla V100 (`sm_70`) usando el fork publico `wjsghk7664/fitq-Volta`, derivado de `Morrowmake/fitq` y compatible bit-exacto con la especificacion FITQ 1.0. La verificacion de integridad (`fitq verify`) paso correctamente con hash SHA-256 registrado en `SHA256SUMS.txt`.

## Capacidades

- Generacion de texto conversacional multi-turno, con pipeline `text-generation`.
- Razonamiento y respuesta a instrucciones (sufijo `-it` del modelo base).
- Contexto largo: ventana objetivo de 64k tokens, adecuada para documentos extensos y conversaciones prolongadas.
- Capacidad de mezcla de expertos: solo se activan ~4B parametros por token, lo que reduce el coste computacional por inferencia frente a un denso de 26B.
- Modo "uncensored": el modelo base elimina o relaja los filtros de rechazo, permitiendo respuestas sobre temas que los modelos alineados estandar suelen declinar.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada (el modelo base Gemma 4 suele ser multilingue, pero no se confirma en esta ficha).

## Casos de uso

- Investigacion sobre alineacion y seguridad: el caracter "uncensored" permite estudiar el comportamiento del modelo ante prompts que los modelos alineados rechazan, util para analisis de sesgos, jailbreaks y robustez de filtros.
- Despliegue en estaciones de trabajo con GPU de 12 GiB: gracias al offload hibrido GPU+CPU/RAM, se puede ejecutar un MoE de 26B en equipos con una RTX 3060/4070 de 12 GB y suficiente RAM, algo inviable con los pesos en bf16.
- Procesamiento de documentos largos: con 64k tokens de contexto, el modelo puede resumir, extraer informacion o responder preguntas sobre contratos, informes o bases de conocimiento extensas en una sola pasada.
- Generacion de texto creativo sin restricciones: escritura de ficcion, guiones o contenido donde los filtros estandar limitan la expresion, siempre que el uso cumpla la legalidad aplicable.
- Prototipado rapido de asistentes conversacionales: el formato `.fitq` hardware-neutro facilita mover el mismo checkpoint entre un portatil con Metal, una estacion con RTX 40 y un servidor con A100 sin reconvertir.
- Evaluacion comparativa de cuantizacion: util como referencia para medir la perdida de calidad de FITQ 3,25 bpw frente al modelo base en bf16 en tareas de razonamiento y generacion.
- Fine-tuning o destilacion sobre el modelo cuantizado: aunque el formato `.fitq` no es directamente entrenable, sirve como referencia para estudiar el impacto de la cuantizacion antes de aplicar QLoRA sobre el modelo original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM objetivo: 12 GiB (presupuesto de cuantizacion), con KV cache `q8` que consume ~1,48 GiB por tarjeta a 64k de contexto y un usuario.
- Los pesos completos mas la KV no caben en una sola GPU de 12 GiB: el propio autor indica que incluso a 2 bits se necesitarian >= 13,26 GiB por tarjeta, por lo que el checkpoint esta pensado para offload hibrido GPU+CPU/RAM.
- GPU compatibles: cualquier runtime CUDA `sm_70` o superior (V100, RTX 30/A100, RTX 40, H100, RTX 50) y Apple Metal.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB, RTX 4070 12 GB, RTX 5070 12 GB y equivalentes, siempre con offload a RAM del sistema; se recomienda un minimo de 32-64 GB de RAM del sistema para el offload.
- Despliegue: runtime FITQ (repositorio `Morrowmake/fitq` y fork Volta `wjsghk7664/fitq-Volta`). No se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma-4-26B-A4B-it-uncensored-FITQ-3.25bpw | 26,54B totales / ~4B activos | 64k | `.fitq` 3,25 bpw, 12,1 GB | Apache 2.0 | Hugging Face (0 descargas) |
| TrevorJS/gemma-4-26B-A4B-it-uncensored (base) | 26,54B totales / ~4B activos | no disponible | bf16 (pesos originales) | Apache 2.0 | Hugging Face |
| Gemma 4 26B A4B (oficial, referencia) | 26,54B totales / ~4B activos | no disponible | safetensors bf16 | Gemma license | Hugging Face / Google |

La comparativa con otras alternativas cuantizadas de la misma categoria (por ejemplo, versiones GGUF Q4_K_M o AWQ de Gemma 4 26B A4B) no esta disponible en la informacion proporcionada; no se dispone de datos de rendimiento para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- El modelo base es "uncensored": no aplica los filtros de rechazo habituales, por lo que puede generar contenido ofensivo, ilegal o peligroso. El despliegue en produccion exige moderacion externa y cumplimiento normativo (por ejemplo, la AI Act en la UE).
- Riesgo de alucinacion: inherente a los modelos de lenguaje; la cuantizacion a 3,25 bpw puede incrementarlo respecto al modelo en bf16, aunque no hay datos publicados que lo cuantifiquen.
- La cuantizacion FITQ 1.0 requiere su runtime especifico; no es directamente compatible con llama.cpp, Ollama, vLLM o TGI, lo que limita las opciones de despliegue y el ecosistema de herramientas.
- El offload hibrido GPU+CPU/RAM implica latencias mas altas que la inferencia totalmente en GPU; no se han publicado cifras de throughput.
- Idiomas soportados no documentados en esta ficha; el comportamiento multilingue debe validarse empiricamente.
- Licencia Apache 2.0 heredada del modelo base: permite uso comercial, pero el autor advierte que los terminos completos estan en la model card upstream y deben revisarse, ya que el modelo base podria tener condiciones adicionales no reflejadas aqui.
- Modelo con 0 descargas y 0 likes en el momento de la ficha: no hay validacion comunitaria ni reportes independientes de calidad.
- El contexto de 64k es un objetivo de la cuantizacion; el contexto nativo del modelo base no se especifica en la informacion disponible.

## Enlaces

- [Hugging Face: karwin7664/gemma-4-26B-A4B-it-uncensored-FITQ-3.25bpw](https://huggingface.co/karwin7664/gemma-4-26B-A4B-it-uncensored-FITQ-3.25bpw)
- [Modelo base: TrevorJS/gemma-4-26B-A4B-it-uncensored](https://huggingface.co/TrevorJS/gemma-4-26B-A4B-it-uncensored)
- [Especificacion del formato FITQ 1.0](https://github.com/Morrowmake/fitq/blob/main/FORMAT.md)
- [Repositorio FITQ (Morrowmake)](https://github.com/Morrowmake/fitq)
- [Fork Volta de FITQ (wjsghk7664)](https://github.com/wjsghk7664/fitq-Volta)
- [SHA256SUMS.txt del checkpoint](SHA256SUMS.txt)

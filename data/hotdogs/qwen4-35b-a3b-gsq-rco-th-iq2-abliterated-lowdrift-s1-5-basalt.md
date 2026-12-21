# hotdogs/Qwen4-35B-A3B-GSQ-RCO-TH-IQ2-Abliterated-LowDrift-s1.5-Basalt

## Resumen

Qwen4-35B-A3B-GSQ-RCO-TH-IQ2-Abliterated-LowDrift-s1.5-Basalt es un empaquetado comunitario en formato Basalt (derivado de GGUF) del modelo Qwen4-35B-A3B, un transformer de tipo Mixture-of-Experts con 35.000 millones de parametros totales y 3.000 millones activos por token, según la nomenclatura del identificador. El paquete lo publica el usuario hotdogs a partir del GGUF tailandes Wisp-patched de centillex, al que se le fusiona una LoRA de abliteration LowDrift (rango 2, alpha 2, fuerza efectiva 1.5) sobre 78 tensores de las capas 8 a 33, y se le añade una tabla n-gram PLE cuantizada en IQ4_NL y un drafter especulativo DFlash2 junto con la capa MTP.

El resultado es un artefacto de 33,3 GB (31,051 GiB) pensado para ejecutarse con el motor Basalt, con cuantizacion mixta IQ2_S para los pesos principales, Q8_0 para los tensores fusionados y los tensores QSA `attn_k`/`attn_v`, y un cabezal `output.weight` en Q5_K heredado del parche Wisp. Su relevancia es acotada pero concreta: permite probar en hardware modesto un modelo de 35B con vision, decodificacion especulativa y comportamiento de rechazo reducido, a costa de una cuantizacion agresiva y de una combinacion de modificaciones que el propio autor declara no haber evaluado en GPU ni en tailandes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (nomenclatura Qwen4-35B-A3B); incluye atencion QSA y torre de vision |
| Parametros totales | 35.000 millones (según identificador del modelo) |
| Parametros activos | 3.000 millones (según identificador del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ2_S (pesos principales), Q8_0 (78 tensores fusionados y `attn_k`/`attn_v`), Q5_K (`output.weight`), IQ4_NL (tabla PLE n-gram) |
| Idiomas soportados | no disponible (el paquete incluye un parche tailandes Wisp) |
| Licencia | Apache-2.0 (con fichero LICENSE-DFlash2 adicional para el drafter) |
| Formato de pesos | Basalt (`.basalt`, derivado de GGUF); 18 secciones, 1.022 tensores |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de tipo Mixture-of-Experts con 35B de parametros totales y 3B activos, segun la nomenclatura Qwen4-35B-A3B. El paquete conserva la torre de vision, el tokenizador, la plantilla de chat y los metadatos GGUF, e incluye dos mecanismos de decodificacion especulativa: una seccion DFlash2 y una capa MTP embebida. Ademas incorpora una tabla n-gram PLE (probablemente un mecanismo de lookup de n-gramas) cuantizada en IQ4_NL, que ocupa aproximadamente 10,7 GiB y puede fijarse en RAM con la opcion `--ple-io ram`.

No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base empleo RLHF o DPO. Lo que si documenta el autor es el proceso de modificacion: sobre el GGUF IQ2_S de centillex (parche Wisp para tailandes) se fusiona la LoRA LowDrift de abliteration (rango 2, alpha 2, 78 tensores objetivo en capas 8-33: `linear_attn.out_proj`, `self_attn.o_proj`, `down_proj` de expertos compartidos y `down_proj` de expertos enrutados) con fuerza efectiva 1.5 y escala de fusion 1.0. Los 78 tensores fusionados se recuantizan de F16 a Q8_0; el resto mantiene sus tipos IQ2_S/QSA. La verificacion de conversion paso con 1.022 tensores y 0 diferencias frente al GGUF fusionado.

## Capacidades

- Generacion de texto en el pipeline `text-generation`.
- Razonamiento y codigo: capacidades esperables del modelo base Qwen4-35B-A3B, aunque no hay evaluacion publicada en este paquete.
- Vision: la torre de vision y el proyector estan incluidos; el comando de ejemplo usa `--vision dynamic`.
- Decodificacion especulativa: DFlash2 por defecto, con retroceso a MTP (`--drafter mtp`) o desactivacion (`--spec 0`).
- Comportamiento de rechazo reducido mediante abliteration LowDrift (fuerza efectiva 1.5).
- Soporte de tailandes a traves del parche Wisp del modelo base, si bien el autor indica que la combinacion con IQ4_NL no se probo en tailandes.
- Tool calling, function calling, agentes y razonamiento multi-paso: no disponible (no se documenta en la informacion proporcionada).
- Etiquetas think: no disponible (no se mencionan en la model card).

## Casos de uso

- Prototipado local de un MoE de 35B en equipos sin GPU de datacenter: el empaquetado IQ2_S de 31 GiB permite cargar el modelo en estaciones de trabajo con suficiente RAM o VRAM, usando Basalt como motor de inferencia.
- Evaluacion de abliteration para investigacion de seguridad: el paquete permite medir cuanto cambia la tasa de rechazo y la calidad tras fusionar la LoRA LowDrift con fuerza 1.5, comparando contra el IQ2_S sin abliterar del mismo autor.
- Despliegue con vision en flujos de inspeccion de imagenes: al conservar la torre de vision y el proyector, puede usarse con `--vision dynamic` para tareas de descripcion o extraccion de informacion de imagenes en entornos con recursos limitados.
- Procesamiento de texto en tailandes: el parche Wisp del modelo base esta preservado, por lo que es candidato para tareas de generacion en ese idioma, siempre que se valide la calidad tras la cuantizacion IQ2_S y la fusion de la LoRA.
- Servicio de generacion de texto con decodificacion especulativa: DFlash2 y MTP permiten reducir la latencia por token en el motor Basalt, con la advertencia de que la aceptacion del drafter puede degradarse por la edicion LowDrift en capas 8-33.
- Banco de pruebas de cuantizacion mixta: el artefacto sirve para estudiar el impacto de combinar IQ2_S en pesos, Q8_0 en tensores fusionados y una tabla PLE en IQ4_NL, con verificacion de integridad documentada (SHA-256 y 1.022 tensores sin diferencias).
- Inferencia con presupuesto de memoria ajustado: la opcion `--ple-io ram` permite fijar la tabla n-gram de ~10,7 GiB en RAM del sistema en lugar de VRAM, liberando memoria de GPU para el resto de pesos.

## Benchmarks y rendimiento

El autor cita la evaluacion oficial de cinco benchmarks del build IQ2_S de GSQ-RCO, sin desglose por tarea en la informacion disponible:

| Build | Media de tareas | Recuperacion frente al modelo sin cuantizar |
|---|---|---|
| IQ2_S (GSQ-RCO) | 72,31 | 95,3% |
| IQ3_XXS (GSQ-RCO) | 76,08 | 100,2% |

No se ejecuto ningun benchmark sobre el paquete fusionado con LowDrift ni sobre la combinacion con IQ4_NL: el host de construccion no tenia GPU. Tampoco hay cifras de throughput ni de tasa de aceptacion del drafter DFlash2.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el fichero pesa 31,051 GiB; a ello se suma la tabla PLE IQ4_NL de aproximadamente 10,7 GiB si no se fija en RAM del sistema con `--ple-io ram`. Presupuesto practico de unos 32-45 GiB en funcion de la configuracion de KV cache y de donde residan los pesos.
- KV cache: el comando de ejemplo usa `--kv int8`, lo que reduce la memoria de cache frente a precision completa.
- GPU recomendadas: no disponible (el autor no midio en GPU). Por tamano, encajan aceleradores con 40-80 GB (A100 80GB, H100, L40S 48GB) o configuraciones multi-GPU; en consumer, solo cabria repartiendo pesos entre RAM y VRAM con offload, algo no documentado para Basalt.
- Cabe en consumer GPU: no de forma completa en una unica GPU de 24 GB; requeriria offload a RAM del sistema.
- Opciones de despliegue: motor Basalt (`bin/basalt serve ... --kv int8 --vision dynamic`). No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible; el host de construccion era CPU-only y no se midio ninguna cifra.
- Parametros de muestreo sugeridos por la tarjeta de origen: `temperature` 0,6-0,7, `top_p` 0,95, `presence_penalty` 1,5.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este paquete (IQ2_S + LowDrift s1.5 + PLE IQ4_NL + DFlash2) | 35B totales / 3B activos | no disponible | Media IQ2_S base 72,31 (95,3% recuperacion); sin benchmark del paquete fusionado | Apache-2.0 | Hugging Face, formato Basalt |
| hotdogs/Qwen4-35B-A3B-GSQ-RCO-TH-IQ2-Basalt | 35B totales / 3B activos | no disponible | no disponible | Apache-2.0 | Hugging Face, formato Basalt |
| hotdogs/Qwen4-35B-A3B-TH-IQ3_XXS-Abliterated-LowDrift-s1.5-Basalt | 35B totales / 3B activos | no disponible | Media IQ3_XXS base 76,08 (100,2% recuperacion) | Apache-2.0 | Hugging Face, formato Basalt |
| centillex/Qwen4-35B-A3B-GSQ-RCO-TH-GGUF | 35B totales / 3B activos | no disponible | no disponible | Apache-2.0 (segun modelo base) | Hugging Face, formato GGUF |
| Qwen/Qwen4-35B-A3B (upstream) | 35B totales / 3B activos | no disponible | no disponible | Apache-2.0 (segun modelo base) | Hugging Face, pesos originales |

La comparativa se limita a variantes del mismo modelo base, ya que no hay datos de benchmarks ni de contexto para contrastar con arquitecturas de otros fabricantes.

## Limitaciones y advertencias

- Cuantizacion IQ2_S: es el build oficial mas pequeno de GSQ-RCO, con una recuperacion del 95,3% en la media de cinco benchmarks; se espera perdida de calidad frente a IQ3_XXS o al modelo sin cuantizar.
- Abliteration: la edicion LowDrift reduce el comportamiento de rechazo de forma deliberada; debe evaluarse su idoneidad para el caso de uso previsto antes de desplegar.
- Tabla PLE en IQ4_NL: el autor la describe como lossy y experimental, y no se probo en tailandes ni en GPU.
- DFlash2: entrenado sobre Qwen4 stock; como la edicion LowDrift toca las capas 8-33, la tasa de aceptacion del drafter puede ser inferior a la del modelo original. El objetivo verifica cada borrador, por lo que la correccion no se compromete, pero si la velocidad; se recomienda `--drafter mtp` si la aceptacion es baja.
- Sin mediciones de rendimiento: no hay cifras de latencia, throughput ni benchmarks del paquete fusionado; el host de construccion no tenia GPU.
- Sin datos de contexto ni de idiomas: la longitud de contexto y la lista de idiomas soportados no estan disponibles en la informacion proporcionada.
- Licencia: Apache-2.0 para el paquete, con un fichero LICENSE-DFlash2 adicional para el drafter; conviene revisar ambas antes de uso comercial.
- Empaquetado comunitario no oficial: no esta afiliado ni respaldado por los autores del modelo base, de la cuantizacion, de la LoRA, del drafter ni del motor.
- Riesgo de alucinacion: no hay evaluacion especifica en la informacion disponible; debe asumirse el riesgo habitual de un modelo de 35B cuantizado a IQ2_S.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/hotdogs/Qwen4-35B-A3B-GSQ-RCO-TH-IQ2-Abliterated-LowDrift-s1.5-Basalt
- Contraparte IQ2_S sin abliterar: https://huggingface.co/hotdogs/Qwen4-35B-A3B-GSQ-RCO-TH-IQ2-Basalt
- Contraparte IQ3_XXS s1.5: https://huggingface.co/hotdogs/Qwen4-35B-A3B-TH-IQ3_XXS-Abliterated-LowDrift-s1.5-Basalt
- Modelo base GGUF tailandes: https://huggingface.co/centillex/Qwen4-35B-A3B-GSQ-RCO-TH-GGUF
- Cuantizacion GSQ-RCO: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Pesos originales: https://huggingface.co/Qwen/Qwen4-35B-A3B
- LoRA de abliteration LowDrift: https://huggingface.co/blaschkelabs/Qwen4-35B-A3B-Abliterated-LowDrift-LoRA
- Motor y conversor Basalt: https://github.com/jesdga95/basalt
- Documentacion del drafter DFlash2: DFlash2.md (incluido en el repositorio)
- Procedencia y verificacion: PROVENANCE.md (incluido en el repositorio)
- Sumas de verificacion: SHA256SUMS (incluido en el repositorio)

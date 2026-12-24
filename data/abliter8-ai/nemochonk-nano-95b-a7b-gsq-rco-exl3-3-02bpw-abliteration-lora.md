# abliter8-ai/NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-3.02bpw-Abliteration-LoRA

## Resumen

NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-3.02bpw-Abliteration-LoRA es un adaptador LoRA de rango 3 y precision BF16 (PEFT) publicado por abliter8-ai que implementa una edicion de "abliteration" (proyeccion fuera del subespacio de direccion de rechazo) sobre el checkpoint cuantizado EXL3 de 3.02 bits por peso de NemoChonk-Nano-95B-A7B-GSQ-RCO. El adaptador pesa 2.22 MiB (2.325.184 bytes) frente a los 38 GiB de una copia completa del modelo, lo que permite alternar entre comportamiento alineado y comportamiento sin censura adjuntando o retirando el LoRA en tiempo de carga.

El modelo base es un transformer Mixtral-style de 95.000 millones de parametros totales con 7.000 millones activos (MoE, arquitectura de mezcla de expertos) cuantizado con EXL3 (ExLlamaV3) a 3.02 bpw, con cuantizacion GSQ y RCO. El adaptador se genera descomponiendo las matrices cuantizadas `.trellis`/`.suh`/`.svh` mediante un decodificador `mul1` bit-exact de EXL3 y calculando la actualizacion proyectiva `dW = -B diag(s) B^T W` sobre 72 matrices de escritura de salida (`mixer.o_proj`, `ffn.shared_w2`, `ffn.routed_expert_up_proj`) en los bloques logicos 8 a 35, con un error absoluto medio de reconstruccion de 0.000680.

Su relevancia practica es que demuestra un metodo de "abliteration por delta de bajo rango": en lugar de duplicar checkpoints de 38 GiB, un loft de rango 3 reproduce casi exactamente la edicion completa, lo que reduce coste de almacenamiento y permite desplegar el modelo con o sin censura desde el mismo peso base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) sobre base Mistral/NemoChonk; el adaptador es un LoRA PEFT de rango 3 aplicado sobre 72 modulos de salida en bloques 8 a 35 |
| Parametros totales | 95.000 millones (95B) en el modelo base |
| Parametros activos | 7.000 millones (7B) en el modelo base |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 (ExLlamaV3) a 3.02 bpw con GSQ y RCO; el adaptador es BF16 |
| Idiomas soportados | en, fr, de, zh |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia "other") |
| Formato de pesos | safetensors (adapter_model.safetensors, 2.22 MiB, 144 tensores BF16 en 72 modulos); base en formato EXL3 (.trellis/.suh/.svh) |

Nota adicional: el adaptador tiene r=3, alpha=3.0, contiene 144 tensores BF16 sobre 72 modulos objetivo verificados, y el modelo base declara `base_model_relation: adapter`. Tambien existe un sidecar de runtime de 1.03 MB (`--ablate`) para conmutacion por peticion con cero VRAM y cero KV-bleed en los runtimes basalt y Crucible.

## Arquitectura y entrenamiento

El modelo base es un transformer Mixtral-style con mezcla de expertos: 95.000 millones de parametros totales y 7.000 millones activos por token, cuantizado con EXL3 a 3.02 bpw mediante GSQ y RCO. El adaptador LoRA de rango 3 no ha sido entrenado con un dataset supervisado clasico, sino construido analiticamente: se descomponen las matrices objetivo cuantizadas con un decodificador EXL3 `mul1` bit-exact, se calcula `lora_A = diag(s)(B^T W)` y `lora_B = -B` a partir de la direccion de rechazo extraida del checkpoint `OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored` (sha256 `29b6c8b38d933396...`), y se obtiene una actualizacion proyectiva `dW = -B diag(s) B^T W` sobre las 72 matrices de salida de los bloques 8 a 35.

La innovacion tecnica destacable es que la proyeccion se aplica sobre los pesos ya cuantizados EXL3 reproduciendo el resultado de una copia "uncensored" completa con un error absoluto medio de 0.000680 (maximo 0.001323) en las 72 matrices `mul1` decodificadas. No se dispone de informacion sobre datos de entrenamiento del modelo base, proceso de RLHF/DPO ni innovaciones adicionales (decodificacion especulativa, attention linear, etc.), por lo que se marca como no disponible.

## Capacidades

- Generacion de texto en los idiomas declarados (en, fr, de, zh).
- Razonamiento y generacion de codigo y matematicas: capacidad heredada del modelo base 95B-A7B, aunque en la informacion disponible no se detallan evaluaciones concretas.
- Eliminacion de la direccion de rechazo (abliteration): el adaptador induce un comportamiento menos restrictivo ("uncensored") al aplicarse sobre el checkpoint de 3.02 bpw.
- Conmutacion dinamica: al ser un LoRA PEFT de 2.22 MiB, permite activar o desactivar la edicion de abliteracion cargando o descargando el adaptador, sin duplicar el modelo.
- Compatibilidad con ExLlamaV3 y TabbyAPI como adaptador drop-in; el sidecar `--ablate` de 1.03 MB permite conmutacion por peticion con cero VRAM y cero KV-bleed en los runtimes basalt y Crucible.
- Soporte de tool calling, function calling, agentes y multi-step reasoning: no disponible en la informacion proporcionada.
- Capacidades de vision, audio o thinking mode: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue de bajo coste de un MoE de 95B con y sin abliteracion: en lugar de almacenar dos checkpoints de ~38 GiB, se carga el checkpoint base de 3.02 bpw y se adjunta o retira el LoRA de 2.22 MiB segun la politica del cliente, reduciendo el almacenamiento de pesos a la mitad aproximadamente.
- Servidores de inferencia con TabbyAPI / ExLlamaV3: el adaptador se carga como LoRA compatible con el motor de decodificacion EXL3, lo que facilita su integracion en pilas ya existentes sin recompilar el modelo ni cambiar el formato de pesos.
- Conmutacion por peticion en produccion: con el sidecar de runtime `--ablate` de 1.03 MB en los runtimes basalt o Crucible se puede activar la abliteracion unicamente para las peticiones que lo requieran, con cero consumo de VRAM adicional y sin contaminacion de la caché KV entre peticiones.
- Investigacion sobre alineacion y direcciones de rechazo: el LoRA documenta el subespacio de rango 3 extraido del checkpoint `OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored`, lo que permite estudiar la aplicacion y retirada de la direccion de rechazo de forma controlada y reproducible.
- Evaluacion reproducible de cuantizacion EXL3: al incluir el error de reconstruccion de 0.000680 medio y 0.001323 maximo frente al decodificador `mul1`, sirve como banco de pruebas para validar decodificadores EXL3 y flujos de cuantizacion.
- Escenarios con restricciones de memoria de almacenamiento: en entornos con ancho de banda o disco limitados, el delta de 2.22 MiB frente a 38 GiB simplifica la distribucion y versionado del modelo modificado.
- Generacion de texto multilingue (en, fr, de, zh) con el matiz de comportamiento ajustado por el LoRA, adecuado para prototipos donde se quiera comparar respuestas con y sin la edicion de abliteracion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia, el modelo base tiene 95B de parametros totales con 7B activos cuantizados a 3.02 bpw (unos 35-40 GiB de pesos, coherente con las menciones del model card a checkpoints de "28-39 GiB"), pero la VRAM real depende de contexto y de la precision de la caché KV, que no se detalla.
- GPU recomendadas: no disponible en la informacion proporcionada. Por el tamano del checkpoint (~38 GiB) quedaria fuera de GPUs de consumo de gama alta en configuracion estandar, aunque la informacion disponible no confirma requisitos concretos.
- Cabe en consumer GPU: no disponible.
- Opciones de despliegue: ExLlamaV3, TabbyAPI (mencionados como compatibles), y los runtimes propios basalt y Crucible con sidecar `--ablate`. Otras opciones como vLLM, llama.cpp, Ollama o TGI no aparecen en la informacion disponible; llama.cpp/Ollama no son compatibles de forma documentada con EXL3.
- Latencia y throughput estimados: no disponible.
- Nota de recursos: el adaptador LoRA ocupa 2.22 MiB, y el sidecar de abliteracion de runtime ocupa 1.03 MB, ambos despreciables en comparacion con los pesos base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-3.02bpw + LoRA de abliteracion (este) | 95B totales / 7B activos | no disponible | EXL3 3.02 bpw + LoRA BF16 2.22 MiB | mistral-5-ecosystem-open-weight-license | Hugging Face |
| NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-3.02bpw (base, sin LoRA) | 95B totales / 7B activos | no disponible | EXL3 3.02 bpw | mistral-5-ecosystem-open-weight-license | Hugging Face |
| NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-2.18bpw-Abliteration-LoRA | 95B totales / 7B activos | no disponible | EXL3 2.18 bpw + LoRA BF16 | mistral-5-ecosystem-open-weight-license | Hugging Face |
| OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored | 95B totales / 7B activos | no disponible | no disponible (checkpoint de origen de la direccion de rechazo) | no disponible | Hugging Face |

No se dispone de datos de benchmarks que permitan comparar el rendimiento real entre estas variantes; la unica metrica cuantitativa disponible es la fidelidad de reconstruccion del LoRA respecto al checkpoint uncensored (error absoluto medio 0.000680, maximo 0.001323).

## Limitaciones y advertencias

- El adaptador solo es valido para el checkpoint `abliter8-ai/NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-3.02bpw`: la actualizacion proyectiva depende de la matriz cuantizada `W`, por lo que no debe aplicarse sobre el checkpoint de 2.18 bpw ni sobre otras variantes (para 2.18 bpw existe un LoRA especifico).
- Riesgo de alucinacion: el modelo base no presenta datos públicos de evaluacion en la informacion disponible; la abliteracion suele aumentar la propension a generar contenido sensible o inexacto al reducir la direccion de rechazo, sin que se documenten mediciones especificas.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Limitaciones de idioma: solo se declaran en, fr, de y zh; no se garantiza un comportamiento equivalente en castellano ni en otros idiomas.
- Restricciones de licencia: la licencia `mistral-5-ecosystem-open-weight-license` es "other"; hay que revisar `LICENSE.md` antes de uso comercial. La etiqueta `uncensored` y `abliteration` indica que el comportamiento se ha modificado, lo que puede afectar al cumplimiento de politicas internas.
- Longitud de contexto no documentada: no se puede garantizar el rendimiento en contextos largos.
- Requisitos de VRAM no documentados: el despliegue a 3.02 bpw de un MoE de 95B exige infraestructura multi-GPU o de gama profesional, pero no hay cifras verificables en la ficha.
- El sidecar `--ablate` esta ligado a los runtimes basalt y Crucible; su uso con ExLlamaV3 generico o TabbyAPI puede no estar soportado.
- Tamano del repo de 0.0 GB reportado por Hugging Face y solo 51 descargas y 0 likes: el vector es reciente y su adopcion es baja, con poca validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/abliter8-ai/NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-3.02bpw-Abliteration-LoRA
- Modelo base (3.02 bpw): https://huggingface.co/abliter8-ai/NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-3.02bpw
- LoRA de abliteracion para 2.18 bpw: https://huggingface.co/abliter8-ai/NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-2.18bpw-Abliteration-LoRA
- Checkpoint de origen de la direccion de rechazo: https://huggingface.co/OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored
- Perfil del autor: https://huggingface.co/abliter8-ai
- Runtime basalt: https://github.com/abliter8-ai/basalt
- Runtime Crucible: https://github.com/abliter8-ai/crucible-strix-halo

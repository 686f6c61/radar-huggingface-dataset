# abliter8-ai/NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-2.18bpw-Abliteration-LoRA

## Resumen

NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-2.18bpw-Abliteration-LoRA es un adaptador LoRA de tipo PEFT publicado por abliter8-ai que aplica una edicion de "abliteration" (eliminacion de la direccion de rechazo) sobre el checkpoint cuantizado en EXL3 de 2,18 bits por peso del modelo base NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-2.18bpw. No es un modelo completo: es un parche de 2,22 MiB (2.325.184 bytes) con rango 3 en BF16 que reproduce, mediante proyeccion en el espacio de salida, el efecto de un checkpoint completo sin censura de 38 GiB.

El problema que resuelve es el coste de almacenamiento y despliegue: en lugar de mantener dos copias del modelo de 95 B parametros (una alineada y otra sin censura), basta con adjuntar o desactivar este adaptador para alternar entre ambos comportamientos. El adaptador esta calibrado especificamente contra los pesos cuantizados de 2,18 bpw, ya que la actualizacion `dW = -B diag(s) B^T W` depende de la matriz de pesos cuantizada concreta.

El modelo base es un Mixture-of-Experts de 95 B parametros totales y 7 B activos (segun la nomenclatura A7B del identificador), con soporte para ingles, frances, aleman y chino, y distribuido bajo la licencia Mistral 5 Ecosystem Open Weight. Su relevancia actual reside en la tecnica de distribucion de variantes sin censura como adaptadores ligeros en lugar de checkpoints duplicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (inferida del identificador A7B y de los modulos `mixer.o_proj`, `ffn.shared_w2`, `ffn.routed_expert_up_proj`) |
| Parametros totales | 95 B (segun identificador del modelo base) |
| Parametros activos | 7 B (segun identificador A7B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 a 2,18 bits por peso en el modelo base; el adaptador LoRA esta en BF16 |
| Idiomas soportados | en, fr, de, zh |
| Licencia | mistral-5-ecosystem-open-weight-license (`license: other`) |
| Formato de pesos | safetensors (adapter_model.safetensors, PEFT LoRA); el base en formato EXL3 (.trellis / .suh / .svh) |
| Tamano del adaptador | 2,22 MiB (144 tensores BF16) |
| Rango LoRA | r = 3, alpha = 3.0 |
| Modulos objetivo | 72 modulos en bloques decoder 8..35: `mixer.o_proj`, `ffn.shared_w2`, `ffn.routed_expert_up_proj` |
| Error de reconstruccion | 0.000651 error absoluto medio; 0.001341 error absoluto maximo |

## Arquitectura y entrenamiento

El adaptador no entrena un modelo nuevo, sino que extrae la subespacio de direccion de rechazo de rango 3 del modelo `OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored` (sha256: 29b6c8b38d933396...) y lo empaqueta como LoRA PEFT. La construccion es analitica: se descomprime cada matriz objetivo `.trellis` / `.suh` / `.svh` del checkpoint EXL3 de 2,18 bpw mediante un decodificador `mul1` bit-exacto de ExLlamaV3, y se calculan `lora_A = diag(s)(B^T W)` y `lora_B = -B`, de modo que la actualizacion proyectiva `dW = -B diag(s) B^T W` se aplica sobre los pesos cuantizados reales.

La innovacion tecnica destacable es la fidelidad al checkpoint cuantizado: al calibrar contra la representacion EXL3 real (no contra pesos en BF16), el adaptador reproduce la edicion de abliteration completa con un error medio de 0.000651 y maximo de 0.001341 sobre las 72 matrices `mul1` decodificadas. Se cubren 144 tensores BF16 en 72 modulos objetivo sin modulos omitidos, restringidos a los bloques decoder 8..35. El autor advierte que este adaptador debe usarse con el checkpoint de 2,18 bpw y que existe un adaptador separado para el checkpoint de 3,02 bpw. No se dispone de informacion sobre datos de entrenamiento, RLHF o DPO del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto en ingles, frances, aleman y chino.
- Eliminacion de la direccion de rechazo (abliteration) del modelo base, lo que permite respuestas sin censura sobre temas que el modelo alineado rechazaria.
- Alternancia entre comportamiento alineado y sin censura adjuntando o desactivando el adaptador LoRA, sin duplicar el checkpoint.
- Compatibilidad con ExLlamaV3 y TabbyAPI para servir el modelo cuantizado en EXL3.
- Integracion con el runtime `basalt` y `Crucible` de abliter8-ai mediante un sidecar `--ablate` de 1,03 MB para alternancia por peticion con cero VRAM adicional y cero contaminacion de KV cache.
- Soporte de tool calling, agentes, razonamiento multi-paso, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue de un asistente sin filtros de rechazo en entornos de investigacion sobre seguridad de modelos: el adaptador permite comparar el comportamiento alineado y el abliterado sobre el mismo checkpoint de 2,18 bpw, adjuntando o retirando el LoRA de 2,22 MiB, sin duplicar 38 GiB de pesos.
- Servido en produccion con ExLlamaV3 y TabbyAPI: el adaptador se carga como LoRA PEFT sobre el modelo EXL3, manteniendo el consumo de VRAM del checkpoint base y anadiendo solo 2,22 MiB de pesos.
- Alternancia por peticion en entornos multi-tenant: usando el sidecar `--ablate` de 1,03 MB en `basalt` o `Crucible`, se puede activar o desactivar la abliteration por solicitud sin recargar el modelo ni contaminar la KV cache.
- Evaluacion de robustez frente a jailbreaks: investigadores que necesitan un modelo base sin rechazo para medir la eficacia de mecanismos de seguridad pueden usar este adaptador como referencia controlada.
- Generacion de texto multilingue (en, fr, de, zh) en aplicaciones donde el filtrado de contenido del modelo alineado resulta demasiado restrictivo, como generacion creativa o analisis de contenido sensible.
- Reproducibilidad de ediciones de abliteration: el adaptador documenta el procedimiento exacto (decodificacion `mul1` bit-exacta, calculo de `lora_A` y `lora_B`) y sirve como referencia para replicar la tecnica sobre otros checkpoints EXL3.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato cuantitativo de rendimiento es el error de reconstruccion de la proyeccion: 0.000651 de error absoluto medio y 0.001341 de error absoluto maximo sobre las 72 matrices `mul1` decodificadas.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador anade solo 2,22 MiB, por lo que el requisito dominante es el del checkpoint base EXL3 de 2,18 bpw de 95 B parametros (aproximadamente 28-39 GiB segun el propio autor menciona para copias completas; el valor exacto de VRAM de inferencia no esta disponible).
- GPU recomendadas: no disponible en la informacion proporcionada; el modelo base de 95 B en EXL3 de 2,18 bpw requiere GPUs con capacidad de VRAM suficiente para el checkpoint cuantizado.
- Cabe en consumer GPU: no disponible; el tamano del checkpoint base (decenas de GiB) sugiere que no cabe en GPUs consumer de 24 GB.
- Opciones de despliegue: ExLlamaV3, TabbyAPI, `basalt` y `Crucible` (runtimes de abliter8-ai); vLLM, llama.cpp, Ollama o TGI no estan mencionados en la informacion proporcionada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| abliter8-ai/NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-2.18bpw-Abliteration-LoRA (este) | Adaptador LoRA r=3 sobre base de 95 B / 7 B activos | no disponible | mistral-5-ecosystem-open-weight-license | PEFT safetensors (2,22 MiB) | Aplicado sobre checkpoint EXL3 de 2,18 bpw |
| abliter8-ai/NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-3.02bpw-Abliteration-LoRA | Adaptador LoRA sobre base de 95 B / 7 B activos | no disponible | mistral-5-ecosystem-open-weight-license | PEFT safetensors | Variante calibrada para el checkpoint de 3,02 bpw |
| OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored | 95 B / 7 B activos | no disponible | no disponible | no disponible | Checkpoint completo sin censura del que se extrae la direccion de rechazo; ocupa 28-39 GiB |
| abliter8-ai/NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-2.18bpw | 95 B / 7 B activos | no disponible | mistral-5-ecosystem-open-weight-license | EXL3 2,18 bpw | Checkpoint base alineado sobre el que se aplica este adaptador |

## Limitaciones y advertencias

- El adaptador esta calibrado exclusivamente para el checkpoint de 2,18 bpw; usarlo con el checkpoint de 3,02 bpw produce una proyeccion incorrecta, ya que la actualizacion depende de la matriz de pesos cuantizada concreta.
- La abliteration elimina la direccion de rechazo del modelo, lo que puede aumentar la probabilidad de generar contenido sensible o inapropiado; no es adecuado para despliegues sin moderacion adicional.
- No se han publicado benchmarks que cuantifiquen el impacto de la abliteration en el rendimiento del modelo base (razonamiento, codigo, matematicas, etc.).
- La licencia `mistral-5-ecosystem-open-weight-license` (`license: other`) impone restricciones que deben revisarse en el archivo LICENSE.md antes de cualquier uso comercial.
- El modelo base solo declara soporte para en, fr, de y zh; el rendimiento en otros idiomas, incluido el castellano, no esta documentado.
- La longitud de contexto, los requisitos exactos de VRAM y el rendimiento en latencia no estan disponibles en la informacion proporcionada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion ni validacion independiente.
- El adaptador se distribuye para ExLlamaV3/TabbyAPI y los runtimes propietarios de abliter8-ai; la compatibilidad con otros motores de inferencia no esta documentada.

## Enlaces

- Hugging Face (adaptador): https://huggingface.co/abliter8-ai/NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-2.18bpw-Abliteration-LoRA
- Modelo base: https://huggingface.co/abliter8-ai/NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-2.18bpw
- Adaptador para checkpoint de 3,02 bpw: https://huggingface.co/abliter8-ai/NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-3.02bpw-Abliteration-LoRA
- Modelo sin censura de origen: https://huggingface.co/OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored
- Perfil del autor: https://huggingface.co/abliter8-ai
- Runtime basalt: https://github.com/abliter8-ai/basalt
- Runtime Crucible: https://github.com/abliter8-ai/crucible-strix-halo

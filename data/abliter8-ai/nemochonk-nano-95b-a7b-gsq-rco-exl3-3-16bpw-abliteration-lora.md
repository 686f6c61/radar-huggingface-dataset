# abliter8-ai/NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-3.16bpw-Abliteration-LoRA

## Resumen
NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-3.16bpw-Abliteration-LoRA es un adaptador LoRA de rango 3 en formato PEFT/ExLlamaV3 publicado por abliter8-ai. No es un modelo independiente: es un parche de abliteración (eliminación de la dirección de rechazo) de 2,22 MiB (2.325.184 bytes) diseñado específicamente para el checkpoint cuantizado `abliter8-ai/NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-3.16bpw`, un modelo MoE de 95B parámetros totales y 7B activos derivado de la familia Mistral/NemoChonk.

El adaptador reproduce la edición proyectiva de abliteración extraída de `OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored` sobre las 72 matrices de salida de los bloques decodificadores 8 a 35 (`mixer.o_proj`, `ffn.shared_w2` y `ffn.routed_expert_up_proj`), con un error absoluto medio de reconstrucción de 0,000677 y un máximo de 0,001529. La relevancia práctica es que evita duplicar un checkpoint de 39 GiB: basta con adjuntar o desadjuntar un adaptador de 2,3 MB para alternar entre comportamiento alineado y comportamiento sin censura.

El modelo está orientado a inferencia de texto multilingüe (inglés, francés, alemán y chino) y se distribuye bajo la licencia Mistral 5 Ecosystem Open Weight License, con restricciones de uso comercial que deben revisarse antes de desplegarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE basada en transformer (familia Mistral/NemoChonk); el adaptador es un LoRA PEFT de rango 3 |
| Parametros totales | 95B (modelo base); adaptador LoRA: 2.325.184 bytes (2,22 MiB), 144 tensores BF16 |
| Parametros activos | 7B (denominación A7B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 a 3,16 bits por peso (bpw); adaptador en BF16 |
| Idiomas soportados | en, fr, de, zh |
| Licencia | mistral-5-ecosystem-open-weight-license (etiquetada como "other") |
| Formato de pesos | safetensors (adapter_model.safetensors, formato PEFT); modelo base en formato EXL3/ExLlamaV3 (.trellis, .suh, .svh) |

## Arquitectura y entrenamiento
El adaptador no se entrena en el sentido convencional: se construye mediante una proyección de espacio de salida de rango 3 (`dW = -B diag(s) B^T W`) extraída de la dirección de rechazo del modelo `OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored` (sha256: 29b6c8b38d933396…). Para cada una de las 72 matrices objetivo de los bloques 8 a 35, se descomprime la matriz cuantizada EXL3 mediante un decodificador `mul1` bit-exacto y se calculan `lora_A = diag(s)(B^T W)` y `lora_B = -B`, de modo que el adaptador aplica la misma edición que un checkpoint abliterado completo.

El adaptador está acoplado a la cuantización concreta: la actualización depende de la matriz de pesos cuantizada `W` de cada checkpoint, por lo que existen variantes emparejadas para 3,02 bpw y 2,18 bpw. El repositorio declara 72 módulos objetivo verificados sin módulos omitidos, 144 tensores BF16 y un error absoluto medio de reconstrucción de 0,000677. No se dispone de información sobre el entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO).

## Capacidades
- Generación de texto en inglés, francés, alemán y chino.
- Razonamiento y generación de código heredados del modelo base MoE de 95B (no se detallan capacidades específicas en la información disponible).
- Comportamiento sin censura (uncensored) mediante la eliminación de la dirección de rechazo en los bloques 8 a 35.
- Conmutación entre modo alineado y modo abliterado adjuntando o desadjuntando el adaptador LoRA, sin duplicar el checkpoint.
- Compatibilidad con ExLlamaV3, TabbyAPI y TensorFold como runtimes de inferencia.
- Alternativa de despliegue con sidecar de runtime `--ablate` de 1,03 MB en `abliter8-ai/basalt` o `Crucible`, que permite activar y desactivar la abliteración por petición con cero VRAM adicional y sin contaminación de KV cache.
- Soporte de tool calling, agentes, visión o audio: no disponible en la información proporcionada.

## Casos de uso
- Despliegue de un modelo de 95B sin censura sin duplicar almacenamiento: en lugar de mantener dos checkpoints de 39 GiB (alineado y abliterado), se sirve un único checkpoint EXL3 de 3,16 bpw y se alterna el comportamiento cargando o descargando el adaptador de 2,22 MiB.
- Investigación sobre alineación y seguridad: permite comparar las respuestas del mismo modelo con y sin la dirección de rechazo aplicada, manteniendo idénticos los pesos cuantizados y aislando el efecto de la abliteración.
- Evaluación de robustez de salvaguardas: útil para probar cómo se comporta un modelo Mistral/NemoChonk de 95B cuando se elimina la dirección de rechazo en las capas 8 a 35, con una edición reproducible y cuantificada (error medio 0,000677).
- Servicio de inferencia con conmutación por petición: usando el sidecar `--ablate` de 1,03 MB en basalt o Crucible, un mismo servidor puede atender peticiones en modo alineado y en modo abliterado sin recargar el modelo ni consumir VRAM adicional.
- Generación de texto multilingüe (en, fr, de, zh) en entornos donde se requiere un modelo MoE de 95B con 7B activos para equilibrar calidad y coste de cómputo por token.
- Experimentación con cuantización EXL3 de muy bajo bitrate (3,16 bpw): el repositorio sirve como referencia de cómo aplicar ediciones de pesos sobre matrices cuantizadas EXL3 mediante adaptadores PEFT de bajo rango.
- Integración en pipelines de investigación con TabbyAPI o ExLlamaV3: el adaptador se carga como LoRA estándar sobre el checkpoint base emparejado, sin necesidad de recompilar ni reconvertir pesos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El único dato cuantitativo de rendimiento es la fidelidad de reconstrucción del adaptador: error absoluto medio de 0,000677 y error absoluto máximo de 0,001529 sobre las 72 matrices `mul1` EXL3 decodificadas.

## Requisitos de hardware
- VRAM estimada para inferencia: el checkpoint base cuantizado a 3,16 bpw ocupa aproximadamente 39 GiB según la model card; el adaptador LoRA añade 2,22 MiB. La VRAM total depende del contexto y del overhead de ExLlamaV3 (no disponible).
- GPU recomendadas: no disponible en la información proporcionada; por el tamaño del checkpoint (≈39 GiB) se requiere una GPU con al menos 48 GB de VRAM para cargar el modelo completo, o varias GPU.
- Cabe en GPU de consumo: no con el checkpoint completo a 3,16 bpw; la variante de 2,18 bpw podría reducir el requisito, pero no se detalla.
- Opciones de despliegue: ExLlamaV3, TabbyAPI, TensorFold, y los runtimes basalt y Crucible de abliter8-ai con sidecar `--ablate`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-3.16bpw-Abliteration-LoRA (este) | 95B totales / 7B activos | no disponible | EXL3 3,16 bpw + LoRA r=3 | Mistral 5 Ecosystem Open Weight | Adaptador de abliteración de 2,22 MiB acoplado al checkpoint de 3,16 bpw |
| abliter8-ai/NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-3.02bpw-Abliteration-LoRA | 95B / 7B | no disponible | EXL3 3,02 bpw + LoRA | Mistral 5 Ecosystem Open Weight | Misma técnica, emparejado a 3,02 bpw |
| abliter8-ai/NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-2.18bpw-Abliteration-LoRA | 95B / 7B | no disponible | EXL3 2,18 bpw + LoRA | Mistral 5 Ecosystem Open Weight | Misma técnica, emparejado a 2,18 bpw |
| OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored | 95B / 7B | no disponible | no disponible | no disponible | Checkpoint completo abliterado del que se extrae la dirección de rechazo |

## Limitaciones y advertencias
- El adaptador está acoplado a una cuantización concreta: usar el LoRA de 3,16 bpw con un checkpoint de 3,02 bpw o 2,18 bpw produce resultados incorrectos, ya que la actualización depende de la matriz cuantizada `W`.
- La abliteración elimina la dirección de rechazo, por lo que el modelo puede generar contenido que el modelo base alineado rechazaría; debe evaluarse el riesgo antes de exponerlo a usuarios finales.
- La licencia Mistral 5 Ecosystem Open Weight License impone restricciones de uso comercial que deben revisarse; el campo de licencia aparece como "other".
- Riesgo de alucinación y sesgos: no se han publicado evaluaciones específicas para este adaptador; los sesgos del modelo base no se documentan en la información disponible.
- La longitud de contexto no está especificada en la información proporcionada.
- Los idiomas soportados se limitan a en, fr, de y zh según las etiquetas; no hay datos sobre rendimiento en castellano.
- El adaptador tiene rango 3, por lo que solo aproxima la edición de abliteración en un subespacio de dimensión 3; el error de reconstrucción es bajo (0,000677 de media) pero no nulo.
- El repositorio tiene 0.0 GB de tamaño declarado y 33 descargas, lo que sugiere un uso muy limitado y poca validación comunitaria.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/abliter8-ai/NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-3.16bpw-Abliteration-LoRA
- Modelo base emparejado: https://huggingface.co/abliter8-ai/NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-3.16bpw
- Variante 3,02 bpw: https://huggingface.co/abliter8-ai/NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-3.02bpw-Abliteration-LoRA
- Variante 2,18 bpw: https://huggingface.co/abliter8-ai/NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-2.18bpw-Abliteration-LoRA
- Checkpoint abliterado de origen: https://huggingface.co/OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored
- Perfil del autor: https://huggingface.co/abliter8-ai
- Runtime basalt: https://github.com/abliter8-ai/basalt
- Runtime Crucible (Strix Halo): https://github.com/abliter8-ai/crucible-strix-halo
- Imagen del modelo: https://abliter8-ai.b-cdn.net/a8-github/AE657BCC-C186-45DF-A981-98EF121167AB.png

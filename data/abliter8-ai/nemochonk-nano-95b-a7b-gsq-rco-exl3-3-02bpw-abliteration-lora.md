# abliter8-ai/NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-3.02bpw-Abliteration-LoRA

## Resumen

NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-3.02bpw-Abliteration-LoRA es un adaptador LoRA de PEFT de rango 3 orientado a la ablación de la dirección de rechazo (abliteration) sobre el checkpoint cuantizado `abliter8-ai/NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-3.02bpw`, un modelo de 95B parámetros totales y 7B activos (MoE) derivado de la familia Mistral/NemoChonk. Lo publica el usuario `abliter8-ai` y su función es reproducir el efecto de un checkpoint "uncensored" completo sin duplicar los aproximadamente 38 GiB de pesos.

El adaptador ocupa 2,22 MiB (2.325.184 bytes) y contiene 144 tensores BF16 distribuidos en 72 módulos objetivo (bloques lógicos 8..35: `mixer.o_proj`, `ffn.shared_w2` y `ffn.routed_expert_up_proj`). Aplica una proyección de rango 3 en el espacio de salida (`dW = -B diag(s) B^T W`) calculada contra las matrices cuantizadas EXL3 reales, con un error absoluto medio de reconstrucción de 0,000680.

Su relevancia práctica es de ingeniería de despliegue: permite alternar entre comportamiento alineado y abliterado adjuntando o retirando un adaptador de 2,3 MB en lugar de mantener dos copias del modelo de 95B, algo crítico en entornos con VRAM y almacenamiento limitados. Está pensado para ExLlamaV3/TabbyAPI y para los runtimes propios del autor (`basalt`, `Crucible`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre un transformer MoE de la familia Mistral/NemoChonk; rango r=3, alpha=3.0 |
| Parametros totales | No disponible para el adaptador (el modelo base se denomina 95B); el adaptador pesa 2,22 MiB en 144 tensores BF16 |
| Parametros activos | Aproximadamente 7B en el modelo base (denominacion A7B); no disponible para el adaptador |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | El adaptador es BF16; el modelo base objetivo usa EXL3 a 3.02 bpw (existe una variante de adaptador para el checkpoint de 2.18 bpw) |
| Idiomas soportados | Ingles, frances, aleman, chino |
| Licencia | Mistral-5-ecosystem-open-weight-license (etiquetada como "other" en Hugging Face) |
| Formato de pesos | safetensors (PEFT LoRA, `adapter_model.safetensors`) |

## Arquitectura y entrenamiento

El artefacto no es un modelo completo sino un adaptador LoRA de rango 3 que codifica una dirección de rechazo extraída de `OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored` (sha256 `29b6c8b38d933396…`). La construcción es analítica, no por fine-tuning supervisado: se descomprimieron las matrices `.trellis`, `.suh` y `.svh` de cada objetivo del checkpoint EXL3 a 3.02 bpw mediante un decodificador `mul1` bit-exacto, y después se calcularon `lora_A = diag(s)(B^T W)` y `lora_B = -B`, de modo que la actualización resultante `dW = -B diag(s) B^T W` reproduce la edición proyectiva completa.

Los 72 módulos objetivo cubren `mixer.o_proj`, `ffn.shared_w2` y `ffn.routed_expert_up_proj` (`latent_out`) en los bloques 8..35, con 0 módulos omitidos. El error absoluto medio de reconstrucción es 0,000680 y el máximo 0,001323 sobre las 72 matrices EXL3 `mul1` decodificadas. No se documentan datos de entrenamiento, número de tokens, composición del dataset ni etapas de RLHF/DPO, ya que el adaptador no se entrena con datos.

## Capacidades

- Generación de texto en el modelo base (pipeline `text-generation`).
- Razonamiento, código y matemáticas: capacidades heredadas del modelo base, no verificadas en la información disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: inglés, francés, alemán y chino según los metadatos.
- Capacidad especial: ablación de la dirección de rechazo (abliteration) aplicada de forma conmutable mediante el adaptador, con efecto equivalente a un checkpoint "uncensored".
- Compatibilidad declarada con ExLlamaV3, TabbyAPI y los runtimes `basalt` y `Crucible` del autor.

## Casos de uso

- Despliegue con conmutación de alineación: cargar el checkpoint EXL3 de 3.02 bpw y adjuntar o retirar el LoRA de 2,22 MiB según la política de contenido del entorno, sin duplicar los 38 GiB de pesos.
- Servidores de inferencia con VRAM ajustada: usar el adaptador en lugar de un segundo checkpoint de 28–39 GiB permite servir la variante abliterada en GPUs donde no caben dos copias del modelo.
- Investigación sobre seguridad y refusal: comparar respuestas del modelo base y del modelo con el adaptador adjunto para medir el efecto de la proyección de rango 3 en la dirección de rechazo.
- Integración con TabbyAPI/ExLlamaV3: cargar el LoRA como adaptador PEFT estándar en un servidor OpenAI-compatible para experimentación con prompts que el modelo base rechaza.
- Uso con `basalt` o `Crucible`: emplear el sidecar de runtime de 1,03 MB con la opción `--ablate` para alternar por petición con cero VRAM adicional y sin contaminación de KV cache.
- Evaluación de cuantización EXL3: validar que el adaptador coincide con el checkpoint de 3.02 bpw y no con el de 2.18 bpw, usando esta correspondencia como prueba de reproducibilidad del pipeline de decodificación `mul1`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato cuantitativo reportado es el error de reconstrucción de la proyección: error absoluto medio 0,000680 y error absoluto máximo 0,001323 sobre las 72 matrices EXL3 `mul1` decodificadas.

## Requisitos de hardware

- VRAM del adaptador: 2,22 MiB en disco y en memoria para los pesos BF16; el requisito dominante es el del modelo base de 95B en EXL3 a 3.02 bpw, no disponible en la información proporcionada.
- GPU recomendadas: no disponible en la información proporcionada; el modelo base de 95B en EXL3 requiere GPUs de gran capacidad de memoria.
- GPU de consumo: no disponible; el adaptador en sí no añade requisitos apreciables, pero el modelo base de 95B excede el rango habitual de GPU de consumo.
- Opciones de despliegue: ExLlamaV3, TabbyAPI (formato PEFT LoRA), `basalt` y `Crucible` (con sidecar `--ablate` de 1,03 MB para conmutación por petición). No se mencionan vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| abliter8-ai/NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-3.02bpw-Abliteration-LoRA | Adaptador de 2,22 MiB sobre base de 95B (A7B) | No disponible | PEFT LoRA safetensors | Mistral-5-ecosystem-open-weight-license | Requiere el checkpoint base de 3.02 bpw |
| abliter8-ai/NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-2.18bpw-Abliteration-LoRA | Adaptador equivalente para el checkpoint de 2.18 bpw | No disponible | PEFT LoRA safetensors | Mistral-5-ecosystem-open-weight-license | No es intercambiable con el de 3.02 bpw |
| OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored | 95B (A7B) | No disponible | Checkpoint completo | No disponible | Fuente de la dirección de rechazo extraída |
| abliter8-ai/NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-3.02bpw | 95B (A7B) | No disponible | EXL3 3.02 bpw | Mistral-5-ecosystem-open-weight-license | Modelo base alineado sobre el que se aplica el adaptador |

## Limitaciones y advertencias

- El adaptador está acoplado al checkpoint EXL3 de 3.02 bpw: la actualización `dW = -B diag(s) B^T W` depende de las matrices cuantizadas concretas, por lo que usarlo con el checkpoint de 2.18 bpw u otro distinto produce resultados incorrectos.
- La licencia es Mistral-5-ecosystem-open-weight-license, etiquetada como "other" en Hugging Face; hay que revisar `LICENSE.md` antes de cualquier uso comercial.
- El propósito declarado es eliminar la dirección de rechazo del modelo; esto implica que el modelo resultante puede generar contenido que el modelo base rechazaría, con los riesgos legales y de seguridad asociados.
- No hay benchmarks publicados que cuantifiquen la pérdida de calidad derivada de la abliteración.
- No se documentan sesgos conocidos, tasas de alucinación ni límites de contexto más allá de los del modelo base.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamaño de repo de 0.0 GB; no hay evidencia de uso en producción.
- Los idiomas soportados se limitan a inglés, francés, alemán y chino según los metadatos; no se declara soporte de español.

## Enlaces

- Hugging Face: https://huggingface.co/abliter8-ai/NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-3.02bpw-Abliteration-LoRA
- Modelo base: https://huggingface.co/abliter8-ai/NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-3.02bpw
- Adaptador para el checkpoint de 2.18 bpw: https://huggingface.co/abliter8-ai/NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-2.18bpw-Abliteration-LoRA
- Modelo fuente de la dirección de rechazo: https://huggingface.co/OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored
- Perfil del autor: https://huggingface.co/abliter8-ai
- Runtime basalt: https://github.com/abliter8-ai/basalt
- Runtime Crucible: https://github.com/abliter8-ai/crucible-strix-halo

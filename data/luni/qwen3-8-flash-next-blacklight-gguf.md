# Luni/Qwen3.8-Flash-Next-Blacklight-GGUF

## Resumen

Blacklight es un ajuste fino (finetune) de escritura creativa y roleplay sobre `Qwen/Qwen3.8-Flash-Next`, un modelo MoE de 125B parámetros totales con 6B activos y 256k tokens de contexto. Lo desarrolla el usuario Luni como proyecto personal y se publica en formato GGUF cuantizado, además de en variantes LoRA, Basalt (NVFP4-DQ8) y BF16 según la model card. El objetivo declarado es doble: conseguir una prosa con ritmo humano y disciplina de punto de vista (POV) en ficción y escenas multirrol, y preservar intactas las capacidades de razonamiento, tool calling y memoria de contexto largo del modelo base.

La relevancia de esta ficha radica en que documenta una práctica habitual en la comunidad: tomar un MoE grande, aplicar un adaptador ligero de trunk y un vector de control de rechazo ortogonal (`L17-42`) en vez de reentrenar los expertos enrutados, y distribuirlo en cuantizaciones GGUF dinámicas MinMax. La model card sostiene que todo el entrenamiento se hizo en una única RTX 5090, y que el modelo ofrece entre 150 y 180 tok/s en local sobre Basalt con una GPU de 24-32 GB de VRAM y 64-128 GB de RAM.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (adaptación sobre Qwen3.8-Flash-Next: LoRA de trunk + vector de control de rechazo ortogonal) |
| Parámetros totales | 125B (según model card, nomenclatura 125B-A6B del modelo base) |
| Parámetros activos | 6B (según nomenclatura A6B del modelo base; no verificado en esta ficha) |
| Longitud de contexto | 256k tokens (262 144 configurado en ejemplo de servicio) |
| Tipos de cuantización | GGUF dinámico MinMax: `UD-IQ4_XS`, `UD-Q4_K_XL`, `UD-IQ3_M`, `UD-IQ2_S`, `UD-Q5_K_M`, `Q8_0`; además NVFP4-DQ8 en formato Basalt |
| Idiomas soportados | inglés (`en`), alemán (`de`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF, safetensors (LoRA), `.basalt` (NVFP4-DQ8), `.prof` y `.gguf` para el vector de control |

## Arquitectura y entrenamiento

Sobre el modelo base `Qwen/Qwen3.8-Flash-Next` (MoE de 125B con 6B activos y ventana de 256k tokens), Blacklight aplica un LoRA de trunk de aproximadamente 578 MiB y un vector de control de rechazo ortogonal denominado "Heretic dualpole" restringido a las capas `L17-42`. La model card indica que los expertos enrutados no se tocan: el adaptador actúa sobre tronco, atención, expertos compartidos, embeddings y pesos de salida, y las cuantizaciones GGUF mantienen esos componentes en alta precisión (`Q8_0`) comprimiendo solo los expertos enrutados del MoE y la tabla de embeddings por capa (PLE). Se incluye además un perfil de enrutamiento de expertos calibrado (`.prof`) para el servidor Basalt.

El entrenamiento se declara realizado íntegramente en una RTX 5090, con datos de ficción humana curada, roleplay multi-turno uno a uno, ficción interactiva con estado y escenas en alemán con forma `du`, buscando eliminar guiones en raya abusivos y texto sintético. La model card afirma que el razonamiento con etiquetas think se mantiene conmutables en cuatro niveles de esfuerzo (`none`, `low`, `medium`, `high`), que el tool calling queda intacto y que el entrenamiento en contexto largo conserva coherencia hasta 256k tokens en historiales de SillyTavern. No se especifica el número de tokens de entrenamiento ni la composición exacta del dataset, y no se menciona RLHF ni DPO.

## Capacidades

- Generación de texto creativo en inglés y alemán, orientada a ficción, narrativa interactiva y roleplay.
- Razonamiento con etiquetas think y nivel de esfuerzo conmutable (`none`, `low`, `medium`, `high`).
- Tool calling / function calling heredado del modelo base y preservado tras el ajuste.
- Contexto largo de hasta 256k tokens, para mantener coherentes historiales extensos de conversación.
- Capacidades multimodales de entrada imagen-texto (el tag de pipeline es `image-text-to-text` y la variante Basalt incluye visión).
- Control de punto de vista y disciplina de personaje en escenas con múltiples personajes.
- Muestreo con recomendaciones específicas: temperatura 0,80-0,90, top-p 0,95, top-k 40, min-p 0,05, presence penalty 0,10-0,15 y repetition penalty 1,03 con `penalty_last_n = 128`.

## Casos de uso

- **Roleplay conversacional en SillyTavern**: con hasta 256k tokens de contexto, el modelo sostiene historiales multi-turno y escenas con varios personajes sin perder coherencia; el nivel `low` de esfuerzo de razonamiento está recomendado como valor por defecto para escenas espaciales y multirrol.
- **Ficción interactiva con estado**: su entrenamiento específico en ficción interactiva con estado permite gestionar tramas que dependen de decisiones previas del usuario sin reiniciar el contexto.
- **Escritura creativa asistida en alemán**: el modelo incluye escenas en alemán con forma `du`, útil para proyectos narrativos o de roleplay en ese idioma con un registro natural y no corporativo.
- **Generación de prosa larga**: su disciplina de POV y el control de guiones en raya y frases sintéticas lo hacen adecuado para capítulos o relatos donde se exige una voz narrativa estable.
- **Despliegue local en estación de escritorio con GPU consumer**: con `UD-IQ2_S` sobre Basalt, la model card sitúa el servicio en 150-180 tok/s con 24-32 GB de VRAM y 64 GB de RAM, lo que permite un flujo de generación interactivo sin depender de la nube.
- **Integración con herramientas en pipelines de agente**: al conservar tool calling y razonamiento con etiquetas think, puede usar se convierte en componente de agentes que necesitan además un estilo narrativo consistente en su salida.
- **Investigación sobre adaptación de bajo coste en MoE**: la combinación de LoRA de trunk, vector de control `L17-42` y perfil de enrutamiento `.prof` es una referencia práctica para reproducir ajustes comportamentales sin reentrenar expertos enrutados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- **GPU consumer**: la model card indica 24-32 GB de VRAM con 64-128 GB de RAM para la variante `UD-IQ2_S`, con 150-180 tok/s en Basalt (RTX 5090 citada como máquina de entrenamiento).
- **Perfiles por cuantización**: `UD-IQ4_XS` para equipos de 64-96 GB; `UD-Q4_K_XL` como insignia de 4 bits MinMax; `UD-IQ3_M` para 48 GB de VRAM + 64 GB de RAM; `UD-IQ2_S` para 24-32 GB + 64 GB de RAM; `UD-Q5_K_M` para 128-192 GB; `Q8_0` como referencia.
- **Consejo de ejecución**: derivar a RAM del sistema la tabla PLE (~51 GB) con `-ot "per_layer_token_embd=CPU"` para liberar VRAM para los expertos activos y la caché KV.
- **Opciones de despliegue**: servidor Basalt con `--kv int8 --ple-io direct` y `--expert-profile`; llama.cpp u otro runtime compatible con GGUF (el nombre del repo apunta a GGUF, aunque la librería declarada es `basalt`).
- **Latencia y throughput**: 150-180 tok/s en la configuración Basalt NVFP4-DQ8 descrita; no hipotetizar cifras para los GGUF, que la model card no cuantifica.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Notas |
|---|---|---|---|---|---|
| Blacklight (`Luni/Qwen3.8-Flash-Next-Blacklight-GGUF`) | 125B totales / 6B activos | 256k | Sin benchmarks públicos; 150-180 tok/s en Basalt | Apache 2.0 | Finetune de Qwen3.8-Flash-Next para ficción y roleplay |
| `Qwen/Qwen3.8-Flash-Next` (modelo base) | 125B / 6B activos | 256k | No disponible en esta búsqueda | Apache 2.0 (según la model card del adaptador) | Base multimodal con tool calling y razonamiento; sin ajuste narrativo |
| `Luni/Qwen3.8-Flash-Next-Blacklight-LoRA` | Adaptador (~578 MiB) | Hereda del base | No disponible | Apache 2.0 | Misma receta, pensada para fusionar sobre BF16 o empalmar en packs `.basalt` |
| `Luni/Qwen3.8-Flash-Next-Blacklight-Basalt` | 125B / 6B activos | 256k | 150-180 tok/s | Apache 2.0 | Paquete único NVFP4-DQ8 con visión, MTP, `.prof` y `.gguf` |

No se dispone de benchmarks que permitan comparar cuantitativamente frente a ×otros ajustes comunitarios de Qwen3.8-Flash-Next.

## Limitaciones y advertencias

- **Sin benchmarks publicados**: no hay evaluaciones estándar (MMLU, HumanEval, GSM8K) en la información proporcionada, por lo que el impacto real del adaptador sobre el razonamiento y el código no está medido.
- **Sesgos**: los datos priorizan ficción humana en inglés y alemán, con probable sesgo de registro narrativo y de género literario frente a otros dominios.
- **Alucinación**: no se documenta ningún mecanismo de mitigación específico, y el aviso de riesgo es relevante para uso factual.
- **Idiomas**: solo se declaran inglés y alemán; la cobertura en castellano no está garantizada ni documentada.
- **Restricción de licencia**: Apache 2.0 permite uso comercial, pero el repo de GGUF tiene 0 descargas y 0 likes, lo que indica ausencia de validación comunitaria y de pruebas de terceros.
- **Estado del repo**: con 0 descargas y 0 likes, la ficha debe tratarse como referencia documental; no hay evidencia de estabilidad de inferencia en producción.
- **Funcionamiento de que la cuantización reduzca calidad**: los perfiles `UD-IQ2_S` y `UD-IQ3_M` comprimen los expertos enrutados y la tabla PLE, lo que puede degradar la coherencia en contextos muy largos; la model card recomienda `Q8_0` como referencia.
- **Dependencia de la pila Basalt**: el throughput de 150-180 tok/s solo se ha descrito en el servidor Basalt con NVFP4-DQ8, perfil `.prof` y vector de control `L17-42`; en GGUF con llama.cpp el comportamiento no está documentado.
- **El vector de control de rechazo** permite contenido sin filtrado; debe considerarse en despliegues con requisitos de moderación.
- **Discrepancia de nombres**: el repo de esta ficha es de cuantizaciones GGUF, mientras la model card describe sobre todo el adaptador y el paquete Basalt; los nombres de archivo concretos incluidos en este repo no están detallados en la información disponible.

## Enlaces

- Repo de cuantizaciones GGUF: https://huggingface.co/Luni/Qwen3.8-Flash-Next-Blacklight-GGUF
- LoRA y vector de control: https://huggingface.co/Luni/Qwen3.8-Flash-Next-Blacklight-LoRA
- Paquete Basalt NVFP4-DQ8: Luni/Qwen3.8-Flash-Next-Blacklight-Basalt (referenciado en la model card)
- Modelo fusionado BF16: Luni/Qwen3.8-Flash-Next-Blacklight (referenciado en la model card)
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next

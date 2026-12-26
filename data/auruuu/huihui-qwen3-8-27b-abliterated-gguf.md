# Auruuu/Huihui-Qwen3.8-27B-abliterated-GGUF

## Resumen

Huihui-Qwen3.8-27B-abliterated-GGUF es una version sin censura (abliterada) del modelo Qwen/Qwen3.8-27B, distribuida en cuantizaciones GGUF para su uso en llama.cpp y transformadores. El trabajo lo firma el usuario Auruuu en Hugging Face, a partir de la abliteracion desarrollada por huihui-ai y la tecnica remove-refusals-with-transformers, que elimina los mecanismos de rechazo del modelo base modificando los pesos de determinadas capas sin recurrir a TransformerLens.

El modelo se presenta como un conversacional multimodal de tipo image-text-to-text, con 27B de parametros segun su denominacion, ventana de contexto ampliable mediante RoPE scaling hasta 1.048.576 tokens y soporte de atencion hibrida. Se ofrece una familia muy amplia de variantes cuantizadas orientadas a ejecucion en dispositivos locales: cuantizaciones K-class personalizadas (K_L), series derivadas de Unsloth (UD y UD-DW), GSQ-RCO, Swift, Underdog-Saluki y una serie ternaria de 2 bits (Ternary-Bonsai) que requiere un fork especifico de llama.cpp.

Su relevancia actual radica en que combina un modelo de 27B con contexto de hasta 1M tokens y variantes de muy baja precision pensadas para "on-device", lo que permite explorar inferencia local en GPU de consumo y Apple Silicon, aunque con las advertencias habituales de las tecnicas de abliteracion (perdida de calidad, sesgos y responsabilidad legal del uso). El repositorio ocupa 865,3 GB y la model card no publica resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion hibrida (hybrid-attention), segun etiquetas del repositorio; arquitectura de estado subespacial mencionada, pero no confirmada en detalle |
| Parametros totales | 27B (segun nomenclatura; no verificado en la informacion disponible) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | 1.048.576 tokens segun los parametros de ejecucion (`--yarn-orig-ctx 262144`, `--rope-scale 4`); contexto nativo no confirmado |
| Tipos de cuantizacion | BF16, Q2_K_L, Q3_K_L, Q4_K_L, Q5_K_L, Q6_K_L, Q8_0_L, UD-DW, UD, GSQ-RCO, Swift, Underdog-Saluki y serie ternaria/2-bit (Ternary-Bonsai) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); proyeccion multimodal `mmproj-model-bf16.gguf` |

## Arquitectura y entrenamiento

Segun la informacion disponible, el modelo base Qwen/Qwen3.8-27B emplea atencion hibrida, dispone de componentes de estado (tensores `ssm_out` en las representaciones GGUF) y de proyeccion visual para tareas image-text-to-text. El repositorio etiqueta el modelo como "hybrid-attention", y la model card menciona que ni MTP ni el componente visual han sido modificados durante la abliteracion. No se publican detalles sobre volumen de datos de entrenamiento, composicion del dataset ni uso de RLHF o DPO.

La modificacion realizada es una abliteracion (eliminacion de direcciones de rechazo en los pesos) aplicada de forma iterativa y parcial: en la ultima version, las capas 0 a 16 se mantienen sin ablacionar y las capas 17 a 52 (indexacion 0-based) son las modificadas; en las series derivadas mas recientes, solo se abliteran las capas 22 a 52. Para mejorar la calidad de las cuantizaciones bajas, ciertos tensores objetivo (`token_embd`, `output`, `ffn_down`, `ssm_out`, `attn_output`) se convierten a Q8_0 (variantes K_L) o a BF16 (Q8_0_L), lo que rompe la monotonia habitual de tamano entre niveles de cuantizacion. Las variantes ternarias provienen de prism-ml/Ternary-Bonsai-2-27B-gguf y requieren los kernels de atencion hibrida ternaria del fork PrismML-Eng/llama.cpp.

## Capacidades

- Generacion de texto conversacional multirrol, con soporte de modo de razonamiento mediante etiquetas think, y capacidad de desactivarlo.
- Capacidades multimodales de imagen a texto (pipeline image-text-to-text) mediante el proyector `mmproj` en formato GGUF.
- Procesamiento de contexto muy largo: hasta 1.048.576 tokens con RoPE scaling de tipo YaRN y factor 4 sobre una base de 262.144 tokens.
- Generacion de codigo y matematicas (comportamiento esperado del modelo base, sin datos de benchmarks publicados en esta ficha).
- Soporte de plantillas de conversacion y prompt de rol via `--jinja` en llama-server.
- Ejecucion local en CUDA y Metal segun las etiquetas del repositorio.
- Respuestas sin filtrar por politicas de rechazo del modelo original, al estar abliterado.

## Casos de uso

- Investigacion en seguridad de modelos: evaluar como se comporta un modelo de 27B cuando se eliminan los mecanismos de rechazo, usando las cuantizaciones publicadas y comparandolas con el original, para estudiar la robustez de alineamientos.
- Procesamiento de documentos extensos en local: con ventana configurada de hasta 1M tokens se pueden analizar dossiers, transcripciones o bases de codigo muy grandes sin chunking agresivo, usando BF16 en dos GPU con 96 GB de VRAM o cuantizaciones bajas en un solo equipo.
- Asistencia multimodal privada: analisis de capturas, diagramas o imagenes combinado con instrucciones de texto, desplegado con llama-server `--mmproj` en una estacion de trabajo sin salida a la nube.
- Generacion de codigo en flujos internos: integracion del endpoint de llama-server en un IDE o pipeline de revisión para autocompletado y explicaciones de codigo, aprovechando la plantilla de chat con Jinja.
- Chat de larga duracion sin estado en servidor externo: atencion de conversaciones multirrol con memoria de contexto larga en entornos con requisitos de privacidad, empleando cuantizaciones Q4_K_L o UD-DW en una GPU de consumo alta.
- Experimentacion con inferencia ultra-baja precision: pruebas de calidad y latencia con la serie Ternary-Bonsai (2 bits) en el fork de PrismML para evaluar despliegues en dispositivos con memoria muy limitada.
- Redaccion sin restricciones de filtro editorial: usos creativos o de ficcion que requieran contenido que el modelo base rechazaria, asumiendo la responsabilidad legal del operador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- BF16 con contexto completo de 1M: la model card indica 2x RTX 6000 Pro (96 GB de VRAM en total) como configuracion de referencia, con `-ngl 99`, flash attention activada y cache K/V en BF16.
- Cuantizaciones bajas (Q2_K_L, Q3_K_L, Q4_K_L, UD-DW): permiten ejecucion en GPU de consumo con 24 GB (RTX 4090, RTX 3090) o en Apple Silicon con Metal, aunque el tamano exacto de cada archivo no esta disponible y la conversion especial a Q8_0/BF16 de ciertos tensores puede hacer que Q2_K_L pese mas que Q3_K y Q4_K.
- Serie ternaria 2-bit (Ternary-Bonsai): orientada a inferencia on-device, pero exige el fork PrismML-Eng/llama.cpp; no funciona con llama.cpp estandar.
- Opciones de despliegue: llama-server (llama.cpp) con flags especificos (`--rope-scaling yarn`, `--rope-scale 4`, `--yarn-orig-ctx 262144`, `--override-kv qwen2.context_length=int:1048576`, `--cache-type-k/-v bf16`, `-b 4096`, `-ub 1024`, `--jinja`), y compatibilidad de endpoints; no se documentan resultados con vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Huihui-Qwen3.8-27B-abliterated-GGUF | 27B (no verificado) | hasta 1.048.576 con YaRN | apache-2.0 | GGUF | Abliterado, multimodal, multiples series de cuantizacion |
| Qwen/Qwen3.8-27B | 27B (no verificado) | no disponible | apache-2.0 (segun repositorio) | pesos originales | Modelo base, con filtros de rechazo |
| unsloth/Qwen3.8-27B-GGUF | 27B (no verificado) | no disponible | no disponible | GGUF (UD, UD-IQ1_S a BF16) | Cuantizaciones de referencia de Unsloth, sin abliterar |
| prism-ml/Ternary-Bonsai-2-27B-gguf | 27B (no verificado) | no disponible | no disponible | GGUF ternario 2-bit | Requiere fork de llama.cpp con kernels ternarios |

No se dispone de datos de rendimiento comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteracion es una tecnica cruda y de prueba de concepto; elimina rechazos pero no garantiza comportamientos seguros y puede degradar el rendimiento general del modelo.
- Las series mas recientes (UD, UD-DW, GSQ-RCO, Swift, Underdog-Saluki, Ternary) solo abliteran capas 22 a 52 o 17 a 52, dejando el resto intacto, por lo que el comportamiento puede ser inconsistente y la model card advierte de posibles "disclaimer warnings".
- Riesgo de alucinacion y de respuestas daninas mayor que en el modelo base, sin evaluacion publicada en la informacion disponible.
- La licencia apache-2.0 se indica en el repositorio, pero el modelo base y las variantes derivadas provienen de terceros con sus propias condiciones; se recomienda revisar la licencia de cada origen antes de uso comercial.
- El tamano del repositorio (865,3 GB) y las cuantizaciones modificadas (K_L, Q8_0_L) requieren planificar almacenamiento y no siguen la relacion habitual de tamanos entre niveles.
- La serie ternaria no funciona en llama.cpp estandar: necesita el fork PrismML-Eng/llama.cpp.
- El campo de idiomas no esta publicado; el soporte multilingue no se puede confirmar.
- No hay benchmarks ni datos de latencia o throughput publicados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Auruuu/Huihui-Qwen3.8-27B-abliterated-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio de abliteracion de referencia: https://github.com/Sumandora/remove-refusals-with-transformers
- Origen de cuantizaciones UD: https://huggingface.co/unsloth/Qwen3.8-27B-GGUF
- Origen GSQ-RCO: https://huggingface.co/ISTA-DASLab/Qwen3.8-27B-GSQ-RCO-GGUF
- Origen serie Swift: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-27B-GSQ-RCO-GGUF
- Origen Underdog-Saluki: https://huggingface.co/ConwayResearch/Underdog-Saluki-27B-1.0
- Origen serie ternaria: https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf
- Fork de llama.cpp para kernels ternarios: https://github.com/PrismML-Eng/llama.cpp
- Directorio patch-unsloth (referencia en la model card): https://huggingface.co/huihui-ai/Huihui-Qwen3.8-27B-abliterated-GGUF/tree/main/patch-unsloth
- Repositorio huihui-ai de referencia (mencionado en la model card): https://huggingface.co/huihui-ai/Huihui-Qwen3.8-27B-abliterated-GGUF

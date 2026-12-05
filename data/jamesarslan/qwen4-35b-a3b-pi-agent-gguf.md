# jamesarslan/Qwen4-35B-A3B-Pi-Agent-GGUF

## Resumen

Qwen4-35B-A3B-Pi-Agent-GGUF es una compilacion de cuantizaciones GGUF del modelo Qwen4-35B-A3B-Pi-Agent, un ajuste fino (LoRA) sobre el modelo base Qwen/Qwen4-35B-A3B de Alibaba. Lo publica el usuario independiente jamesarslan y esta orientado especificamente a tareas de agente de codigo: tool calling, razonamiento multi-paso y flujos de trabajo tipo SWE-agent. La particularidad tecnica del repositorio no es el modelo en si, sino el metodo de cuantizacion: un esquema de imatrix dinamica de Unsloth que preserva las capas densas modificadas por el LoRA en precision Q8_0 mientras comprime el resto, evitando la perdida de calidad que el autor observo con una cuantizacion Q4_K_M estandar.

El modelo base es un transformer MoE hibrido con atencion densa, atencion lineal/SSM y 256 expertos enrutados, ademas de una tabla Engram de 20B parametros (`per_layer_token_embd`) que se puede mantener en RAM de sistema mediante `-ot per_layer_token_embd=CPU`. Incorpora decodificacion especulativa MTP de profundidad 2 y soporte de vision a traves de un proyector `mmproj-BF16.gguf` separado.

Es relevante ahora porque demuestra que es posible desplegar un modelo de agente de codigo de gran tamano en hardware de consumo (desde 16-20 GB de VRAM en la variante UD-IQ3_XXS) sin renunciar a las capacidades del ajuste fino, y porque documenta de forma cuantitativa el impacto de las decisiones de cuantizacion sobre benchmarks de tool calling y generacion de codigo. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido (atencion densa + atencion lineal/SSM + 256 expertos enrutados + capa MTP) |
| Parametros totales | 56.376.690.560 (dato de safetensors del modelo base) |
| Parametros activos | aproximadamente 3B (denominacion A3B); no se detalla el desglose exacto |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | UD-IQ3_XXS, UD-IQ4_XS, UD-Q4_K_XL, UD-Q5_K_XL, Q6_K, Q8_0 (mas proyector de vision mmproj-BF16) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base y el LoRA estan en safetensors/PEFT |
| Tamano del repo | 493.2 GB |
| Vocabulario / tokenizer | BPE de Qwen4 con 247.587 entradas y plantilla Jinja oficial |
| Tabla Engram | 20B parametros (`per_layer_token_embd`), 11,52 GB en Q4_0 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B combina capas de atencion densa con capas de atencion lineal/SSM (tensores `attn_qkv_gate`, `ssm_out`, `ssm_beta_alpha`) y un MLP de expertos compartidos (`ffn_*_shexp`) junto a 256 expertos enrutados. Sobre esa base, el ajuste fino Pi-Agent modifica unicamente los aproximadamente 2,2B parametros densos de atencion, atencion lineal/SSM y MLP de expertos compartidos, dejando intactos los 256 expertos enrutados y la tabla Engram de 20B. Incluye una capa MTP (multi-token prediction) que habilita decodificacion especulativa de profundidad 2.

El repositorio GGUF aplica una "cuantizacion dinamica preservadora de LoRA": con llama.cpp b12992 y una imatrix de Unsloth de 93 fragmentos, mantiene las capas densas modificadas por el LoRA y las hiperconexiones en Q8_0 sin perdida (con un coste de aproximadamente +1 GB), deja `output.weight` en Q6_K y cuantiza el resto de forma agresiva. El autor documenta que una cuantizacion Q4_K_M estandar provocaba caidas de -10,0% en BFCL-Pi15 (90% a 80%) y -1,2% en HumanEval (92,1% a 90,9%), y que el esquema preservador recupera esos valores. Los pesos se entregan ya fusionados en FP32/BF16, sin necesidad de cargar LoRA en tiempo de ejecucion. No se detalla en la informacion disponible el volumen de tokens de entrenamiento ni la composicion exacta del dataset del ajuste fino.

## Capacidades

- Generacion de texto y razonamiento general en ingles.
- Generacion de codigo con resultados altos en HumanEval y MBPP-Sanitized segun el autor.
- Tool calling y function calling, con soporte de esquemas de herramientas (BFCL).
- Razonamiento matematico (GSM8K, MATH-500).
- Flujos de agente multi-paso orientados a tareas de ingenieria de software (SWE-agent).
- Capacidades multimodales de vision mediante el proyector `mmproj-BF16.gguf` (0,90 GB).
- Decodificacion especulativa MTP de profundidad 2 para acelerar la inferencia.
- Compatibilidad con plantilla de chat Jinja oficial de Qwen4 y tokenizer BPE exacto.
- Integracion directa en llama.cpp (b12992+), Pi 1.5.2, LM Studio, Ollama y KoboldCpp.

## Casos de uso

- Agente de codigo autonomo en local: el modelo puede ejecutar bucles de edicion de ficheros, ejecucion de tests y correccion de errores gracias a su soporte de tool calling y a los resultados declarados en BFCL (90% en BFCL-Pi15). Adecuado para entornos de desarrollo sin conexion a la nube.
- Asistente de refactorizacion en IDE: con la variante UD-IQ4_XS (aproximadamente 20,4 GB de VRAM) cabe en una RTX 3090 o 4090 y permite integrarse en extensiones de editor mediante llama.cpp como backend.
- Automatizacion de generacion de tests: el alto resultado en HumanEval (92,7% pass@1 en UD-Q4_K_XL) lo hace util para producir funciones y pruebas unitarias en pipelines de CI/CD.
- Analisis de documentacion tecnica con imagenes: la variante con proyector de vision permite procesar diagramas de arquitectura o capturas de pantalla junto al texto, util para soporte tecnico y onboarding.
- Resolucion de problemas matematicos y verificacion numerica: el 99% declarado en GSM8K y el 85% en MATH-500 (UD-IQ3_XXS) lo hacen apto para asistentes de calculo y validacion de formulas.
- Despliegue en estaciones de trabajo con GPU de consumo: la variante UD-IQ3_XXS (aproximadamente 15,6 GB de VRAM mas 11,5 GB de RAM) permite ejecutar el modelo en una RTX 4070 Ti Super o en Apple Silicon de 24-32 GB, habilitando prototipado de agentes sin infraestructura de servidor.
- Servicio de atencion a desarrolladores: con tool calling y contexto de conversacion, puede gestionar consultas tecnicas multi-turno integrado en un backend de llama.cpp u Ollama.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados de forma independiente):

| Benchmark | Cuantizacion | Metrica | Valor |
|---|---|---|---|
| HumanEval | UD-Q4_K_XL | pass@1 | 92,7 |
| GSM8K | UD-Q4_K_XL | accuracy | 99,0 |
| MBPP-Sanitized | UD-Q4_K_XL | pass@1 | 92,0 |
| Combined Agentic Tools | UD-IQ4_XS | accuracy | 88,0 |
| BFCL-Pi15 | UD-IQ4_XS | accuracy | 90,0 |
| MATH-500 | UD-IQ3_XXS | accuracy | 85,0 |

El autor indica que la suite de evaluacion consta de 514 problemas publicos y se ejecuto sin LoRA en tiempo de ejecucion (Zero Runtime LoRA). No se han publicado resultados de benchmarks verificados de forma independiente en la informacion disponible.

## Requisitos de hardware

- UD-IQ3_XXS: 27,15 GB en disco; aproximadamente 15,6 GB de VRAM mas 11,5 GB de RAM. Recomendado para RTX 4070 Ti Super / 5070 Ti (16-20 GB) o Apple Silicon de 24-32 GB.
- UD-IQ4_XS: 31,93 GB en disco; aproximadamente 20,4 GB de VRAM mas 11,5 GB de RAM. Recomendado para RTX 3090 / 4090 (24 GB) o Apple Silicon de 36 GB.
- UD-Q4_K_XL: 35,71 GB en disco; aproximadamente 24,2 GB de VRAM mas 11,5 GB de RAM. Recomendado para RTX 5090 (32 GB) o Apple Silicon de 48 GB.
- UD-Q5_K_XL: 38,39 GB en disco; aproximadamente 26,9 GB de VRAM mas 11,5 GB de RAM. Recomendado para 32 GB de VRAM con contexto ajustado, Apple Silicon de 48 GB o A6000.
- Q6_K: 41,25 GB en disco; aproximadamente 29,7 GB de VRAM mas 11,5 GB de RAM. Recomendado para 48-64 GB de memoria unificada o dos GPU de 24 GB.
- Q8_0: 59,99 GB en disco (dos fragmentos); aproximadamente 38,5 GB de VRAM mas 21,5 GB de RAM. Recomendado para 64-96 GB de memoria unificada, A100-80GB o H100.
- Proyector de vision mmproj-BF16.gguf: 0,90 GB adicionales.
- Opciones de despliegue: llama.cpp (b12992+), Pi 1.5.2, LM Studio, Ollama y KoboldCpp. La tabla Engram se puede derivar a CPU con `-ot per_layer_token_embd=CPU`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Pi-Agent-GGUF | 56,4B totales / aprox. 3B activos | no disponible | Agente de codigo y tool calling | Apache 2.0 | GGUF en Hugging Face |
| Qwen4-35B-A3B (base) | 56,4B totales / aprox. 3B activos | no disponible | Generacion de texto general | Apache 2.0 (segun modelo base) | Safetensors en Hugging Face |
| Qwen4-35B-A3B-Pi-Agent-LoRA | 56,4B totales / aprox. 3B activos | no disponible | Agente de codigo (adaptador LoRA) | Apache 2.0 | LoRA F16 de 44,4 MB y pesos PEFT |

No se dispone de datos de benchmarks comparativos verificados entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Los resultados de benchmarks estan declarados por el autor y marcados como no verificados; deben tratarse con cautela hasta disponer de evaluacion independiente.
- El modelo esta entrenado y etiquetado unicamente para ingles; el rendimiento en castellano u otros idiomas no esta documentado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la ficha, lo que limita la evidencia de uso en produccion por terceros.
- La longitud de contexto no se especifica en la informacion disponible.
- El ajuste fino modifica solo los parametros densos; las capacidades dependen en gran medida del modelo base Qwen4-35B-A3B.
- El esquema de cuantizacion preservador de LoRA requiere llama.cpp b12992 o superior; versiones anteriores pueden no cargar correctamente los pesos.
- El tamano del repositorio (493,2 GB) implica descargas muy grandes si se quieren todas las variantes; conviene descargar solo el fichero GGUF necesario.
- Riesgo de alucinacion inherente a los modelos de lenguaje, no cuantificado en la model card.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base Qwen4-35B-A3B para uso comercial.
- La tabla Engram de 20B requiere 11,5 GB adicionales de RAM de sistema si se deriva a CPU.

## Enlaces

- Repositorio GGUF: https://huggingface.co/jamesarslan/Qwen4-35B-A3B-Pi-Agent-GGUF
- Repositorio LoRA y pesos PEFT: https://huggingface.co/jamesarslan/Qwen4-35B-A3B-Pi-Agent-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B

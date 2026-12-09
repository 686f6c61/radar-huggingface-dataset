# master-is-six/Qwen3.5-9B-Uncensored-GGUF

## Resumen

Qwen3.5-9B-Uncensored-GGUF es la distribucion cuantizada en formato GGUF del modelo Qwen3.5-9B-Uncensored, un derivado "abliterated" (sin censura) del Qwen3.5-9B de Alibaba Qwen. Lo publica el usuario independiente master-is-six y esta pensado para inferencia local en llama.cpp, LM Studio y Ollama. El pipeline declarado es image-text-to-text, es decir, el modelo conserva capacidad multimodal de vision mediante un proyector separado (mmproj-F16.gguf).

El modelo base tiene 8.953.803.264 parametros (aproximadamente 9B) y arquitectura Qwen3.5, que segun la model card incorpora componentes SSM (se observan tensores ssm_out, ssm_beta_alpha en la receta de cuantizacion), lo que apunta a una arquitectura hibrida transformer-SSM. La licencia declarada es Apache-2.0. El repositorio ocupa 40,4 GB e incluye seis niveles de cuantizacion calibrados con imatrix, mas el proyector de vision.

El valor diferencial que reclama el autor es la cuantizacion "Optimal-Quant-DP" (DP-5GB), resuelta mediante programacion dinamica tipo multiple-choice knapsack, que con 4,819 GiB obtiene una perplejidad en WikiText-2 de 7,3445, inferior a la de Q4_K_M (7,3652) pese a ocupar 484 MiB menos. Es relevante para quien quiera ejecutar un VLM de 9B sin censura en GPU de consumo de 6-8 GB de VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (hibrida, con componentes SSM; transformer con atencion y capas SSM) |
| Parametros totales | 8.953.803.264 (aproximadamente 9B) |
| Parametros activos | no disponible (no se declara MoE) |
| Longitud de contexto | 32.768 tokens (valor usado en el ejemplo de llama-server con -c 32768) |
| Tipos de cuantizacion | DP-5GB (Optimal-Quant-DP), Q4_K_M, IQ4_XS, Q5_K_M, Q6_K, Q8_0, mas proyector de vision mmproj-F16 |
| Idiomas soportados | en, zh, ja |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); proyector de vision GGUF F16 |

## Arquitectura y entrenamiento

El modelo base es Qwen3.5-9B, y la receta de cuantizacion revela tensores propios de una arquitectura hibrida: ademas de las proyecciones de atencion (attn_q, attn_k, attn_v, attn_output, attn_qkv_gate) aparecen ssm_out y ssm_beta_alpha, lo que indica capas de espacio de estados (SSM) combinadas con atencion clasica. El modelo incorpora un proyector de vision nativo (mmproj-F16.gguf, 876 MiB) que habilita la entrada de imagenes, coherente con el pipeline image-text-to-text.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en la model card proporcionada. El termino "abliterated" y "uncensored" sugiere que el autor aplico una tecnica de ablacion de direcciones de rechazo sobre el modelo base para reducir las negativas, pero no se detalla el procedimiento. La innovacion tecnica documentada es la cuantizacion Optimal-Quant-DP: una asignacion por capas resuelta con programacion dinamica que asigna Q5_K a proyecciones de alta sensibilidad (output, atenciones, ssm), Q4_K a token_embd y ffn_down, IQ4_XS a ffn_up y Q3_K a ffn_gate, optimizando el equilibrio tamano-perplejidad.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento y respuesta a instrucciones (modelo instructivo derivado de Qwen3.5).
- Comprension de imagenes y capturas de pantalla (image-text-to-text) mediante el proyector mmproj-F16.
- Capacidades multilingues en ingles, chino y japones.
- Soporte de tool calling y function calling (el autor cita ToolCall 100% en un modelo de la misma familia; no verificado para esta variante concreta).
- Uso como agente con razonamiento multi-paso (declarado en la familia, no verificado aqui).
- Modo sin censura (abliterated): menor tendencia al rechazo de peticiones.
- Compatibilidad con endpoints y servidores tipo OpenAI a traves de llama-server.

## Casos de uso

- Asistente conversacional local sin conexion: el modelo puede gestionar dialogos multi-turno con hasta 32.768 tokens de contexto en una GPU de consumo de 8 GB usando Q4_K_M, sin enviar datos a la nube.
- Analisis de capturas de pantalla e interfaces: con el proyector mmproj-F16 puede describir o interpretar imagenes de UI, util para pruebas de accesibilidad o documentacion automatica de pantallas.
- Procesamiento de documentos con imagenes: extraccion de informacion de graficos o tablas escaneadas combinando vision y generacion de texto en un unico modelo de 9B.
- Prototipado de agentes con tool calling: integrado en llama-server con API compatible con OpenAI, sirve para orquestar llamadas a funciones en entornos de desarrollo locales.
- Generacion de codigo asistida en local: al ser un modelo Qwen3.5, hereda competencia en codigo; util en entornos sin acceso a APIs externas por requisitos de privacidad.
- Investigacion sobre alineacion y censura: la variante abliterated permite estudiar el comportamiento del modelo base frente a contenido restringido comparando respuestas.
- Despliegue en dispositivos con VRAM limitada: la cuantizacion DP-5GB (4,819 GiB) permite ejecutar el modelo en GPU de 6 GB manteniendo perplejidad inferior a Q4_K_M.

## Benchmarks y rendimiento

| Metrica | DP-5GB | Q4_K_M | IQ4_XS |
|---|---|---|---|
| Tamano exacto | 4,819 GiB | 5,291 GiB | 4,898 GiB |
| Perplejidad WikiText-2 (32x512) | 7,3445 ± 0,2118 | 7,3652 ± 0,2134 | 7,4215 ± 0,2158 |

Los datos de perplejidad son los unicos benchmarks publicados en la informacion disponible para esta variante. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la informacion disponible. Las cifras de ScreenSpot-v2 (94,42% o 94,67%) y ToolCall 100% que aparecen en la model card corresponden a otros modelos de la suite del autor (Jumping-Omni y Omni-Agent), no a esta variante, por lo que no se atribuyen aqui.

## Requisitos de hardware

- VRAM estimada: DP-5GB aproximadamente 6 GB; Q4_K_M aproximadamente 8 GB; Q8_0 aproximadamente 12 GB o mas.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080, RTX 4090; en datacenter, A100 o H100 para mayor contexto y throughput.
- Cabe en GPU de consumo: si, desde 6 GB con DP-5GB y desde 8 GB con Q4_K_M.
- Opciones de despliegue: llama.cpp (llama-server), Ollama (ollama run hf.co/...), LM Studio, y cualquier runtime compatible con GGUF.
- Al cargar vision, sumar los 876 MiB del proyector mmproj-F16 al presupuesto de VRAM.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3.5-9B-Uncensored-GGUF (este) | 9B | 32.768 | Apache-2.0 | GGUF con vision y 6 niveles de cuantizacion |
| Qwen/Qwen3.5-9B (base) | 9B | no disponible | Apache-2.0 | Modelo original con alineacion estandar, sin ablacion |
| Omni-Agent-Qwen3.5-9B-Uncensored-GGUF (misma suite) | 9B | no disponible | Apache-2.0 | Variante orientada a agentes web/GUI y prompt, con proyector de vision |
| Jumping-Omni-Qwen3.5-9B-Uncensored-GGUF (misma suite) | 9B | no disponible | Apache-2.0 | Variante "Super Big Cup+" con MTP nativo y ScreenSpot-v2 94,42% |

No se dispone de datos de rendimiento comparativo frente a modelos de otros autores (por ejemplo, Llama o Mistral de tamano similar) en la informacion proporcionada.

## Limitaciones y advertencias

- Al ser una variante abliterated, la reduccion de rechazos puede aumentar la probabilidad de generar contenido danino, sesgado o inexacto; requiere filtros y supervision en produccion.
- Riesgo de alucinacion inherente a modelos de 9B; no debe usarse como fuente de verdad sin verificacion.
- La model card no documenta el dataset de entrenamiento ni el proceso de ablacion, lo que limita la reproducibilidad y la evaluacion de sesgos.
- Idiomas soportados declarados: en, zh, ja; el rendimiento en castellano no esta verificado y puede ser inferior.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias sobre el contenido generado ni sobre las implicaciones legales del modo sin censura.
- El contexto maximo verificado en los ejemplos es 32.768 tokens; no se confirma un limite superior.
- No cargar los archivos *.imatrix.gguf como modelo; son datos de calibracion.
- Para tareas de vision es imprescindible adjuntar el proyector mmproj-F16; sin el, las imagenes no se procesan.

## Enlaces

- Hugging Face: https://huggingface.co/master-is-six/Qwen3.5-9B-Uncensored-GGUF
- Modelo base no cuantizado: https://huggingface.co/master-is-six/Qwen3.5-9B-Uncensored
- Modelo original: https://huggingface.co/Qwen/Qwen3.5-9B
- Variante Jumping-Omni: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.5-9B-Uncensored-GGUF
- Variante Omni-Agent: https://huggingface.co/master-is-six/Omni-Agent-Qwen3.5-9B-Uncensored-GGUF
- Galeria de demos web: https://huggingface.co/spaces/master-is-six/Web-Qwen4-Live-Gallery

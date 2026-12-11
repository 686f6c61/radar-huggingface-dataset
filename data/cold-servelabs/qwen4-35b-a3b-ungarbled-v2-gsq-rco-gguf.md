# Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-v2-GSQ-RCO-GGUF

## Resumen
Qwen4-35B-A3B-Ungarbled-v2-GSQ-RCO-GGUF es una distribucion cuantizada en formato GGUF del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el laboratorio independiente Cold-Serve Labs. El modelo parte de la arquitectura Qwen4 de tipo Mixture of Experts (MoE, etiquetada como "A3B", con aproximadamente 3 mil millones de parametros activos por token) y anade dos LoRA de correccion multilingue fusionadas de forma exacta sobre la cuantizacion GSQ-RCO de ISTA-DASLab: una para japones, aleman, frances y polaco (Ungarbled-v1) y otra de correccion del aleman (German-Fix). El resultado es un GGUF con decodificacion especulativa MTP integrada y sin sobrecarga de `--lora` en tiempo de ejecucion.

El objetivo del modelo es corregir las "fugas" multilingues del Qwen4 original, es decir, la aparicion de caracteres chinos, hangul u otros scripts no latinos dentro de respuestas en aleman, frances, japones o polaco. Segun la model card, las fugas en modo Thinking-HIGH bajan del 64,0 % al 9,1 % y en Thinking-OFF del 60,8 % al 15,2 %, con cero fugas entre scripts CJK y hangul. Todo ello manteniendo sin regresion estadisticamente significativa HumanEval, GSM8K, IFEval y la generacion creativa HTML/Three.js.

La relevancia actual reside en que ofrece una via practica para desplegar un modelo MoE multilingue de gran tamano en hardware de consumo o en una sola GPU profesional, con cuantizaciones de 16,7 a 17,6 GiB de VRAM estimada y licencia Apache-2.0. Es una ficha orientada a desarrolladores que necesitan inferencia local multilingue fiable en aleman, frances, japones y polaco sin renunciar a las capacidades del Qwen4 base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) Qwen4, con atencion hibrida Gated DeltaNet/SSM, hyper-connections, indexer y cabeza MTP de decodificacion especulativa |
| Parametros totales | 20.480.458.752 (~20,5 mil millones, dato de safetensors) |
| Parametros activos | ~3 mil millones (denominacion A3B; valor exacto no disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GSQ-RCO en Q2_K_XL, IQ3_XXS (recomendada) e IQ3_S; existen GGUFs estandar UD-Q4_K_XL, UD-Q6_K y Q8_0 en un repo hermano |
| Idiomas soportados | aleman (de), frances (fr), japones (ja), polaco (pl), neerlandes (nl), ingles (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (dos shards por cuantizacion), con pesos fusionados en F16 y `lm_head` en F32 |

## Arquitectura y entrenamiento
El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con atencion hibrida que combina atencion completa con capas Gated DeltaNet (SSM), hyper-connections, un indexer y una cabeza MTP (multi-token prediction) para decodificacion especulativa. La cuantizacion GSQ-RCO de ISTA-DASLab aplica precision mixta y mantiene los 256 expertos enrutados por capa, el `token_embd` en BF16 y la capa MTP `blk.40` sin tocar. Sobre esa base, Cold-Serve Labs fusiona dos LoRA mediante concatenacion de bloques de bajo rango exacta en CPU (error de truncamiento de rango 0.000000): la Ungarbled-v1 (JP/DE/FR/PL) y la German-Fix-LoRA de Max77788990, ambas a escala 1.0.

La fusion afecta solo a 251 tensores adaptados (311 modulos PEFT: 250 proyecciones no experto del cuerpo, incluidas atencion completa, `attn_qkv_gate`, `ssm_out`, `ssm_beta_alpha` de Gated DeltaNet y `shared_expert`, mas `output.weight`/`lm_head`). Los 660 tensores intactos del shard 1 se verifican por SHA-256 como bit-identicos al upstream ISTA-DASLab. No se documenta en la informacion disponible el numero de tokens de entrenamiento de las LoRA ni la composicion exacta de sus datasets, ni si hubo RLHF o DPO. La innovacion principal es la fusion exacta de LoRA sin perdida de rango y la preservacion bit-exacta de los tensores cuantizados, con MTP integrado y cero sobrecarga de `--lora` en runtime.

## Capacidades
- Generacion de texto multilingue en aleman, frances, japones, polaco, neerlandes, ingles y chino, con correccion especifica de fugas de script en los cuatro primeros idiomas.
- Razonamiento en dos modos: Thinking-HIGH y Thinking-OFF, con metricas de fuga reportadas para ambos.
- Generacion de codigo: HumanEval reportado como 164/164 sin regresion estadisticamente significativa.
- Razonamiento matematico: GSM8K con n=100 y empate exacto al 94,0 %.
- Seguimiento de instrucciones: IFEval con n=200 sin regresion significativa.
- Generacion creativa de HTML y Three.js sin regresion reportada.
- Decodificacion especulativa MTP integrada en el propio GGUF.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponible en la informacion proporcionada.

## Casos de uso
- Atencion al cliente en aleman, frances o polaco: el modelo corrige las fugas de caracteres CJK que el Qwen4 base produce en estos idiomas, lo que reduce respuestas con caracteres corruptos en produccion; requiere fijar `presence_penalty=0.0` para evitar que el preset por defecto (1.5) empuje la probabilidad hacia palabras en ingles o caracteres chinos.
- Generacion de codigo en pipelines de CI/CD: con HumanEval 164/164 sin regresion y formato GGUF compatible con llama.cpp, puede integrarse como generador de parches o tests en un runner con GPU de 24 GB usando IQ3_XXS.
- Razonamiento matematico asistido en entornos educativos o de analisis: GSM8K al 94,0 % en Thinking-HIGH permite resolver problemas aritmeticos de varios pasos en local sin depender de API externa.
- Traduccion y redaccion tecnica JP-DE-FR-PL: las LoRA de correccion estan entrenadas especificamente para estos idiomas, por lo que es adecuado para localizacion de documentacion donde la fidelidad de script es critica.
- Despliegue en estacion de trabajo con una sola GPU: con VRAM estimada de 16,7 GiB en IQ3_XXS (token_embd en CPU) cabe en una RTX 4090 de 24 GB, permitiendo inferencia privada de un MoE de 20,5 mil millones de parametros.
- Generacion creativa de interfaces web: la model card reporta ausencia de regresion en HTML/Three.js, por lo que sirve para prototipado de demos interactivas generadas por el modelo.
- Evaluacion comparativa de cuantizaciones: al publicar tres cuantizaciones GSQ-RCO con checksums SHA-256 y metricas de retencion (`proj_kept`, `cos_delta`), es util para estudiar el impacto de la precision mixta en modelos MoE multilingues.

## Benchmarks y rendimiento
Los datos disponibles son metricas internas de la model card, no benchmarks publicos estandar completos.

| Metrica | Resultado reportado |
|---|---|
| Fugas multilingues Thinking-HIGH (DE/FR/JA/PL) | 64,0 % -> 9,1 % (0,0 % fugas cruzadas CJK/Hangul) |
| Fugas multilingues Thinking-OFF | 60,8 % -> 15,2 % (0/125 fugas cruzadas) |
| HumanEval | 164/164 sin regresion estadisticamente significativa |
| GSM8K (n=100) | 94,0 % exacto, empate |
| IFEval (n=200) | sin regresion estadisticamente significativa |
| Retencion `proj_kept` (251 tensores) | min 0,9992 / media 1,0000 |
| `cos_delta` | min 0,9945 / media 0,9985 |
| `lm_head` `proj_kept` | 1,0000 |

No se han publicado resultados de benchmarks estandar adicionales (MMLU, etc.) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada en inferencia (con `token_embd` en CPU): ~15,7 GiB para GSQ-RCO-Q2_K_XL, ~16,7 GiB para GSQ-RCO-IQ3_XXS (recomendada) y ~17,6 GiB para GSQ-RCO-IQ3_S.
- GPU recomendadas: RTX 4090 (24 GB) para las tres cuantizaciones; A100 40/80 GB y H100 para mayor contexto o mayor paralelismo; RTX 3090 (24 GB) tambien suficiente en IQ3_XXS.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090 y tarjetas con 24 GB o mas; en tarjetas de 16 GB es ajustado y depende de la longitud de contexto y del offload.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y clientes compatibles con OpenAI; el repo hermano ofrece GGUFs estandar Q4-Q8 y una LoRA GGUF de runtime de 153,25 MiB compatible con vLLM.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-v2-GSQ-RCO-GGUF | ~20,5 B totales / ~3 B activos | no disponible | Apache-2.0 | GGUF (Q2_K_XL, IQ3_XXS, IQ3_S) | Correccion multilingue JP/DE/FR/PL, MTP integrado |
| Qwen/Qwen4-35B-A3B (base) | ~20,5 B totales / ~3 B activos | no disponible | Apache-2.0 | safetensors y derivados | Modelo original sin correccion de fugas |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | ~20,5 B totales / ~3 B activos | no disponible | Apache-2.0 | GGUF GSQ-RCO | Cuantizacion de precision mixta sin LoRA de correccion |
| Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-v2-JP-DE-FR-PL-GGUF | ~20,5 B totales / ~3 B activos | no disponible | Apache-2.0 | GGUF estandar (UD-Q4_K_XL, UD-Q6_K, Q8_0) | Misma correccion en cuantizaciones estandar |

## Limitaciones y advertencias
- Requiere `presence_penalty=0.0`; el preset por defecto de Qwen4 (1.5) penaliza tokens gramaticales nativos y kanji, favoreciendo palabras en ingles o caracteres chinos.
- Aunque las fugas bajan al 9,1 % (Thinking-HIGH) y 15,2 % (Thinking-OFF), no se eliminan por completo; quedan casos residuales en produccion.
- Riesgo de alucinacion: no se documenta en la informacion disponible, pero es inherente a los modelos generativos de este tamano.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- La longitud de contexto no se especifica; planificar el despliegue sin asumir ventanas largas.
- Las cuantizaciones GSQ-RCO Q2/IQ3 son agresivas; para tareas sensibles a precision conviene usar los GGUFs estandar Q4-Q8 del repo hermano.
- El modelo depende de componentes upstream (Qwen4 base, GSQ-RCO de ISTA-DASLab y LoRA de terceros); cualquier cambio de licencia upstream afecta al uso comercial, aunque las licencias declaradas son Apache-2.0.
- La fusion de LoRA se verifica bit-exacta solo para los 660 tensores intactos; los 251 tensores fusionados dependen de la fidelidad de la concatenacion de rango.
- No hay datos publicados de tool calling, agentes, vision ni audio; no asumir estas capacidades.

## Enlaces
- Hugging Face: https://huggingface.co/Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-v2-GSQ-RCO-GGUF
- Repo hermano con GGUFs estandar: https://huggingface.co/Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-v2-JP-DE-FR-PL-GGUF
- LoRA PEFT / GGUF de runtime: https://huggingface.co/Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-v2-JP-DE-FR-PL-LoRA
- Modelo base Qwen4: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizacion GSQ-RCO de ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- LoRA Ungarbled-v1: https://huggingface.co/Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-v1-JP-DE-FR-PL-LoRA
- German-Fix-LoRA: https://huggingface.co/Max77788990/Qwen4-35B-A3B-German-Fix-LoRA
- Investigacion de Cold-Serve Labs: https://coldservelabs.com/research
- Web del laboratorio: https://coldservelabs.com
- GitHub: https://github.com/Cold-Serve-Labs
- X: https://x.com/Coldservelabs
- Ko-fi: https://ko-fi.com/coldservelabs
- Papers referenciados en tags: arxiv:2604.18556, arxiv:2605.00649

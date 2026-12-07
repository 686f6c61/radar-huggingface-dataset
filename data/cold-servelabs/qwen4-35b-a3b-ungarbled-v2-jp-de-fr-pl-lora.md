# Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-v2-JP-DE-FR-PL-LoRA

## Resumen

Qwen4-35B-A3B-Ungarbled-v2-JP-DE-FR-PL-LoRA es un adaptador LoRA de tipo PEFT publicado por Cold-Serve Labs, un laboratorio independiente de pesos abiertos. No es un modelo completo, sino un adaptador que se aplica sobre el modelo base Qwen/Qwen4-35B-A3B, un transformer MoE de Qwen con 35B de parametros totales y 3B activos. Su proposito es corregir un problema concreto de "fuga" multilingue: el modelo base tiende a insertar caracteres o palabras de otros idiomas (especialmente CJK, hangul o cirilico) en respuestas en aleman, frances, japones y polaco, especialmente en modo razonamiento.

El adaptador fusiona dos LoRA previos (Ungarbled-v1 de Cold-Serve Labs y German-Fix-LoRA de Max77788990) mediante concatenacion de bloques de bajo rango exacta en CPU, sin error de truncamiento de rango en FP32. El resultado es un unico adaptador drop-in de 311 modulos PEFT y 62,60M de parametros, que reduce las fugas multilingues en modo Thinking-HIGH del 64,0% al 9,1% (metrica Clean Any) sin regresion estadisticamente significativa en HumanEval, GSM8K, IFEval ni renderizado HTML/Three.js.

Es relevante porque aborda un fallo practico de produccion en modelos MoE multilingues de gran tamano: la contaminacion de idioma en la salida, que degrada la calidad percibida y rompe pipelines de traduccion o generacion localizada. Ademas, mantiene congelados los 256 expertos enrutados del MoE, la tabla PLE de n-gramas de 20,5B, la torre de vision y la cabeza MTP, lo que reduce el coste de entrenamiento y el riesgo de olvido catastrofico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE Qwen4-35B-A3B, con atencion Gated-DeltaNet y tabla PLE de n-gramas |
| Parametros totales | 80.326.656 (adaptador LoRA); modelo base 35B totales |
| Parametros activos | 3B en el modelo base (MoE con 256 expertos enrutados) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF UD-Q4_K_XL, UD-Q6_K, Q8_0; GSQ-RCO Q2_K_XL, IQ3_XXS, IQ3_S (en repos derivados) |
| Idiomas soportados | de, fr, ja, pl, nl, en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT), GGUF (LoRA GGUF y standalone en repos derivados) |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) con 256 expertos enrutados y 3B de parametros activos sobre 35B totales. El modelo base incorpora ademas una tabla PLE (n-gram lookup embedding) de 20,5B de parametros, una torre de vision y una cabeza de borrador MTP (multi-token prediction) para decodificacion especulativa. El adaptador LoRA no modifica ninguno de estos componentes: los 256 expertos, la tabla PLE, la torre de vision y la cabeza MTP permanecen 100% congelados.

El entrenamiento del adaptador combina dos LoRA previos mediante concatenacion exacta de bloques de bajo rango en CPU, con error de aproximacion de truncamiento de rango de 0,000000 en FP32. El resultado son 311 modulos PEFT y 62,60M de parametros, con 251 pares GGUF y 502 tensores (153,25 MiB). No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se uso RLHF o DPO. La innovacion tecnica destacable es precisamente esa fusion exacta de adaptadores que preserva las actualizaciones completas de atencion y Gated-DeltaNet de ambos LoRA, en lugar de mezclas parciales o divisiones por capas que degradan el rendimiento multilingue.

## Capacidades

- Generacion de texto multilingue en aleman, frances, japones, polaco, neerlandes, ingles y chino, con supresion de fugas entre idiomas y entre sistemas de escritura.
- Razonamiento en modo Thinking-HIGH y modo Thinking-OFF del modelo base, con reduccion de fugas del 64,0% al 9,1% en Thinking-HIGH y del 60,8% al 15,2% en Thinking-OFF (metrica Clean Any).
- Generacion de codigo: HumanEval sin regresion (164/164) respecto al modelo base.
- Razonamiento matematico: GSM8K con empate exacto del 94,0% (n=100).
- Seguimiento de instrucciones: IFEval sin regresion significativa (n=200).
- Generacion creativa de HTML y Three.js sin regresion en el renderizado.
- Capacidades heredadas del modelo base: tool calling, agentes y razonamiento multi-paso, vision (torre congelada) y decodificacion especulativa MTP.
- Soporte zero-shot para polaco y japones no vistos durante el ajuste especifico.

## Casos de uso

- Localizacion de producto en aleman, frances, japones y polaco: el adaptador elimina la contaminacion de caracteres CJK o hangul en la salida, lo que permite publicar contenido localizado sin revision manual de cada cadena generada.
- Traduccion automatica de documentacion tecnica: al mantener limpio el idioma de destino y no degradar IFEval, el modelo puede integrarse en pipelines de traduccion por lotes con control de calidad automatizado.
- Atencion al cliente multilingue en Europa: el modelo gestiona conversaciones multi-turno en de, fr, pl y nl con menor riesgo de insertar terminos en ingles o chino, algo critico para la percepcion de calidad en soporte.
- Generacion de codigo en produccion: soporta tool calling y mantiene HumanEval intacto, por lo que puede integrarse en pipelines de CI/CD para autocompletado, revision de parches y generacion de tests sin perder precision por el ajuste multilingue.
- Asistentes de razonamiento con modo thinking: el modo Thinking-HIGH reducido en fugas sirve para tareas de analisis multi-paso en idiomas europeos, donde la salida debe permanecer en el idioma del usuario durante cadenas de razonamiento largas.
- Investigacion sobre robustez multilingue: el adaptador y sus metricas (M1 cross-script, M2 same-script, Clean Any) sirven como referencia reproducible para estudiar fugas de idioma en modelos MoE, con prompts congelados y semilla fija.
- Despliegue en hardware de consumo: los repos derivados ofrecen GGUF GSQ-RCO de baja VRAM (Q2_K_XL, IQ3_XXS, IQ3_S) que permiten ejecutar el modelo base ajustado en GPUs consumer mediante llama.cpp.

## Benchmarks y rendimiento

Resultados verificados en la model card con `presence_penalty=0.0`, llama.cpp b13032, seed 20261207, T=0.6, top_p=0.95, top_k=20, sobre 100 prompts congelados en DE/FR/PL/JA.

| Arm | M1 cross-script (4 idiomas) | Raw Any | Clean Any | de Clean EN (n=40) | fr Clean (n=20) | pl zero-shot Clean (n=20) | ja Clean (n=20) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Base Qwen4-35B-A3B | 22,0% | 65,0% | 64,0% | 40,0% (16/40, 8 CJK) | 50,0% | 70,0% | 50,0% |
| Ungarbled v1 | 3,0% | 22,0% | 19,0% | 20,0% (8/40, 0 CJK) | 10,0% | 35,0% | 5,0% |
| Max77788990 DE LoRA | 4,0% | 24,0% | 19,0% | 2,5% (1/40, 0 CJK) | 20,0% | 20,0% | 25,0% |
| Ungarbled-v2 (1,0 x v1 + 1,0 x Max77788990) | 0,0% (0/99) | 15,2% | 9,1% | 5,0% (2/40, 0 CJK) | 0,0% | 10,0% | 0,0% |

Significancia estadistica de Ungarbled-v2 frente al base: McNemar p < 0,0001, IC 95% [-60,6, -39,4] pp agrupado en los 4 idiomas, con 0,0% de fugas cross-script en las 99 respuestas puntuadas en Thinking-HIGH. En Thinking-OFF, las fugas bajan del 60,8% al 15,2% (Clean) con 0/125 fugas cross-script. Sin regresion en HumanEval (164/164), GSM8K (94,0% exacto, n=100) e IFEval (n=200).

## Requisitos de hardware

- El adaptador LoRA ocupa 0,4 GB en el repositorio y 153,25 MiB en formato GGUF LoRA, por lo que el coste adicional sobre el modelo base es minimo.
- El modelo base Qwen4-35B-A3B requiere VRAM acorde a sus 35B totales y 3B activos; la VRAM exacta no esta disponible en la informacion proporcionada.
- Los repos derivados ofrecen cuantizaciones GGUF UD-Q4_K_XL, UD-Q6_K y Q8_0, y GSQ-RCO Q2_K_XL, IQ3_XXS e IQ3_S pensadas para entornos de baja VRAM.
- GPU recomendadas: no disponible de forma explicita; por tamano del modelo base, se orienta a GPU de datacenter (A100, H100) o consumer de gama alta con cuantizacion agresiva.
- Despliegue: llama.cpp (probado con b13032), PEFT para carga del adaptador safetensors, y GGUF standalone sin flag `--lora` en los repos derivados. Soporte de vLLM, TGI u Ollama no confirmado en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Fugas multilingues (Clean Any, 4 idiomas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | 64,0% | Apache-2.0 | Hugging Face |
| Ungarbled v1 (LoRA) | 35B base + adaptador | no disponible | 19,0% | Apache-2.0 | Hugging Face |
| Max77788990 German-Fix-LoRA | 35B base + adaptador | no disponible | 19,0% | Apache-2.0 | Hugging Face |
| Ungarbled-v2 (este modelo) | 35B base + 62,60M adaptador | no disponible | 9,1% | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Requiere `presence_penalty=0.0`: el preset por defecto de Qwen4 usa 1,5, lo que penaliza tokens gramaticales nativos y kanji y empuja la probabilidad hacia tokens en ingles o chino simplificado. Sin este ajuste, la supresion de fugas se degrada.
- El adaptador no es un modelo autonomo: necesita cargarse sobre Qwen/Qwen4-35B-A3B o sobre los GGUF standalone derivados.
- Las metricas de fugas se miden sobre 100 prompts congelados y una unica semilla; la generalizacion a otros dominios y prompts no esta cuantificada.
- El rendimiento en idiomas distintos de de, fr, ja, pl, nl, en y zh no esta evaluado.
- Riesgo de alucinacion heredado del modelo base, no mitigado por el adaptador.
- Sesgos conocidos: no documentados en la informacion disponible.
- La licencia Apache-2.0 permite uso comercial, pero se debe verificar el cumplimiento de la licencia del modelo base Qwen y de los adaptadores upstream.
- El modelo se publico con 0 descargas y 0 likes, por lo que no hay validacion independiente de la comunidad.
- La fecha de creacion (2026-12-07) y el nombre Qwen4 indican un modelo experimental; conviene validar en el entorno de produccion antes de adoptarlo.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-v2-JP-DE-FR-PL-LoRA
- GGUF standalone: https://huggingface.co/Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-v2-JP-DE-FR-PL-GGUF
- GGUF GSQ-RCO de baja VRAM: https://huggingface.co/Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-v2-JP-DE-FR-PL-GSQ-RCO-GGUF
- Adaptador upstream v1: https://huggingface.co/Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-v1-JP-DE-FR-PL-LoRA
- Adaptador upstream German-Fix: https://huggingface.co/Max77788990/Qwen4-35B-A3B-German-Fix-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Investigacion de Cold-Serve Labs: https://coldservelabs.com/research
- Sitio web: https://coldservelabs.com
- GitHub: https://github.com/Cold-Serve-Labs
- X: https://x.com/Coldservelabs
- Ko-fi: https://ko-fi.com/coldservelabs

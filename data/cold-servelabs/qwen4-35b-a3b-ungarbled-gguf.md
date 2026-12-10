# Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-GGUF

## Resumen

Qwen4-35B-A3B-Ungarbled es un ajuste fino de solo pesos (weight-only fine-tune) sobre Qwen/Qwen4-35B-A3B, desarrollado por Cold-Serve Labs, un laboratorio independiente de IA de pesos abiertos. El modelo base es un transformer de tipo mezcla de expertos (MoE) de la familia Qwen4, con licencia Apache-2.0, y este ajuste corrige un problema concreto: las fugas multilingues (leaks) en las que el modelo, al generar en aleman, frances o japones, intercala fragmentos en chino, hangul o ingles dentro del texto de salida.

La intervencion es quirurgica: se fusionan 221 tensores adaptados (251 modulos PEFT, incluyendo 250 proyecciones del cuerpo no experto en F16 y la capa de salida en F32) sobre los pesos del modelo base, dejando intactos los 690 tensores del primer shard (expertos enrutados del MoE, gates del router, embeddings de tokens y la cabeza MTP). El resultado se distribuye como GGUFs independientes listos para usar en llama.cpp, LM Studio u Ollama, sin necesidad de cargar un adaptador LoRA en tiempo de ejecucion.

El repositorio incluye cuantizaciones Q4 a Q8 (UD-Q4_K_XL, UD-Q6_K, Q8_0) y una nota importante: esta version v1 ha sido superada por Ungarbled-v2, que combina este ajuste con un LoRA de correccion del aleman y reduce las fugas multilingues del 64,0 % al 9,1 % en modo Thinking-HIGH. El modelo total declara 56.376.690.560 parametros en safetensors, aunque el nombre comercial "35B-A3B" indica 35 mil millones de parametros totales con aproximadamente 3 mil millones activos por token, mas una tabla PLE (n-gram) de 20,5 mil millones de parametros que se mapea desde CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con cabeza MTP y tabla PLE (n-gram) |
| Parametros totales | 56.376.690.560 (safetensors); nombre comercial 35B |
| Parametros activos | Aproximadamente 3B (segun denominacion A3B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | UD-Q4_K_XL, UD-Q6_K, Q8_0; en repo hermano: Q2_K_XL, IQ3_XXS, IQ3_S |
| Idiomas soportados | de, fr, ja, pl, nl, en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con enrutamiento disperso: de los 35 mil millones de parametros nominales, solo unos 3 mil millones se activan por token, lo que reduce el coste computacional de inferencia frente a un modelo denso del mismo tamano. Incorpora una cabeza MTP (multi-token prediction) en el bloque 40 y una tabla PLE (probabilistic lookup embedding) de 20,5 mil millones de parametros que se mapea desde CPU mediante mmap, lo que explica la brecha entre los 56,4 mil millones de parametros en safetensors y los 35 mil millones del nombre comercial.

El ajuste de Cold-Serve Labs es de solo pesos: no se reentrena el modelo, sino que se aplica un delta calculado sobre 251 modulos PEFT. Los 250 modulos no expertos del cuerpo se fusionan en F16 y la capa de salida (lm_head) en F32, de modo que la actualizacion quirurgica del cabezal de salida (rel_delta = 7,2e-4) conserva una correlacion rho = 1.000000 sin perdida por redondeo. Los 690 tensores restantes del primer shard (expertos enrutados, gates del router, token_embd y blk.40 MTP) y el segundo shard (tabla PLE) se verifican como bit-identicos al modelo original mediante SHA-256. El entrenamiento del delta se orienta a eliminar fugas entre escrituras (chino/hangul) y dentro de la misma escritura (ingles/frances/aleman/japones), con ganancias zero-shot en polaco y neerlandes no vistos durante el ajuste. No se especifica en la informacion disponible el volumen de tokens de entrenamiento ni si se empleo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multilingue en aleman, frances, japones, polaco, neerlandes, ingles y chino.
- Razonamiento en modo Thinking (incluye modo Thinking-HIGH, citado en las metricas de fuga), con etiquetas think.
- Generacion de codigo y matematicas heredadas del modelo base Qwen4 (no se detallan benchmarks especificos).
- Soporte de vision mediante el proyector opcional mmproj-Qwen4-35B-A3B-BF16.gguf (0,84 GiB).
- Prediccion multi-token (MTP) integrada en la arquitectura.
- Capacidad de ejecucion en llama.cpp (b12973+), LM Studio y Ollama sin flag --lora.
- Compatibilidad con endpoints y clientes OpenAI (presence_penalty configurable).
- Correccion de fugas multilingues en la salida: reduce la mezcla de chino/hangul e ingles dentro de texto aleman, frances y japones.

## Casos de uso

- Atencion al cliente en aleman y frances: el ajuste elimina las interpolaciones en chino o hangul que el modelo base produce en conversaciones multi-turno, lo que evita respuestas incoherentes en produccion con clientes europeos.
- Documentacion tecnica en japones: para equipos que redactan manuales o articulos en japones y necesitan que la salida no mezcle caracteres chinos o coreanos, el modelo mantiene la escritura correcta sin enmascaramiento en tiempo de ejecucion.
- Generacion de contenido en polaco y neerlandes: aunque no formaron parte del ajuste, las ganancias zero-shot permiten usar el modelo para marketing o traduccion en estos idiomas con menor tasa de fuga que el modelo base.
- Despliegue en estaciones de trabajo con GPU de consumo: la cuantizacion UD-Q4_K_XL (36,48 GiB totales) y las variantes Q2_K_XL/IQ3 (16-24 GB de VRAM) permiten ejecutar el modelo en GPUs consumer mediante llama.cpp u Ollama.
- Asistentes de codigo en entornos multilingues: el soporte de tool calling y endpoints compatibles con OpenAI permite integrarlo en pipelines de CI/CD o en asistentes de IDE que necesitan respuestas estables en varios idiomas.
- Procesamiento de imagenes con el proyector de vision: tareas de descripcion de imagenes o extraccion de informacion visual en aleman, frances o japones, usando el mmproj opcional junto con el GGUF principal.
- Investigacion sobre fidelidad multilingue: el repositorio conserva checksums SHA-256 y los tensores no modificados son bit-identicos, lo que permite reproducir experimentos de fuga y comparar v1 frente a v2.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K u otros). La model card solo reporta metricas internas de fuga multilingue: en el conjunto Stress20 Think-OFF con n=20 por idioma, cambiar presence_penalty de 0,0 a 1,5 eleva la tasa de fuga en aleman del 25 % al 70 % (2,85 veces la densidad de fuga) y multiplica por 13,8 la densidad de fuga en japones (de 0,56 a 7,77 palabras por cada 1000). La version v2 del ajuste reduce las fugas en Thinking-HIGH del 64,0 % al 9,1 % verificado (15,2 % sin filtrar) con 0,0 % de fugas entre escrituras chino/coreano.

## Requisitos de hardware

- VRAM estimada: UD-Q4_K_XL ocupa 36,48 GiB en total (25,75 GiB de shard 1 + 10,73 GiB de shard 2 PLE mapeado desde CPU); UD-Q6_K, 50,07 GiB; Q8_0, 58,50 GiB.
- Variantes de baja VRAM (repo hermano GSQ-RCO): Q2_K_XL con 16,74 GiB, IQ3_XXS con 17,70 GiB (99,6 % de recuperacion del base) e IQ3_S con 18,64 GiB, aptas para GPUs de 16-24 GB.
- GPU recomendadas: para Q8_0 y UD-Q6_K se requiere una GPU de 48-80 GB (A100 80GB, H100, RTX 6000 Ada); para UD-Q4_K_XL, una GPU de 40-48 GB (A100 40GB, L40S, RTX 6000 Ada) o combinacion de GPU y CPU con mmap del shard PLE.
- GPU de consumo: las variantes IQ3 y Q2 caben en RTX 4090 (24 GB), RTX 3090 (24 GB) y, con ajuste, en GPUs de 16 GB como la RTX 4080 o la RTX 4060 Ti de 16 GB.
- Opciones de despliegue: llama.cpp (b12973 o superior, con backend Vulkan, CUDA, ROCm o Metal), LM Studio, Ollama y clientes compatibles con la API de OpenAI.
- Latencia y throughput: no disponibles en la informacion proporcionada. La arquitectura MoE con unos 3B parametros activos sugiere un coste por token inferior al de un modelo denso de 35B, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Ungarbled (este) | 56,4B totales / ~3B activos | No disponible | Apache-2.0 | GGUF (Q4-Q8) | Ajuste de fugas multilingues DE/FR/JA/PL/NL |
| Qwen/Qwen4-35B-A3B (base) | 56,4B totales / ~3B activos | No disponible | Apache-2.0 | Safetensors, GGUF | Modelo original sin correccion de fugas |
| Qwen4-35B-A3B-Ungarbled-v2 | 56,4B totales / ~3B activos | No disponible | Apache-2.0 | GGUF, LoRA | Sucesor con LoRA de correccion del aleman; fugas del 9,1 % |
| unsloth/Qwen4-35B-A3B-GGUF | 56,4B totales / ~3B activos | No disponible | Apache-2.0 | GGUF | Cuantizaciones upstream sin ajuste de fugas |

No se dispone de datos de benchmarks que permitan comparar el rendimiento bruto frente a alternativas de otros fabricantes; la comparativa se limita a parametros, licencia y formato.

## Limitaciones y advertencias

- El repositorio v1 esta marcado como superado por Ungarbled-v2; los nuevos usuarios deberian migrar a v2 para obtener tasas de fuga menores (9,1 % frente al 64,0 % en Thinking-HIGH).
- Es obligatorio usar presence_penalty = 0.0; el preset oficial de Qwen4 (1,5) multiplica por 2,85 la fuga en aleman y por 13,8 la densidad de fuga en japones.
- El ajuste cubre aleman, frances y japones; polaco y neerlandes solo se benefician de forma zero-shot y no se garantiza su calidad.
- Riesgo de alucinacion inherente al modelo base; no se documentan evaluaciones de veracidad.
- El modelo base puede presentar sesgos sociales y culturales no auditados en la informacion disponible.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; la responsabilidad del despliegue recae en el integrador.
- La inferencia requiere llama.cpp b12973 o superior; versiones anteriores pueden no soportar el formato de shard doble con PLE.
- La tabla PLE de 20,5B parametros se mapea desde CPU, por lo que el rendimiento depende del ancho de banda de memoria del sistema y no solo de la GPU.
- El proyector de vision es opcional y debe descargarse por separado (mmproj-Qwen4-35B-A3B-BF16.gguf, 0,84 GiB).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizaciones upstream: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Version v2 (GGUF): https://huggingface.co/Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-v2-JP-DE-FR-PL-GGUF
- Version v2 (LoRA): https://huggingface.co/Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-v2-JP-DE-FR-PL-LoRA
- Version v2 (GSQ-RCO, baja VRAM): https://huggingface.co/Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-v2-JP-DE-FR-PL-GSQ-RCO-GGUF
- Version v1 LoRA: https://huggingface.co/Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-v1-JP-DE-FR-PL-LoRA
- Version v1 GSQ-RCO (baja VRAM): https://huggingface.co/Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-v1-JP-DE-FR-PL-GSQ-RCO-GGUF
- LoRA de correccion del aleman: https://huggingface.co/Max77788990/Qwen4-35B-A3B-German-Fix-LoRA
- Investigacion de Cold-Serve Labs: https://coldservelabs.com/research
- Sitio del autor: https://coldservelabs.com
- GitHub: https://github.com/Cold-Serve-Labs
- X (Twitter): https://x.com/Coldservelabs
- Ko-fi: https://ko-fi.com/coldservelabs

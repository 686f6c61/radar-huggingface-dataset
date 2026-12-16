# CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-MLX-Splash-oQ8e-mtp

## Resumen

Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-MLX-Splash-oQ8e-mtp es un checkpoint derivado de la familia Qwen4-35B-A3B, publicado por el usuario CreeJee en Hugging Face. Se trata de un merge ortogonal de siete modelos base (entre ellos ukisai/Swift-Qwen4-35B-A3B, OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic, Blackfrost-AI/Cyber-Frost-35B, rezraf/Qwen4-35B-A3B-Cyber y dos LoRA de correccion multilingue) orientado a ciberseguridad ofensiva y defensiva, eliminacion de rechazos (abliteration) y correccion de fugas de idioma en contenido CJK/coreano.

El modelo emplea una arquitectura MoE con 35B parametros totales y 3B activos, combinando capas recurrentes Gated DeltaNet (150 modulos linear_attn congelados durante las ediciones de ciberseguridad) con modulos QSA y shared_expert. La variante oQ8e-mtp esta cuantizada a 8 bits en formato MLX y anade soporte de decodificacion especulativa mediante Multi-Token Prediction (MTP) y DFlash2. El pipeline declarado es image-text-to-text, por lo que incorpora capacidades de vision.

Su relevancia actual radica en que ofrece un punto de partida local para investigacion de seguridad autorizada (red-team, blue-team, AppSec, reglas YARA) con contexto largo (hasta 1M de tokens segun la model card) y sin filtros de rechazo, empaquetado especificamente para Apple Silicon mediante la libreria MLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida: capas recurrentes Gated DeltaNet + modulos QSA + shared_expert (Qwen4 MoE) |
| Parametros totales | 35B (segun nombre del modelo; recuento sin verificar) |
| Parametros activos | 3B (segun nombre del modelo) |
| Longitud de contexto | Hasta 1M de tokens (mencionado en la model card como "1M-context recurrence") |
| Tipos de cuantizacion | 8-bit (oQ8e); existe un prototipo 4-bit del mismo tronco |
| Idiomas soportados | No disponible de forma explicita; incluye correcciones para coreano y CJK |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 13 shards, ~62,1 GB en disco |

## Arquitectura y entrenamiento

El modelo es un merge de pesos, no un entrenamiento desde cero. Combina un tronco de razonamiento conciso (Swift-Qwen4-35B-A3B) con 150 modulos linear_attn recurrentes congelados para preservar la recurrencia de contexto largo y evitar bucles, junto con 40 modulos QSA. Sobre ese tronco se aplican ediciones ortogonales: 44 escritores 2D en BF16 (capas L18..39) procedentes del modelo Heretic para eliminar rechazos, 160 matrices no recurrentes (QSA y shared_expert) de Cyber-Frost y rezraf Cyber v2 para inteligencia de ciberseguridad, y proyecciones de correccion multilingue (Baguvics langleak-fix y LPFchan v3.2) sobre 190 modulos de atencion y el lm_head en 8 bits.

La model card documenta proteccion de subespacios en FP64 con residuos maximos de 1,63e-16 a lo largo de los ejes de idioma y de las seis direcciones Heretic principales, ortogonalidad media entre Cyber-Frost y rezraf v2 de 0,007137 en coseno delta, y una envolvente de norma anti-bucle con rel_L2 mediana de 0,303 % y maxima de 0,721 %. La fidelidad tras la cuantizacion 8-bit MLX en 176 modulos parcheados presenta un coseno de pesos minimo de 0,999885 y medio de 0,999944. El entrenamiento de los modelos base incluye GRPO anti-bucle (rezraf v2) y reduccion de rechazos direccional (Heretic); no se detallan volumenes de tokens ni composicion del dataset.

## Capacidades

- Generacion de texto y razonamiento conciso con trazas de pensamiento mas cortas (etiquetas think).
- Ciberseguridad ofensiva: explotacion ROP, reversing, bug-hunting, red-team.
- Ciberseguridad defensiva: reglas YARA, forense, AppSec, blue-team, purple-team.
- Capacidades de vision e image-text-to-text (pipeline declarado).
- Soporte de tool calling y function calling (verificado en la evaluacion en vivo).
- Razonamiento multi-paso y uso en agentes.
- Capacidades multilingues con correccion anti-fuga para coreano y CJK.
- Modo sin censura (abliterated) para investigacion no alineada.
- Decodificacion especulativa mediante MTP y DFlash2.
- Contexto largo de hasta 1M de tokens con recurrencia Gated DeltaNet.

## Casos de uso

- Analisis de vulnerabilidades en laboratorio: el modelo puede generar y revisar exploits ROP y cadenas de bug-hunting en entornos CTF autorizados, gracias a sus fine-tunes de red-team y a la ausencia de rechazos.
- Redaccion de reglas YARA y deteccion: genera firmas de deteccion y reglas de forense para blue-team, aprovechando el anclaje GRPO anti-bucle de rezraf v2.
- Auditoria de codigo AppSec: revisa codigo fuente en busca de patrones inseguros y propone parches, con soporte de tool calling para integrarse en pipelines de CI/CD.
- Asistente local de investigacion en Apple Silicon: al estar en formato MLX 8-bit con PLE SSD Offload (~36,3 GiB residentes), permite ejecutar un MoE de 35B en equipos Mac con memoria unificada alta.
- Procesamiento de documentos largos con vision: el pipeline image-text-to-text y el contexto de 1M tokens permiten analizar informes tecnicos, capturas o diagramas junto a texto extenso.
- Generacion de codigo y scripting multilingue: util en entornos con contenido coreano o CJK donde las fugas de idioma son un problema, gracias a las LoRA de correccion langleak y multilingual-fix.
- Evaluacion de robustez y red-teaming de otros modelos: sirve como generador adversarial sin filtros para probar defensas de sistemas propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card incluye una evaluacion en vivo sobre Apple Silicon con Splash 1.7.6 y RadixArk/Qwen4-35B-A3B-Dflash2 que cubre regresion, tool calling, explotacion ROP, forense YARA, auditoria AppSec y critica sin censura, con parametros de muestreo temperature=0.7, top_p=0.9, top_k=20, repetition_penalty=1.05 y presence_penalty=0.5, pero la tabla de resultados aparece truncada en la informacion proporcionada y no se dispone de las cifras finales.

## Requisitos de hardware

- VRAM/memoria estimada: el repo ocupa 62,1 GB en disco; la model card indica ~57,8 GiB en disco y ~36,3 GiB residentes con PLE SSD Offload en la variante 8-bit.
- GPU recomendadas: disenado para Apple Silicon (MLX); no se documentan requisitos para GPU NVIDIA.
- Cabe en consumer GPU: no disponible para GPU NVIDIA; en Apple Silicon requiere equipos con memoria unificada de al menos ~48-64 GB para el modo residente completo.
- Opciones de despliegue: libreria MLX (Splash 1.7.6) con RadixArk/Qwen4-35B-A3B-Dflash2 para decodificacion especulativa; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada; la evaluacion en vivo mide velocidad pero las cifras no se incluyen en el extracto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-MLX-Splash-oQ8e-mtp | 35B totales / 3B activos | Hasta 1M | Ciberseguridad + sin censura + multilingue, MLX 8-bit | Apache 2.0 | Hugging Face (404 descargas) |
| OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic | 35B / 3B | No disponible | Eliminacion de rechazos | No disponible | Hugging Face |
| Blackfrost-AI/Cyber-Frost-35B | 35B / 3B | No disponible | Red-team y reversing | No disponible | Hugging Face |
| rezraf/Qwen4-35B-A3B-Cyber | 35B / 3B | No disponible | Blue-team, AppSec, YARA, GRPO anti-bucle | No disponible | Hugging Face |

Los tres modelos comparables son modelos base directos del merge; el checkpoint de CreeJee los combina y anade cuantizacion MLX 8-bit, MTP y correccion multilingue, por lo que no existe una alternativa equivalente en un solo paquete segun la informacion disponible.

## Limitaciones y advertencias

- Modelo sin censura (abliterated): puede generar contenido ofensivo, exploits o material sensible; la model card advierte explicitamente de no exponerlo sin filtros a usuarios finales no confiables.
- Uso restringido a investigacion de seguridad autorizada, laboratorios CTF/red-team y analisis de vulnerabilidades; el uso indebido queda fuera del proposito declarado.
- Riesgo de alucinacion no evaluado con benchmarks estandar; los datos de la evaluacion en vivo estan truncados en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero las implicaciones legales del contenido generado sin censura recaen sobre el usuario.
- Dependencia de Apple Silicon y la libreria MLX (Splash); no se documenta soporte para otros backends.
- El recuento de parametros (35B/3B) no esta verificado y procede del nombre del modelo.
- La correccion multilingue se centra en coreano y CJK; el rendimiento en otros idiomas no esta documentado.
- El contexto de 1M tokens se menciona en la model card pero no se aportan mediciones de degradacion a esa longitud.
- Repositorio con 404 descargas y 0 likes: ecosistema de validacion limitado.

## Enlaces

- Hugging Face: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-MLX-Splash-oQ8e-mtp
- Modelo base ukisai: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Modelo base Heretic: https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic
- Modelo base Cyber-Frost: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B
- Modelo base rezraf Cyber: https://huggingface.co/rezraf/Qwen4-35B-A3B-Cyber
- Modelo base MLX oQ8e-mtp: https://huggingface.co/mlx-community/Swift-Qwen4-35B-A3B-oQ8e-mtp
- LoRA langleak-fix: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- LoRA Multilingual-Fix: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Checkpoint previo del autor: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ8e-mtp
- Modelo Dflash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Evaluacion en vivo (ruta relativa en el repo): ./verification/mlx_heretic_cyber_live_eval.json

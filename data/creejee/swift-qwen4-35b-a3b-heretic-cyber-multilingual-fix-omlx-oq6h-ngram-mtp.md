# CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-oMLX-oQ6h-ngram-mtp

## Resumen
Swift-Qwen4-35B-A3B Heretic + Dual-Cyber (v4) Multilingual-Fix es una variante cuantizada en formato oMLX `oQh v2` (Trellis) de la familia Qwen4-35B-A3B, publicada por el usuario CreeJee sobre el trabajo previo de Jundot, UkisAI y otros autores. Se trata de un modelo de arquitectura Mixture-of-Experts (MoE) con 35.000 millones de parametros totales y 3.000 millones activos, orientado a tareas de vision-lenguaje (`image-text-to-text`) y con soporte de decodificacion especulativa mediante un cabezal MTP (multi-token prediction).

El modelo combina injertos de cuatro linajes: el ajuste conciso de razonamiento de `ukisai/Swift-Qwen4-35B-A3B`, las correcciones anti-fuga CJK de `Baguvics` y `LPFchan v3.2`, la reduccion direccional de rechazos (`Heretic`) de `OS-Software`, y el "Dual-Cyber v4" de `Blackfrost-AI/Cyber-Frost-35B` junto con `rezraf/Qwen4-35B-A3B-Cyber`. Todo ello se ha fusionado en un unico pase FP32/FP64 sobre los pesos nativos `t6` Trellis y `8-bit affine`.

Su relevancia practica radica en el formato de despliegue: el repositorio ocupa 71,6 GB en disco, pero 41,0 GB corresponden a una tabla N-gram PLE en BF16 que, con el offload SSD activado, no consume RAM residente. Los pesos residentes reales son de aproximadamente 30,6 GB, lo que permite ejecutarlo en Mac con 48 GB o mas de memoria unificada. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Qwen4, `qwen4_moe`) con atencion/GDN, vision encoder y cabezal MTP |
| Parametros totales | 35B (35.000 millones, segun nomenclatura del modelo) |
| Parametros activos | 3B (3.000 millones, segun nomenclatura del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQh v2 Trellis (`t6`, 6-bit) con `8-bit affine` en `lm_head` y bloques `affine_blocks`; tabla PLE N-gram en BF16 sin cuantizar |
| Idiomas soportados | no disponible (incluye correcciones multilingues y anti-fuga CJK; tag `korean`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato oMLX `oqh-trellis` v2, libreria `mlx`) |

Datos adicionales del repositorio: tamano total 71,6 GB en 18 shards, de los cuales 8 shards (41,0 GB / 38,15 GiB) contienen la tabla PLE N-gram BF16. RAM residente aproximada: 30,6 GB. Pipeline: `image-text-to-text`.

## Arquitectura y entrenamiento
El modelo es un transformer MoE de la familia Qwen4 con 35B parametros totales y 3B activos por token. Incorpora un encoder de vision (capacidad multimodal `image-text-to-text`), un cabezal MTP para decodificacion especulativa y una tabla N-gram PLE (probablemente "positional language embedding" o similar) que se consulta en BF16. Las capas recurrentes GDN (gated delta network) aparecen como modulo diferenciado en el proceso de injerto, con 150 modulos congelados.

El entrenamiento original de Qwen4-35B-A3B no se detalla en la informacion disponible. Lo que si se documenta es el proceso de fusion: sobre la base cuantizada de `Jundot/Qwen4-35B-A3B-oQ6h-ngram-mtp` (imatrix de 1024 muestras con 99,96% de cobertura de expertos), se aplica un injerto en un solo pase FP32/FP64 de cuatro contribuciones: `Swift` (razonamiento conciso), `Baguvics` + `LPFchan v3.2` (correccion anti-fuga CJK, rango 37, escala 0,80), `OS-Software Heretic` (44 modulos escritores en capas L18-L39), y `Dual-Cyber v4` (160 modulos no recurrentes, rango 32 SVD con proyeccion ortogonal FP64, residuo maximo 1,51e-16). Los expertos enrutados (`switch_mlp`), el cabezal MTP, el encoder de vision y los shards PLE quedan byte-identicos al modelo base.

## Capacidades
- Generacion de texto y razonamiento conciso (ajuste `Swift`).
- Procesamiento de imagenes y texto (`image-text-to-text`) mediante encoder de vision.
- Capacidades multilingues con correcciones anti-fuga CJK y soporte de coreano.
- Modo de razonamiento con etiquetas think (heredado de la familia Qwen4/Swift).
- Decodificacion especulativa mediante cabezal MTP (`mtp_enabled: true`).
- Reduccion direccional de rechazos (`Heretic`), orientada a dominios tecnicos sensibles.
- Conocimiento especializado en ciberseguridad: red-team, blue-team, purple-team, AppSec y reglas YARA.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso
- Analisis de vulnerabilidades en laboratorios autorizados: el injerto `Cyber-Frost` + `rezraf` aporta conocimiento de AppSec y red-team, y la reduccion Heretic evita rechazos en consultas tecnicas legitimas de seguridad.
- Generacion de reglas YARA y firmas de deteccion: el tag `yara` y el linaje Dual-Cyber indican especializacion en blue-team; se usaria para redactar reglas a partir de muestras o descripciones de malware en entornos controlados.
- Revision de codigo con contexto visual: al ser `image-text-to-text`, puede analizar capturas de paneles, diagramas de arquitectura o trazas junto con el codigo fuente en un mismo prompt.
- Asistente multilingue con correccion anti-fuga CJK: util en pipelines que mezclan coreano, chino y latin, donde los modelos base tienden a filtrar caracteres del idioma equivocado; las correcciones `Baguvics` y `LPFchan v3.2` mitigan ese problema.
- Razonamiento conciso en produccion: el ajuste `Swift` reduce la verbosidad, adecuado para agentes o APIs donde el coste por token de salida importa.
- Despliegue local en Mac con memoria unificada de 48 GB o mas: el offload SSD de la tabla PLE permite ejecutar un modelo de 35B con 30,6 GB de RAM residente, viable en estaciones de trabajo Apple Silicon sin GPU dedicada.
- Ejercicios CTF y formacion en seguridad ofensiva: el modelo esta declarado para labs de red-team y CTF, con rechazos reducidos en dominios tecnicos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- RAM residente: aproximadamente 30,6 GB para la variante `oQ6h` (esta ficha); el resto de tiers de la misma familia van de 14,6 GB (`oQ2h`) a 22,4 GB (`oQ4h`).
- Disco: 71,6 GB totales, de los cuales 41,0 GB son la tabla PLE BF16 que se descarga en SSD con `qwen4_ple_ssd_offload: true`.
- Mac recomendado: 48 GB o mas de memoria unificada para `oQ6h`; 24 GB para `oQ2h`/`oQ2.5h`; 32 GB para `oQ3h`; 36 GB para `oQ4h`.
- GPU dedicadas (A100, H100, RTX 4090): no aplica; el formato `oqh-trellis` v2 requiere el motor MLX en proceso, no compatible con CUDA ni con `mlx-lm` estandar.
- Opciones de despliegue: exclusivamente oMLX v0.8.6rc2+ (v0.8.7+ recomendado) con `external_engine: None`, `trust_remote_code: true`, `qwen4_ple_ssd_offload: true` y `mtp_enabled: true`. No compatible con Splash ni con `mlx-lm` de serie; para esos motores existen repositorios hermanos `-MLX-Splash-oQ*e-mtp`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (`oQ6h-ngram-mtp`) | 35B totales / 3B activos | no disponible | oMLX oQh v2 Trellis, 6-bit | Apache 2.0 | Hugging Face, solo oMLX |
| `Jundot/Qwen4-35B-A3B-oQ6h-ngram-mtp` | 35B / 3B | no disponible | oMLX oQh v2, 6-bit | no disponible | Hugging Face |
| `Swift-Qwen4-35B-A3B` (UkisAI) | 35B / 3B | no disponible | safetensors/MLX | no disponible | Hugging Face |
| `Blackfrost-AI/Cyber-Frost-35B` | 35B / 3B | no disponible | no disponible | no disponible | Hugging Face |
| `rezraf/Qwen4-35B-A3B-Cyber` | 35B / 3B | no disponible | no disponible | no disponible | Hugging Face |

La comparativa se limita a los linajes citados en la model card; no hay datos de rendimiento ni de contexto para ninguno de ellos en la informacion disponible.

## Limitaciones y advertencias
- El modelo esta explicitamente "uncensored" y "abliterated": la reduccion de rechazos puede producir respuestas inapropiadas fuera de contextos de seguridad autorizados. Uso previsto estrictamente en ingenieria de seguridad autorizada, analisis de vulnerabilidades, reglas blue-team y labs CTF/red-team.
- Dependencia fuerte de un motor concreto: solo funciona con oMLX v0.8.6rc2+ y requiere `trust_remote_code: true`, lo que implica ejecutar codigo remoto del repositorio. No es portable a vLLM, llama.cpp, Ollama ni TGI.
- El offload SSD de la tabla PLE es obligatorio; sin el, la RAM necesaria se dispara y el modelo no cabe en equipos de 48 GB. El rendimiento en disco puede afectar la latencia.
- Los injertos de pesos proceden de multiples autores y linajes; aunque la model card reporta cosenos superiores a 0,9987 en los modulos parcheados, no hay evaluacion independiente de calidad ni de alucinacion.
- La licencia Apache 2.0 cubre el repositorio, pero los modelos base y LoRA de origen pueden tener condiciones adicionales no detalladas en la informacion disponible; conviene verificar cada linaje antes de uso comercial.
- No hay datos de benchmarks, contexto maximo ni idiomas soportados verificados; la evaluacion en produccion requiere pruebas propias.
- El recuento de parametros aparece marcado como no verificado en la metadata de Hugging Face.

## Enlaces
- Repositorio principal: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-oMLX-oQ6h-ngram-mtp
- Modelo base cuantizado: https://huggingface.co/Jundot/Qwen4-35B-A3B-oQ6h-ngram-mtp
- Linaje Swift: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Correccion anti-fuga CJK (Baguvics): https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- Correccion multilingue (LPFchan): https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Linaje Heretic: https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic
- Linaje Cyber: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B
- Linaje Cyber (rezraf): https://huggingface.co/rezraf/Qwen4-35B-A3B-Cyber
- Tier oQ2h: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-oMLX-oQ2h-ngram-mtp
- Tier oQ2.5h: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-oMLX-oQ2.5h-ngram-mtp
- Tier oQ3h: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-oMLX-oQ3h-ngram-mtp
- Tier oQ4h: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-oMLX-oQ4h-ngram-mtp

# CreeJee/Swift-Qwen4-35B-A3B-UD-Multilingual-Fix-GGUF

## Resumen

Swift-Qwen4-35B-A3B-UD-Multilingual-Fix-GGUF es una cuantización GGUF dinámica (Unsloth Dynamic) de la familia Qwen4, concretamente sobre la variante Swift-Qwen4-35B-A3B de UkisAI, que incorpora dos LoRA de corrección fusionadas en paso único: langleak-fix de Baguvics y Multilingual-Fix v3.2 de LPFchan. Lo publica CreeJee en Hugging Face y está orientado a inferencia local con llama.cpp, LM Studio y Ollama, incluyendo decodificación especulativa mediante borradores DFlash2 y soporte MTP (multi-token prediction).

El modelo es un MoE de aproximadamente 35.000 millones de parámetros totales con unos 3.000 millones activos (designación A3B), de ahí la eficiencia en inferencia pese al tamaño del repositorio. El pipeline declarado es image-text-to-text, por lo que conserva capacidades de visión, y los tags indican soporte multilingüe con correcciones específicas para fugas de idioma y problemas de coreano. La licencia Apache 2.0 permite uso comercial sin restricciones significativas.

La relevancia actual radica en que combina un MoE grande con cuantizaciones de 4 a 8 bits, decodificación especulativa MTP y fusiones LoRA destinadas a mitigar degradación multilingüe, todo dentro del ecosistema GGUF que funciona en GPUs de consumo y Apple Silicon. El repositorio acumula 34.310 descargas y 3 likes, con actualizaciones frecuentes (última el 31 de diciembre de 2026).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con MTP y visión; tags qwen4/qwen4exp |
| Parametros totales | Aproximadamente 35B (20.480.458.752 según metadatos del Hub para los pesos en BF16) |
| Parametros activos | Aproximadamente 3B (designación A3B) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | UD-IQ4_XS, UD-Q4_K_M, UD-Q4_K_XL, UD-Q5_K_M, UD-Q5_K_XL, UD-Q6_K_XL, UD-Q8_K_XL; además GSQ-RCO IQ3_M e IQ4_XS |
| Idiomas soportados | No disponibles (tags mencionan multilingüe y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp, LM Studio, Ollama, Strata) |

## Arquitectura y entrenamiento

Se trata de un modelo MoE derivado de Qwen4 (tags qwen4 y qwen4exp), con 35B parámetros totales y aproximadamente 3B activos, lo que reduce el coste computacional por token. Incorpora MTP (multi-token prediction) a través de tensores `blk.40.*` en el shard 1, activables con `--spec-type draft-mtp` en llama.cpp a partir de la build b13077. El pipeline incluye entrada de imagen y texto, lo que indica un encoder visual integrado.

El proceso de construcción documentado implica la fusión en paso único desde BF16 puro a Q8_0 de dos LoRA: langleak-fix de Baguvics (scale 1.0, 190 módulos del tronco) y Multilingual-Fix v3.2 de LPFchan (rank 37, scale 0.80, sobre lm_head), sobre el modelo base Swift-Qwen4-35B-A3B de UkisAI. Las cuantizaciones Unsloth Dynamic v3.5 se generan con Q8_0 en el tronco denso y cuantización de 4 a 8 bits en los expertos enrutados, sin modificar los 256 expertos enrutados durante el transplante. No se dispone de datos sobre el número de tokens de entrenamiento ni sobre el proceso de RLHF/DPO original.

## Capacidades

- Generación de texto y razonamiento dentro del paradigma MoE de Qwen4.
- Capacidades de visión: el pipeline image-text-to-text y el tag vision indican aceptación de imágenes junto a texto.
- Decodificación especulativa mediante borradores DFlash2 (Q4_K_M y Q8_0) y MTP nativo.
- Correcciones multilingües y mitigación de fugas de idioma (tags langleak-fix, multilingual-fix) con énfasis declarado en coreano.
- Compatibilidad con llama.cpp, LM Studio, Ollama y Strata.
- Razonamiento multi-paso y soporte de agentes: no disponible en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en GPU de consumo: al ser un MoE con unos 3B activos, las cuantizaciones IQ4_XS (19,49 GiB) o Q4_K_M (22,04 GiB) caben en GPUs de 24 GB como la RTX 4090 o en Apple Silicon con 32 GB o más, permitiendo despliegues sin nube.
- Asistente multimodal en escritorio: el pipeline image-text-to-text permite describir imágenes, extraer texto de capturas o analizar diagramas manteniendo las cuantizaciones GGUF en LM Studio u Ollama.
- Procesamiento multilingüe con protección frente a fuga de idioma: las LoRA fusionadas atacan la degradación de idiomas y el tag korean sugiere mejoras específicas para coreano; útil en aplicaciones que mezclan castellano, inglés y coreano en un mismo flujo.
- Servidores de chat con decodificación especulativa: usar los borradores DFlash2 y `--spec-type draft-mtp` con llama-server reduce la latencia en respuestas largas, apropiado para interfaces conversacionales multi-turno.
- Orquestación de agentes en entornos de CI/CD o automatización: aunque no se documenta tool calling, la combinación de MoE eficiente y MTP permite integrar el modelo como generador de texto en pipelines con GPU compartida.
- Investigación comparativa de cuantizaciones: el repositorio ofrece siete niveles UD-* más GSQ-RCO IQ3_M/IQ4_XS, lo que sirve para medir el impacto de la cuantización en calidad multilingüe y visión sin reentrenar.
- Despliegue en clústeres heterogéneos con PLE en CPU: `-ot per_layer_token_embd=CPU` mueve la tabla de embeddings N-gram por capa a RAM, permitiendo liberar VRAM en GPUs modestas o en configuraciones ROCm con la variante Unified Radiance.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: UD-IQ4_XS ocupa 19,49 GiB por shard principal (dos shards); UD-Q4_K_M 22,04 GiB; UD-Q5_K_M 27,02 + 15,36 GB; UD-Q8_K_XL y niveles superiores crecen proporcionalmente hasta el tamaño del repositorio de 247 GB con todas las variantes.
- GPU recomendadas: RTX 4090 (24 GB) para IQ4_XS/Q4_K_M; A100 40 GB, H100, RTX 5090 o Apple Silicon con 32–64 GB para Q5/Q6/Q8.
- Cabe en GPU de consumo: sí, en RTX 4090/5090 y en Apple Silicon con 24 GB o más usando IQ4_XS o Q4_K_M; con `-ot per_layer_token_embd=CPU` se alivia la VRAM en equipos con menos memoria.
- Opciones de despliegue: llama.cpp (>= b13077 para MTP), llama-server, LM Studio, Ollama, Strata v0.2.47+, y la variante ROCm Unified Radiance para AMD.
- Latencia y throughput estimados: no disponibles; el autor recomienda `--flash-attn on`, `--jinja` y decodificación especulativa DFlash2/MTP para reducirla.
- Ajustes recomendados: `--spec-type draft-mtp`, `-ot per_layer_token_embd=CPU`, muestreo `--temp 0.7 --top-p 0.95 --top-k 20 --repeat-penalty 1.05`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| CreeJee/Swift-Qwen4-35B-A3B-UD-Multilingual-Fix-GGUF | ~35B totales / ~3B activos | No disponible | Apache 2.0 | GGUF UD | LoRA multilingüe y langleak fusionadas, DFlash2/MTP |
| ukisai/Swift-Qwen4-35B-A3B | ~35B / ~3B activos | No disponible | No disponible | BF16 y GGUF | Modelo base sin las LoRA de corrección |
| LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA | N/A (LoRA) | N/A | No disponible | LoRA | Aporta la corrección multilingüe v3.2 |
| Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA | N/A (LoRA) | N/A | No disponible | LoRA | Aporta la corrección de fuga de idioma |

## Limitaciones y advertencias

- Alucinación: no hay documentación sobre tasas de alucinación; en modelos fusionados con LoRA conviene validar en el dominio de destino.
- Multilingüe: los idiomas exactos no están listados; los tags indican coreano y corpus multilingüe, pero no se garantiza cobertura de todos los idiomas.
- Contexto: la longitud de contexto no aparece en la información proporcionada; verificar antes de usarlo en tareas de contexto largo.
- Licencia Apache 2.0 permite uso comercial, pero las LoRA y el modelo base deben conservar avisos de atribución.
- MTP solo funciona en llama.cpp >= b13077; builds b12971–b13076 ignoran los tensores `blk.40.*` sin avisar, lo que desactiva la decodificación especulativa.
- El repositorio completo ocupa 247 GB por las múltiples cuantizaciones; descargar solo el nivel requerido.
- Las cuantizaciones de 4 bits pueden degradar la calidad multilingüe y de visión; para producción sensible usar Q6_K_XL o Q8_K_XL.
- Los borradores DFlash2 tienen licencias propias (DFLASH_LICENSE y DFLASH_NOTICE) que deben revisarse aparte.
- Requiere carga en dos shards (00001-of-00002) y el tronco denso en Q8_0 consume más VRAM de la esperada para un MoE.

## Enlaces

- Hugging Face: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-UD-Multilingual-Fix-GGUF
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B y https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-GGUF
- LoRA langleak-fix: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- LoRA Multilingual-Fix v3.2: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Variante AMD ROCm Unified Radiance: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Unified-Radiance
- Variante Apple Silicon oMLX: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Unified-oMLX
- GSQ-RCO GGUF: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-GSQ-RCO-GGUF
- Unsloth Dynamic GGUF: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Unsloth-UD-GGUF
- Heretic GGUF: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-GGUF
- Heretic Cyber GGUF: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-GGUF
- Strata: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Strata
- Basalt: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Basalt
- Apoyo al autor: https://buymeacoffee.com/creejee

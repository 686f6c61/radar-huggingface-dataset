# Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-v1-JP-DE-FR-PL-GSQ-RCO-GGUF

## Resumen

Qwen4-35B-A3B-Ungarbled-v1-JP-DE-FR-PL-GSQ-RCO-GGUF es una coleccion de cuantizaciones GGUF de baja VRAM derivadas de Qwen/Qwen4-35B-A3B, publicada por Cold-Serve Labs, un laboratorio independiente de pesos abiertos. El modelo base es un transformer con mezcla de expertos (MoE) de la familia Qwen4 (tag `qwen4exp`), distribuido bajo licencia Apache-2.0. La aportacion de este repositorio no es un modelo nuevo desde cero, sino un ajuste quirurgico de pesos (weight-only) que corrige fugas de tokens entre idiomas (chino/coreano y tambien ingles) en aleman, frances y japones, con mejoras zero-shot en polaco y neerlandes.

El repositorio se apoya en las cuantizaciones GSQ-RCO de ISTA-DASLab y las fusiona en streaming con un conjunto reducido de tensores adaptados (221 tensores GGUF, 251 modulos PEFT), preservando bit a bit (SHA-256 identico) los 690 tensores no tocados: los 256 expertos enrutados por capa, el `token_embd` en BF16 residente en CPU, la tabla PLE de n-gramas de 20,5B y la cabeza de decodificacion especulativa MTP en `blk.40`.

Es relevante ahora porque ofrece despliegue multilingue limpio en GPU de consumo (a partir de ~15,7 GiB de VRAM) con decodificacion especulativa MTP integrada, y porque la propia model card advierte de que esta version v1 ha sido superada por una v2 con mejores tasas de fuga. El dato real de parametros en safetensors es de 20.480.458.752, aunque el nombre comercial hace referencia a "35B-A3B".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), con cabeza MTP de decodificacion especulativa y tabla PLE de n-gramas |
| Parametros totales | 20.480.458.752 (safetensors); el nombre comercial indica "35B-A3B" |
| Parametros activos | 3B (segun denominacion A3B; no verificado en la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GSQ-RCO-Q2_K_XL, GSQ-RCO-IQ3_XXS (recomendada), GSQ-RCO-IQ3_S; tambien existen UD-Q4_K_XL, UD-Q6_K y Q8_0 en el repo v1 estandar |
| Idiomas soportados | de, fr, ja, pl, nl, en, zh (segun metadatos); el ajuste se centra en DE, FR, JA, PL y NL |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (shards de 2 partes), tabla PLE en GGUF Q8_0/BF16, LoRA PEFT opcional |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos: cada capa contiene 256 expertos enrutados (segun la descripcion del repositorio), lo que permite activar solo una fraccion de los parametros por token. Incluye una tabla PLE (n-gram) de 20,5B parametros compartida, un `token_embd` en BF16 de 1,02 GiB residente en CPU y una capa MTP (`blk.40`, 0,49 GiB) que habilita decodificacion especulativa integrada. El contexto maximo no se detalla en la informacion disponible.

El ajuste "Ungarbled" es un finetune weight-only: se adaptan 251 modulos PEFT (250 proyecciones del cuerpo no expertas fusionadas en F16 y el `output.weight`/`lm_head` fusionado en F32, con un `rel_delta` de 7,2e-4 y correlacion `rho = 1.000000`), mientras que los expertos enrutados y el resto de tensores permanecen bit a bit identicos a ISTA-DASLab. No se documentan en la informacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF/DPO. La innovacion principal es la correccion de fugas entre idiomas sin enmascaramiento de tokens en tiempo de ejecucion, mas la preservacion de la cabeza MTP para decodificacion especulativa.

## Capacidades

- Generacion de texto multilingue en aleman, frances, japones, polaco, neerlandes, ingles y chino.
- Correccion de fugas entre scripts (chino/coreano) y dentro del mismo script (ingles/idioma extranjero) en DE, FR y JA.
- Mejoras zero-shot en polaco y neerlandes no vistos durante el ajuste.
- Decodificacion especulativa MTP integrada en las cuantizaciones GSQ-RCO.
- Soporte de cuantizacion mixta de baja VRAM con expertos intactos.
- Compatibilidad con LoRA PEFT en tiempo de ejecucion (repo LoRA separado, 110,94 MiB).
- Soporte de vision mediante proyector opcional (mencionado en la model card, detalles no disponibles).
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking: la model card menciona evaluaciones "Thinking-HIGH" y "Think-OFF", lo que sugiere soporte de modo de razonamiento, aunque sin especificaciones detalladas.

## Casos de uso

- Atencion al cliente multilingue en Europa: el ajuste corrige fugas de chino e ingles en aleman y frances, lo que permite respuestas limpias en centros de contacto con clientes DE/FR sin enmascaramiento en tiempo de ejecucion.
- Generacion de contenido en japones: la reduccion de densidad de fuga en japones (hasta 13,8x con `presence_penalty=1.5` frente a 0.0) hace que el modelo sea adecuado para redaccion y traduccion JA en produccion.
- Despliegue en GPU de consumo: con la cuantizacion IQ3_XXS (~16,7 GiB de VRAM con `token_embd` en CPU) cabe en tarjetas de 24 GB, lo que permite servir un MoE multilingue en estaciones de trabajo locales.
- Traduccion y localizacion DE/FR/PL/NL: las mejoras zero-shot en polaco y neerlandes permiten usar el modelo para localizacion sin ajuste adicional especifico por idioma.
- Investigacion sobre fugas multilingues: el repositorio preserva checksums SHA-256 y ofrece ablaciones causales (por ejemplo, el efecto de `presence_penalty`), lo que lo hace util para reproducir estudios sobre contaminacion entre idiomas.
- Inferencia de baja latencia con MTP: la cabeza de decodificacion especulativa integrada acelera la generacion en `llama.cpp` para cargas interactivas.
- Pipelines de evaluacion y benchmarking: la separacion entre cuantizaciones GSQ-RCO y el repo LoRA permite comparar el efecto del ajuste con y sin fusion de pesos.

## Benchmarks y rendimiento

La model card reporta metricas de fuga y de recuperacion de cuantizacion, no benchmarks estandar (MMLU, HumanEval, GSM8K). Se presentan a continuacion los datos disponibles.

| Metrica | Valor |
|---|---|
| Fuga multilingue Thinking-HIGH (4 idiomas), v1 | 64,0 % |
| Fuga multilingue Thinking-HIGH, v2 (referencia) | 9,1 % verificado / 15,2 % sin filtrar |
| Fuga entre scripts chino/coreano, v2 | 0,0 % |
| Tasa de fuga en aleman, `presence_penalty=0.0` vs 1.5 (Stress20, Think-OFF) | 25 % vs 70 % (2,85x) |
| Densidad de fuga en japones, `presence_penalty=0.0` vs 1.5 | 0,56 vs 7,77 palabras/1k (13,8x) |
| Recuperacion base GSQ-RCO (Q2_K_XL / IQ3_XXS / IQ3_S) | 97,7 % / 99,6 % / 99,1 % |
| `rho` del cuerpo (min / media) | 0,9860 / 0,9976 |
| `rho` de `lm_head` | 1,0000 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada (con `token_embd` en CPU): ~15,7 GiB (Q2_K_XL), ~16,7 GiB (IQ3_XXS, recomendada), ~17,6 GiB (IQ3_S).
- VRAM para cuantizaciones estandar del repo v1: 24-48 GB (UD-Q4_K_XL, UD-Q6_K, Q8_0).
- GPU recomendadas: tarjetas de 24 GB (RTX 3090, RTX 4090) para las GSQ-RCO de baja VRAM; A100/H100 para cuantizaciones mayores o mayor throughput.
- Cabe en GPU de consumo: si, en RTX 3090/4090 con las cuantizaciones IQ3_XXS o Q2_K_XL.
- Opciones de despliegue: `llama.cpp` (soporte de `--ple` para la tabla n-gram, `token_embd` en CPU), LM Studio, Ollama y clientes compatibles con OpenAI; el repo LoRA permite cargar el ajuste sobre el modelo base.
- Ficheros complementarios: tabla PLE `ngram/Qwen4-35B-A3B-ngram-Q8_0.gguf` (20,27 GiB, mmap en CPU, cero VRAM) y tabla BF16 de 38,15 GiB compatible.
- Latencia y throughput: no disponible en la informacion proporcionada, aunque la cabeza MTP integrada esta pensada para decodificacion especulativa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Ungarbled-v1 (este) | 20,48B (nombre 35B-A3B) | no disponible | MoE multilingue con correccion de fugas | Apache-2.0 | GGUF + LoRA |
| Qwen4-35B-A3B (base) | 20,48B (nombre 35B-A3B) | no disponible | MoE multilingue original | Apache-2.0 | safetensors/GGUF |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 20,48B (nombre 35B-A3B) | no disponible | Cuantizacion GSQ-RCO sin ajuste de fugas | Apache-2.0 | GGUF |
| Ungarbled-v2 (sucesor) | 20,48B (nombre 35B-A3B) | no disponible | Correccion de fugas mejorada (64,0 % -> 9,1 %) | Apache-2.0 | GGUF + LoRA |

## Limitaciones y advertencias

- Version superada: la model card indica explicitamente que v1 ha sido reemplazada por Ungarbled-v2, que reduce la fuga multilingue del 64,0 % al 9,1 % verificado; la mayoria de usuarios nuevos deberian usar v2.
- Sensibilidad a `presence_penalty`: es obligatorio usar `presence_penalty=0.0`; con el preset oficial de Qwen4 (1,5) la fuga en aleman sube del 25 % al 70 % y la densidad de fuga en japones se multiplica por 13,8.
- Riesgo de alucinacion: no cuantificado en la informacion disponible.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Limitaciones de contexto e idioma: el ajuste se centra en DE, FR, JA, PL y NL; el rendimiento en otros idiomas (por ejemplo, chino o arabe, pese a figurar en los tags) no se detalla.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B y de las cuantizaciones ISTA-DASLab.
- Dependencia de ficheros complementarios: las cuantizaciones GSQ-RCO de baja VRAM requieren la tabla PLE de n-gramas (20,27 GiB) y, opcionalmente, el proyector de vision.
- Integridad de pesos: solo los 221 tensores adaptados difieren del original; el resto es bit a bit identico, lo que limita el alcance de la correccion a las proyecciones del cuerpo y la `lm_head`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-v1-JP-DE-FR-PL-GSQ-RCO-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizaciones GSQ-RCO de ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Repo GGUF estandar v1: https://huggingface.co/Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-v1-JP-DE-FR-PL-GGUF
- Repo LoRA v1: https://huggingface.co/Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-v1-JP-DE-FR-PL-LoRA
- LoRA de correccion de aleman: https://huggingface.co/Max77788990/Qwen4-35B-A3B-German-Fix-LoRA
- Sucesor Ungarbled-v2 LoRA: https://huggingface.co/Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-v2-JP-DE-FR-PL-LoRA
- Sucesor Ungarbled-v2 GSQ-RCO GGUF: https://huggingface.co/Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-v2-JP-DE-FR-PL-GSQ-RCO-GGUF
- Sucesor Ungarbled-v2 GGUF: https://huggingface.co/Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-v2-JP-DE-FR-PL-GGUF
- Web del laboratorio: https://coldservelabs.com
- Investigacion: https://coldservelabs.com/research
- GitHub: https://github.com/Cold-Serve-Labs
- X: https://x.com/Coldservelabs
- Ko-fi: https://ko-fi.com/coldservelabs
- Paper referenciado: arxiv:2604.18556
- Paper referenciado: arxiv:2605.00649

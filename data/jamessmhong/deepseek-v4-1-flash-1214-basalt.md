# jamessmhong/DeepSeek-V4.1-Flash-1214-Basalt

## Resumen

DeepSeek-V4.1-Flash-1214-Basalt es un paquete de pesos cuantizados en formato `.basalt` del modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214`, publicado por el usuario jamessmhong para su uso con el motor de inferencia Basalt (versiones v0.7.3+ y v0.8.0+). El modelo base es un transformer de arquitectura Mixture of Experts (MoE) de DeepSeek, y estos packs incluyen la cuantización de los expertos en formatos de baja precisión (Unsloth UD-IQ2_XXS o AtomicChat AD-Q2_K) manteniendo el backbone denso en Q8_0 nativo, junto con el proyector de visión BF16, un drafter especulativo DSpark Q8_0 y un perfil de enrutamiento de expertos medido sobre 38,7 millones de lookups reales.

La relevancia de esta publicación radica en que hace viable ejecutar un MoE de gran tamaño (el pack principal ocupa 310,2 GB) en hardware de consumo y estaciones de trabajo con 192-256 GB de RAM y GPUs de 16-24 GB, gracias al streaming de la matriz Engram desde NVMe (125,9 GiB sin ocupar RAM) y al enrutamiento de expertos guiado por perfil. El contexto soportado llega hasta 1.048.576 tokens, e incluye soporte de visión, tool calling paralelo y decodificación especulativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) transformer con MLA, hyper-connections y matriz Engram |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 1.048.576 tokens (`--max-context`) |
| Tipos de cuantizacion | UD-IQ2_XXS (expertos) + Q8_0 (backbone denso) + Q5_K (Engram); AD-Q2_K (expertos, capas críticas en MXFP4 + Q2_K/Q3_K) + Q5_K (Engram) |
| Idiomas soportados | no disponible (el perfil de enrutamiento se midió con coreano e inglés, entre otros) |
| Licencia | MIT |
| Formato de pesos | `.basalt` (packs autocontenidos); proyector de visión `mmproj-DeepSeek-V4.1-Flash-1214-BF16.gguf`; drafter DSpark `Q8_0` |

## Arquitectura y entrenamiento

El modelo base sigue una arquitectura MoE con atención MLA (Multi-head Latent Attention), hyper-connections nativas en F32 (`hc_attn_fn`, `hc_ffn_fn`) y tensores compresor/indexer de MLA en BF16. Los packs conservan estas capas en precisión completa mientras cuantizan únicamente los expertos, lo que reduce el tamaño sin degradar las partes sensibles del modelo. La matriz de embeddings por capa (`per_layer_token_embd.weight`, 125,9 GiB, denominada Engram) se mantiene en Q5_K y se transmite por filas desde disco, con cero consumo de RAM.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base usó RLHF o DPO. Los packs incluyen un perfil de enrutamiento (`deepseek41-1214-40x384.prof`) generado a partir de 38.734.488 lookups reales de decodificación sobre matemáticas, Python, Rust, C#/MQL5, coreano e inglés; según el autor, este perfil eleva la cobertura estática top-9 de 5,72 % a 17,07 % (3,0×) y la top-67 de 32,40 % a 53,68 % sin impacto en calidad. También se incluye un drafter especulativo DSpark Q8_0 para decodificación especulativa (`--spec 6` recomendado en v0.8.0+).

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento (etiquetas think) activable.
- Generación de código en múltiples lenguajes (se validó con Python, Rust y C#/MQL5).
- Razonamiento matemático avanzado: el autor reporta 10/10 en un conjunto de 10 problemas difíciles de AIME y algoritmia con temperatura 0.
- Soporte de visión mediante proyector `mmproj-DeepSeek-V4.1-Flash-1214-BF16.gguf` (`--vision dynamic`).
- Tool calling paralelo: el pack embebe la plantilla de chat actualizada de DeepSeek-V4.1-Flash-1214.
- Contexto largo de hasta 1.048.576 tokens, con configuración medida a 512K × 4 slots.
- Decodificación especulativa con drafter DSpark Q8_0 integrado.
- Ejecución multi-GPU en modo peer (Blackwell sm_120 nativo; Ada sm_89 y Ampere sm_86/sm_80 mediante flags de compilación).

## Casos de uso

- Razonamiento matemático y algorítmico de alta dificultad: el modelo resuelve problemas tipo AIME con modo de pensamiento activado; el autor reporta 10/10 en su suite de 10 problemas difíciles y 23/23 en una suite de 23 problemas, con tiempos de 188 s y 373,9 s respectivamente en el pack UD-IQ2_XXS.
- Asistente de programación en producción: soporta tool calling paralelo y generación de código en varios lenguajes; puede integrarse en pipelines de revisión o generación de parches con la plantilla de chat oficial embebida.
- Análisis de documentos extensos con visión: gracias al contexto de hasta 1.048.576 tokens y al proyector de visión, permite procesar repositorios completos, informes largos o capturas de pantalla en una sola ventana.
- Despliegue en estación de trabajo con RAM limitada: el streaming de la matriz Engram desde NVMe permite servir el modelo con 192-256 GB de RAM y 16-24 GB de VRAM, adecuado para equipos con almacenamiento NVMe rápido.
- Investigación sobre cuantización de MoE: los dos packs (UD-IQ2_XXS y AD-Q2_K) y el perfil de enrutamiento permiten comparar precisión y rendimiento entre configuraciones con el mismo motor.
- Servicio multi-usuario con contexto largo: la configuración medida de 512K × 4 slots con KV en FP8 y 4 peticiones concurrentes (`--max-running 4`) sirve para cargas de trabajo con sesiones simultáneas de contexto muy largo.
- Evaluación de decodificación especulativa: el drafter DSpark integrado permite medir el impacto de `--spec` (el autor reporta 42,4 tok/s sin especulación frente a 56,4 tok/s con `spec 5` en AD-Q2_K).

## Benchmarks y rendimiento

El autor publica mediciones propias en un equipo con Threadripper 3970X, RTX 5070 Ti 16 GB, RTX 3090 Ti 24 GB en modo peer y 256 GB de RAM:

| Pack y configuración | Contexto × slots | RAM usada (expertos) | specbench (code / json / prose) | Suite 23 problemas (think=on) | Suite 10 problemas AIME (temp=0) |
|---|---:|---:|---:|---:|---:|
| UD-IQ2_XXS (v0.8.0+, spec 6, perfil 1214, rp 0.10) | 512K × 4 | 124,4 GiB | 89,6 / 99,8 / 53,4 (media 80,9 tok/s) | 23/23 en 188 s | 10/10 en 373,9 s (78,5 tok/s ef.) |
| AD-Q2_K (v0.7.3, spec 5) | 256K × 3 | ~168 GiB | 55,5 / 70,2 / 43,5 (media 56,4 tok/s) | 23/23 en 342 s | 10/10 en 527,6 s (53,6 tok/s ef.) |
| AD-Q2_K (v0.7.3, spec 0, referencia) | 128K × 4 | ~168 GiB | 39,4 / 42,0 / 45,8 (media 42,4 tok/s) | 23/23 en 411 s | 10/10 en 852,3 s (41,1 tok/s ef.) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM: no se indica un mínimo explícito; el autor ejecuta con 16 GB + 24 GB en modo peer y reserva 256 MiB (`--vram-reserve-mib 256`).
- RAM: 192-256 GB para el pack UD-IQ2_XXS con 40 GB de VRAM; 128 GB si se dispone de 64+ GB de VRAM; 256 GB para el pack AD-Q2_K.
- Almacenamiento: NVMe con al menos 310,2 GB (UD-IQ2_XXS) o 359,9 GB (AD-Q2_K) para los packs, más el streaming de la matriz Engram de 125,9 GiB.
- GPUs probadas: RTX 5070 Ti 16 GB (Blackwell sm_120) y RTX 3090 Ti 24 GB como peer; soporte de Ada (sm_89) y Ampere (sm_86/sm_80) mediante flags de compilación (`-DPEER_ADA=ON`, `-DPEER_AMPERE=ON`).
- Despliegue: motor Basalt v0.7.3+ o v0.8.0+ (`bin/basalt serve`); no se mencionan otros motores (vLLM, llama.cpp, Ollama, TGI) compatibles con el formato `.basalt`.
- Throughput medido: 80,9 tok/s de media en specbench con UD-IQ2_XXS y spec 6; 56,4 tok/s con AD-Q2_K y spec 5; 42,4 tok/s con AD-Q2_K sin especulación.

## Comparativa con modelos similares

| Modelo | Pack / formato | Tamaño | Contexto | Rendimiento reportado | Licencia |
|---|---|---:|---:|---|---|
| DeepSeek-V4.1-Flash-1214-Basalt (UD-IQ2_XXS) | `.basalt` | 310,2 GB | hasta 1.048.576 | 80,9 tok/s medios; 23/23 y 10/10 en suites del autor | MIT |
| DeepSeek-V4.1-Flash-1214-Basalt (AD-Q2_K) | `.basalt` | 359,9 GB | hasta 1.048.576 | 56,4 tok/s medios (spec 5); 23/23 y 10/10 | MIT |
| DeepSeek-V4.1-Flash-1214-OpenUncensored-Basalt | `.basalt` | no disponible | no disponible | no disponible | no disponible |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | pesos oficiales | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Requiere el motor Basalt (v0.7.3+ o v0.8.0+); el formato `.basalt` no es compatible con motores estándar como vLLM, llama.cpp o TGI.
- Los requisitos de RAM (192-256 GB) y almacenamiento NVMe (310-360 GB) excluyen su uso en equipos de consumo convencionales.
- La cuantización de expertos a 2 bits (UD-IQ2_XXS, AD-Q2_K) puede introducir degradación de calidad no cuantificada en la información disponible; el autor afirma "zero quality impact" para el perfil de enrutamiento, pero no publica comparativas de perplejidad frente al modelo base.
- El perfil de enrutamiento se midió sobre un conjunto concreto de dominios (matemáticas, Python, Rust, C#/MQL5, coreano, inglés); su eficacia en otros dominios o idiomas no está verificada.
- Los benchmarks publicados son mediciones propias del autor en un equipo concreto, no evaluaciones independientes ni estándar.
- La licencia MIT se aplica al pack, pero no se detalla la licencia del modelo base ni posibles restricciones heredadas.
- Riesgo de alucinación y sesgos: no se documentan en la información disponible.
- El número de likes (1) y la ausencia de pipeline declarado sugieren un uso limitado y poca validación comunitaria.

## Enlaces

- Pack en Hugging Face: https://huggingface.co/jamessmhong/DeepSeek-V4.1-Flash-1214-Basalt
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Motor Basalt: https://github.com/jesdga95/basalt
- PR de soporte Ampere/Ada peer: https://github.com/jesdga95/basalt/pull/2681
- Edición sin censura: https://huggingface.co/jamessmhong/DeepSeek-V4.1-Flash-1214-OpenUncensored-Basalt

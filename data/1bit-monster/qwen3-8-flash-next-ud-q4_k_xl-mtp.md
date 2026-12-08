# 1bit-MONSTER/Qwen3.8-Flash-Next-UD-Q4_K_XL-MTP

## Resumen
Qwen3.8-Flash-Next-UD-Q4_K_XL-MTP es un paquete listo para ejecutar que combina una cuantización GGUF dinámica UD-Q4_K_XL del modelo Qwen3.8-Flash-Next con su cabecera de borrador MTP (multi-token prediction) correspondiente. No introduce pesos nuevos: empaqueta en un único repositorio archivos que Unsloth ya publicaba por separado en `unsloth/Qwen3.8-Flash-Next-GGUF`, documentando la combinación de cuantización y flags que el autor midió como el punto óptimo de velocidad en hardware AMD de consumo (iGPU Strix Halo).

El modelo base es Qwen3.8-Flash-Next, un MoE de aproximadamente 175 000 millones de parámetros totales con 512 expertos y top-10 activos, identificado en los metadatos GGUF con la arquitectura `qwen4exp`. El paquete está pensado para la ruta GGUF de llama.cpp dentro del motor propietario del autor (1bit engine) y se distribuye bajo licencia qwen-community-1.0.

Su relevancia práctica reside en la documentación de rendimiento: el autor reporta que la cuantización sola decodifica a unos 26 tok/s en Strix Halo, y que al emparejarla con la cabecera MTP se alcanzan 40-49 tok/s, la mayor aceleración medida dentro de la familia Qwen3.8. El repositorio incluye además métricas de calidad frente a Q8_0 y advierte explícitamente de que la procedencia exacta de los archivos es `provenance-unrecorded`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (metadatos GGUF: `qwen4exp`); 512 expertos, top-10 activos |
| Parametros totales | 176 943 899 520 (~176,9 B) |
| Parametros activos | no disponible (top-10 de 512 expertos; no se publica el recuento exacto) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | UD-Q4_K_XL (Dynamic 2.0 de Unsloth) para el modelo base; Q8_0 para la cabecera MTP |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (`license: other` en la model card) |
| Formato de pesos | GGUF (4 shards para el modelo + 1 archivo MTP) |

## Arquitectura y entrenamiento
El modelo base es un transformer de mezcla de expertos (MoE) con 512 expertos y enrutamiento top-10, según la model card. Los metadatos del shard 1 declaran `general.name = Qwen3.8 Flash Next` y `general.architecture = qwen4exp`, sin campo `general.quantized_by`. El paquete añade una cabecera de borrador MTP independiente en Q8_0 (4 137 429 120 bytes) que actúa como modelo de decodificación especulativa: se invoca con `--spec-type draft-mtp -md MTP/mtp-Qwen3.8-Flash-Next-Q8_0.gguf -ngld 99 --spec-draft-n-max 3`, y el autor verificó que `--spec-draft-n-max 5` resultaba más lento que 3.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base. La model card sí documenta que la procedencia de los archivos es `provenance-unrecorded`: no se puede afirmar el comando del cuantizador ni el sha256 de origen, y ninguna revisión de `unsloth/Qwen3.8-Flash-Next-GGUF` publica exactamente estos bytes (comprobado el 2026-12-01 contra los 42 commits que tocan la ruta UD-Q4_K_XL). Los sha256 por archivo del propio repositorio son el único anclaje disponible.

## Capacidades
- Generación de texto conversacional: el tag `conversational` y la orientación del modelo base apuntan a uso de chat multi-turno.
- Decodificación especulativa mediante cabecera MTP: acelera la inferencia de 26 a 40-49 tok/s en el hardware medido.
- Razonamiento y código: capacidades heredadas del modelo base Qwen3.8-Flash-Next; no se detallan en la información disponible.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; la model card no enumera idiomas.
- Modo thinking, visión o audio: no disponible en la información proporcionada.
- Compatibilidad con endpoints: el tag `endpoints_compatible` sugiere integración con infraestructura de serving estándar.

## Casos de uso
- Inferencia local en hardware AMD de consumo: el paquete está optimizado y medido para iGPU Strix Halo, donde la combinación UD-Q4_K_XL + MTP ofrece 40-49 tok/s con unos 110 GB de RAM residente para los pesos. Es el escenario principal documentado por el autor.
- Servicio conversacional de baja latencia en un solo equipo: la decodificación especulativa con la cabecera MTP reduce el tiempo por token de forma sustancial frente a la cuantización sola, lo que hace viable un chatbot interactivo en un nodo con suficiente memoria.
- Despliegue con presupuesto de memoria ajustado: las flags `-ot per_layer_token_embd=CPU` (libera unos 27 GB, baja a 17-23 tok/s) y `--cpu-moe` (10-17 tok/s) permiten ejecutar el modelo cuando no se dispone de los ~110 GB completos, aceptando menor throughput.
- Evaluación de calidad de cuantizaciones: el repositorio publica PPL, KLD y same top-p frente a Q8_0, lo que sirve como referencia reproducible para quien compare cuantizaciones de la familia Qwen3.8.
- Integración en el motor 1bit: la ruta nativa `1bit serve --mtp` está pensada para ejecutar este bundle directamente, una vez verificado el fix upstream `ggml-org#28243` que el autor integró en su PR #110.
- Reproducción de benchmarks de decodificación especulativa: los comandos y resultados documentados permiten replicar la comparación entre MTP activado y desactivado en llama.cpp con la rama `qwen4exp/mtp`.

## Benchmarks y rendimiento

| Prueba | Resultado | Estado MTP |
|---|---|---|
| Decodificación, UD-Q4_K_XL residente | ~26 tok/s | off (sin drafter) |
| Decodificación con cabecera MTP | 40-49 tok/s | on, `--spec-draft-n-max 3` |
| Decodificación con `-ot per_layer_token_embd=CPU` (libera ~27 GB) | 17-23 tok/s | off |
| Decodificación con `--cpu-moe` | 10-17 tok/s | off |
| Prefill | no medido | no disponible |

| Métrica de calidad | Valor | Referencia |
|---|---|---|
| PPL | 3,3346 ± 0,0547 | Q8_0 de Unsloth @ `f5d175de` (base 3,3139 ± 0,054) |
| KLD media | 0,00672 ± 0,00312 | misma base |
| RMS Δp | 7,795 ± 0,152 % | misma base |
| Same top-p | 92,641 ± 0,204 % | misma base |
| Δp mediana | −0,003 % (cola 1 %: −27,7 %; cola 0,1 %: −60,0 %; mínimo −85,8 %) | misma base |

Medición realizada el 2026-12-06 con `-c 512 -b 512 --chunks 64`, `-ngl 0 --no-repack`, CPU, 64/64 chunks. La referencia BF16 completa (335 GiB en safetensors) no cabe en la máquina de medición, por lo que la comparación es contra Q8_0 y no contra BF16. El autor señala que el same top-p del 92,64 % queda por debajo de su umbral del 95 %, aunque la mediana de token no se ve afectada y la divergencia se concentra en el ~5 % inferior de tokens.

## Requisitos de hardware
- VRAM/RAM estimada para inferencia: del orden de 110 GB residentes solo para los pesos en UD-Q4_K_XL; el repo completo ocupa 115,5 GB.
- Hardware medido: iGPU AMD Strix Halo (ruta GGUF de llama.cpp en el motor 1bit).
- GPU dedicadas (A100, H100, RTX 4090): no se han publicado mediciones en la información disponible.
- ¿Cabe en GPU de consumo? No en tarjetas con 24 GB o menos; requiere aproximadamente 110 GB de memoria, por lo que el escenario realista es iGPU con memoria unificada grande o configuraciones multi-GPU/servidor.
- Opciones de despliegue: llama.cpp (rama `qwen4exp/mtp` de `danielhanchen/llama.cpp` para la cabecera MTP standalone en el momento de la medición), motor 1bit (`1bit serve --mtp`), y la ruta GGUF estándar para el modelo base. vLLM, TGI, Ollama y similares no se mencionan en la información disponible.
- Latencia y throughput: 26 tok/s sin MTP y 40-49 tok/s con MTP en Strix Halo; 17-23 tok/s con offload de embeddings a CPU; 10-17 tok/s con `--cpu-moe`. Prefill no medido.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-UD-Q4_K_XL-MTP (este) | ~176,9 B totales, MoE 512 expertos top-10 | no disponible | UD-Q4_K_XL + MTP Q8_0 | qwen-community-1.0 | Bundle con MTP; 40-49 tok/s en Strix Halo |
| unsloth/Qwen3.8-Flash-Next-GGUF (Q8_0) | ~176,9 B (mismo base) | no disponible | Q8_0 | qwen-community-1.0 | Referencia de calidad usada en las mediciones; sin cabecera MTP empaquetada |
| Qwen/Qwen3.8-Flash-Next (BF16) | ~176,9 B (mismo base) | no disponible | BF16 safetensors (335 GiB) | qwen-community-1.0 | Referencia completa; no publica GGUF y no cabe en la máquina de medición del autor |

No se dispone de datos de benchmarks comparativos frente a otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias
- Procedencia no registrada: el autor no puede afirmar el comando del cuantizador ni el sha256 de origen de ninguno de los cinco archivos; los bytes no coinciden con ninguna revisión publicada de `unsloth/Qwen3.8-Flash-Next-GGUF`. Los sha256 del propio repo son el único anclaje.
- Calidad por debajo del umbral del autor: same top-p del 92,64 % frente a Q8_0, por debajo del 95 % fijado como criterio; la divergencia se concentra en la cola inferior de tokens (cola 0,1 %: −60,0 %).
- Referencia de calidad contra Q8_0, no contra BF16: no existe GGUF BF16 y la referencia completa de 335 GiB no cabe en la máquina de medición.
- Ruta MTP no reverificada en el motor nativo: los números se obtuvieron con la rama `qwen4exp/mtp`; el autor indica que `1bit serve --mtp` "debería funcionar, pero no se ha reverificado" tras integrar el fix upstream.
- Dependencia de build específica: upstream llama.cpp no podía cargar la cabecera MTP standalone `qwen4exp` en el momento de la medición (`check_tensor_dims: output_hc_norm.weight not found`).
- Requisito de memoria elevado: ~110 GB residentes para los pesos; las alternativas de offload reducen el throughput a 10-23 tok/s.
- Prefill sin medir: no hay datos de latencia de prefill para este bundle.
- Idiomas, contexto y sesgos: no disponible en la información proporcionada.
- Licencia qwen-community-1.0: es necesario revisar el archivo LICENSE del repositorio para conocer las restricciones exactas de uso comercial.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/1bit-MONSTER/Qwen3.8-Flash-Next-UD-Q4_K_XL-MTP
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- GGUF de referencia de Unsloth: https://huggingface.co/unsloth/Qwen3.8-Flash-Next-GGUF
- Colección de variantes Qwen3.8 de 1bit-MONSTER: https://huggingface.co/collections/1bit-MONSTER/qwen38-variants-1bit-monster-6b0efbb746440fc0c454e3f1
- Página de familias del autor: https://huggingface.co/1bit-MONSTER#families
- Punto de entrada del autor: https://huggingface.co/1bit-MONSTER#start-here
- Issue de seguimiento de calidad (engine#3723): https://github.com/1bit-MONSTER/engine/issues/3723#issuecomment-7453823125
- Fix upstream de carga de la cabecera MTP: ggml-org/llama.cpp#28243
- Rama de llama.cpp usada en las mediciones: `danielhanchen/llama.cpp`, rama `qwen4exp/mtp`

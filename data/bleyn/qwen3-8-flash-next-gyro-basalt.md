# Bleyn/Qwen3.8-Flash-Next-Gyro-Basalt

## Resumen

Qwen3.8-Flash-Next-Gyro-Basalt es un paquete de pesos cuantizados en formato `.basalt` del modelo Qwen3.8-Flash-Next, publicado por el usuario Bleyn para el motor de inferencia Basalt. No es un modelo entrenado desde cero, sino una conversión y reempaquetado del modelo base de Qwen en el que los expertos enrutados se almacenan como códigos APR trellis en una base rotada mediante Hadamard por bloques (el llamado pliegue Gyro), dentro de tipos de empaquetado ggml 144-149. El repositorio incluye dos variantes del mismo modelo: Gyro-S (58,2 GiB) y Gyro-M (89,4 GiB), ambas con arquitectura `qwen4exp`, 48 capas, 512 expertos con 10 activos por token y una ventana de contexto de 262.144 tokens (ampliable con YaRN).

La relevancia de este artefacto es de infraestructura más que de modelado: demuestra un formato de cuantización MoE de 4 bits orientado a reducir el tráfico de expertos desde disco durante la inferencia, e incluye en un único archivo los pesos, el tokenizador, la plantilla de chat, el borrador MTP para decodificación especulativa, las copias de hiperconexión en 8 bits y el proyector de visión (907 MB). Está pensado para desarrolladores que despliegan modelos MoE grandes en hardware con VRAM limitada y almacenamiento rápido, no para uso directo con llama.cpp, Ollama o vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen4exp` (transformer Mixture-of-Experts), 48 capas |
| Parametros totales | no disponible |
| Parametros activos | 10 expertos activos por token sobre 512 totales (`512x56B`) |
| Longitud de contexto | 262.144 tokens (ampliable con YaRN) |
| Tipos de cuantizacion | 4 bits; APR trellis en base rotada Hadamard (Gyro), tipos ggml 144-149; Gyro-S derivado de TQ1_0, Gyro-M derivado de TQ2_0 |
| Idiomas soportados | no disponible |
| Licencia | Qwen Community License 1.0 (`qwen-community-1.0`) |
| Formato de pesos | `.basalt` (packs Gyro-S de 58,2 GiB y Gyro-M de 89,4 GiB) |

Datos adicionales del paquete: dimensión de embedding 2560, 24 cabezas de atención y 2 cabezas KV. El tamaño total del repositorio es de 283,5 GB. El pack Gyro-S tiene SHA-256 `c12f0926ac7fd56124dc85b9a09d0afb73ea3ff59836967188cc333097554f10`; el Gyro-M, `b07e49844faf71e139a5f7697627415bf8855cfe6e3f0bab4537201670f6ecc5`.

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3.8-Flash-Next, un transformer Mixture-of-Experts con 48 capas, 512 expertos y 10 activos por token, dimensión de embedding 2560 y 24 cabezas de atención con 2 cabezas KV (GQA). El paquete no contiene información sobre el entrenamiento del modelo base: no se documentan tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO.

La innovación técnica del artefacto está en la representación de los expertos: se almacenan como códigos APR trellis en una base rotada mediante Hadamard por bloques (pliegue Gyro), con layout de expertos versión 9, que solo interpretan motores con soporte Gyro. El paquete integra además un borrador MTP (cabeza densa más vocabulario de borrador de 248.320 tokens, con 24.000 ids muestreados) para decodificación especulativa; la cabeza densa es la del checkpoint, no auto-destilada (`meta.mtp.dense.tuning` es `null`), por lo que la aceptación del borrador corresponde a una cabeza sin ajustar. La conversión se realizó con `tools/convert/convert.py` de la rama de Basalt en la revisión `70bf1406c3`, usando `--compat-bf16` en las proyecciones que llevaban `IQ4_NL` en el origen (decuantización a bf16 con error máximo absoluto medido por tensor). Los tensores de hiperconexión, ya en BF16, se convirtieron de forma exacta. El cuantizador del GGUF origen se identifica como Agention (APR, rotor encoder).

## Capacidades

- Generación de texto y razonamiento en un modelo MoE de gran escala, con ventana de contexto de 262.144 tokens.
- Capacidad multimodal de visión mediante el proyector `vision/mmproj` (907 MB) incluido en el paquete.
- Decodificación especulativa mediante el borrador MTP integrado (aceptación medida del 63,6 % en conversacional, 96,8 % en estructurado y 60,2 % en prosa en el pack Gyro-M).
- Soporte de plantilla de chat y tokenizador embebidos en el propio archivo.
- Tool calling, uso de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Idiomas soportados: no disponible.

## Casos de uso

- Despliegue de un MoE de contexto largo en un único nodo con GPU de VRAM limitada: el formato Gyro reduce el tamaño de los expertos a 4 bits y permite al motor Basalt servir solo los expertos necesarios desde SSD, lo que hace viable un modelo de 262.144 tokens de contexto en hardware que no podría cargar los pesos completos en VRAM.
- Inferencia con decodificación especulativa: el borrador MTP incluido en el pack permite acelerar la generación en tareas estructuradas (aceptación del 96,8 % en modo `struct` según el bench del autor), útil en pipelines que generan JSON o código con formato fijo.
- Procesamiento de documentos largos con componente visual: el proyector de visión embebido permite pasar páginas escaneadas o capturas junto con prompts de hasta 262.144 tokens, por ejemplo para extracción de información de informes extensos.
- Evaluación de formatos de cuantización MoE: investigadores que comparan TQ1_0 frente a TQ2_0 y el efecto del pliegue Gyro en latencia y aceptación del borrador pueden usar los dos packs del repositorio como banco de pruebas reproducible (el autor publica SHA-256 de cada fuente y de cada conversión).
- Servidor de chat con contexto masivo: el pack incluye tokenizador y plantilla de chat, de modo que el servidor de Basalt puede exponer el modelo sin dependencias externas de tokenización.
- Benchmarking de motores de inferencia: el repositorio documenta el comando `basalt-bench` con configuración concreta (`-t conv,struct,prose -p 16384 -r 2`), lo que sirve como referencia para comparar motores alternativos sobre el mismo modelo.

## Benchmarks y rendimiento

El autor publica resultados de `basalt-bench` (dos repeticiones en caliente, build `70bf1406c3`) para el pack Gyro-M:

| Metrica | Gyro-M | Gyro-S (referencia del autor) |
|---|---|---|
| Prefill (tok/s, a 16.384) | 218 ± 3 | no disponible en el extracto |
| Decode conversacional (tok/s) | 31 ± 1 | no disponible en el extracto |
| Decode estructurado (tok/s) | 51 ± 1 | no disponible en el extracto |
| Decode prosa (tok/s) | 31 ± 1 | no disponible en el extracto |
| Aceptación MTP (conv / struct / prose) | 63,6 % / 96,8 % / 60,2 % | struct: 85,4 % |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los números anteriores son de rendimiento del motor, no de precisión de la tarea.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Como referencia, el autor indica que en su host el motor sirvió en streaming unos 3,7 GiB de 28,2 GiB del modelo en Gyro-S y unos 10 GiB de 35,0 GiB en Gyro-M, con 9.782 y 12.829 expertos servidos desde SSD respectivamente; el resto residía en memoria.
- GPU recomendadas: no disponible. El diseño depende de almacenamiento SSD rápido y de un motor con soporte Gyro; no se documentan modelos de GPU concretos.
- ¿Cabe en GPU de consumo? No disponible. Los packs ocupan 58,2 GiB y 89,4 GiB, por lo que no caben íntegros en GPUs de consumo; el caso de uso previsto es el streaming parcial desde SSD.
- Opciones de despliegue: exclusivamente el motor Basalt (librería `basalt`, binario `basalt-bench` y servidor del mismo proyecto). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, ya que el layout de expertos versión 9 requiere el pliegue Gyro.
- Latencia y throughput: prefill de 218 ± 3 tok/s a 16.384 tokens y decode de 31-51 tok/s según el modo, medidos en el host del autor para Gyro-M.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-Gyro-Basalt (Gyro-S / Gyro-M) | MoE 512 expertos, 10 activos; totales no disponibles | 262.144 (YaRN) | `.basalt`, 4 bits APR trellis | Qwen Community License 1.0 | Hugging Face, solo motor Basalt |
| Qwen/Qwen3.8-Flash-Next (modelo base) | no disponible | no disponible | pesos originales de Qwen | Qwen Community License 1.0 | Hugging Face |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

La información proporcionada no incluye datos de otros modelos comparables, por lo que no se puede establecer una comparativa de rendimiento frente a alternativas.

## Limitaciones y advertencias

- Dependencia total del motor Basalt: el layout de expertos versión 9 y el pliegue Gyro solo los interpretan motores con soporte Gyro en la revisión `70bf1406c3` o posterior; otros runtimes no pueden cargar el pack.
- El borrador MTP usa la cabeza densa del checkpoint sin ajustar (`meta.mtp.dense.tuning` es `null`), por lo que la aceptación especulativa es la de una cabeza no destilada y puede ser inferior a la de artefactos con cabeza ajustada.
- Los pesos provienen de GGUF cuantizados por terceros (Agention) y se reconvirtieron con `--compat-bf16`; hay pérdida acumulada de precisión en las proyecciones `IQ4_NL` y en las de `Q8_0` (error máximo absoluto medido y registrado por tensor, pero no nulo).
- El tamaño de los packs (58,2 GiB y 89,4 GiB) y el streaming desde SSD implican que el rendimiento depende críticamente de la velocidad del almacenamiento; el propio autor atribuye la caída de throughput de Gyro-M frente a Gyro-S al mayor volumen servido desde disco.
- Licencia Qwen Community License 1.0: es una licencia comunitaria con condiciones específicas, no una licencia open source permisiva; debe revisarse antes de uso comercial.
- Idiomas soportados no documentados en la ficha; no se puede garantizar cobertura multilingüe más allá de lo que ofrezca el modelo base.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada.
- El repositorio ha sido modificado (el autor indica que se eliminó un build anterior con el mismo nombre), por lo que conviene verificar los SHA-256 publicados antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/Bleyn/Qwen3.8-Flash-Next-Gyro-Basalt
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Motor Basalt: https://github.com/jesdga95/basalt
- Commit del modelo base citado en la model card: `de4b8e4d43b917e7706784d8bb445c9af86a3540` (repositorio de Qwen/Qwen3.8-Flash-Next)
- Checksums: `sha256.txt` dentro del repositorio de Hugging Face

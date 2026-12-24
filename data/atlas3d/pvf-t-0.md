# Atlas3D/PVF-T-0

## Resumen

PVF-T-0 es un repositorio de artefactos de investigación publicado por Atlas3D el 12 de diciembre de 2026, no un modelo con pesos propios. Contiene 18 checkpoints de adaptadores en formato PyTorch (`.pt`) —LoRAs, micro-aLoRAs y adaptadores "collar"— que suman 1.480.093.364 bytes (1,38 GiB), producidos durante los experimentos del proyecto PVF-T-0. El repositorio no redistribuye los pesos de los modelos base: estos se referencian mediante pines SHA-256 de `config.json` y `tokenizer.json` de tres modelos stock: `Qwen/Qwen3.5-4B`, `Qwen/Qwen3.5-0.8B` y `google/gemma-4-E4B-it`.

El propósito es la auditabilidad y reproducibilidad de experimentos de "falsificación": entre los adaptadores hay controles negativos deliberadamente falsificados (por ejemplo, `phase4_icot_si_24k_4b_lora_ckpt.pt`, los `*_neg_alora.pt` y los `*_08b_bs_alora.pt`), de modo que las ejecuciones del proyecto puedan verificarse sin redistribuir pesos base. El repositorio incluye `SHA256SUMS.txt` para validar la integridad de los 18 checkpoints, y el código de carga y evaluación vive en un repositorio separado de GitHub.

La relevancia actual es metodológica y de trazabilidad: el paquete permite a investigadores reproducir los brazos positivos y negativos del tracker PVF-T-0 emparejando cada `.pt` con la versión exacta de su modelo base. No es una distribución apta para despliegue en producción, como advierte explícitamente su propia model card (`certifies_zero_unknowns: false`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA / micro-aLoRA / "collar" sobre modelos base transformer existentes (no es un modelo independiente) |
| Parametros totales | No aplicable (repositorio de adaptadores); 18 checkpoints `.pt` que totalizan 1.480.093.364 bytes |
| Parametros activos | No aplicable (no es MoE) |
| Longitud de contexto | No disponible (depende del modelo base emparejado) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | MIT para los adaptadores; modelos base bajo sus propias licencias: Apache-2.0 (Qwen3.5-4B y Qwen3.5-0.8B) y Gemma Terms of Use (gemma-4-E4B-it) |
| Formato de pesos | `.pt` de PyTorch (no son directorios PEFT de Hugging Face); validacion con `SHA256SUMS.txt` |

## Arquitectura y entrenamiento

No existe una arquitectura de modelo propia: se trata de un conjunto de adaptadores de bajo rango (LoRA, micro-aLoRA y una variante que el autor denomina "collar") que se inyectan sobre los transformers Qwen3.5-4B, Qwen3.5-0.8B o Gemma-4-E4B-it. Los checkpoints se almacenan como ficheros `.pt` brutos de PyTorch, por lo que el cargador y las rutinas de evaluación deben tomarse del arnés complementario en `Atlas3DSS/PVF-T-0` en GitHub, no de la librería estándar PEFT.

El repositorio agrupa 3 checkpoints en `adapters/overnight_24k_icot_si/` y 15 en `adapters/fold2/`, con tamaños individuales entre 10,39 MiB y 266,30 MiB. La model card indica que proceden de ejecuciones GPU de PVF-T-0 y que se publican junto a hashes criptográficos. Varios checkpoints son explícitamente controles negativos o brazos de falsificación (por ejemplo, uno donde "no-replay" colapsa `X_mcq`), lo que hay que tener en cuenta antes de reutilizar cualquiera de ellos. No se documentan el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- El repositorio no es un modelo ejecutable por sí mismo: no contiene scripts de inferencia ni de evaluación.
- Se limita a distribuir adaptadores y pines SHA-256 de tres modelos base (`Qwen/Qwen3.5-4B`, `Qwen/Qwen3.5-0.8B`, `google/gemma-4-E4B-it`).
- Incluye verificación de integridad mediante `SHA256SUMS.txt` de los 18 checkpoints.
- Incluye controles negativos falsificados para aislar el efecto de los adaptadores positivos.
- Capacidades de generación, razonamiento, código, matemáticas o visión: no disponibles independientemente; dependen íntegramente del modelo base emparejado.
- Soporte de tool calling, agentes y multilingüismo: no disponible en el repositorio.
- Capacidades especiales (modo think, visión, audio): no disponibles en el repositorio.

## Casos de uso

- Auditoría de reproducibilidad: descargar los adaptadores, comprobar con `sha256sum -c` sobre `SHA256SUMS.txt` y emparejarlos con las versiones exactas de los modelos base verificando los pines de `config.json` y `tokenizer.json`; sirve para confirmar que una ejecución histórica de PVF-T-0 se puede reproducir bit a bit.
- Estudio de controles negativos: usar los `*_neg_alora.pt` y `*_08b_bs_alora.pt` como referencia de comportamiento esperado en brazos sin efecto, útil para validar tarjetas de evaluación o detectar regresiones en pipelines de medida.
- Reproducción del brazo overnight 24K iCoT-SI: descargar solo `adapters/overnight_24k_icot_si/*` con el filtro `--include` y ejecutar el arnés de `Atlas3DSS/PVF-T-0` para replicar la caída de `X_mcq` documentada.
- Desarrollo de nuevos adaptadores para comparación sobre Qwen3.5-4B: los pines SHA-256 permiten fijar una línea base exacta antes de introducir variantes propias.
- Referencia metodológica para experimentos de falsificación: documentar el patrón de publicación (hash de pesos, hash de tokenizer, controles negativos explícitos) al diseñar nuestros propios artefactos de investigación.
- Validación de carga de adaptadores `.pt` en Linux con PyTorch y `transformers`: útil para probar el arnés de carga frente a ficheros no-PEFT antes de integrarlo en un pipeline interno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Espacio en disco: al menos 1,5 GiB para los 18 adaptadores (1,38 GiB reales); los ficheros individuales van de 10,39 MiB a 266,30 MiB.
- VRAM adicional: la de los pesos del modelo base emparejado (`Qwen/Qwen3.5-4B`, `Qwen/Qwen3.5-0.8B` o `google/gemma-4-E4B-it`); la model card no detalla cifras concretas para estos modelos.
- Entorno: Linux, Python y PyTorch para cargar los `.pt`, más `transformers` para el modelo base.
- GPU recomendadas: no disponible; depende del modelo base elegido.
- Compatibilidad con GPU de consumo: no disponible; el modelo base más pequeño referenciado es `Qwen/Qwen3.5-0.8B`.
- Opciones de despliegue: el autor indica explícitamente que no se usa para despliegue; la carga debe hacerse con el arnés de `Atlas3DSS/PVF-T-0`. No hay soporte documentado para vLLM, llama.cpp, Ollama o TGI con estos `.pt` sin convertir.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible: el repositorio no es un modelo comparable en el sentido habitual (parámetros, contexto, licencia de pesos) y no se ofrecen referencias a proyectos análogos en la información disponible.

## Limitaciones y advertencias

- El repositorio no contiene pesos de modelos base; hay que descargarlos por separado de sus repositorios de Hugging Face.
- No incluye scripts de inferencia ni de evaluación; dependen del repositorio externo `Atlas3DSS/PVF-T-0`.
- Varios `.pt` son controles negativos o brazos falsificados (`phase4_icot_si_24k_4b_lora_ckpt.pt`, `*_neg_alora.pt`, `*_08b_bs_alora.pt`): no usarlos como adaptadores de producción.
- La model card declara `certifies_zero_unknowns: false`.
- Los resultados de evaluación por artefacto no viven en el repositorio de Hugging Face, sino en el repositorio de GitHub y en el panel "Live Click-a-Dot Dashboard".
- Los modelos base tienen licencias propias: Apache-2.0 para los Qwen y Gemma Terms of Use para `google/gemma-4-E4B-it`; las restricciones de uso de Gemma se aplican aunque los adaptadores sean MIT.
- Compatibilidad frágil: los pines SHA-256 de `config.json` y `tokenizer.json` asumen versiones exactas de los modelos base; cualquier cambio de revisión puede invalidar la carga.
- Idiomas, cuantización y contexto no están documentados para estos adaptadores.
- Riesgo de alucinación, sesgos y comportamientos heredados de los modelos base no evaluados en el material proporcionado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Atlas3D/PVF-T-0
- Colección PVF-T-0: https://huggingface.co/collections/Atlas3D/pvf-t-0-6b1da3be12c6bd26d1593d44
- Panel "Live Click-a-Dot": https://atlas3dss.github.io/PVF-T-0/
- Repositorio de evidencia en GitHub: https://github.com/Atlas3DSS/PVF-T-0
- Modelo base Qwen/Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Modelo base Qwen/Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Modelo base google/gemma-4-E4B-it: https://huggingface.co/google/gemma-4-E4B-it

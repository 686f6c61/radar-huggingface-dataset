# loetmacht/Qwen3.8-Flash-Next-abliterated-SC117-Basalt-UD-IQ2_XS

## Resumen

Este repositorio contiene un empaquetado en un único fichero `.basalt` del modelo Qwen3.8-Flash-Next en su variante "abliterated", es decir, con las capas de rechazo eliminadas mediante intervención sobre los pesos. Lo publica el usuario loetmacht como artefacto para el runtime Basalt, partiendo del trabajo previo de SC117 (desabliteración y cuantización GGUF) y de Unsloth (herramientas de cuantización). No es una versión oficial de Qwen ni de Basalt: es un repack que reorganiza los tensores en secciones propias del motor Basalt.

El modelo subyacente es un transformer de tipo mezcla de expertos (MoE) con capacidades de visión y decodificación especulativa mediante MTP (multi-token prediction). El pack incluye el proyector multimodal derivado de Qwen3-VL, una tabla de embeddings n-grama por capa y los expertos enrutados cuantizados. El tamaño total del repositorio es de 79,9 GB, con aproximadamente 74,35 GiB de secciones efectivas.

Su relevancia es acotada: se trata de una cuantización agresiva de 2 bits (UD-IQ2_XS) pensada para ejecutar un modelo de gran tamaño en entornos con unos 80 GB de RAM, aceptando una degradación de calidad significativa. El autor advierte explícitamente de que esta variante no tiene referencia de calidad medida (KLD) y que debe evaluarse empíricamente antes de usarla en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con visión (etiqueta `qwen35` / Flash-Next) y capa MTP para decodificación especulativa |
| Parametros totales | no disponible |
| Parametros activos | no disponible (arquitectura MoE confirmada, sin cifra publicada) |
| Longitud de contexto | 262.144 tokens (flag de servicio `--max-context 262144`) |
| Tipos de cuantizacion | UD-IQ2_XS (expertos: IQ2_S en gate/up y Q5_0 en down; tabla n-grama en IQ4_NL; proyecciones densas en Q4_K; expertos MTP en Q2_0; matrices hc8 en int8) |
| Idiomas soportados | no disponible |
| Licencia | Qwen Community License 1.0 (el proyector de visión declara licencia `other`, atribuida a ISTA DASLab) |
| Formato de pesos | `.basalt` (fichero único con secciones `experts`, `gguf`, `dense`, `mtp/*`, `hc8`, `vision/*`, `tokenizer/*`, `meta`) |

## Arquitectura y entrenamiento

La arquitectura es un transformer de mezcla de expertos con atención estándar, identificado internamente como `qwen35` en los metadatos del pack. Incorpora una capa MTP (multi-token prediction) que actúa como drafter para decodificación especulativa, y un proyector multimodal (`mmproj`) compatible con el merger de Qwen3-VL para entrada de imágenes. El pack incluye además matrices de hiperconexión (`hc8`) almacenadas como filas int8 y una tabla de embeddings n-grama por capa (`per_layer_token_embd`) de 11,5 GB en IQ4_NL.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO en el modelo original; la model card no los detalla. La innovación técnica relevante de este artefacto no está en el entrenamiento sino en el empaquetado: el conversor copia byte a byte los tensores del GGUF de origen (expertos, densas y tabla n-grama), de modo que los bytes de expertos y tabla son idénticos a los del GGUF de SC117. La variante "abliterated" implica una modificación post-entrenamiento de los pesos para suprimir comportamientos de rechazo, sin que se documente el método exacto empleado.

## Capacidades

- Generación de texto y razonamiento de propósito general, heredados del modelo Qwen3.8-Flash-Next subyacente.
- Procesamiento de imágenes mediante el proyector de visión incluido (`vision/mmproj`, 0,845 GiB), basado en el merger de Qwen3-VL.
- Decodificación especulativa con la capa MTP integrada en el pack, que acelera la generación al puntuar la cabeza completa (sin vocabulario de draft reducido).
- Ventana de contexto larga de hasta 262.144 tokens con caché KV en int8.
- Comportamiento "abliterated": supresión de las capas de rechazo, lo que altera las respuestas ante peticiones que el modelo original declinaría.
- Soporte de tool calling, agentes y razonamiento multi-paso: no confirmado en la información disponible.
- Capacidades multilingües: no disponible.

## Casos de uso

- Evaluación de modelos abliterated en investigación: el pack permite cargar en un solo fichero una variante sin rechazo para estudiar cómo cambia el comportamiento del modelo en tareas de seguridad y alineación, con la ventaja de que el formato `.basalt` evita gestionar múltiples shards GGUF.
- Procesamiento de documentos largos con imágenes: gracias a la ventana de 262.144 tokens y al proyector de visión, se puede usar para analizar informes escaneados, tablas y texto extenso en una sola pasada, siempre que se acepte la pérdida de calidad de la cuantización a 2 bits.
- Despliegue en estaciones con 80 GB de RAM: el perfil de 80 tok/s medido en una RTX 5070 Ti de 16 GB (con descarga de expertos a RAM) lo hace viable en equipos de gama alta de consumo sin GPU de datacenter.
- Prototipado de asistentes multimodales: la integración de visión y texto en un único artefacto simplifica la puesta en marcha de demos de comprensión de imágenes y conversación multi-turno.
- Pruebas de decodificación especulativa: la capa MTP incluida permite medir el impacto del drafter en el throughput dentro del runtime Basalt, útil para comparar configuraciones de serving.
- Generación de texto creativo sin restricciones de rechazo: para casos donde se requiere que el modelo no decline peticiones por políticas de contenido, con la advertencia de que esto implica riesgos de seguridad y de cumplimiento.
- Benchmarking de cuantizaciones de 2 bits: sirve como referencia para comparar la calidad de UD-IQ2_XS frente a otras ladders de cuantización sobre la misma arquitectura.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| Decodificación | 80 tok/s | Medido en RTX 5070 Ti (16 GB), configuración `--max-running 1` |
| Mean KLD (variante oficial IQ2_XS) | 0,653 | Referencia del tier oficial no abliterated; no aplica a esta variante |
| Max KLD (variante oficial IQ2_XS) | 0,960 | Referencia del tier oficial no abliterated; no aplica a esta variante |
| Calidad de esta variante | no evaluada | La rama abliterated no dispone de referencia KLD |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM: el pack ocupa 74,35 GiB de secciones; con caché KV int8 y contexto máximo de 262.144 tokens, la memoria necesaria excede ampliamente una GPU de consumo. El autor cita un escenario de "80 GB en RAM" para contexto largo.
- GPU recomendadas: A100 80 GB o H100 para mantener todo en VRAM; en configuraciones híbridas GPU + RAM, una RTX 5070 Ti de 16 GB logró 80 tok/s con descarga de expertos.
- Cabe en GPU de consumo: parcialmente, con offload de expertos a RAM del sistema; no cabe completa en ninguna GPU de consumo actual.
- Opciones de despliegue: exclusivamente el runtime Basalt (versión ≥ 0.7.0), con el comando `basalt serve PACK`. No es compatible con llama.cpp, vLLM, Ollama ni TGI, al usar un formato propietario.
- Latencia y throughput: 80 tok/s de decodificación medidos en el hardware citado; no se publican cifras de prefill ni de latencia de primer token.
- Requiere un parche de una línea en `moe_expert_pve.hpp` (añadir `Q4_K && !d_type` a `moe_backend_supports_type()`) en builds 0.7.2, ya que de lo contrario el servicio falla con `native_mmvq cannot serve expert type`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Este pack (Qwen3.8-Flash-Next abliterated IQ2_XS) | no disponible (MoE) | 262.144 | `.basalt` | Qwen Community License 1.0 | Solo runtime Basalt; calidad no medida |
| SC117/Qwen3.8-Flash-Next-abliterated-GGUF (UD-IQ2_XS) | no disponible (MoE) | 262.144 | GGUF (3 shards) | Qwen Community License 1.0 | Mismo contenido de pesos; requiere cargador GGUF estándar |
| Qwen3.8-Flash-Next oficial (tier IQ2_XS) | no disponible (MoE) | 262.144 | GGUF | Qwen Community License 1.0 | Sin abliterar; Mean KLD 0,653 / Max 0,960 |
| jesdga/Qwen3.8-Flash-Next-Basalt | no disponible (MoE) | 262.144 | `.basalt` | no disponible | Empaquetado Basalt de referencia, no abliterated |

## Limitaciones y advertencias

- Calidad no evaluada: la rama abliterated carece de referencia KLD, por lo que no hay métrica objetiva de degradación frente al modelo original. El autor recomienda inspección manual.
- Cuantización muy agresiva: IQ2_XS a 2 bits introduce pérdida de precisión notable; el tier oficial equivalente ya presenta Mean KLD de 0,653, lo que indica divergencia significativa respecto al modelo en precisión completa.
- La abliteración elimina las capas de rechazo, lo que puede producir contenido inapropiado, peligroso o ilegal según el contexto. No es apto para aplicaciones de cara al público sin filtros externos.
- Dependencia de un runtime propietario: solo funciona con Basalt ≥ 0.7.0, y en la versión 0.7.2 requiere un parche manual del código fuente. No hay interoperabilidad con el ecosistema GGUF estándar.
- Licencia del proyector de visión: el `mmproj` declara licencia `other` atribuida a ISTA DASLab; debe verificarse antes de redistribuir el componente de visión.
- Licencia Qwen Community License 1.0: incluye restricciones de uso comercial que deben revisarse antes de desplegar en producción.
- Idiomas soportados no documentados, lo que impide garantizar cobertura multilingüe.
- Repositorio sin descargas ni likes en el momento de la consulta, y publicado por un autor no verificado; no hay garantía de mantenimiento ni de soporte.
- El conversor tiene fallos conocidos: `--hc-fp8` provoca un crash en packs Flash-Next y `--dflash2` es rechazado para la arquitectura `qwen35`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loetmacht/Qwen3.8-Flash-Next-abliterated-SC117-Basalt-UD-IQ2_XS
- Modelo base GGUF: https://huggingface.co/SC117/Qwen3.8-Flash-Next-abliterated-GGUF
- Repack Basalt de referencia: https://huggingface.co/jesdga/Qwen3.8-Flash-Next-Basalt
- Runtime Basalt: https://huggingface.co/jesdga/Qwen3.8-Flash-Next-Basalt

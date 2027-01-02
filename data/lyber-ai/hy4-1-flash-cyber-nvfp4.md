# lyber-ai/Hy4.1-Flash-Cyber-NVFP4

## Resumen

Hy4.1-Flash-Cyber-NVFP4 es una adaptación del modelo base tencent/Hy4.1-flash (familia Hunyuan) realizada por lyber-ai, orientada a ciberseguridad ofensiva y tareas agénticas de terminal y explotación web. Se distribuye como un checkpoint multimodal image-text-to-text con arquitectura MoE (tag `moe`) y cuantización NVFP4 mediante `compressed-tensors`, lo que reduce el tamaño de los pesos para despliegues con GPU NVIDIA Blackwell.

El modelo está afinado (finetune) sobre el base, se presenta como "uncensored" y añade soporte de razonamiento, tool calling y flujos agénticos multi-paso, con una ventana de contexto declarada de 1 millón de tokens (tag `1m-context`) y decodificación especulativa mediante DFlash2 (tag `dfly2`). El repo ocupa 227,0 GB, coherente con un checkpoint de gran tamaño en precisión NVFP4.

Su relevancia actual radica en combinar contexto de 1M tokens, capacidades multimodales y un perfil orientado a benchmarks de ciberseguridad (WebExploitBench, Terminal-Bench, PostExploitBench, CyberArena, DeepSWE). El acceso es restringido: requiere aceptar la licencia en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) multimodal image-text-to-text; familia Hunyuan (tag `hy_v4_flash`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1.000.000 tokens (tag `1m-context`) |
| Tipos de cuantizacion | NVFP4 (4 bits, `compressed-tensors`); tag `8-bit` |
| Idiomas soportados | en, zh, es, fr, ja, ko, ru |
| Licencia | lyber-community-model-license-1.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de tencent/Hy4.1-flash, un transformer de tipo MoE de la familia Hunyuan, y se ha convertido a NVFP4 con `compressed-tensors` para reducir huella de memoria. Incorpora el mecanismo de decodificación especulativa DFlash2 (tag `dfly2`), orientado a acelerar la generación en cargas agénticas con contextos muy largos.

El afinamiento (finetune) sobre el base está especializado en dominios de ciberseguridad (web exploit, terminal, post-exploit) y en flujos agénticos con tool calling. No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset, uso de RLHF/DPO ni detalles del proceso de cuantización más allá de la marca `compressed-tensors`. El modelo se etiqueta como `uncensored`, lo que implica un ajuste orientado a reducir rechazos, sin que se documenten los métodos concretos.

## Capacidades

- Generación de texto y razonamiento, con modo de razonamiento (etiquetas think mencionadas en la model card).
- Capacidades multimodales image-text-to-text: procesa imágenes junto con texto.
- Codificación y tareas de desarrollo (tag `coding`, benchmark DeepSWE).
- Especialización en ciberseguridad: explotación web, terminal y post-explotación (WebExploitBench, Terminal-Bench, PostExploitBench, CyberArena).
- Tool calling y function calling.
- Uso agéntico con razonamiento multi-paso.
- Soporte multilingüe en siete idiomas: inglés, chino, español, francés, japonés, coreano y ruso.
- Contexto extremo de 1M tokens para documentos largos y sesiones agénticas extensas.
- Decodificación especulativa (DFlash2) para acelerar la inferencia.
- "Uncensored": política de rechazo reducida orientada a casos de uso técnicos.

## Casos de uso

- Auditoría de seguridad ofensiva automatizada: el modelo puede ejecutar cadenas de reconocimiento, explotación web y post-explotación mediante tool calling, con contexto de 1M tokens para mantener el estado de sesiones largas.
- Investigación de vulnerabilidades en entornos controlados (CTF, laboratorios aislados): genera payloads y scripts de explotación asistidos por sus benchmarks de dominio (WebExploitBench, PostExploitBench).
- Agentes de terminal en pipelines de DevOps: el tag Terminal-Bench indica capacitación en interacción con shell y comandos, útil para automatizar diagnóstico y remediación dentro de contenedores.
- Revisión y desarrollo de código de seguridad (DeepSWE): puede analizar repositorios extensos gracias a la ventana de 1M tokens y proponer parches o pruebas.
- Asistencia en análisis de capturas y documentos técnicos con imágenes: al ser multimodal image-text-to-text, puede interpretar diagramas de red, pantallazos de consola o informes escaneados.
- Asistencia multilingüe en SOC y documentación de incidentes: cubre inglés, chino, español, francés, japonés, coreano y ruso para redactar informes y resumir alertas.
- Análisis de trazas y logs de gran volumen: la ventana de 1M tokens permite ingestas completas de logs o artefactos sin fragmentación.

## Benchmarks y rendimiento

La model card referencia los benchmarks WebExploitBench, Terminal-Bench, PostExploitBench, CyberArena y DeepSWE, pero no se han publicado resultados numéricos en la información disponible.

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el tamaño del repo es de 227,0 GB, pero los parámetros totales no están verificados y no debe inferirse VRAM a partir del repo.
- Cuantización NVFP4: orientada a GPU NVIDIA con soporte FP4 (arquitectura Blackwell, p. ej. serie B100/B200); el requisito exacto no está documentado.
- GPU recomendadas: no disponibles en la información suministrada.
- Consumo en GPU de consumo: no disponible; un checkpoint de 227 GB excede con claridad la memoria de tarjetas RTX 4090 (24 GB) y similares, aunque no se confirma requisito mínimo.
- Opciones de despliegue: transformers (librería declarada) y `compressed-tensors`; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; se cita DFlash2 como mecanismo de decodificación especulativa sin cifras publicadas.

## Comparativa con modelos similares

No se dispone de datos de parámetros, contexto medido ni benchmarks de los alternativas en la información proporcionada, por lo que la comparación se limita a los atributos documentados del modelo y del base.

| Modelo | Tipo | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| lyber-ai/Hy4.1-Flash-Cyber-NVFP4 | MoE multimodal NVFP4, finetune de dominio ciberseguridad | 1M tokens | lyber-community-model-license-1.0 | Gated en Hugging Face |
| tencent/Hy4.1-flash (base) | MoE multimodal | no disponible | no disponible | Hugging Face (referenciado como base) |
| Otras alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; el etiquetado `uncensored` puede implicar un filtrado de seguridad reducido y riesgos de contenido no deseado en producción.
- Riesgo de alucinación: no evaluado en la información disponible; el modo de razonamiento no garantiza veracidad.
- Limitaciones de contexto o idioma: ventana declarada de 1M tokens mediante tag, sin medición publicada; cobertura lingüística limitada a siete idiomas.
- Restricciones de licencia: `lyber-community-model-license-1.0` es una licencia "other"; deben revisarse sus términos antes de uso comercial. El acceso está restringido (gated) y requiere aceptar condiciones en Hugging Face.
- Caveats para producción: el modelo está especializado en ciberseguridad ofensiva (explotación web, post-explotación), por lo que su uso debe restringirse a entornos autorizados y legales; la cuantización NVFP4 puede degradar la precisión frente al base en FP16/BF16; no hay datos publicados de latencia, throughput ni resultados de benchmarks.
- El recuento de parámetros no está verificado y no debe usarse para dimensionar hardware.

## Enlaces

- Hugging Face: https://huggingface.co/lyber-ai/Hy4.1-Flash-Cyber-NVFP4
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.

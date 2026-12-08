# 42ailab/Hy-MT2-30B-A3B-GGUF

## Resumen

Hy-MT2-30B-A3B es un modelo de traducción multilingüe desarrollado por Tencent Hunyuan, publicado bajo licencia Apache-2.0. Se trata del modelo de mayor tamaño de la familia Hy-MT2, con una arquitectura de mezcla de expertos (MoE) de aproximadamente 30.000 millones de parámetros totales y unos 3.000 millones activos por paso de inferencia, lo que permite un equilibrio entre calidad y coste computacional. El modelo está diseñado específicamente para traducción entre 33 idiomas y para seguir instrucciones de traducción.

Este repositorio concreto, mantenido por 42ailab, no contiene pesos nuevos: es una cuantización GGUF (Q4_K_M) del modelo original `tencent/Hy-MT2-30B-A3B`, convertida por el equipo AngelSlim de Tencent y redistribuida con fines de empaquetado para el motor de inferencia local 42model. Los archivos son idénticos byte a byte a los del repositorio original de AngelSlim, con los mismos digests sha256.

La relevancia de esta ficha radica en que permite ejecutar un modelo de traducción de 30B en hardware de consumo mediante cuantización a 4 bits (16,98 GiB), algo inviable con los pesos en precisión completa. El modelo está orientado a pipelines de traducción, no a propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), transformer; detalles de capas y atención no disponibles |
| Parametros totales | 30.064.725.888 (≈30B) |
| Parametros activos | ≈3B por paso de inferencia (30B-A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (única incluida en este repo); otras cuantizaciones no disponibles |
| Idiomas soportados | 33 idiomas (lista concreta no disponible) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (archivo `Hy-MT2-30B-A3B-Q4_K_M.gguf`, 16,98 GiB) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de mezcla de expertos con aproximadamente 30.000 millones de parámetros totales y alrededor de 3.000 millones activos por token generado, lo que reduce el coste de inferencia frente a un modelo denso del mismo tamaño. La información disponible no detalla el número de capas, la configuración de los expertos, el mecanismo de atención ni la longitud de contexto.

Los datos de entrenamiento (número de tokens, composición del corpus, uso de RLHF/DPO) no están disponibles en la información proporcionada. La model card cita el informe técnico HY-MT1.5 (arXiv:2512.24092) como referencia de los autores originales, pero no se incluyen en esta ficha detalles sobre el proceso de entrenamiento. La conversión a GGUF fue realizada por el equipo AngelSlim de Tencent; no se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Traducción multilingüe entre 33 idiomas.
- Seguimiento de instrucciones de traducción (por ejemplo, tono, registro o restricciones de estilo).
- Generación de texto conversacional en el contexto de tareas de traducción.
- Formato GGUF compatible con motores de inferencia locales y con endpoints compatibles (según los tags del repositorio).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Traducción de documentación técnica: el modelo puede traducir manuales y referencias de API entre los 33 idiomas soportados siguiendo instrucciones de terminología, lo que resulta adecuado para mantener coherencia en glosarios.
- Localización de interfaces de producto: integrado en un pipeline de CI/CD, traduce cadenas de recursos (JSON, YAML) manteniendo el formato y aplicando instrucciones de estilo por idioma.
- Traducción de correspondencia y correo profesional: con 3B parámetros activos, ofrece latencia baja en hardware de consumo, apropiado para traducción interactiva en aplicaciones de escritorio.
- Subtitulado y traducción de transcripciones: combinado con un motor de reconocimiento de voz, el modelo traduce segmentos de audio transcritos, aprovechando su capacidad de seguir instrucciones para respetar límites de longitud.
- Traducción en entornos con requisitos de privacidad: al ejecutarse localmente en formato GGUF, permite traducir documentos sensibles sin enviarlos a servicios en la nube.
- Atención al cliente multilingüe: el modelo puede traducir mensajes entrantes y respuestas salientes en un sistema de soporte, con instrucciones de tono por canal.
- Investigación en traducción automática: sirve como referencia MoE cuantizada para experimentos de evaluación y comparación de calidad entre idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 17-19 GB con la cuantización Q4_K_M (16,98 GiB de pesos más overhead de contexto y caché KV).
- GPU recomendadas: A100, H100 o L40S para despliegue en servidor; en consumo, RTX 4090 (24 GB) es la opción más segura para Q4_K_M.
- Cabe en GPU de consumo: sí, en tarjetas con 24 GB o más (RTX 3090, RTX 4090). En tarjetas de 16 GB requeriría cuantizaciones más agresivas no incluidas en este repositorio.
- Opciones de despliegue: llama.cpp, Ollama y motores compatibles con GGUF; el repositorio menciona endpoints compatibles y el motor 42model (`42model download hy-mt2:30b-a3b-q4_k_m`). Soporte de vLLM y TGI no disponible para formato GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Hy-MT2-30B-A3B (este) | ≈30B totales / ≈3B activos | no disponible | Apache-2.0 | GGUF Q4_K_M | Traducción, 33 idiomas |
| Hy-MT2 (otras tallas de la familia) | no disponible | no disponible | Apache-2.0 | no disponible | Misma familia; tallas menores no detalladas |
| tencent/Hy-MT2-30B-A3B (original) | ≈30B totales / ≈3B activos | no disponible | Apache-2.0 | safetensors (presumiblemente) | Pesos sin cuantizar; requiere más VRAM |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo especializado en traducción: su uso para generación general, código o razonamiento no está validado y probablemente rinda por debajo de modelos de propósito general.
- Riesgo de alucinación y de traducciones inventadas en segmentos ambiguos o con terminología muy específica; se recomienda revisión humana en dominios críticos.
- Sesgos conocidos: no documentados en la información disponible; cabe esperar sesgos derivados de los datos de entrenamiento del modelo original.
- Limitaciones de contexto e idioma: la lista concreta de los 33 idiomas y la longitud de contexto no están disponibles, lo que impide validar coberturas específicas.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero se debe conservar el aviso de licencia y atribuir a los autores originales (Tencent Hunyuan); este repositorio es una redistribución de 42ailab.
- La cuantización Q4_K_M introduce pérdida de precisión respecto a los pesos originales; para máxima calidad en producción conviene evaluar el modelo sin cuantizar.
- Los archivos están fijados por sha256 y no se actualizarán; si el repositorio original cambia, esta copia permanece estable, pero tampoco recibirá mejoras.
- El repositorio tiene muy pocas descargas (193) y ningún like, lo que sugiere poca validación comunitaria de esta copia concreta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/42ailab/Hy-MT2-30B-A3B-GGUF
- Modelo base: https://huggingface.co/tencent/Hy-MT2-30B-A3B
- Repositorio original GGUF (AngelSlim): https://huggingface.co/AngelSlim/Hy-MT2-30B-A3B-GGUF
- ModelScope (42ailab): https://modelscope.cn/models/42ailab/Hy-MT2-30B-A3B-GGUF
- ModelScope (AngelSlim): https://www.modelscope.cn/models/AngelSlim/Hy-MT2-30B-A3B-GGUF
- Informe técnico HY-MT1.5: https://arxiv.org/abs/2512.24092
- 42ailab: https://42ailab.com
- 42model: https://42model.com

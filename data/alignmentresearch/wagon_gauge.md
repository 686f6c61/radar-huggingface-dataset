# AlignmentResearch/wagon_gauge

## Resumen

Wagon gauge es un modelo de investigación publicado por AlignmentResearch en Hugging Face bajo acceso restringido (gated). Se distribuye en formato safetensors con código personalizado (etiqueta `custom_code`), lo que implica que su arquitectura no se corresponde con un transformer estándar y requiere cargar módulos de código específicos para poder instanciarlo. Con 149.018.126 parámetros totales (aproximadamente 149 millones) y un repositorio de 0,6 GB, se sitúa en la franja de modelos pequeños, aptos para experimentación en hardware de consumo.

La etiqueta `gauge` junto con el nombre del modelo sugiere un enfoque de investigación orientado a la interpretabilidad o al alineamiento, probablemente relacionado con transformaciones de gauge o simetrías internas en las representaciones. No obstante, la información pública disponible es muy limitada: no se declaran idiomas soportados, pipeline, ni datos de entrenamiento, y la licencia es de tipo "collaborator-use", lo que restringe su uso a colaboradores autorizados.

El modelo es relevante ahora por dos motivos. Primero, porque ejemplifica una tendencia creciente de modelos de investigación con código personalizado y acceso controlado, donde la reproducibilidad depende de aceptar condiciones y de disponer del código auxiliar. Segundo, porque su reducido tamaño lo hace interesante como banco de pruebas para técnicas de alineamiento o análisis de representaciones sin necesidad de grandes clústeres.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (código personalizado, etiqueta `custom_code`) |
| Parametros totales | 149.018.126 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | collaborator-use (acceso restringido, gated) |
| Formato de pesos | safetensors (con código personalizado) |

## Arquitectura y entrenamiento

La información pública no describe la arquitectura interna. La presencia de la etiqueta `custom_code` y del término `gauge` en el identificador apunta a una implementación que no sigue el patrón estándar de `transformers`, y que probablemente incorpora módulos propios para definir capas, transformaciones o mecanismos de atención específicos. Sin la model card ni el código accesible, no es posible confirmar si se trata de un transformer modificado, un modelo híbrido o una arquitectura experimental basada en simetrías de gauge.

Tampoco se dispone de datos sobre el corpus de entrenamiento: número de tokens, composición del dataset, uso de RLHF, DPO u otras técnicas de ajuste. No se han publicado resultados de evaluación ni detalles sobre innovaciones técnicas como decodificación especulativa o atención lineal. Cualquier afirmación al respecto sería especulativa y, por tanto, se omite.

## Capacidades

- Generación de texto: no confirmada en la información disponible; el pipeline no está declarado.
- Razonamiento y matemáticas: no disponible.
- Generación de código: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (no se declaran idiomas).
- Capacidades especiales (modo thinking, visión, audio): no disponibles.
- Carga mediante código personalizado: requiere confiar en el código auxiliar del repositorio, lo que constituye en sí una capacidad técnica relevante para investigación.

## Casos de uso

- Investigación en alineamiento y representaciones: el modelo puede emplearse como banco de pruebas para estudiar transformaciones de gauge en espacios latentes, dado su tamaño reducido y su orientación declarada por el nombre y el autor.
- Experimentación académica con arquitecturas no estándar: al requerir código personalizado, sirve para comparar implementaciones alternativas frente a transformers convencionales en entornos controlados.
- Reproducción de experimentos de alineamiento: colaboradores autorizados pueden replicar pipelines internos de AlignmentResearch sobre un modelo de 149 M de parámetros que cabe en una sola GPU.
- Evaluación de robustez y sesgos en modelos pequeños: su tamaño permite ejecutar barridos sistemáticos de prompts y métricas de sesgo con coste computacional bajo.
- Docencia y formación: útil en cursos de interpretabilidad para ilustrar cómo se implementa y carga un modelo con código propio y pesos safetensors.
- Pruebas de integración de infraestructura: sirve para validar pipelines de despliegue (carga de safetensors, gestión de acceso gated, verificación de código remoto) antes de aplicarlos a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,6 GB solo para pesos (149 M × 4 bytes), más overhead de activaciones y del código personalizado.
- VRAM estimada en fp16/bf16: en torno a 0,3 GB para pesos, más overhead; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM (RTX 3050, RTX 4060, RTX 4090, A100, H100); el modelo no requiere hardware de gama alta.
- Cabe en GPU consumer: sí, en la práctica totalidad de tarjetas actuales, e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: no confirmadas. Al usar código personalizado, es probable que no funcione directamente con vLLM, llama.cpp, Ollama o TGI sin adaptación; se recomienda cargarlo con `transformers` y `trust_remote_code=True` tras aceptar las condiciones de acceso.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (modelos de investigación de ~150 M de parámetros con código personalizado y licencia collaborator-use), y no se han publicado métricas que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar condiciones; no es de uso libre ni redistribuible sin autorización.
- Licencia collaborator-use: restringe el uso comercial y limita la explotación a colaboradores aceptados; conviene revisar los términos exactos antes de cualquier despliegue.
- Código personalizado: la carga con `trust_remote_code=True` ejecuta código del autor, lo que introduce un riesgo de seguridad que debe evaluarse en entornos aislados.
- Idiomas no declarados: no se puede garantizar un rendimiento adecuado en castellano ni en ningún otro idioma concreto.
- Contexto desconocido: sin especificación de ventana de contexto, no es apto para tareas que requieran documentos largos sin validación previa.
- Riesgo de alucinación: no evaluado; al no haber benchmarks ni model card, no hay garantías sobre fidelidad factual.
- Sesgos: no documentados; un modelo de investigación sin evaluación publicada puede presentar sesgos no caracterizados.
- Madurez: con 17 descargas y 0 likes, es un artefacto de investigación reciente (noviembre de 2026) sin comunidad ni soporte; no se recomienda para producción.

## Enlaces

- Hugging Face: https://huggingface.co/AlignmentResearch/wagon_gauge
- No se han encontrado papers, blogs, repositorios o demos adicionales en la información proporcionada.

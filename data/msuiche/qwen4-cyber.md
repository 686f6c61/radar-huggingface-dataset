# msuiche/qwen4-cyber

## Resumen

msuiche/qwen4-cyber es una modificación del modelo base Qwen/Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) desarrollado por Qwen. La ficha del repositorio indica que se trata de una variante orientada a ciberseguridad, construida mediante técnicas de abliteration (ablación de direcciones de rechazo) y control vectors, y distribuida en formato GGUF. El autor del repositorio es el usuario msuiche, no el equipo de Qwen, por lo que se trata de un derivado comunitario y no de un modelo oficial.

El modelo hereda la arquitectura y el tamaño del base: aproximadamente 35 000 millones de parámetros totales con unos 3000 millones activos por token (nomenclatura A3B), lo que lo sitúa en la categoría de MoE de gran tamaño con coste de inferencia reducido. La modificación busca eliminar los mecanismos de rechazo del modelo original para permitir respuestas en dominios ofensivos y de seguridad, algo relevante para investigadores de seguridad que necesitan evaluar comportamiento adversarial, análisis de malware o pruebas de penetración asistidas.

El acceso está restringido (gated) y requiere aceptar condiciones en Hugging Face. El repositorio tiene un tamaño declarado de 0,0 GB y apenas 218 descargas y 6 likes en el momento de la consulta, lo que indica una difusión muy limitada y poca validación comunitaria. No se dispone de información sobre idiomas soportados, pipeline ni resultados de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), derivada de Qwen/Qwen4-35B-A3B |
| Parametros totales | ~35 000 millones (nomenclatura 35B); el campo safetensors del repo indica 319 488, dato no coherente con el nombre del modelo |
| Parametros activos | ~3000 millones (según nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (el repo declara tag gguf); niveles concretos no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo con tag gguf; tamano declarado 0,0 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos en el que solo una fracción de los parámetros (del orden de 3000 millones) se activa por token, lo que reduce el coste computacional de inferencia frente a un modelo denso del mismo tamaño total. La variante qwen4-cyber no aporta información sobre un reentrenamiento propio: los tags del repositorio (control-vector, glp, abliteration) apuntan a una modificación post-entrenamiento basada en la manipulación de direcciones de activación y vectores de control para alterar el comportamiento de rechazo del modelo original.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni sobre innovaciones técnicas específicas de esta variante. Tampoco se documenta el procedimiento exacto de abliteration ni los parámetros del control vector aplicado. Toda la información sobre arquitectura y entrenamiento del base proviene de la referencia al modelo Qwen original, no de documentación propia de este repositorio.

## Capacidades

- Generación de texto y razonamiento general, heredadas del modelo base Qwen4-35B-A3B.
- Orientación declarada a ciberseguridad: el nombre y los tags sugieren respuestas en dominios de seguridad ofensiva y análisis técnico.
- Eliminación de rechazos mediante abliteration, lo que permite abordar consultas que el modelo base declinaría.
- Posible soporte de tool calling y function calling, si el modelo base lo incluye (no confirmado en este repositorio).
- Capacidades multilingües no documentadas en esta ficha.
- No se confirma soporte de visión, audio ni modo thinking en esta variante.

## Casos de uso

- Investigación en seguridad ofensiva: el modelo puede emplearse para generar y analizar técnicas de explotación en entornos controlados, aprovechando la abliteration para evitar rechazos en consultas técnicas legítimas de pentesting.
- Análisis de malware y ingeniería inversa: útil para explicar comportamiento de muestras y redactar informes técnicos, siempre en laboratorios aislados y con supervisión humana.
- Red teaming de modelos: sirve como contraparte para evaluar los mecanismos de seguridad de otros modelos y estudiar cómo se comportan ante prompts adversarios.
- Formación y concienciación: generación de escenarios de ataque simulados para entrenar a equipos defensivos, dado que el modelo no bloquea la descripción de técnicas.
- Automatización de tareas de threat intelligence: resumen y clasificación de indicadores y reportes de seguridad con contexto largo, si el contexto del base lo permite (no confirmado aquí).
- Evaluación de riesgos de modelos abliterated: caso de uso meta para estudiar el impacto de eliminar salvaguardas y documentar sus efectos en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; para un MoE de ~35B totales en GGUF, las cuantizaciones Q4 requieren del orden de 20-24 GB y Q8 en torno a 35-40 GB, aunque estos valores son estimaciones genéricas y no están confirmados para esta variante.
- GPU recomendadas: no disponible en la documentación del repo; por tamaño, cabría esperar A100/H100 para precisión alta y RTX 4090 para cuantizaciones bajas.
- Compatibilidad con GPU de consumo: probable en cuantizaciones Q4 con 24 GB de VRAM, sin confirmación oficial.
- Opciones de despliegue: llama.cpp y Ollama por el formato GGUF; vLLM y TGI no confirmados para esta variante.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| msuiche/qwen4-cyber | ~35B totales / ~3B activos (MoE) | no disponible | Apache 2.0 | Gated en HF, 218 descargas |
| Qwen/Qwen4-35B-A3B (base) | ~35B totales / ~3B activos (MoE) | no disponible | Apache 2.0 | Público en HF |
| Otras variantes abliterated de la familia Qwen | Variable | Variable | Apache 2.0 en su mayoría | Públicas en HF |

La comparativa se limita al modelo base y a variantes comunitarias del mismo tipo, ya que no se dispone de datos de rendimiento de esta ficha para contrastar con alternativas.

## Limitaciones y advertencias

- Modelo derivado no oficial: no está validado por Qwen y carece de evaluación publicada.
- La abliteration elimina salvaguardas: aumenta el riesgo de generar contenido dañino, ilegal o inseguro sin filtros, lo que exige uso en entornos controlados.
- Riesgo elevado de alucinación en dominios técnicos especializados, agravado por la ausencia de benchmarks.
- Sesgos del modelo base no mitigados y posiblemente amplificados por la modificación.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; la responsabilidad legal del uso recae en el desplegador.
- Repositorio con muy poca tracción (218 descargas, 6 likes) y tamaño declarado de 0,0 GB, lo que sugiere pesos incompletos o no subidos; verificar antes de usar.
- Acceso restringido: requiere aceptar condiciones en Hugging Face.
- Sin información sobre idiomas, contexto ni cuantizaciones concretas; no apto para producción sin evaluación previa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/msuiche/qwen4-cyber
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.

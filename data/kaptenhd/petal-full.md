# KAPTENHD/PeTal-full

## Resumen

PeTal es un modelo publicado en Hugging Face por el usuario KAPTENHD bajo licencia gemma. El repositorio, de 14,6 GB, contiene un archivo comprimido (`PeTal-full.zip`) que al descomprimirse genera una aplicación macOS (`PeTal.app`), según indica la model card. La información disponible no permite confirmar la arquitectura interna, el número de parámetros ni el proceso de entrenamiento; la model card se limita a instrucciones de descarga y ejecución en Mac con al menos 8 GB de RAM.

La relevancia de esta ficha es limitada: se trata de una publicación con cero descargas y cero likes en el momento de la consulta, sin documentación técnica asociada, sin pipeline declarado y sin resultados de evaluación. El tag de licencia `gemma` sugiere que el modelo deriva de la familia Gemma de Google, pero no se aporta ninguna evidencia que lo confirme ni se detalla qué variante se habría utilizado como base.

Dado que la model card está redactada parcialmente en árabe y se centra en el empaquetado para macOS, cualquier evaluación rigurosa del modelo requiere inspeccionar los pesos contenidos en el ZIP, algo que no se ha podido hacer con la información proporcionada. Los datos que siguen reflejan exclusivamente lo declarado por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (declarado en la model card) |
| Licencia | gemma |
| Formato de pesos | no disponible (el repositorio contiene un ZIP con una app macOS) |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura del modelo. La model card no menciona si se trata de un transformer denso, un modelo de mezcla de expertos o una arquitectura híbrida, ni detalla el número de capas, dimensiones ocultas o mecanismo de atención. Tampoco se indica si incorpora innovaciones como decodificación especulativa o atención lineal.

Respecto al entrenamiento, no hay datos sobre el volumen de tokens, la composición del dataset, el uso de RLHF, DPO u otras técnicas de alineación. El tag de licencia `gemma` y el tamaño del repositorio (14,6 GB) son los únicos indicios, compatibles con un ajuste fino de un modelo de la familia Gemma, pero se trata de una inferencia no confirmada por el autor.

## Capacidades

- Generación de texto: no se documentan capacidades específicas más allá de la ejecución como aplicación de escritorio.
- Razonamiento, código y matemáticas: no disponible.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: la model card declara únicamente inglés (`en`), aunque el texto de presentación está en árabe.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Evaluación local en macOS: el modelo se distribuye como aplicación de escritorio para Mac con un requisito mínimo de 8 GB de RAM, por lo que su uso previsto parece ser la inferencia local en equipos de Apple.
- Pruebas de concepto en desarrollo: un investigador podría descomprimir el ZIP y examinar los pesos para determinar la arquitectura real y el modelo base utilizado.
- Experimentación con licencia Gemma: útil para quienes quieran explorar las condiciones de la licencia Gemma en un artefacto empaquetado.
- Docencia sobre distribución de modelos: sirve como ejemplo de publicación de un modelo como aplicación de escritorio en lugar de pesos en formato estándar.
- Análisis de seguridad de artefactos: el formato ZIP con una app ejecutable permite estudiar riesgos de cadena de suministro en la distribución de modelos.
- Comparación de empaquetados: permite contrastar este enfoque con publicaciones que usan safetensors o GGUF y despliegue vía vLLM, llama.cpp u Ollama.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el autor indica un mínimo de 8 GB de RAM en Mac, sin especificar si es memoria unificada o VRAM.
- GPU recomendadas: no disponible; el autor solo menciona compatibilidad con macOS.
- Compatibilidad con GPU de consumo: el requisito declarado es un Mac con al menos 8 GB de RAM; no se detalla el chip (Apple Silicon o Intel).
- Opciones de despliegue: la model card describe únicamente la ejecución de `PeTal.app` tras descomprimir el ZIP; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se conocen modelos comparables porque se desconoce la arquitectura, el tamaño y el rendimiento de PeTal; el único dato objetivo es su licencia Gemma y su empaquetado como aplicación macOS.

## Limitaciones y advertencias

- Ausencia total de documentación técnica: no hay información sobre arquitectura, parámetros, contexto ni entrenamiento, lo que impide evaluar su idoneidad para producción.
- Formato de distribución atípico: el repositorio contiene un ZIP con una aplicación ejecutable, lo que dificulta la auditoría de los pesos y aumenta el riesgo de cadena de suministro.
- Licencia Gemma: impone restricciones de uso comercial y obligaciones de atribución que deben revisarse antes de cualquier despliegue.
- Idiomas: solo se declara inglés; no hay evidencia de soporte multilingüe.
- Riesgo de alucinación y sesgos: no evaluable sin benchmarks ni documentación.
- Cero adopción: sin descargas ni likes, no existe validación por parte de la comunidad.
- Requisito de hardware restrictivo: limitado a macOS con al menos 8 GB de RAM según el autor.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/KAPTENHD/PeTal-full
- Descarga directa del ZIP: https://huggingface.co/KAPTENHD/PeTal-full/resolve/main/PeTal-full.zip

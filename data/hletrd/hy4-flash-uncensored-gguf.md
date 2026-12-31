# hletrd/Hy4-flash-Uncensored-GGUF

## Resumen

Hy4-flash-Uncensored-GGUF es una cuantización comunitaria en formato GGUF del modelo base tencent/Hy4-flash, publicada por el usuario hletrd en Hugging Face. Se trata de una variante "uncensored" (sin las capas de rechazo habituales del modelo original) distribuida en múltiples niveles de cuantización compatibles con llama.cpp y con endpoints compatibles con la API de OpenAI.

El modelo base es un transformer de gran escala desarrollado por Tencent, con aproximadamente 218.938 millones de parámetros totales según los metadatos del Hub. El repositorio ocupa 849,4 GB y utiliza calibración mediante imatrix para generar las cuantizaciones, lo que suele mejorar la preservación de la calidad en niveles bajos de bits por parámetro.

Su relevancia actual radica en que permite ejecutar un modelo de más de 200.000 millones de parámetros en entornos locales o privados con llama.cpp, algo inviable en formato de precisión completa para la mayoría de usuarios. La licencia tencent-hy-license y el acceso restringido (gated) del repositorio imponen condiciones adicionales que deben revisarse antes de cualquier uso en producción.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles internos no disponibles) |
| Parametros totales | 218.938.353.741 (según metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF cuantizado con imatrix (niveles concretos no disponibles) |
| Idiomas soportados | no disponible |
| Licencia | tencent-hy-license (other) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base tencent/Hy4-flash es una arquitectura transformer de aproximadamente 218.938 millones de parámetros totales, orientada a generación de texto conversacional. Esta versión GGUF ha sido generada mediante cuantización post-entrenamiento con calibración imatrix, técnica que ajusta la cuantización por capas usando estadísticas de activación de un corpus de calibración, y que habitualmente ofrece mejor fidelidad que la cuantización uniforme a igualdad de tamaño.

No hay información disponible sobre el número de tokens de entrenamiento del modelo base, la composición del dataset, el uso de RLHF o DPO, ni innovaciones técnicas específicas como decodificación especulativa o atención lineal. Tampoco se documenta el procedimiento exacto de eliminación de restricciones ("uncensoring") aplicado por el autor de la cuantización. Los tags indican que el modelo es conversacional y compatible con endpoints.

## Capacidades

- Generación de texto conversacional multi-turno en inglés y posiblemente otros idiomas (no confirmados).
- Comportamiento "uncensored": el autor indica que se han retirado o atenuado las capas de rechazo del modelo base.
- Compatibilidad con llama.cpp y endpoints compatibles con la API de OpenAI, lo que facilita integración en aplicaciones existentes.
- Soporte de cuantización mediante imatrix, que permite ejecutar el modelo en hardware con memoria reducida.
- Capacidades de razonamiento, código, matemáticas o tool calling: no disponibles en la información proporcionada.

## Casos de uso

- Investigación sobre alineación y seguridad en LLM: el modelo permite estudiar el comportamiento de una variante sin rechazos frente al modelo base original, comparando respuestas en dominios sensibles.
- Despliegue local privado: al ser GGUF compatible con llama.cpp, puede ejecutarse en servidores propios sin enviar datos a la nube, útil para entornos con requisitos de confidencialidad.
- Integración mediante API compatible con OpenAI: puede servir como backend alternativo en aplicaciones ya construidas sobre dicha API, cambiando únicamente la URL del endpoint.
- Experimentación con cuantización: el uso de imatrix en un modelo de ~219.000 millones de parámetros permite evaluar la degradación de calidad por nivel de cuantización en benchmarks propios.
- Generación de texto creativo sin filtros: escritura de ficción o contenido editorial donde el autor prefiera evitar las restricciones del modelo base (con las cautelas legales oportunas).
- Generación de datos sintéticos en pipelines de investigación: producción de textos para entrenar o evaluar otros modelos, sujeta al cumplimiento de la licencia tencent-hy-license.
- Evaluación de rendimiento conversacional: pruebas comparativas de calidad de cuantización entre niveles GGUF con las mismas instrucciones y la misma máquina.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma exacta; con ~219.000 millones de parámetros, incluso a 4 bits por peso el modelo ronda los 110-120 GB, por lo que las cuantizaciones más agresivas son las únicas viables en configuraciones prácticas.
- GPU recomendadas: hardware de centro de datos con gran memoria, como multi-GPU H100, A100 de 80 GB o configuraciones equivalentes; una sola RTX 4090 (24 GB) no es suficiente para el modelo completo.
- ¿Cabe en consumer GPU? No en una única GPU de consumo; solo con cuantizaciones muy bajas y offloading parcial a RAM del sistema o CPU mediante llama.cpp, con latencia muy alta.
- Opciones de despliegue: llama.cpp, Ollama (si admite el formato del repo), endpoints compatibles con OpenAI, servidores con suficiente memoria en CPU+RAM; vLLM no soporta GGUF de forma nativa generalizada, no disponible como opción confirmada para este repositorio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hletrd/Hy4-flash-Uncensored-GGUF | ~218.938 M | no disponible | GGUF | tencent-hy-license | Repo gated |
| tencent/Hy4-flash (modelo base) | ~218.938 M (según derivación) | no disponible | no disponible | tencent-hy-license | Modelo oficial en Hugging Face |
| Otras cuantizaciones GGUF de Hy4-flash | ~218.938 M | no disponible | GGUF | tencent-hy-license | No disponibles en la información |

La comparación con alternativas de otros desarrolladores de tamaño equivalente (por ejemplo, modelos MoE de más de 200.000 millones de parámetros) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar el repositorio.
- Licencia tencent-hy-license: impone restricciones específicas de uso que deben revisarse; el uso comercial no está garantizado y depende de los términos de dicha licencia.
- Variante "uncensored": al eliminar o atenuar las capas de rechazo, el modelo puede producir contenido inapropiado, ofensivo o inseguro; se recomienda filtrado adicional en producción.
- Riesgo de alucinación: inherente a un modelo de este tipo; no se han publicado tasas de alucinación.
- Idiomas y contexto: no disponibles; no es posible confirmar el soporte multilingüe ni la ventana de contexto máxima.
- Tamaño muy elevado: 849,4 GB de repositorio y ~219.000 millones de parámetros hacen inviable la ejecución en hardware de consumo sin cuantización extrema y offloading.
- No se documenta el procedimiento de cuantización ni el corpus de calibración imatrix, por lo que la fidelidad frente al modelo base no está verificada.
- No hay benchmarks publicados por el autor que respalden las afirmaciones de calidad.
- Repositorio de terceros: la integridad y procedencia del contenido debe verificarse antes de su uso en entornos críticos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hletrd/Hy4-flash-Uncensored-GGUF
- Modelo base: https://huggingface.co/tencent/Hy4-flash

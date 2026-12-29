# ateamsoft/docgrain

## Resumen
Docgrain es un modelo publicado por el usuario ateamsoft en Hugging Face, con licencia MIT y pesos disponibles en formatos ONNX y GGUF. Los metadatos del Hub indican 27.854.794.240 parámetros totales (unos 27,85 mil millones) y un tamaño de repositorio de 19,7 GB, lo que lo sitúa en la categoría de modelos de gran tamaño para ejecución local o en servidores dedicados. La model card no proporciona arquitectura, contexto, datos de entrenamiento ni idiomas, por lo que la ficha refleja únicamente la información disponible.

El modelo está etiquetado como "conversational" y "endpoints_compatible", lo que sugiere un uso pensado para chat e integración vía API compatible con endpoints estándar. Su relevancia actual es limitada al no existir benchmarks, documentación técnica ni uso comunitario: se trata de un repositorio recién creado (29 de diciembre de 2026) con cero descargas y cero likes, por lo que cualquier evaluación en producción requiere verificación previa por parte del equipo adopante.

No se dispone de datos sobre idiomas soportados, longitud de contexto, parámetros activos (no consta que sea MoE) ni formato de pesos más allá de la mención a ONNX y GGUF. Las secciones siguientes marcan sistemáticamente los huecos como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 27.854.794.240 (~27,85 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; los tags indican pesos en ONNX y GGUF, sin detallar niveles de cuantizacion |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | ONNX, GGUF (según tags del Hub) |

## Arquitectura y entrenamiento
La model card no describe la arquitectura. Los 27,85 mil millones de parámetros totales y la ausencia de mención a parámetros activos permiten suponer un modelo denso, pero esto no está confirmado por el autor. Tampoco se publican el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF, DPO u otro ajuste por preferencias.

Como innovaciones técnicas, no se documenta ninguna; únicamente se declaran los formatos de exportación ONNX y GGUF, que facilitan la integración con runtimes de inferencia como ONNX Runtime, llama.cpp u Ollama. La compatibilidad con endpoints (tag "endpoints_compatible") indica que puede servirse mediante una API conversacional estándar, pero no se especifica qué servidor o protocolo concreto.

## Capacidades
- Generación de texto conversacional (tag "conversational").
- Integración vía endpoints compatibles (tag "endpoints_compatible"), útil para APIs de chat.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingüe; los idiomas son "no disponible".
- No se documentan capacidades de visión, audio, modo pensamiento ni otras habilidades especiales.

## Casos de uso
- Chat conversacional servido por API: al estar etiquetado como "conversational" y "endpoints_compatible", puede desplegarse detrás de un servidor compatible con endpoints para asistencia en texto, siempre que se valide su comportamiento en la aplicación concreta.
- Evaluación local con ONNX Runtime: los pesos en ONNX permiten integrar el modelo en aplicaciones Python o .NET que ya usen ONNX Runtime, útil para prototipos internos de generación de texto.
- Experimentación con llama.cpp u Ollama usando los pesos GGUF: adecuado para pruebas en equipos con GPU de gran memoria o, si las cuantizaciones lo permiten, en estaciones de trabajo con VRAM abundante.
- Servicios internos de resumen y redacción de documentos: con ~27,85 B de parámetros, el modelo puede abordar tareas de generación libre, pero requiere evaluación previa de calidad y de alucinación porque no hay benchmarks.
- Base para fine-tuning investigador: la licencia MIT facilita adaptaciones académicas y comerciales, y el tamaño de 27,85 B es manejable con técnicas de PEFT o LoRA en GPUs de 80 GB.
- Despliegue en infraestructura propia con modelos GGUF cuantizados: el formato GGUF es compatible con servidores tipo llama.cpp, lo que permite servir peticiones de chat sin depender de servicios en la nube.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa por el tamaño (~27,85 B), en FP16 se requerirían en torno a 56 GB de pesos, y en cuantizaciones de 8 bits o 4 bits se reduciría aproximadamente a la mitad o a la cuarta parte; estas cifras son estimaciones basadas en el número de parámetros y no han sido confirmadas por el autor.
- GPU recomendadas: no disponibles; por tamaño de pesos, encajaría en GPUs con 80 GB (A100, H100) para precisión completa, o en RTX 4090 (24 GB) solo con cuantizaciones agresivas de 4 bits, sujeto a verificación.
- Cabe en GPU consumer: no confirmado; el repo ocupa 19,7 GB, por lo que al menos un subconjunto de artefactos cabría en una GPU de 24 GB si la cuantización elegida lo permite.
- Opciones de despliegue: ONNX Runtime (formato ONNX), llama.cpp u Ollama (formato GGUF) y servidores compatibles con endpoints conversacionales; no se documenta soporte de vLLM o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No se dispone de información sobre arquitectura, longitud de contexto, rendimiento ni datos de entrenamiento del modelo, por lo que no es posible establecer una comparativa rigurosa. A título orientativo por número de parámetros (~27,85 B), los posibles referentes de la misma escala serían modelos de familias como Gemma, Qwen o Mistral en sus versiones de ~27-32 B; sin embargo, al faltar benchmarks y contexto, la comparativa se considera no disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Docgrain (ateamsoft) | ~27,85 B | no disponible | MIT | Hugging Face (ONNX, GGUF) |
| Referentes de ~27-32 B | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Sesgos conocidos: no documentados; al no haber información de entrenamiento ni evaluación, no puede descartarse sesgo.
- Riesgo de alucinación: elevado por la ausencia de benchmarks y validación publicada; cualquier uso en producción requiere evaluación propia.
- Limitaciones de contexto o idioma: se desconoce la ventana de contexto y los idiomas soportados.
- Restricciones de licencia: MIT permite uso comercial con reconocimiento de autoría y sin garantía; conviene conservar el archivo de licencia en redistribuciones.
- Caveats de producción: el repositorio es reciente (creado en diciembre de 2026) con 0 descargas y 0 likes, sin pipeline declarado; la ausencia de documentación técnica hace recomendable auditar los pesos y medir calidad y latencia antes de integrarlo.
- La procedencia y trazabilidad del entrenamiento no están documentadas; verificar integridad de los artefactos descargados.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/ateamsoft/docgrain

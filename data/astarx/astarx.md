# ASTARX/ASTARX

## Resumen

ASTARX es un modelo publicado en Hugging Face por el usuario del mismo nombre, derivado del modelo base Qwen/Qwen2.5-1.5B-Instruct. Con 1.543.714.304 parámetros (~1,5 mil millones) y una licencia Apache 2.0, se presenta con un conjunto de etiquetas que lo posicionan como un modelo orientado a agentes autónomos, ejecución en terminal, ausencia de rechazos ("zero-refusal", "uncensored") y compatibilidad con endpoints. El repositorio tiene un tamaño de 3,8 GB y acceso restringido (gated), lo que obliga a aceptar condiciones en Hugging Face antes de descargarlo.

La información disponible en la model card es escasa y en gran parte proviene de las etiquetas y metadatos del repositorio, no de una documentación técnica detallada. La librería declarada es `open_clip` y el pipeline asignado es `graph-ml`, lo que resulta atípico para un modelo derivado de Qwen2.5 y sugiere una configuración de despliegue o empaquetado particular más que una arquitectura distinta. El dataset de entrenamiento o ajuste referenciado es `OpenDataArena/Spark-234K`.

Su relevancia actual es limitada pero concreta: se trata de un modelo pequeño (1,5B) cuantizado en GGUF, pensado para ejecución local en macOS con MLX y para flujos de agente con acceso a terminal. Es un caso de modelo de nicho, con pocas descargas (16) y sin likes, por lo que debe evaluarse con cautela y verificar su comportamiento real antes de usarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen2.5-1.5B-Instruct); metadatos del repo indican open_clip y pipeline graph-ml |
| Parametros totales | 1.543.714.304 (~1,5B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Qwen2.5-1.5B-Instruct soporta hasta 32.768 tokens, pero no se confirma para este derivado) |
| Tipos de cuantizacion | GGUF (etiqueta del repo); niveles concretos no disponibles |
| Idiomas soportados | Ingles, espanol y arabe (etiquetas en, es, ar); cobertura real no verificada |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (etiqueta); safetensors presentes en el repo (parametros reales reportados sobre safetensors) |
| Acceso | Restringido (gated): requiere aceptar condiciones en Hugging Face |
| Tamano del repositorio | 3,8 GB |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen/Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1,5 mil millones de parámetros. No se dispone de información detallada sobre la arquitectura interna del derivado ASTARX, más allá de los metadatos del repositorio que declaran la librería `open_clip` y el pipeline `graph-ml`. Esta combinación no es la habitual para un modelo de lenguaje derivado de Qwen, por lo que probablemente refleja la configuración de empaquetado o el sistema de despliegue del autor, no un cambio arquitectónico sustancial.

En cuanto al entrenamiento, la model card referencia el dataset `OpenDataArena/Spark-234K`, pero no se especifica el número de tokens, la composición del corpus, ni si se aplicaron técnicas de RLHF, DPO o ajuste supervisado adicional sobre el modelo base. Tampoco se documentan innovaciones técnicas como decodificación especulativa, atención lineal o modos de razonamiento explícitos. Las etiquetas "uncensored" y "zero-refusal" indican que el ajuste se orientó a reducir los rechazos del modelo base, pero no hay detalles sobre el método empleado ni sobre los datos usados para ello.

## Capacidades

- Generación de texto conversacional multi-turno, heredada del modelo base Qwen2.5-1.5B-Instruct.
- Ejecución de comandos en terminal y operación como agente autónomo (etiquetas "terminal-execution" y "autonomous-agent").
- Comportamiento "zero-refusal" / "uncensored": el modelo está ajustado para minimizar rechazos ante peticiones, lo que implica riesgos de seguridad que deben gestionarse externamente.
- Soporte multilingüe declarado para inglés, español y árabe (según etiquetas; cobertura real no verificada).
- Compatibilidad con endpoints (etiqueta "endpoints_compatible"), lo que facilita su despliegue mediante APIs compatibles.
- Ejecución local en macOS mediante MLX (etiqueta "mlx") y pesos en GGUF para inferencia con llama.cpp u Ollama.
- Capacidades de tool calling / function calling: no confirmadas en la información disponible, aunque el modelo base Qwen2.5-Instruct las soporta y podrían haberse conservado.

## Casos de uso

- Automatización de tareas en terminal: el modelo puede recibir instrucciones en lenguaje natural y traducirlas a comandos de shell, adecuado para scripts de administración en macOS gracias a su soporte MLX y su tamaño reducido.
- Agentes autónomos locales: al ejecutarse en un portátil con 1,5B parámetros cuantizados, permite construir agentes que operan sin conexión y sin enviar datos a la nube, útil en entornos con requisitos de privacidad.
- Asistente de desarrollo en local: con contexto conversacional y capacidad de generar código, puede integrarse en editores o terminales para sugerencias y explicaciones sin depender de APIs externas.
- Prototipado de pipelines de agente: su compatibilidad con endpoints y formato GGUF facilita montar un servidor de pruebas rápido con vLLM, llama.cpp u Ollama para validar flujos multi-paso antes de escalar a modelos mayores.
- Procesamiento multilingüe ligero: para tareas de traducción o atención al cliente en inglés, español y árabe en dispositivos con recursos limitados, siempre que se valide la calidad real en cada idioma.
- Investigación sobre alineación y rechazos: al ser un modelo "uncensored", sirve como caso de estudio para analizar cómo el ajuste afecta a la tasa de rechazos y a la seguridad de las respuestas en un modelo pequeño.
- Experimentación con graph-ml: el pipeline declarado permite explorar integraciones del modelo en grafos de cómputo o flujos de datos estructurados, aunque la documentación al respecto es inexistente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en FP16, aproximadamente 3 GB para los pesos (1,5B × 2 bytes) más overhead de contexto; en cuantización GGUF de 4 bits, alrededor de 1 GB de pesos y 1,5-2 GB en total con contexto moderado.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para FP16 (GTX 1650, RTX 3050); para cuantización 4-bit basta con 2 GB, por lo que cabe en iGPU y en Apple Silicon.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060, RTX 4090 y en chips Apple M1/M2/M3 mediante MLX.
- Opciones de despliegue: llama.cpp, Ollama (formato GGUF), MLX en macOS, y servidores compatibles con endpoints; vLLM y TGI son posibles pero no están confirmados para este derivado.
- Latencia y throughput: no disponibles; en un modelo de 1,5B cuantizado se espera decodificación de decenas de tokens por segundo en GPU de consumo, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ASTARX | ~1,5B | No disponible | Apache 2.0 | Gated en HF, 16 descargas | Derivado de Qwen2.5-1.5B-Instruct, orientado a agentes y terminal |
| Qwen2.5-1.5B-Instruct | ~1,5B | 32.768 tokens | Apache 2.0 | Abierto, ampliamente usado | Modelo base oficial, con benchmarks publicados y soporte de tool calling |
| Llama 3.2 1B Instruct | ~1,2B | 128.000 tokens | Llama 3.2 Community License | Abierto (con condiciones) | Alternativa de Meta para edge, con contexto largo |
| SmolLM2-1.7B-Instruct | ~1,7B | 8.192 tokens | Apache 2.0 | Abierto | Modelo pequeño de Hugging Face optimizado para dispositivos |

La comparación directa con benchmarks no es posible porque ASTARX no publica resultados. Frente a su modelo base, la principal diferencia es el ajuste orientado a agentes y la reducción de rechazos, a costa de transparencia y documentación.

## Limitaciones y advertencias

- Documentación muy escasa: la model card no detalla datos de entrenamiento, método de ajuste ni evaluación, lo que impide verificar afirmaciones como "zero-refusal" o el rendimiento multilingüe.
- Acceso restringido: requiere aceptar condiciones en Hugging Face, lo que añade fricción para su uso en pipelines automatizados.
- Riesgo de alucinación: al ser un modelo de 1,5B, la tasa de errores factuales es mayor que en modelos de mayor tamaño; no debe usarse sin verificación en tareas críticas.
- Comportamiento "uncensored": la reducción deliberada de rechazos puede producir contenido inapropiado o respuestas inseguras; es necesario implementar filtros y salvaguardas externas.
- Ejecución en terminal: un agente que traduce instrucciones a comandos de shell conlleva riesgos de seguridad (borrado de archivos, ejecución de comandos destructivos); debe ejecutarse en entornos aislados y con permisos mínimos.
- Idiomas: aunque se declaran inglés, español y árabe, no hay evidencia de calidad en español o árabe; el modelo base está optimizado principalmente para inglés y chino.
- Licencia Apache 2.0: permite uso comercial, pero al derivar de Qwen2.5 conviene revisar también las condiciones del modelo base y del dataset `OpenDataArena/Spark-234K`.
- Metadatos inconsistentes: la librería `open_clip` y el pipeline `graph-ml` no encajan con un modelo de lenguaje, lo que sugiere posible mala configuración del repositorio y aumenta el riesgo de problemas al cargarlo.
- Contexto no confirmado: no se especifica la longitud de contexto efectiva del derivado; asumir los 32.768 tokens del modelo base puede ser incorrecto.

## Enlaces

- Hugging Face: https://huggingface.co/ASTARX/ASTARX
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Dataset referenciado: https://huggingface.co/datasets/OpenDataArena/Spark-234K
- Repositorio del modelo base en GitHub (Qwen2.5): https://github.com/QwenLM/Qwen2.5
